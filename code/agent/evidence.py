"""Build the cutoff-aware evidence pack for one case.

Deterministic rules applied here (each is provable from the schema/contract):
  * a record is *visible* only if reported_on <= as_of (published by the cutoff);
  * a NULL count with settles_on is *pending*; we also record whether it settles
    by the decision deadline (it still cannot be used today);
  * an ad limit is *active* if effective_on <= as_of and reported_on <= as_of;
    the latest such version wins;
  * a scope can be funded only if it belongs to the case and eligible == 1.

Anything that needs semantic judgement (dashboard export vs signed
reconciliation, contaminated A/B arms, peer comparability) is NOT decided
silently: the default choice is recorded with `needs_judgement` so the planner
(and the evaluator) can see it.
"""
from __future__ import annotations

import re
from collections import defaultdict

from .data import Dataset

# Words that mark a snapshot as provisional / not the settled count.
_WEAK_DEF = re.compile(r"dashboard|operational|rolling|refresh time|includes repeated|pending|provisional|preliminary|raw export", re.I)
_STRONG_DEF = re.compile(r"signed|reconcil|verified|audited|settled|final|replacing", re.I)


def _visible(rec: dict, as_of: str) -> bool:
    return rec["reported_on"] <= as_of


def _pick_snapshot(snaps: list[dict], value_key: str, as_of: str, deadline: str) -> dict:
    """Return {chosen, status, alternatives, needs_judgement, note} for one (delivery, metric)."""
    vis = sorted([s for s in snaps if _visible(s, as_of)], key=lambda s: s["reported_on"])
    future = [s for s in snaps if not _visible(s, as_of)]
    out = {"chosen": None, "status": "unavailable", "needs_judgement": False,
           "visible_ids": [s["report_id"] for s in vis],
           "after_cutoff_ids": [s["report_id"] for s in future], "note": ""}
    if not vis:
        out["note"] = "no report published by as_of" + (f"; {len(future)} published later (not usable)" if future else "")
        return out
    settled = [s for s in vis if s[value_key] is not None]
    if not settled:
        p = vis[-1]
        out.update(chosen=p, status="pending",
                   note=f"pending; settles {p.get('settles_on')} "
                        f"({'by' if (p.get('settles_on') or '9999') <= deadline else 'after'} decision deadline {deadline})")
        return out
    defs = {(s.get("measurement_definition") or "") for s in settled}
    def _d(s):
        return s.get("measurement_definition") or ""
    weak_free = [s for s in settled if not _WEAK_DEF.search(_d(s))]
    strong = [s for s in weak_free if _STRONG_DEF.search(_d(s))]
    chosen = (strong or weak_free or settled)[-1]
    out.update(chosen=chosen, status="confirmed")
    if len(defs) > 1 or len(settled) > 1:
        out["needs_judgement"] = True
        out["note"] = "multiple visible snapshots; default = latest signed/non-dashboard one"
    return out


def _active_limit(versions: list[dict], as_of: str) -> tuple[dict | None, list[dict]]:
    ok = [v for v in versions if v["effective_on"] <= as_of and v["reported_on"] <= as_of]
    ok.sort(key=lambda v: (v["effective_on"], v["reported_on"], v["limit_id"]))
    return (ok[-1] if ok else None), sorted(versions, key=lambda v: (v["effective_on"], v["reported_on"]))


def build_pack(ds: Dataset, case_id: str) -> dict:
    req = ds.requests[case_id]
    as_of, deadline = req["as_of"], req["decision_deadline"]
    event, sec_metric = req["success_event"], req["secondary_metric"]
    brief = ds.briefs.get(req["campaign_id"], {})

    scope_ids = list(ds.scopes_by_case.get(case_id, []))
    mentioned_deliveries = sorted(set(re.findall(r"delivery_\d+", req["question"])))
    mentioned_ads = sorted(set(re.findall(r"\bad_\d+", req["question"])))

    # Peer ads for this campaign and any deliveries the question names explicitly.
    peer_ads = [a for a in ds.ads_by_campaign.get(req["campaign_id"], []) if ds.ads[a]["ad_source"] == "peer"]
    delivery_ids: list[str] = []
    for sid in scope_ids:
        delivery_ids += ds.deliveries_by_scope.get(sid, [])
    extra = set(mentioned_deliveries)
    for a in peer_ads:
        extra.update(ds.deliveries_by_ad.get(a, []))
    extra -= set(delivery_ids)
    extra_ids = sorted(d for d in extra if d in ds.deliveries)

    def delivery_view(did: str, role: str) -> dict:
        d = ds.deliveries[did]
        sc = ds.scopes.get(d["scope_id"], {})
        outs = ds.outcomes_by_delivery.get(did, [])
        prim_snaps = [o for o in outs if o["stage"] == "outcome"]
        prim_events = sorted({o["event"] for o in prim_snaps})
        prim = _pick_snapshot([o for o in prim_snaps if o["event"] == event] or prim_snaps, "count", as_of, deadline)
        sec = _pick_snapshot([s for s in ds.secondary_by_delivery.get(did, []) if s["metric"] == sec_metric]
                             or ds.secondary_by_delivery.get(did, []), "numerator", as_of, deadline)
        funnel = [o for o in outs if o["stage"] == "funnel" and _visible(o, as_of)]
        return {
            "delivery_id": did, "role": role, "ad_id": d["ad_id"], "scope_id": d["scope_id"],
            "scope_case_id": sc.get("case_id"), "delivery_date": d["delivery_date"],
            "impressions": d["impressions"], "clicks": d["clicks"], "interactions": d["interactions"],
            "video_starts": d["video_starts"], "spend_usd": d["spend_usd"],
            "primary": prim, "primary_events_seen": prim_events, "secondary": sec,
            "funnel": [{"report_id": f["report_id"], "event": f["event"], "count": f["count"],
                        "reported_on": f["reported_on"]} for f in funnel],
            "all_outcome_snapshots": [{k: o[k] for k in ("report_id", "event", "stage", "count", "reported_on",
                                                         "settles_on", "measurement_definition")}
                                      for o in sorted(outs, key=lambda o: o["reported_on"])],
            "all_secondary_snapshots": [{k: s[k] for k in ("report_id", "metric", "numerator", "denominator",
                                                           "window_days", "reported_on", "settles_on")}
                                        for s in sorted(ds.secondary_by_delivery.get(did, []), key=lambda s: s["reported_on"])],
        }

    deliveries = [delivery_view(d, "case") for d in delivery_ids]
    reference = [delivery_view(d, "peer_or_reference") for d in extra_ids]

    # Ad limits: per (scope, ad) active version + full timeline.
    limits = []
    for sid in scope_ids:
        by_ad = defaultdict(list)
        for l in ds.limits_by_scope.get(sid, []):
            by_ad[l["ad_id"]].append(l)
        for ad_id, versions in sorted(by_ad.items()):
            active, timeline = _active_limit(versions, as_of)
            limits.append({"scope_id": sid, "ad_id": ad_id,
                           "active": active, "timeline": timeline,
                           "needs_judgement": len(versions) > 1})

    # A/B comparisons touching any case or reference delivery.
    comp_ids = sorted({a["comparison_id"] for d in delivery_ids + extra_ids for a in ds.ab_by_delivery.get(d, [])})
    comparisons = []
    for cid in comp_ids:
        rows = ds.ab_by_comparison[cid]
        comparisons.append({"comparison_id": cid,
                            "visible": all(r["reported_on"] <= as_of for r in rows),
                            "arms": rows})

    segments = {d: sorted(ds.segments_by_delivery[d], key=lambda s: s["segment_start_ms"])
                for d in delivery_ids + extra_ids if ds.segments_by_delivery.get(d)}

    ad_ids = sorted({d["ad_id"] for d in deliveries + reference} | set(mentioned_ads) | set(peer_ads),
                    key=lambda a: int(a.split("_")[1]))
    ads = {a: ds.ads[a] for a in ad_ids if a in ds.ads}

    pack = {
        "case_id": case_id, "request": req,
        "brief": {"campaign_id": req["campaign_id"], "path": brief.get("path"), "text": brief.get("text", "")},
        "scopes": [ds.scopes[s] for s in scope_ids],
        "deliveries": deliveries, "reference_deliveries": reference,
        "ad_limits": limits, "comparisons": comparisons, "video_segments": segments, "ads": ads,
        "mentioned": {"deliveries": mentioned_deliveries, "ads": mentioned_ads},
    }
    pack["cells"] = compute_cells(pack)
    return pack


def _rate(num, den):
    return round(100.0 * num / den, 2) if (num is not None and den) else None


def compute_cells(pack: dict) -> list[dict]:
    """Aggregate per (ad, scope) using the default snapshot choice. Pure arithmetic."""
    req = pack["request"]
    op, limit = req["secondary_operator"], req["secondary_limit_pct"]
    scopes = {s["scope_id"]: s for s in pack["scopes"]}
    lim = {(l["scope_id"], l["ad_id"]): l["active"] for l in pack["ad_limits"]}
    groups = defaultdict(list)
    for d in pack["deliveries"]:
        groups[(d["ad_id"], d["scope_id"])].append(d)
    cells = []
    for (ad_id, sid), ds_ in sorted(groups.items()):
        spend = round(sum(d["spend_usd"] for d in ds_), 2)
        p_status = {d["primary"]["status"] for d in ds_}
        s_status = {d["secondary"]["status"] for d in ds_}
        outcomes = sum(d["primary"]["chosen"]["count"] for d in ds_) if p_status == {"confirmed"} else None
        if s_status == {"confirmed"}:
            num = sum(d["secondary"]["chosen"]["numerator"] for d in ds_)
            den = sum(d["secondary"]["chosen"]["denominator"] or 0 for d in ds_)
            sec_val = _rate(num, den)
        else:
            num = den = sec_val = None
        p_stat = "confirmed" if p_status == {"confirmed"} else ("pending" if "pending" in p_status else "unavailable")
        s_stat = "confirmed" if sec_val is not None else ("pending" if "pending" in s_status else "unavailable")
        meets = None
        if sec_val is not None and limit is not None:
            meets = sec_val <= limit if op == "<=" else sec_val >= limit
        cpo = round(spend / outcomes, 2) if outcomes else None
        sc = scopes.get(sid, {})
        active = lim.get((sid, ad_id))
        caps = [c for c in (sc.get("max_spend_usd"), active["max_spend_usd"] if active else None) if c is not None]
        cells.append({
            "ad_id": ad_id, "scope_id": sid, "delivery_ids": [d["delivery_id"] for d in ds_],
            "eligible": sc.get("eligible") == 1, "scope_cap_usd": sc.get("max_spend_usd"),
            "active_limit_id": active["limit_id"] if active else None,
            "active_limit_usd": active["max_spend_usd"] if active else None,
            "active_limit_capacity": active["remaining_capacity"] if active else None,
            "fundable_usd": min(caps) if caps else None,
            "spend_usd": spend, "qualifying_outcomes": outcomes, "primary_status": p_stat,
            "cost_per_outcome": cpo,
            "outcomes_per_dollar": round(outcomes / spend, 6) if (outcomes is not None and spend) else None,
            "secondary_num": num, "secondary_den": den, "secondary_value_pct": sec_val,
            "secondary_status": s_stat, "meets_limit": meets,
            "primary_report_ids": [d["primary"]["chosen"]["report_id"] for d in ds_ if d["primary"]["chosen"]],
            "secondary_report_ids": [d["secondary"]["chosen"]["report_id"] for d in ds_ if d["secondary"]["chosen"]],
            "needs_judgement": any(d["primary"]["needs_judgement"] or d["secondary"]["needs_judgement"] for d in ds_),
        })
    return cells
