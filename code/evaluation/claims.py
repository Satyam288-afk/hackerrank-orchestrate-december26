"""Claim checks: do the plan's comparisons and citations support what it says?

Deterministic, no model calls. For one output row and its evidence pack:

1. Analyzed A/B findings
   - the comparison is a recorded test visible at as_of, and the arms named are its arm IDs;
   - every arm delivery was retrieved;
   - every $ amount, % rate and "n of d" count quoted in the finding matches a value
     recomputed from the arm's records (spend, outcomes, cost per outcome, secondary
     rate and its counts), the request, or a model computation that code verified;
   - if the test is confounded (a second element also changed) or its assignment is
     contaminated, the finding must say so rather than credit one element.
2. Proposed tests
   - at least two arms, a non-empty `varied` and `held_fixed`, and a decision rule that
     covers both the primary and the secondary metric;
   - when cost fields are given: available-for-test = budget - rollout allocation, and
     fits_budget agrees with the numbers.
3. Evidence behind the decision
   - every funded (ad, scope) cites its scope and the primary and secondary reports its
     numbers come from, and has delivery history in that scope.

    python3 code/evaluation/claims.py --pred output.csv              # scored rows
    python3 code/evaluation/claims.py --pred dataset/sample_output.csv --split sample  # calibration on worked plans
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

from agent.data import load  # noqa: E402
from agent.evidence import build_pack  # noqa: E402

MONEY = re.compile(r"\$\s?(\d+(?:,\d{3})*(?:\.\d+)?)")
PCT = re.compile(r"(\d+(?:\.\d+)?)\s?%")
FRAC = re.compile(r"(?<![-/\d])\b(\d+)\s*(?:of|/|out of)\s*(\d+)\b(?![/\d])")  # not dates (2025-12-21/24) or lists (50/83/66)
CONFOUND = re.compile(r"also reports a CTA difference|different advertised .* and destination|changed in both|"
                      r"Refill delivery|recorded separately", re.I)
CAVEAT = re.compile(r"confound|also (?:differ|chang)|CTA (?:also )?(?:differ|changed)|CTA difference|both|"
                    r"can(?:no|')t (?:be )?credit|not isolat|isolate|contaminat|refill|separately|not (?:a )?clean|"
                    r"two (?:changes|elements)|multiple|destination|edition|not attribut|cannot attribut", re.I)


def _match(x: float, values: set[float], decimals: int) -> bool:
    for v in values:
        if v is None:
            continue
        if abs(v - x) <= 0.011 or round(v, decimals) == x:
            return True
    return False


def _dec(s: str) -> int:
    return len(s.split(".")[1]) if "." in s else 0


def arm_metrics(pack: dict, comp: dict) -> tuple[dict, list[str]]:
    req = pack["request"]
    dv = {d["delivery_id"]: d for d in pack["deliveries"] + pack["reference_deliveries"]}
    arms, missing = {}, []
    for row in comp["arms"]:
        a = arms.setdefault(row["arm_id"], {"deliveries": [], "spend": 0.0, "outcomes": 0, "num": 0, "den": 0,
                                            "p_ok": True, "s_ok": True, "rows": []})
        a["rows"].append(row)
        d = dv.get(row["delivery_id"])
        if not d:
            missing.append(row["delivery_id"]); continue
        a["deliveries"].append(d["delivery_id"])
        a["spend"] += d["spend_usd"]
        if d["primary"]["status"] == "confirmed":
            a["outcomes"] += d["primary"]["chosen"]["count"]
        else:
            a["p_ok"] = False
        if d["secondary"]["status"] == "confirmed":
            a["num"] += d["secondary"]["chosen"]["numerator"]; a["den"] += d["secondary"]["chosen"]["denominator"] or 0
        else:
            a["s_ok"] = False
    for a in arms.values():
        a["cpo"] = round(a["spend"] / a["outcomes"], 2) if a["p_ok"] and a["outcomes"] else None
        a["rate"] = round(100 * a["num"] / a["den"], 2) if a["s_ok"] and a["den"] else None
        lim = req["secondary_limit_pct"]
        a["meets"] = None if a["rate"] is None or lim is None else (
            a["rate"] <= lim if req["secondary_operator"] == "<=" else a["rate"] >= lim)
    return arms, missing


def check_row(row: dict, pack: dict, verified_numbers: set[float] | None = None) -> dict:
    req = pack["request"]
    issues = {"comparison": [], "proposed": [], "evidence": []}
    stats = Counter()
    comps = json.loads(row["comparisons_json"])
    recorded = {c["comparison_id"]: c for c in pack["comparisons"]}
    allocated = sum(a["allocation_usd"] for a in json.loads(row["allocations_json"]))
    budget = float(req["budget_usd"])
    base_vals = {budget, req.get("outcome_value_usd"), req.get("incentive_cost_usd"), req.get("secondary_limit_pct"),
                 allocated, budget - allocated} | set(verified_numbers or ())

    for c in comps:
        if c.get("status") == "analyzed":
            stats["analyzed"] += 1
            comp = recorded.get(c.get("comparison_id"))
            if not comp:
                issues["comparison"].append(f"analyzed {c.get('comparison_id')!r} is not a recorded test in the evidence")
                continue
            if not comp["visible"]:
                issues["comparison"].append(f"{comp['comparison_id']} was reported after as_of")
            arms, missing = arm_metrics(pack, comp)
            if missing:
                issues["comparison"].append(f"{comp['comparison_id']}: arm deliveries not retrieved {missing}")
            named = set(c.get("arms") or [])
            if not set(arms) <= named and not named <= set(arms):
                issues["comparison"].append(f"{comp['comparison_id']}: arms {sorted(named)} are not the recorded arms {sorted(arms)}")
            money, pct, fracs = set(base_vals), set(base_vals), set()
            # Every count visible at as_of for this test's deliveries (superseded snapshots included, since a
            # finding may cite them to explain which snapshot it used), plus numbers stated in the test record.
            visible_counts = set()
            for did in [r["delivery_id"] for r in comp["arms"]]:
                d = next((x for x in pack["deliveries"] + pack["reference_deliveries"] if x["delivery_id"] == did), None)
                if not d:
                    continue
                for o in d["all_outcome_snapshots"]:
                    if o["reported_on"] <= req["as_of"] and o["count"] is not None:
                        visible_counts.add(o["count"])
                for o in d["all_secondary_snapshots"]:
                    if o["reported_on"] <= req["as_of"] and o["numerator"] is not None:
                        visible_counts |= {o["numerator"], o["denominator"]}
                visible_counts |= {f["count"] for f in d["funnel"] if f["count"] is not None}
                for seg in pack["video_segments"].get(did, []):
                    if seg["reported_on"] <= req["as_of"]:
                        visible_counts |= {seg["playbacks_at_start"], seg["playbacks_at_end"], seg["cta_clicks"]}
            record_text = " ".join(r["assignment_method"] + " " + r["changed_element"] + " " + r["held_fixed"] for r in comp["arms"])
            record_text += " " + req["question"]   # the request may state audit counts itself
            for m in FRAC.finditer(record_text):
                fracs.add((int(m.group(1)), int(m.group(2))))
            pct |= {float(m.group(1)) for m in PCT.finditer(record_text)}
            report_nums = {int(x.rsplit("_", 1)[1]) for d in pack["deliveries"] + pack["reference_deliveries"]
                           for x in [o["report_id"] for o in d["all_outcome_snapshots"] + d["all_secondary_snapshots"]]}
            for a in arms.values():
                money |= {a["spend"], a["cpo"]}
                # funnel counts and outcome-per-funnel rates (e.g. orders per install) are legitimate derived claims
                for did in a["deliveries"]:
                    d = next(x for x in pack["deliveries"] + pack["reference_deliveries"] if x["delivery_id"] == did)
                    for f in d["funnel"]:
                        if f["count"]:
                            fracs.add((a["outcomes"], f["count"]))
                            pct.add(round(100 * a["outcomes"] / f["count"], 2))
                            pct.add(round(100 * d["primary"]["chosen"]["count"] / f["count"], 2)
                                    if d["primary"]["status"] == "confirmed" else None)
                pct |= {a["rate"]}
                fracs |= {(a["num"], a["den"]), (a["outcomes"], round(a["spend"]))}
                for did in a["deliveries"]:
                    d = next(x for x in pack["deliveries"] + pack["reference_deliveries"] if x["delivery_id"] == did)
                    money.add(d["spend_usd"])
                    s = d["secondary"]["chosen"]
                    if d["secondary"]["status"] == "confirmed" and s["denominator"]:
                        pct.add(round(100 * s["numerator"] / s["denominator"], 2)); fracs.add((s["numerator"], s["denominator"]))
                    if d["primary"]["status"] == "confirmed" and d["primary"]["chosen"]["count"]:
                        money.add(round(d["spend_usd"] / d["primary"]["chosen"]["count"], 2))
            # Relative differences between arms ("a 50% lift", "33% cheaper") are legitimate derived claims.
            av = list(arms.values())
            for i in range(len(av)):
                for j in range(len(av)):
                    if i == j:
                        continue
                    for key in ("outcomes", "cpo", "rate", "spend"):
                        x, y = av[i].get(key), av[j].get(key)
                        if x and y:
                            pct.add(round(100 * (x - y) / y, 2)); pct.add(round(100 * abs(x - y) / y, 2))
                    for key in ("cpo", "rate"):
                        x, y = av[i].get(key), av[j].get(key)
                        if x is not None and y is not None:
                            money.add(round(abs(x - y), 2)); pct.add(round(abs(x - y), 2))
            text = " ".join(str(c.get(k, "")) for k in ("finding",))
            bad = []
            for m in MONEY.finditer(text):
                s = m.group(1).replace(",", ""); stats["numbers"] += 1
                if not _match(float(s), money, _dec(s)):
                    bad.append("$" + s)
            for m in PCT.finditer(text):
                s = m.group(1); stats["numbers"] += 1
                if not _match(float(s), pct, _dec(s)):
                    bad.append(s + "%")
            for m in FRAC.finditer(text):
                stats["numbers"] += 1
                n, d = int(m.group(1)), int(m.group(2))
                if n in report_nums and d in report_nums:   # "5270/5271" = two report IDs, not a count
                    stats["numbers"] -= 1
                    continue
                if (n, d) not in fracs and not any(n == f[0] for f in fracs if f[1] == d) \
                        and not (n in visible_counts and d in visible_counts):
                    bad.append(f"{n} of {d}")
            if bad:
                stats["unsupported_numbers"] += len(bad)
                issues["comparison"].append(f"{comp['comparison_id']}: finding quotes values not found in the arm records: {bad[:4]}")
            design = " ".join(r["changed_element"] + " " + r["assignment_method"] for r in comp["arms"])
            if CONFOUND.search(design):
                stats["confounded"] += 1
                if not CAVEAT.search(text + " " + " ".join(c.get("varied") or [])):
                    issues["comparison"].append(f"{comp['comparison_id']}: test is confounded or contaminated, "
                                                "but the finding does not say so")

        elif c.get("status") == "proposed":
            stats["proposed"] += 1
            miss = [k for k in ("varied", "held_fixed") if not c.get(k)]
            if len(c.get("arms") or []) < 2:
                miss.append("two arms")
            rule = c.get("decision_rule") or ""
            sec_words = [w for w in req["secondary_metric"].split("_") if len(w) > 3 and w not in ("rate", "eligible")]
            if not rule:
                miss.append("decision_rule")
            else:
                if not (re.search(r"%|limit|ceiling|floor|rate", rule, re.I) or any(w in rule.lower() for w in sec_words)):
                    miss.append("secondary metric in decision rule")
                if not re.search(r"cost|per |order|outcome|count|contribution|value|cheaper|lower|more|conversion|"
                                 + "|".join(w for w in req["success_event"].split("_") if len(w) > 4), rule, re.I):
                    miss.append("primary metric in decision rule")
            if miss:
                issues["proposed"].append(f"proposed test missing: {', '.join(miss)}")
            est, avail = c.get("estimated_cost_usd"), c.get("available_for_test_usd")
            if isinstance(avail, (int, float)) and abs(avail - (budget - allocated)) > 0.011:
                issues["proposed"].append(f"available_for_test_usd {avail} != budget left after rollout {budget - allocated:g}")
            if isinstance(est, (int, float)) and isinstance(avail, (int, float)) and c.get("fits_budget") is not None:
                if c["fits_budget"] != (est <= avail + 1e-9):
                    issues["proposed"].append(f"fits_budget={c['fits_budget']} but cost {est} vs available {avail}")

    cited = {r.get("source_id") for r in json.loads(row["evidence_refs_json"])}
    cells = {(c["ad_id"], c["scope_id"]): c for c in pack["cells"]}
    for a in json.loads(row["allocations_json"]):
        k = (a["ad_variant_id"], a["scope"]["scope_id"])
        stats["allocations"] += 1
        cell = cells.get(k)
        if not cell:
            issues["evidence"].append(f"funded {k[0]} in {k[1]} with no delivery history there"); continue
        need = cell["primary_report_ids"] + cell["secondary_report_ids"]
        miss = [x for x in need if x not in cited]
        if k[1] not in cited and (cell["active_limit_id"] or "") not in cited:
            miss.insert(0, f"{k[1]} or its active limit")
        if miss:
            stats["allocations_uncited"] += 1
            issues["evidence"].append(f"funded {k[0]} in {k[1]} without citing {miss[:3]}")
    return {"issues": issues, "stats": stats}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pred", required=True)
    ap.add_argument("--split", default="scored", choices=["scored", "sample"])
    ap.add_argument("--show", type=int, default=12)
    args = ap.parse_args(argv)
    ds = load()
    rows = {r["case_id"]: r for r in csv.DictReader(open(args.pred, newline="", encoding="utf-8"))}
    ids = [c for c in (ds.scored_ids if args.split == "scored" else ds.sample_ids) if c in rows]
    tot, flagged, kinds = Counter(), Counter(), Counter()
    examples = []
    for cid in ids:
        r = check_row(rows[cid], build_pack(ds, cid))
        tot.update(r["stats"])
        for k, v in r["issues"].items():
            if v:
                flagged[k] += 1
                for x in v:
                    kinds[re.sub(r"'[^']*'|\[.*?\]|\$?\d[\d.,]*%?|ad_\d+|scope_\d+|ab-test_\d+", "X", x)[:80]] += 1
                    examples.append((cid, x))
    print(f"{len(ids)} rows | analyzed findings {tot['analyzed']} (confounded/contaminated {tot['confounded']}) | "
          f"numbers checked {tot['numbers']}, unsupported {tot['unsupported_numbers']} | proposed tests {tot['proposed']} | "
          f"allocations {tot['allocations']}, missing citations {tot['allocations_uncited']}")
    print("rows flagged:", dict(flagged))
    for k, n in kinds.most_common(10):
        print(f"  {n:3d}  {k}")
    for cid, x in examples[: args.show]:
        print("   e.g.", cid, x[:200])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
