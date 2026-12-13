"""E0: deterministic baseline planner.

Purpose: (1) a guaranteed-valid submission at all times, (2) the floor every
LLM variant must beat, (3) the fallback when an LLM call fails.

Policy (objective-aware, constraint-first):
  * candidates = cells in eligible scopes of this case, with a confirmed primary
    count > 0, a confirmed secondary that meets the limit, and a positive cap;
  * per scope keep the most efficient candidate (lowest cost per outcome;
    for net_value with a known unit value, the highest net value per dollar);
  * fill scopes in order of efficiency up to min(scope cap, active ad limit),
    never past the budget; everything else stays unallocated.
It does not read the question text, so it ignores case-specific rules; that is
exactly what the LLM planner is for.
"""
from __future__ import annotations


def _efficiency(cell: dict, req: dict) -> float | None:
    if not cell["qualifying_outcomes"] or not cell["spend_usd"]:
        return None
    opd = cell["qualifying_outcomes"] / cell["spend_usd"]
    if req["objective"] == "net_value" and req.get("outcome_value_usd"):
        unit = req["outcome_value_usd"] - (req.get("incentive_cost_usd") or 0)
        net = unit * opd - 1.0  # net value per incremental dollar
        return net if net > 0 else None
    return opd


def metric_entry(cell: dict, req: dict) -> dict:
    obj = req["objective"]
    if obj == "max_confirmed_outcomes":
        prim = {"name": obj, "value": cell["qualifying_outcomes"], "unit": "count"}
    else:
        prim = {"name": "cost_per_outcome", "value": cell["cost_per_outcome"], "unit": "USD"}
    prim["status"] = cell["primary_status"] if prim["value"] is not None else (
        cell["primary_status"] if cell["primary_status"] != "confirmed" else "unavailable")
    return {
        "ad_variant_id": cell["ad_id"], "scope": {"scope_id": cell["scope_id"]},
        "spend_usd": cell["spend_usd"], "qualifying_outcomes": cell["qualifying_outcomes"],
        "primary": prim,
        "secondary": {"name": req["secondary_metric"], "value": cell["secondary_value_pct"], "unit": "percent",
                      "status": cell["secondary_status"], "operator": req["secondary_operator"],
                      "limit": req["secondary_limit_pct"], "meets_limit": cell["meets_limit"]},
    }


def plan(pack: dict) -> dict:
    req = pack["request"]
    budget = float(req["budget_usd"])
    cells = [c for c in pack["cells"] if c["eligible"]]
    cands = []
    for c in cells:
        if c["primary_status"] != "confirmed" or c["meets_limit"] is not True:
            continue
        # No scope cap and no ad limit means no limit below the budget (fundable_usd is None);
        # an explicit cap or limit of 0 means closed.
        if c["fundable_usd"] is not None and c["fundable_usd"] <= 0:
            continue
        eff = _efficiency(c, req)
        if eff is not None:
            cands.append((eff, c))

    # Greedy by efficiency. The scope cap is shared by every ad in the scope;
    # an active ad limit caps only that ad. Leftover scope room can go to the
    # next qualifying ad in the same scope.
    scope_room = {s["scope_id"]: s["max_spend_usd"] for s in pack["scopes"]}
    allocations, remaining, refs = [], budget, [
        {"source_id": pack["case_id"], "detail": f"Budget ${budget:g}; objective {req['objective']}; "
                                                f"{req['secondary_metric']} {req['secondary_operator']} {req['secondary_limit_pct']}%; cutoff {req['as_of']}."}]
    for eff, c in sorted(cands, key=lambda t: -t[0]):
        room = scope_room.get(c["scope_id"])
        caps = [x for x in (c["active_limit_usd"], room, remaining) if x is not None]
        amt = min(caps)
        if amt <= 0:
            continue
        allocations.append({"ad_variant_id": c["ad_id"], "scope": {"scope_id": c["scope_id"]},
                            "allocation_usd": round(amt, 2)})
        remaining -= amt
        if room is not None:
            scope_room[c["scope_id"]] = room - amt

    metrics = [metric_entry(c, req) for c in cells]
    seen = set()
    for c in cells:
        for sid in [c["scope_id"], *c["primary_report_ids"], *c["secondary_report_ids"],
                    *([c["active_limit_id"]] if c["active_limit_id"] else [])]:
            if sid in seen:
                continue
            seen.add(sid)
            refs.append({"source_id": sid, "detail": f"Supports {c['ad_id']} in {c['scope_id']}."})

    if allocations:
        funded = ", ".join(f"{a['ad_variant_id']} in {a['scope']['scope_id']} (${a['allocation_usd']:g})" for a in allocations)
        rationale = (f"Fund {funded}: lowest settled cost per outcome among eligible ads that pass the "
                     f"{req['secondary_metric']} limit, capped at each placement's active limit. "
                     f"Pending or failing results are not funded; the rest stays unallocated.")
    else:
        rationale = ("No eligible ad has a settled primary result that also passes the secondary limit by the cutoff, "
                     "so the budget stays unallocated until those results settle.")
    return {"allocations": allocations, "decision_metrics": metrics, "creative_recommendations": [],
            "comparisons": [], "evidence_refs": refs, "rationale": rationale}
