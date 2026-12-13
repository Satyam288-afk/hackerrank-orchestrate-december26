"""Per-case verdicts for a full run -> evaluation/evaluation.md.

Each verdict reviews the case from evidence retrieval to the decision using the
run's trace (what was retrieved, what the model returned, what the verifier
changed) and the final CSV row:

  Evidence  - brief and the case's own scopes retrieved; deliveries of those scopes
              only; no record published after as_of cited; cited IDs exist.
  Reasoning - model arithmetic re-evaluated; reported secondary values match the
              cited counts (or a declared snapshot override); creative claims point
              at inspected media; proposed tests carry cost/fit fields when the
              question gives prices and a deadline check when it gives a result date.
  Decision  - eligibility, per-ad limits, shared scope caps, budget reconcile; no
              funding of a cell whose settled secondary fails or is unsettled;
              disagreement with the deterministic baseline flagged for review.

Verdict: PASS (no issues), REVIEW (soft issues: worth a human look), FAIL (a hard
constraint or evidence rule broken). Agreement with worked plans is added for
sample cases.

    python3 code/evaluation/report.py --run code/traces/<run_id> --pred output.csv --out code/evaluation/evaluation.md
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from agent import baseline, verifier  # noqa: E402
from agent.data import load  # noqa: E402
from evaluation.claims import check_row  # noqa: E402
from evaluation.main import agreement, constraints  # noqa: E402

_PRICE = re.compile(r"\$\s?\d+[^.]*\b(per arm|each arm|fee|quote|price the test|test (?:at|costs?))", re.I)
_RESULT_DATE = re.compile(r"report by|results? (?:by|before)|in time for|settle (?:by|before)", re.I)


def verdict(case_id: str, row: dict, trace: dict, gold: dict | None) -> dict:
    pack = trace["pack"]
    req = pack["request"]
    llm = trace.get("llm") or {}
    ev, rs, dc = [], [], []           # issue lists per stage (strings)
    hard = False

    # ---- Evidence
    if not pack["brief"].get("text"):
        ev.append("brief not retrieved"); hard = True
    tc = trace["tool_calls"][0]
    own = {s["scope_id"] for s in pack["scopes"]}
    if any(s not in own for s in tc["scopes"]):
        ev.append("retrieved scopes outside the case"); hard = True
    c = constraints(row, pack)
    for f in c["fails"]:
        if "unknown evidence ids" in f:
            ev.append(f); hard = True
    for w in c["warns"]:
        if "published after as_of" in w:
            ev.append(w); hard = True
    ev_ok = f"brief {pack['brief']['path']}; {len(own)} scopes, {len(tc['deliveries'])} deliveries, " \
            f"{len(tc['reference_deliveries'])} reference, {len(tc['comparisons'])} comparisons at cutoff {req['as_of']}"

    # ---- Reasoning
    for x in llm.get("computation_issues", []):
        rs.append(x)
    overrides = {o.get("delivery_id") for o in llm.get("snapshot_overrides", [])}
    mism = [w for w in c["warns"] if "differ from default-snapshot" in w]
    if mism and not overrides:
        rs.append(mism[0] + " with no declared snapshot override")
    creatives = json.loads(row["creative_recommendations_json"])
    for cr in creatives:
        ad = cr.get("ad_variant_id")
        if ad and ad not in pack["ads"]:
            rs.append(f"creative recommendation names unknown ad {ad}"); hard = True
    comps = json.loads(row["comparisons_json"])
    q = req["question"]
    proposed = [x for x in comps if x.get("status") == "proposed"]
    if proposed and _PRICE.search(q) and not any(x.get("estimated_cost_usd") is not None for x in proposed):
        rs.append("question gives test prices but the proposed test has no cost estimate")
    if proposed and _RESULT_DATE.search(q) and not any("fits_deadline" in x for x in proposed):
        rs.append("question gives a result date but the proposed test has no deadline check")
    for x in comps:
        if x.get("status") == "analyzed" and x.get("comparison_id") not in {cc["comparison_id"] for cc in pack["comparisons"]}:
            rs.append(f"analyzed comparison {x.get('comparison_id')} not in evidence"); hard = True
    if llm.get("fallback"):
        rs.append(f"model call failed ({llm.get('error')}); deterministic baseline plan used")
    # Claim checks: do comparisons and citations support what the plan says?
    verified = {float(x["result"]) for x in llm.get("computations", []) if isinstance(x.get("result"), (int, float))}
    cl = check_row(row, pack, verified)
    rs += cl["issues"]["comparison"] + cl["issues"]["proposed"]
    ev += cl["issues"]["evidence"]
    claim_stats = dict(cl["stats"])

    # ---- Decision
    for f in c["fails"]:
        if "unknown evidence ids" not in f:
            dc.append(f); hard = True
    for w in c["warns"]:
        if w.startswith("funded"):
            dc.append(w)
    notes = []
    vi = trace.get("verifier_issues") or []
    cosmetic = [i for i in vi if i.startswith("drop evidence ref") or "-> null (new creative idea)" in i
                or i.startswith("normalize arms") or i.startswith("proposed test available_for_test_usd")
                or i.startswith("proposed test fits_budget")]
    if cosmetic:
        notes.append(f"{len(cosmetic)} format/arithmetic correction(s) by the verifier: " + "; ".join(cosmetic[:3]))
    substantive = [i for i in vi if i not in cosmetic]
    if substantive:
        dc.append(f"verifier repaired {len(substantive)} item(s): {substantive[0]}")
    base = verifier.verify(baseline.plan(pack), pack)[0]
    b = {(a["ad_variant_id"], a["scope"]["scope_id"]): a["allocation_usd"] for a in base["allocations"]}
    p = {(a["ad_variant_id"], a["scope"]["scope_id"]): a["allocation_usd"] for a in json.loads(row["allocations_json"])}
    differs = b != p
    if differs and not llm.get("fallback"):
        dc.append(f"differs from rules-only baseline (baseline {sorted(b.items())}; agent {sorted(p.items())}) -- "
                  f"check the question rule that justifies it")

    soft = bool(ev or rs or dc)
    status = "FAIL" if hard else ("REVIEW" if soft else "PASS")
    out = {"case_id": case_id, "status": status, "evidence": ev or ["ok: " + ev_ok], "reasoning": rs or [
        f"ok: {len(llm.get('computations', []))} computations re-evaluated, metrics consistent with cited counts"],
        "decision": dc or [f"ok: ${c['allocated']:g} of ${c['budget']:g} allocated within limits; "
                           f"{req['secondary_metric']} {req['secondary_operator']} {req['secondary_limit_pct']}% respected"],
        "notes": notes, "claim_stats": claim_stats, "differs_from_baseline": differs, "fallback": bool(llm.get("fallback")),
        "rules": llm.get("question_rules", [])}
    if gold:
        out["agreement"] = agreement(row, gold)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True, help="trace directory of the run that produced --pred")
    ap.add_argument("--pred", required=True)
    ap.add_argument("--split", default="scored", choices=["scored", "sample"])
    ap.add_argument("--out", default=str(HERE / "evaluation.md"))
    ap.add_argument("--judge", default=None, help="optional judge results JSON to merge")
    args = ap.parse_args(argv)

    ds = load()
    ids = ds.scored_ids if args.split == "scored" else ds.sample_ids
    rows = {r["case_id"]: r for r in csv.DictReader(open(args.pred, newline="", encoding="utf-8"))}
    run = Path(args.run)
    judge = json.loads(Path(args.judge).read_text()) if args.judge else {}
    V = []
    for cid in ids:
        t = json.loads((run / f"{cid}.json").read_text())
        V.append(verdict(cid, rows[cid], t, ds.sample_outputs.get(cid) if args.split == "sample" else None))
    cnt = Counter(v["status"] for v in V)
    summ = json.loads((run / "_run_summary.json").read_text()) if (run / "_run_summary.json").exists() else {}

    L = ["# Evaluation report", "",
         f"Run `{run.name}` -> `{Path(args.pred).name}`; {len(V)} cases ({args.split}).", "",
         "## How each case is reviewed", "",
         "- **Evidence**: brief and the case's own scopes retrieved; only deliveries of those scopes plus named or peer "
         "references; nothing published after `as_of` cited; every cited ID exists in the evidence.",
         "- **Reasoning**: every model computation re-evaluated by code; reported secondary values checked against the "
         "cited counts; creative recommendations tied to inspected media; proposed tests carry cost and deadline checks "
         "when the question gives prices or a result date; analyzed comparisons exist in the evidence.",
         "- **Decision**: eligibility, per-ad limits, shared scope caps and budget reconcile; no funding of a placement "
         "whose settled secondary fails or is unsettled; any difference from the rules-only baseline is flagged, because "
         "it should be explained by a rule in the question.",
         "- **Claim checks** (`evaluation/claims.py`): every analyzed A/B finding is checked against the arm records "
         "(recorded test and arm IDs, arm deliveries retrieved, every quoted $ amount, % rate and count recomputed from "
         "the evidence, and a stated caveat when the test is confounded or contaminated); every proposed test needs two "
         "arms, what varies, what is held fixed and a decision rule on both metrics, with budget fields consistent; every "
         "funded placement must cite its scope or limit and the reports behind its numbers.",
         "- **Verdict**: PASS = no issue; REVIEW = soft issue for a human look (most often a justified departure from "
         "the baseline); FAIL = a hard constraint or evidence rule broken.", "",
         "## Summary", "",
         f"| PASS | REVIEW | FAIL | model fallbacks | differs from baseline | verifier repairs |",
         f"|---|---|---|---|---|---|",
         f"| {cnt['PASS']} | {cnt['REVIEW']} | {cnt['FAIL']} | {sum(v['fallback'] for v in V)} | "
         f"{sum(v['differs_from_baseline'] for v in V)} | {summ.get('verifier_repairs', 'n/a')} |", ""]
    CS = Counter()
    for v in V:
        CS.update(v.get("claim_stats", {}))
    n_conf_flag = sum(1 for v in V for x in v["reasoning"] if "confounded or contaminated" in x)
    n_num_flag = sum(1 for v in V for x in v["reasoning"] if "quotes values not found" in x)
    n_prop_flag = sum(1 for v in V for x in v["reasoning"] if x.startswith("proposed test missing")
                      or "available_for_test" in x or "fits_budget" in x)
    n_cite_flag = sum(1 for v in V for x in v["evidence"] if x.startswith("funded"))
    L += ["## Claim checks", "",
          "| Check | Checked | Flagged |", "|---|---|---|",
          f"| Analyzed A/B findings: quoted numbers traced to the arm records | {CS['numbers']} numbers in {CS['analyzed']} findings | "
          f"{CS['unsupported_numbers']} numbers in {n_num_flag} findings |",
          f"| Confounded or contaminated tests acknowledged in the finding | {CS['confounded']} | {n_conf_flag} |",
          f"| Proposed tests complete (arms, varied, held fixed, rule on both metrics, budget fields) | {CS['proposed']} | {n_prop_flag} |",
          f"| Funded placements cite the scope or limit and the reports behind them | {CS['allocations']} | {n_cite_flag} |", ""]
    if args.split == "sample":
        ag = [v["agreement"] for v in V]
        L += [f"Agreement with worked plans: allocations exact {sum(a['alloc_exact'] for a in ag)}/{len(ag)}, "
              f"unallocated exact {sum(a['unalloc_abs_err'] < 0.01 for a in ag)}/{len(ag)}.", ""]
    if judge:
        L += ["## LLM judge (calibration subset)", "", judge.get("summary_md", ""), ""]
    L += ["## Verdicts", ""]
    for v in V:
        L.append(f"### {v['case_id']} — {v['status']}")
        for k in ("evidence", "reasoning", "decision"):
            L.append(f"- **{k.capitalize()}**: " + " | ".join(v[k]))
        if v.get("notes"):
            L.append("- **Notes**: " + " | ".join(v["notes"]))
        if v["case_id"] in judge.get("cases", {}):
            j = judge["cases"][v["case_id"]]
            L.append(f"- **Judge**: {j.get('verdict')} — {j.get('reason')}")
        if "agreement" in v:
            a = v["agreement"]
            L.append(f"- **Worked plan**: allocation exact={a['alloc_exact']}, $L1={a['dollar_l1']}")
        L.append("")
    Path(args.out).write_text("\n".join(L), encoding="utf-8")
    Path(args.out).with_suffix(".json").write_text(json.dumps(V, indent=1, default=str))
    print(f"{args.out}: PASS {cnt['PASS']} REVIEW {cnt['REVIEW']} FAIL {cnt['FAIL']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
