"""Evaluator for the campaign allocation agent.

Layers (deterministic unless noted):
  1. contract    — header, row count, case coverage, JSON arrays of objects, compact JSON, LF
  2. constraints — eligibility, scope ownership, caps, budget reconcile, cited IDs exist,
                   no evidence published after as_of cited as support, metric fidelity
  3. agreement   — against sample_output.csv (only for sample cases)
  4. judge       — LLM rubric (added separately; see judge.py)

    python3 code/evaluation/main.py --pred output.csv --traces code/traces/<run_id>
    python3 code/evaluation/main.py --pred sample_pred.csv --split sample --traces code/traces/<run_id>
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from agent.data import REPO_ROOT, load  # noqa: E402
from agent.evidence import build_pack  # noqa: E402
from agent.verifier import _cap, known_ids  # noqa: E402
from agent.writer import HEADER  # noqa: E402

JSON_COLS = [c for c in HEADER if c.endswith("_json")]
TOL = 0.011


# ---------------------------------------------------------------- 1. contract
def contract(pred_path: Path, expected_ids: list[str]) -> tuple[list[str], dict[str, dict]]:
    errs: list[str] = []
    raw = pred_path.read_bytes()
    if b"\r\n" in raw:
        errs.append("file uses CRLF line endings")
    try:
        raw.decode("utf-8")
    except UnicodeDecodeError:
        errs.append("file is not UTF-8")
    with open(pred_path, newline="", encoding="utf-8") as f:
        rdr = csv.DictReader(f)
        if rdr.fieldnames != HEADER:
            errs.append(f"header mismatch: {rdr.fieldnames}")
        rows = list(rdr)
    by_id: dict[str, dict] = {}
    for r in rows:
        if r["case_id"] in by_id:
            errs.append(f"duplicate case_id {r['case_id']}")
        by_id[r["case_id"]] = r
    missing = [c for c in expected_ids if c not in by_id]
    extra = [c for c in by_id if c not in set(expected_ids)]
    if len(rows) != len(expected_ids):
        errs.append(f"row count {len(rows)} != {len(expected_ids)}")
    if missing:
        errs.append(f"{len(missing)} missing case_ids e.g. {missing[:3]}")
    if extra:
        errs.append(f"{len(extra)} unexpected case_ids e.g. {extra[:3]}")
    for cid, r in by_id.items():
        for col in JSON_COLS:
            try:
                v = json.loads(r[col])
            except json.JSONDecodeError:
                errs.append(f"{cid}.{col}: invalid JSON"); continue
            if not isinstance(v, list) or not all(isinstance(x, dict) for x in v):
                errs.append(f"{cid}.{col}: not an array of objects")
            if "\n" in r[col] or ": " in r[col].replace('": "', '":"') and r[col] != json.dumps(v, ensure_ascii=False, separators=(",", ":")):
                errs.append(f"{cid}.{col}: JSON not compact")
        try:
            float(r["unallocated_budget_usd"])
        except ValueError:
            errs.append(f"{cid}: unallocated_budget_usd not numeric")
        if not r["rationale"].strip():
            errs.append(f"{cid}: empty rationale")
    return errs, by_id


# ------------------------------------------------------------- 2. constraints
def constraints(row: dict, pack: dict) -> dict:
    req = pack["request"]
    budget = float(req["budget_usd"])
    scopes = {s["scope_id"]: s for s in pack["scopes"]}
    allocs = json.loads(row["allocations_json"])
    fails, warns = [], []
    total = 0.0
    for a in allocs:
        ad, sid, amt = a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"), a.get("allocation_usd")
        if not isinstance(amt, (int, float)) or amt <= 0:
            fails.append(f"bad amount {amt} for {ad}/{sid}"); continue
        total += amt
        if sid not in scopes:
            fails.append(f"{sid} not a scope of this case")
        elif scopes[sid]["eligible"] != 1:
            fails.append(f"{sid} ineligible")
        if ad not in pack["ads"] or pack["ads"][ad]["ad_source"] != "campaign":
            fails.append(f"{ad} not a campaign ad of this case")
        cap = _cap(pack, ad, sid) if sid in scopes else None
        if cap is not None and amt > cap + 1e-6:
            fails.append(f"{ad}/{sid} ${amt} > cap ${cap}")
        cell = next((c for c in pack["cells"] if c["ad_id"] == ad and c["scope_id"] == sid), None)
        if cell and cell["meets_limit"] is False:
            warns.append(f"funded {ad}/{sid} whose default-snapshot secondary fails the limit")
        if cell and cell["secondary_status"] != "confirmed":
            warns.append(f"funded {ad}/{sid} with {cell['secondary_status']} secondary")
        if not cell:
            warns.append(f"funded {ad}/{sid} with no delivery history in that scope")
    per_scope: dict[str, float] = {}
    for a in allocs:
        sid = (a.get("scope") or {}).get("scope_id")
        if isinstance(a.get("allocation_usd"), (int, float)):
            per_scope[sid] = per_scope.get(sid, 0.0) + a["allocation_usd"]
    for sid, used in per_scope.items():
        cap = scopes.get(sid, {}).get("max_spend_usd")
        if cap is not None and used > cap + 1e-6:
            fails.append(f"{sid} total ${used:g} > shared scope cap ${cap:g}")
    unalloc = float(row["unallocated_budget_usd"])
    if total > budget + 1e-6:
        fails.append(f"total ${total:g} > budget ${budget:g}")
    if abs(total + unalloc - budget) > 0.011:
        fails.append(f"reconcile: {total:g} + {unalloc:g} != {budget:g}")

    ids = known_ids(pack)
    refs = json.loads(row["evidence_refs_json"])
    unknown = [r.get("source_id") for r in refs if r.get("source_id") not in ids]
    if unknown:
        fails.append(f"unknown evidence ids {unknown[:3]}")
    late = set()
    for d in pack["deliveries"] + pack["reference_deliveries"]:
        late |= set(d["primary"]["after_cutoff_ids"]) | set(d["secondary"]["after_cutoff_ids"])
    cited_late = [r["source_id"] for r in refs if r.get("source_id") in late]
    if cited_late:
        warns.append(f"cites reports published after as_of: {cited_late[:3]}")

    # metric fidelity vs default-snapshot cells (warn only: the agent may justify another snapshot)
    mism = 0
    for m in json.loads(row["decision_metrics_json"]):
        cell = next((c for c in pack["cells"] if c["ad_id"] == m.get("ad_variant_id")
                     and c["scope_id"] == (m.get("scope") or {}).get("scope_id")), None)
        if not cell:
            continue
        sv = (m.get("secondary") or {}).get("value")
        if sv is not None and cell["secondary_value_pct"] is not None and abs(sv - cell["secondary_value_pct"]) > TOL:
            mism += 1
    if mism:
        warns.append(f"{mism} secondary values differ from default-snapshot recomputation")
    return {"fails": fails, "warns": warns, "allocated": round(total, 2), "budget": budget,
            "n_alloc": len(allocs)}


# --------------------------------------------------------------- 3. agreement
def agreement(pred: dict, gold: dict) -> dict:
    pa = {(a["ad_variant_id"], a["scope"]["scope_id"]): float(a["allocation_usd"]) for a in json.loads(pred["allocations_json"])}
    ga = {(a["ad_variant_id"], a["scope"]["scope_id"]): float(a["allocation_usd"]) for a in json.loads(gold["allocations_json"])}
    keys = set(pa) | set(ga)
    jac = len(set(pa) & set(ga)) / len(keys) if keys else 1.0
    l1 = sum(abs(pa.get(k, 0) - ga.get(k, 0)) for k in keys)
    gm = {(m["ad_variant_id"], m["scope"]["scope_id"]): m for m in json.loads(gold["decision_metrics_json"])}
    pm = {(m["ad_variant_id"], m["scope"]["scope_id"]): m for m in json.loads(pred["decision_metrics_json"])}
    hit = tot = 0
    for k, g in gm.items():
        for part in ("primary", "secondary"):
            gv = (g.get(part) or {}).get("value")
            if gv is None:
                continue
            tot += 1
            pv = ((pm.get(k) or {}).get(part) or {}).get("value")
            if pv is not None and abs(float(pv) - float(gv)) <= TOL:
                hit += 1
    return {"alloc_exact": pa == ga, "pairs_exact": set(pa) == set(ga), "pair_jaccard": round(jac, 3),
            "dollar_l1": round(l1, 2),
            "unalloc_abs_err": round(abs(float(pred["unallocated_budget_usd"]) - float(gold["unallocated_budget_usd"])), 2),
            "metric_value_recall": round(hit / tot, 3) if tot else None,
            "has_creative": bool(json.loads(pred["creative_recommendations_json"])),
            "gold_has_creative": bool(json.loads(gold["creative_recommendations_json"])),
            "has_comparison": bool(json.loads(pred["comparisons_json"])),
            "gold_has_comparison": bool(json.loads(gold["comparisons_json"]))}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pred", default=str(REPO_ROOT / "output.csv"))
    ap.add_argument("--split", default="scored", choices=["scored", "sample"])
    ap.add_argument("--json-out", default=None)
    ap.add_argument("--show", type=int, default=10, help="print this many worst sample cases")
    args = ap.parse_args(argv)

    ds = load()
    ids = ds.scored_ids if args.split == "scored" else ds.sample_ids
    errs, by_id = contract(Path(args.pred), ids)
    print(f"[contract] {'PASS' if not errs else 'FAIL'} ({len(errs)} errors)")
    for e in errs[:20]:
        print("   ", e)

    per_case, fail_ct, warn_ct = {}, Counter(), Counter()
    for cid in ids:
        if cid not in by_id:
            continue
        pack = build_pack(ds, cid)
        c = constraints(by_id[cid], pack)
        per_case[cid] = {"constraints": c}
        if c["fails"]:
            fail_ct["cases_with_hard_fail"] += 1
        for w in c["warns"]:
            warn_ct[w.split(":")[0].split(" ")[0] + " " + " ".join(w.split()[1:4])] += 0  # keep keys short
        warn_ct["cases_with_warning"] += bool(c["warns"])
    n = len(per_case)
    allocated = sum(v["constraints"]["allocated"] for v in per_case.values())
    budget = sum(v["constraints"]["budget"] for v in per_case.values())
    print(f"[constraints] cases={n} hard_fail={fail_ct['cases_with_hard_fail']} with_warning={warn_ct['cases_with_warning']} "
          f"spend_rate={allocated / budget:.1%} zero_alloc={sum(v['constraints']['n_alloc'] == 0 for v in per_case.values())}")
    for cid, v in per_case.items():
        if v["constraints"]["fails"]:
            print("   FAIL", cid, v["constraints"]["fails"][:3])

    if args.split == "sample":
        ag = {cid: agreement(by_id[cid], ds.sample_outputs[cid]) for cid in ids if cid in by_id}
        for cid, a in ag.items():
            per_case[cid]["agreement"] = a
        k = len(ag)
        mean = lambda f: sum(f(a) for a in ag.values()) / k  # noqa: E731
        mv = [a["metric_value_recall"] for a in ag.values() if a["metric_value_recall"] is not None]
        print(f"[agreement n={k}] alloc_exact={mean(lambda a: a['alloc_exact']):.1%} "
              f"pairs_exact={mean(lambda a: a['pairs_exact']):.1%} jaccard={mean(lambda a: a['pair_jaccard']):.3f} "
              f"mean_$L1={mean(lambda a: a['dollar_l1']):.1f} unalloc_exact={mean(lambda a: a['unalloc_abs_err'] < 0.01):.1%} "
              f"metric_recall={sum(mv) / len(mv):.3f}")
        cr = sum(a["has_creative"] == a["gold_has_creative"] for a in ag.values()) / k
        cp = sum(a["has_comparison"] == a["gold_has_comparison"] for a in ag.values()) / k
        print(f"[agreement] creative-presence match={cr:.1%} comparison-presence match={cp:.1%}")
        worst = sorted(ag.items(), key=lambda t: -t[1]["dollar_l1"])[: args.show]
        for cid, a in worst:
            print(f"   {cid} L1=${a['dollar_l1']} jac={a['pair_jaccard']} unalloc_err={a['unalloc_abs_err']}")

    if args.json_out:
        Path(args.json_out).write_text(json.dumps({"contract_errors": errs, "cases": per_case}, indent=1, default=str))
    return 0 if not errs and not fail_ct["cases_with_hard_fail"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
