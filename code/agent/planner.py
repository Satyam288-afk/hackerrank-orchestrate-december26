"""LLM planner: evidence pack -> structured plan.

The model does the judgement (question rules, authoritative snapshots, A/B
validity, creative and test design, rationale). Code supplies every fact,
re-checks the model's arithmetic, and the verifier enforces hard limits after.
On any model failure the deterministic baseline plan is used instead.
"""
from __future__ import annotations

import ast
import json
import operator
from pathlib import Path

from . import baseline
from .llm import Backend

PROMPT_DIR = Path(__file__).resolve().parents[1] / "prompts"
NOTES_PATH = Path(__file__).resolve().parents[1] / ".creative_cache" / "creative_notes.json"
_NOTES: dict | None = None


def creative_notes() -> dict:
    global _NOTES
    if _NOTES is None:
        _NOTES = json.loads(NOTES_PATH.read_text()) if NOTES_PATH.exists() else {"videos": {}, "images": {}}
    return _NOTES


def notes_for_ads(ads: dict) -> dict:
    """Per-ad creative description from the cached vision pass; explicit when not inspected."""
    n, out = creative_notes(), {}
    missing = set(n.get("missing_media", []))
    for ad_id, ad in ads.items():
        mp = ad.get("media_path") or ""
        if not mp:
            out[ad_id] = {"format": "text only", "inspected": True}
        elif mp in n.get("videos", {}):
            v = n["videos"][mp]
            out[ad_id] = {"format": "video", "inspected": True, "duration_s": v.get("duration_s"),
                          "opening_0_3s": v.get("opening_0_3s"), "product_first_visible": v.get("product_first_visible"),
                          "offer_or_cta_text": v.get("offer_or_cta_text"), "timeline": v.get("timeline")}
        elif mp in n.get("images", {}):
            out[ad_id] = {"format": "image", "inspected": True,
                          **{k: v for k, v in n["images"][mp].items() if k != "file"}}
        elif "\n" in mp:
            cards = [m.strip() for m in mp.split("\n") if m.strip()]
            out[ad_id] = {"format": f"carousel of {len(cards)} images",
                          "inspected": all(c in n.get("images", {}) for c in cards),
                          "cards": [{"card": i + 1, **{k: v for k, v in n.get("images", {}).get(c, {"subject": "not described"}).items()
                                                      if k != "file"}} for i, c in enumerate(cards)]}
        else:
            out[ad_id] = {"format": "video" if mp.endswith(".mp4") else "image", "inspected": False,
                          "reason": "media file missing from dataset" if mp in missing else "not yet described"}
    return out
SYSTEM_PROMPT = (PROMPT_DIR / "planner_system.md").read_text(encoding="utf-8")

_OBJ = {"type": "object"}
_SCOPE = {"type": "object", "properties": {"scope_id": {"type": "string"}}, "required": ["scope_id"]}
_METRIC = {"type": "object", "properties": {
    "name": {"type": "string"}, "value": {"type": ["number", "null"]}, "unit": {"type": "string"},
    "status": {"type": "string", "enum": ["confirmed", "pending", "unavailable", "partial_window", "projected"]},
    "operator": {"type": "string"}, "limit": {"type": ["number", "null"]},
    "meets_limit": {"type": ["boolean", "null"]}}, "required": ["name", "value", "unit", "status"]}

PLAN_SCHEMA = {
    "type": "object",
    "properties": {
        "question_rules": {"type": "array", "items": {"type": "string"},
                           "description": "Case-specific rules found in the question, restated precisely."},
        "snapshot_overrides": {"type": "array", "items": {"type": "object", "properties": {
            "delivery_id": {"type": "string"}, "use_report_id": {"type": "string"}, "reason": {"type": "string"}},
            "required": ["delivery_id", "use_report_id", "reason"]}},
        "computations": {"type": "array", "items": {"type": "object", "properties": {
            "label": {"type": "string"}, "expression": {"type": "string"}, "result": {"type": "number"}},
            "required": ["label", "expression", "result"]}},
        "allocations": {"type": "array", "items": {"type": "object", "properties": {
            "ad_variant_id": {"type": "string"}, "scope": _SCOPE, "allocation_usd": {"type": "number"}},
            "required": ["ad_variant_id", "scope", "allocation_usd"]}},
        "decision_metrics": {"type": "array", "items": {"type": "object", "properties": {
            "ad_variant_id": {"type": "string"}, "scope": _SCOPE,
            "spend_usd": {"type": ["number", "null"]}, "qualifying_outcomes": {"type": ["number", "null"]},
            "primary": _METRIC, "secondary": _METRIC}, "required": ["ad_variant_id", "scope", "primary", "secondary"]}},
        "creative_recommendations": {"type": "array", "items": {"type": "object", "properties": {
            "ad_variant_id": {"type": ["string", "null"]}, "element": {"type": "string"},
            "proposed_change": {"type": "string"}, "reference": {"type": ["string", "null"]},
            "reason": {"type": "string"}, "source_id": {"type": ["string", "null"]}},
            "required": ["ad_variant_id", "element", "proposed_change"]}},
        "comparisons": {"type": "array", "items": {"type": "object", "properties": {
            "status": {"type": "string", "enum": ["analyzed", "proposed"]},
            "comparison_id": {"type": ["string", "null"]},
            "arms": {"type": "array", "items": {"type": "string"}},
            "varied": {"type": "array", "items": {"type": "string"}},
            "held_fixed": {"type": "array", "items": {"type": "string"}},
            "finding": {"type": "string"}, "decision_rule": {"type": "string"},
            "estimated_cost_usd": {"type": ["number", "null"]}, "available_for_test_usd": {"type": ["number", "null"]},
            "fits_budget": {"type": ["boolean", "null"]}, "fits_deadline": {"type": ["boolean", "null"]}},
            "required": ["status", "comparison_id", "arms", "varied", "held_fixed"]}},
        "unfunded_candidates": {"type": "array", "items": {"type": "object", "properties": {
            "ad_variant_id": {"type": "string"}, "scope_id": {"type": "string"}, "reason": {"type": "string"}},
            "required": ["ad_variant_id", "scope_id", "reason"]}},
        "evidence_refs": {"type": "array", "items": {"type": "object", "properties": {
            "source_id": {"type": "string"}, "detail": {"type": "string"}}, "required": ["source_id", "detail"]}},
        "rationale": {"type": "string"},
    },
    "required": ["question_rules", "computations", "allocations", "unfunded_candidates", "decision_metrics", "creative_recommendations",
                 "comparisons", "evidence_refs", "rationale"],
}


def _table(rows: list[dict], cols: list[str]) -> dict:
    """Column-header table: the same facts as a list of dicts at far fewer tokens."""
    return {"cols": cols, "rows": [[r.get(c) for c in cols] for r in rows]}


def render_pack(pack: dict, base_plan: dict) -> str:
    """Compact, deterministic rendering (stable order) so identical cases hit the cache.
    Leakage guard: nothing published after as_of is included."""
    req = pack["request"]
    as_of = req["as_of"]

    def vis(rows):
        return [r for r in rows if r["reported_on"] <= as_of]

    def note(n):
        return n.split("; ")[0] if "published later" in n else n

    defs: dict[str, str] = {}

    def def_id(text):
        if not text:
            return None
        for k, v in defs.items():
            if v == text:
                return k
        k = f"D{len(defs) + 1}"; defs[k] = text
        return k

    def deliveries(ds_):
        dl, outs, secs = [], [], []
        for d in ds_:
            dl.append({**{k: d[k] for k in ("delivery_id", "ad_id", "scope_id", "scope_case_id", "delivery_date",
                                            "impressions", "clicks", "interactions", "video_starts", "spend_usd")},
                       "default_primary": f"{(d['primary']['chosen'] or {}).get('report_id')} {d['primary']['status']} {note(d['primary']['note'])}".strip(),
                       "default_secondary": f"{(d['secondary']['chosen'] or {}).get('report_id')} {d['secondary']['status']} {note(d['secondary']['note'])}".strip()})
            for o in vis(d["all_outcome_snapshots"]):
                outs.append({**o, "delivery_id": d["delivery_id"], "definition": def_id(o["measurement_definition"])})
            for x in vis(d["all_secondary_snapshots"]):
                secs.append({**x, "delivery_id": d["delivery_id"]})
        return {"deliveries": _table(dl, ["delivery_id", "ad_id", "scope_id", "scope_case_id", "delivery_date", "impressions",
                                          "clicks", "interactions", "video_starts", "spend_usd", "default_primary", "default_secondary"]),
                "outcome_snapshots": _table(outs, ["report_id", "delivery_id", "event", "stage", "count", "reported_on",
                                                   "settles_on", "definition"]),
                "secondary_snapshots": _table(secs, ["report_id", "delivery_id", "metric", "numerator", "denominator",
                                                     "window_days", "reported_on", "settles_on"])}

    # Creative: describe each distinct media file once; ads point to it.
    notes = notes_for_ads(pack["ads"])
    media_key, creatives = {}, {}
    for ad_id, ad in pack["ads"].items():
        mp = ad.get("media_path") or f"text:{ad_id}"
        if mp not in media_key:
            media_key[mp] = f"M{len(media_key) + 1}"
            creatives[media_key[mp]] = notes[ad_id]
    ads = [{"ad_id": a, "brand": ad["brand"], "ad_source": ad["ad_source"], "cta": ad["cta"], "copy": ad["ad_copy"],
            "creative": media_key[ad.get("media_path") or f"text:{a}"]} for a, ad in pack["ads"].items()]

    cell_cols = ["ad_id", "scope_id", "eligible", "scope_cap_usd", "active_limit_id", "active_limit_usd",
                 "active_limit_capacity", "fundable_usd", "spend_usd", "qualifying_outcomes", "primary_status",
                 "cost_per_outcome", "secondary_num", "secondary_den", "secondary_value_pct", "secondary_status",
                 "meets_limit", "delivery_ids", "primary_report_ids", "secondary_report_ids"]
    scope_cols = ["scope_id", "country", "region", "audience", "platform", "channel", "device", "os", "language",
                  "age_band", "eligible", "max_spend_usd"]
    view = {
        "request": req,
        "brief": pack["brief"]["text"],
        "scopes": _table(pack["scopes"], scope_cols),
        "cells": _table(pack["cells"], cell_cols),
        "case_evidence": deliveries(pack["deliveries"]),
        "reference_evidence": deliveries(pack["reference_deliveries"]) if pack["reference_deliveries"] else None,
        "measurement_definitions": defs,
        "ad_limits": _table([{**v, "active": v["limit_id"] == (l["active"] or {}).get("limit_id")}
                             for l in pack["ad_limits"] for v in vis(l["timeline"])],
                            ["limit_id", "scope_id", "ad_id", "max_spend_usd", "remaining_capacity", "effective_on",
                             "reported_on", "active", "reason"]),
        "comparisons": [c for c in pack["comparisons"] if c["visible"]],
        "video_segments": {k: _table(vis(v), ["segment_report_id", "segment_start_ms", "segment_end_ms",
                                              "playbacks_at_start", "playbacks_at_end", "cta_clicks", "reported_on"])
                           for k, v in pack["video_segments"].items() if vis(v)},
        "ads": ads,
        "creatives": creatives,
        "baseline_plan": {"allocations": base_plan["allocations"]},
    }
    return ("EVIDENCE PACK (JSON; tables use cols/rows). Produce the plan for this request.\n"
            + json.dumps(view, ensure_ascii=False, separators=(",", ":"), default=str))


_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.USub: operator.neg, ast.UAdd: operator.pos, ast.FloorDiv: operator.floordiv}


def safe_eval(expr: str) -> float:
    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in _OPS:
            return _OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in _OPS:
            return _OPS[type(n.op)](ev(n.operand))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("floor", "ceil", "min", "max", "round"):
            import math
            f = {"floor": math.floor, "ceil": math.ceil, "min": min, "max": max, "round": round}[n.func.id]
            return f(*[ev(a) for a in n.args])
        raise ValueError(f"disallowed expression node {type(n).__name__}")
    return ev(ast.parse(expr.replace("×", "*").replace("÷", "/").replace("$", "").replace(",", ""), mode="eval"))


def check_computations(comps: list[dict]) -> list[str]:
    issues = []
    for c in comps or []:
        try:
            v = safe_eval(str(c.get("expression", "")))
        except Exception as e:  # noqa: BLE001
            issues.append(f"computation '{c.get('label')}' not evaluable: {e}")
            continue
        r = c.get("result")
        if not isinstance(r, (int, float)) or abs(v - r) > max(0.011, 1e-6 * abs(v)):
            issues.append(f"computation '{c.get('label')}': {c.get('expression')} = {v:.4g}, model said {r}")
    return issues


def skipped_candidates(d: dict, pack: dict) -> list[str]:
    """Eligible cells with confirmed primary and passing settled secondary that the model
    neither funded nor explained in unfunded_candidates. Flags oversights, never decides."""
    funded = {(a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id")) for a in d.get("allocations", [])}
    explained = {(u.get("ad_variant_id"), u.get("scope_id")) for u in d.get("unfunded_candidates", [])}
    out = []
    for c in pack["cells"]:
        k = (c["ad_id"], c["scope_id"])
        if (c["eligible"] and c["primary_status"] == "confirmed" and c["meets_limit"] is True
                and (c["fundable_usd"] or 0) > 0 and k not in funded and k not in explained):
            out.append(f"{c['ad_id']} in {c['scope_id']}: cost per outcome {c['cost_per_outcome']}, "
                       f"{c['secondary_value_pct']}% secondary (passes), fundable ${c['fundable_usd']:g}")
    return out


def _review_message(user: str, d: dict, problems: list[str]) -> str:
    return (user + "\n\nREVIEW FEEDBACK ON YOUR PREVIOUS PLAN (from automated checks):\n"
            + "\n".join(f"- {p}" for p in problems)
            + "\nYour previous plan was:\n" + json.dumps({k: d.get(k) for k in ("allocations", "unfunded_candidates", "rationale")},
                                                        ensure_ascii=False)
            + "\nRe-examine the evidence. Either revise the plan, or keep it and record the specific reason for each "
              "candidate in unfunded_candidates. Return the complete plan.")


def plan(pack: dict, backend: Backend, review: bool = True) -> tuple[dict, dict]:
    base = baseline.plan(pack)
    user = render_pack(pack, base)
    res = backend.complete(SYSTEM_PROMPT, user, PLAN_SCHEMA)
    meta = {"backend": backend.name, "model": res.model, "usage": res.usage, "latency_s": res.latency_s,
            "cached": res.cached, "error": res.error, "prompt_chars": len(SYSTEM_PROMPT) + len(user), "calls": 1}
    if res.data is None:
        meta["fallback"] = "baseline"
        return base, meta
    d = res.data
    problems = skipped_candidates(d, pack) and [f"Qualifying candidate neither funded nor explained: {x}"
                                                 for x in skipped_candidates(d, pack)]
    problems = (problems or []) + [f"Arithmetic mismatch: {x}" for x in check_computations(d.get("computations", []))]
    meta["review_problems"] = problems
    if review and problems:
        res2 = backend.complete(SYSTEM_PROMPT, _review_message(user, d, problems), PLAN_SCHEMA)
        meta["calls"] = 2
        meta["review_usage"] = res2.usage
        meta["review_latency_s"] = res2.latency_s
        meta["review_error"] = res2.error
        if res2.data is not None:
            meta["first_plan_allocations"] = d.get("allocations")
            d = res2.data
            meta["review_problems_after"] = skipped_candidates(d, pack)
    meta["unfunded_candidates"] = d.get("unfunded_candidates", [])
    meta["question_rules"] = d.get("question_rules", [])
    meta["snapshot_overrides"] = d.get("snapshot_overrides", [])
    meta["computations"] = d.get("computations", [])
    meta["computation_issues"] = check_computations(d.get("computations", []))
    out = {k: d.get(k, []) for k in ("allocations", "decision_metrics", "creative_recommendations",
                                     "comparisons", "evidence_refs")}
    out["rationale"] = d.get("rationale", "")
    meta["postprocess"] = complete_metrics_and_refs(out, pack)
    return out, meta


def complete_metrics_and_refs(out: dict, pack: dict) -> dict:
    """Deterministic completion, never overriding the model:
    * add a decision_metrics row (code-computed) for every eligible (ad, scope) cell the model left out;
    * cite the scope, the primary and secondary reports and the active limit behind every metric row
      and allocation, using only records visible at as_of."""
    req = pack["request"]
    as_of = req["as_of"]
    have = {(m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")) for m in out["decision_metrics"]}
    added_m = 0
    for c in pack["cells"]:
        if c["eligible"] and (c["ad_id"], c["scope_id"]) not in have:
            out["decision_metrics"].append(baseline.metric_entry(c, req)); added_m += 1
    # The compact prompt labels distinct media files M1, M2, ...; translate any such
    # citation back to the ad(s) that use that media, so the creative citation survives.
    mkey, seen = {}, {}
    for ad_id, ad in pack["ads"].items():
        mp = ad.get("media_path") or f"text:{ad_id}"
        if mp not in seen:
            seen[mp] = f"M{len(seen) + 1}"
        mkey.setdefault(seen[mp], []).append(ad_id)
    fixed = []
    for r in out["evidence_refs"]:
        sid = r.get("source_id")
        if sid in mkey:
            for ad_id in mkey[sid]:
                fixed.append({"source_id": ad_id, "detail": f"Creative ({pack['ads'][ad_id]['media_path'] or 'text only'}): "
                                                             + str(r.get("detail", ""))})
        else:
            fixed.append(r)
    out["evidence_refs"] = fixed
    for cr in out.get("creative_recommendations", []):
        if cr.get("source_id") in mkey:
            cr["source_id"] = mkey[cr["source_id"]][0]
    cited = {r.get("source_id") for r in out["evidence_refs"]}
    late = set()
    for dv in pack["deliveries"] + pack["reference_deliveries"]:
        late |= {s["report_id"] for s in dv["all_outcome_snapshots"] + dv["all_secondary_snapshots"] if s["reported_on"] > as_of}
    dropped_late = [r.get("source_id") for r in out["evidence_refs"] if r.get("source_id") in late]
    out["evidence_refs"] = [r for r in out["evidence_refs"] if r.get("source_id") not in late]
    cells = {(c["ad_id"], c["scope_id"]): c for c in pack["cells"]}
    scopes = {s["scope_id"]: s for s in pack["scopes"]}
    if pack["case_id"] not in cited:
        out["evidence_refs"].insert(0, {"source_id": pack["case_id"], "detail":
            f"Budget ${req['budget_usd']:g}, objective {req['objective']}, {req['secondary_metric']} "
            f"{req['secondary_operator']} {req['secondary_limit_pct']}%, cutoff {as_of}."})
        cited.add(pack["case_id"])
    keys = [(m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")) for m in out["decision_metrics"]]
    keys += [(a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id")) for a in out["allocations"]]
    added_r = 0

    def add(sid, detail):
        nonlocal added_r
        if sid and sid not in cited and sid not in late:
            out["evidence_refs"].append({"source_id": sid, "detail": detail}); cited.add(sid); added_r += 1

    for ad, sid in keys:
        c = cells.get((ad, sid))
        sc = scopes.get(sid)
        if sc:
            cap = f"spend cap ${sc['max_spend_usd']:g}" if sc["max_spend_usd"] is not None else "no spend cap"
            add(sid, f"{'Eligible' if sc['eligible'] == 1 else 'Ineligible'} placement in {sc['region'] or sc['country']} "
                     f"({sc['audience']}; {sc['os'] or ''} {sc['language'] or ''} {sc['age_band'] or ''}); {cap}.")
        if not c:
            continue
        for rid in c["primary_report_ids"]:
            add(rid, f"{req['success_event']} count for {ad} in {sid}: {c['qualifying_outcomes']} on ${c['spend_usd']:g} "
                     f"({c['primary_status']}).")
        for rid in c["secondary_report_ids"]:
            val = (f"{c['secondary_num']} of {c['secondary_den']} = {c['secondary_value_pct']}%"
                   if c["secondary_value_pct"] is not None else c["secondary_status"])
            add(rid, f"{req['secondary_metric']} for {ad} in {sid}: {val}.")
        if c["active_limit_id"]:
            add(c["active_limit_id"], f"Active limit for {ad} in {sid}: ${c['active_limit_usd']:g}."
                if c["active_limit_usd"] is not None else f"Active limit for {ad} in {sid}.")
    return {"metrics_added": added_m, "refs_added": added_r, "late_refs_dropped": dropped_late}
