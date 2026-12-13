"""Token usage and cost report for the run that produced output.csv.

Reads the recorded usage of every model call behind the submitted CSV:
  * planner calls (first call + any review call) from the final run's traces;
    `final-scored` serves every case from the content-addressed cache, and the
    cache stores the usage of the original call, so these are the real numbers;
  * the one-off creative vision pass (creative_notes.json), whose descriptions
    are part of every planner prompt.

    python3 code/evaluation/usage.py --run code/traces/final-scored --out code/evaluation/usage_report.md
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Anthropic first-party list prices per million tokens (input, output), as of the run.
PRICES = {"claude-sonnet-5-5": (2.00, 10.00), "claude-haiku-5-5": (0.10, 0.50)}


def tokens(u: dict) -> tuple[int, int, int, int]:
    return (u.get("input_tokens", 0) or 0, u.get("cache_creation_input_tokens", 0) or 0,
            u.get("cache_read_input_tokens", 0) or 0, u.get("output_tokens", 0) or 0)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default=str(HERE.parent / "traces" / "final-scored"))
    ap.add_argument("--notes", default=str(HERE.parent / ".creative_cache" / "creative_notes.json"))
    ap.add_argument("--out", default=str(HERE / "usage_report.md"))
    args = ap.parse_args(argv)

    agg = defaultdict(lambda: {"calls": 0, "in": 0, "cw": 0, "cr": 0, "out": 0, "cost": 0.0})
    n_cases = 0
    cases_by_model = defaultdict(int)
    for f in sorted(Path(args.run).glob("case_*.json")):
        t = json.loads(f.read_text())
        m = t.get("llm") or {}
        n_cases += 1
        cases_by_model[(m.get("model") or "baseline (no model)").split(",")[0]] += 1
        for usage in (m.get("usage"), m.get("review_usage")):
            if not usage:
                continue
            model = (m.get("model") or "unknown").split(",")[0]
            a = agg[("planner", model)]
            i, cw, cr, o = tokens(usage)
            a["calls"] += 1; a["in"] += i; a["cw"] += cw; a["cr"] += cr; a["out"] += o
            a["cost"] += usage.get("api_equivalent_cost_usd") or 0.0
    notes = json.loads(Path(args.notes).read_text()) if Path(args.notes).exists() else {"usage": []}
    for u in notes.get("usage", []):
        a = agg[("vision", "claude-sonnet-5-5")]
        i, cw, cr, o = tokens(u)
        a["calls"] += 1; a["in"] += i; a["cw"] += cw; a["cr"] += cr; a["out"] += o
        a["cost"] += u.get("api_equivalent_cost_usd") or 0.0

    def row(name, a):
        tin = a["in"] + a["cw"] + a["cr"]
        return (f"| {name} | {a['calls']} | {tin:,} | {a['cw']:,} | {a['cr']:,} | {a['out']:,} | {tin + a['out']:,} | "
                f"${a['cost']:.2f} |")

    tot = {"calls": 0, "in": 0, "cw": 0, "cr": 0, "out": 0, "cost": 0.0}
    L = ["# Token usage and cost report", "",
         f"Run: `{Path(args.run).name}` (the run that produced the submitted `output.csv`), {n_cases} scored requests.", "",
         "## Providers and models", "",
         "- Provider: Anthropic, called through the Claude Code CLI (`claude -p`) signed in to a Claude Pro subscription.",
         f"- `claude-sonnet-5-5`: planner for {cases_by_model.get('claude-sonnet-5-5', 0)} requests (run first, in priority "
         "order, until the subscription's Sonnet session limit) and the one-off creative vision pass.",
         f"- `claude-haiku-5-5`: planner for the other {cases_by_model.get('claude-haiku-5-5', 0)} requests.",
         "- No other models or providers were used.", "",
         "## Usage", "",
         "Input tokens = uncached input + cache writes + cache reads, as reported by the API for each call. "
         "\"API-equivalent cost\" is the `total_cost_usd` the CLI reports at Anthropic list prices; the actual "
         "out-of-pocket cost was **$0** because the calls ran on the Pro subscription.", "",
         "| Component / model | Calls | Input tokens | of which cache writes | of which cache reads | Output tokens | Total tokens | API-equivalent cost |",
         "|---|---|---|---|---|---|---|---|"]
    for (comp, model), a in sorted(agg.items()):
        L.append(row(f"{comp} · {model}", a))
        for k in tot:
            tot[k] += a[k]
    L.append(row("**Total**", tot))
    tin = tot["in"] + tot["cw"] + tot["cr"]
    L += ["", "## Per request", "",
          f"- Requests in the run: {n_cases}",
          f"- Model calls: {tot['calls']} ({tot['calls'] / n_cases:.2f} per request, vision pass included)",
          f"- Average tokens per request: {(tin + tot['out']) / n_cases:,.0f} ({tin / n_cases:,.0f} input, {tot['out'] / n_cases:,.0f} output)",
          f"- Estimated total cost at API list prices: ${tot['cost']:.2f}; per request: ${tot['cost'] / n_cases:.4f}",
          "- Actual cost: $0 (Claude Pro subscription).", "",
          "## Per-model planner averages", ""]
    for (comp, model), a in sorted(agg.items()):
        if comp == "planner" and a["calls"]:
            t_in = a["in"] + a["cw"] + a["cr"]
            p = PRICES.get(model)
            L.append(f"- `{model}`: {a['calls']} calls, {t_in / a['calls']:,.0f} input and {a['out'] / a['calls']:,.0f} "
                     f"output tokens per call, ${a['cost'] / a['calls']:.4f} per call API-equivalent"
                     + (f" (list price ${p[0]:.2f} / ${p[1]:.2f} per M input/output)" if p else ""))
    L += ["", "## Notes", "",
          "- Development runs (sample evaluations, ablations, spot checks) are excluded; they are recorded in "
          "`docs/EXPERIMENT_LOG.md`.",
          "- Regenerating `output.csv` from the shipped cache makes no model calls.",
          "- The deterministic baseline, verifier and evaluator use no model calls."]
    Path(args.out).write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[10:10 + len(agg) + 3]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
