"""Hard-constraint verifier and repair. Runs on every plan, LLM or baseline.

Guarantees after `verify()`:
  * every allocation names an ad in the pack and a scope that belongs to the
    case and is eligible; amount > 0;
  * each (ad, scope) allocation <= min(scope cap, active ad limit) when known;
  * total allocation <= budget; unallocated = budget - total (computed here,
    never taken from the model);
  * every JSON column is a list of objects;
  * evidence source IDs that do not exist in the pack are dropped and logged.
Each repair is recorded in `issues` so the trace and evaluator can see it.
"""
from __future__ import annotations

import re

_ID = re.compile(r"\b(?:case|scope|delivery|outcome-report|secondary-report|ad-limit|ab-test|arm|video-segment|ad|campaign)_\d+\b")


def known_ids(pack: dict) -> set[str]:
    ids = {pack["case_id"], pack["request"]["campaign_id"]}
    ids |= {s["scope_id"] for s in pack["scopes"]}
    ids |= set(pack["ads"])
    for d in pack["deliveries"] + pack["reference_deliveries"]:
        ids.add(d["delivery_id"]); ids.add(d["scope_id"])
        ids |= {o["report_id"] for o in d["all_outcome_snapshots"]}
        ids |= {s["report_id"] for s in d["all_secondary_snapshots"]}
    for l in pack["ad_limits"]:
        ids |= {v["limit_id"] for v in l["timeline"]}
    for c in pack["comparisons"]:
        ids.add(c["comparison_id"]); ids |= {a["arm_id"] for a in c["arms"]}
    for segs in pack["video_segments"].values():
        ids |= {s["segment_report_id"] for s in segs}
    if pack["brief"].get("path"):
        ids.add(pack["brief"]["path"])
    return ids


def _cap(pack: dict, ad_id: str, scope_id: str) -> float | None:
    scope = next((s for s in pack["scopes"] if s["scope_id"] == scope_id), None)
    caps = [scope["max_spend_usd"]] if scope and scope["max_spend_usd"] is not None else []
    for l in pack["ad_limits"]:
        if l["scope_id"] == scope_id and l["ad_id"] == ad_id and l["active"] and l["active"]["max_spend_usd"] is not None:
            caps.append(l["active"]["max_spend_usd"])
    return min(caps) if caps else None


def _num(x):
    return int(x) if float(x).is_integer() else round(float(x), 2)


def verify(plan: dict, pack: dict) -> tuple[dict, list[str]]:
    issues: list[str] = []
    req = pack["request"]
    budget = float(req["budget_usd"])
    scopes = {s["scope_id"]: s for s in pack["scopes"]}
    ids = known_ids(pack)

    for key in ("allocations", "decision_metrics", "creative_recommendations", "comparisons", "evidence_refs"):
        v = plan.get(key)
        if not isinstance(v, list) or not all(isinstance(x, dict) for x in v):
            issues.append(f"{key}: not a list of objects -> []")
            plan[key] = []

    merged: dict[tuple[str, str], float] = {}
    order: list[tuple[str, str]] = []
    for a in plan["allocations"]:
        ad = a.get("ad_variant_id")
        sid = (a.get("scope") or {}).get("scope_id")
        try:
            amt = float(a.get("allocation_usd"))
        except (TypeError, ValueError):
            issues.append(f"drop allocation with non-numeric amount: {a}"); continue
        if ad not in pack["ads"] or pack["ads"][ad]["ad_source"] != "campaign":
            issues.append(f"drop allocation: {ad} is not a campaign ad in this case"); continue
        if sid not in scopes:
            issues.append(f"drop allocation: {sid} is not a scope of {pack['case_id']}"); continue
        if scopes[sid]["eligible"] != 1:
            issues.append(f"drop allocation: {sid} is ineligible"); continue
        if amt <= 0:
            issues.append(f"drop non-positive allocation {ad}/{sid}"); continue
        k = (ad, sid)
        if k not in merged:
            order.append(k)
        merged[k] = merged.get(k, 0.0) + amt

    out, total = [], 0.0
    scope_used: dict[str, float] = {}
    for ad, sid in order:
        amt = merged[(ad, sid)]
        cap = _cap(pack, ad, sid)
        if cap is not None and amt > cap + 1e-9:
            issues.append(f"clamp {ad}/{sid} {amt:g} -> cap {cap:g}")
            amt = cap
        scope_cap = scopes[sid]["max_spend_usd"]
        if scope_cap is not None and scope_used.get(sid, 0.0) + amt > scope_cap + 1e-9:
            new = max(0.0, scope_cap - scope_used.get(sid, 0.0))
            issues.append(f"clamp {ad}/{sid} {amt:g} -> {new:g}: shared scope cap {scope_cap:g}")
            amt = new
        scope_used[sid] = scope_used.get(sid, 0.0) + amt
        if total + amt > budget + 1e-9:
            new = max(0.0, budget - total)
            issues.append(f"clamp {ad}/{sid} {amt:g} -> {new:g} to stay within budget")
            amt = new
        if amt <= 0:
            continue
        out.append({"ad_variant_id": ad, "scope": {"scope_id": sid}, "allocation_usd": _num(amt)})
        total += amt
    plan["allocations"] = out
    plan["unallocated_budget_usd"] = _num(round(budget - total, 2))
    # Proposed-test budget fields are arithmetic on the final rollout: compute them, don't trust them.
    for c in plan.get("comparisons") or []:
        if not isinstance(c, dict) or c.get("status") != "proposed":
            continue
        if "available_for_test_usd" in c and c["available_for_test_usd"] is not None:
            left = _num(round(budget - total, 2))
            if c["available_for_test_usd"] != left:
                issues.append(f"proposed test available_for_test_usd {c['available_for_test_usd']} -> {left} (budget left after rollout)")
                c["available_for_test_usd"] = left
        est, avail = c.get("estimated_cost_usd"), c.get("available_for_test_usd")
        if isinstance(est, (int, float)) and isinstance(avail, (int, float)) and c.get("fits_budget") is not None:
            fits = est <= avail + 1e-9
            if c["fits_budget"] != fits:
                issues.append(f"proposed test fits_budget {c['fits_budget']} -> {fits} (cost {est} vs available {avail})")
                c["fits_budget"] = fits

    for cr in plan["creative_recommendations"]:
        ad = cr.get("ad_variant_id")
        if ad is not None and ad not in pack["ads"]:
            issues.append(f"creative recommendation ad {ad!r} not in evidence -> null (new creative idea)")
            cr["ad_variant_id"] = None

    recorded = {c["comparison_id"]: c for c in pack["comparisons"] if c.get("visible", True)}
    kept = []
    for c in plan["comparisons"]:
        if c.get("status") == "analyzed" and c.get("comparison_id") not in recorded:
            issues.append(f"drop 'analyzed' comparison {c.get('comparison_id')!r}: not a completed test in the evidence")
            continue
        if c.get("status") == "analyzed":
            # Output spec: analyzed comparisons list the recorded arm IDs. Keep descriptions out of `arms`.
            arm_ids = sorted({r["arm_id"] for r in recorded[c["comparison_id"]]["arms"]})
            named = c.get("arms") or []
            if named != arm_ids and all(any(a in str(x) for x in named) for a in arm_ids):
                issues.append(f"normalize arms of {c['comparison_id']} to recorded IDs {arm_ids}")
                c["arms"] = arm_ids
        kept.append(c)
    plan["comparisons"] = kept

    refs = []
    for r in plan["evidence_refs"]:
        sid = r.get("source_id")
        if sid in ids:
            refs.append(r)
        else:
            issues.append(f"drop evidence ref with unknown source_id {sid!r}")
    plan["evidence_refs"] = refs

    if not isinstance(plan.get("rationale"), str) or not plan["rationale"].strip():
        issues.append("empty rationale"); plan["rationale"] = "See decision metrics."
    return plan, issues


def referenced_ids(text: str) -> set[str]:
    return set(_ID.findall(text or ""))
