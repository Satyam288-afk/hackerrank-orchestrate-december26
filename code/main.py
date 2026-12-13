"""Campaign budget allocation agent — entry point.

    python3 code/main.py                       # scored requests -> ./output.csv (default mode)
    python3 code/main.py --split sample --out sample_pred.csv
    python3 code/main.py --mode baseline       # deterministic E0, no API calls

Every case writes a trace (evidence pack, plan before/after verification,
verifier repairs, model usage) to code/traces/<run_id>/<case_id>.json.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from concurrent.futures import ThreadPoolExecutor  # noqa: E402

from agent import baseline, planner, verifier, writer  # noqa: E402
from agent.llm import make_backend  # noqa: E402
from agent.data import REPO_ROOT, load  # noqa: E402
from agent.evidence import build_pack  # noqa: E402


def run_case(ds, case_id: str, mode: str, backend=None) -> tuple[dict, dict]:
    pack = build_pack(ds, case_id)
    trace = {"case_id": case_id, "mode": mode, "tool_calls": [
        {"tool": "build_evidence_pack", "case_id": case_id,
         "scopes": [s["scope_id"] for s in pack["scopes"]],
         "deliveries": [d["delivery_id"] for d in pack["deliveries"]],
         "reference_deliveries": [d["delivery_id"] for d in pack["reference_deliveries"]],
         "comparisons": [c["comparison_id"] for c in pack["comparisons"]]}]}
    if mode == "baseline":
        raw = baseline.plan(pack)
    else:
        raw, meta = planner.plan(pack, backend)
        trace["llm"] = meta
        trace["tool_calls"].append({"tool": "llm_planner", "backend": meta["backend"], "model": meta["model"],
                                    "cached": meta["cached"], "error": meta["error"]})
    trace["raw_plan"] = json.loads(json.dumps(raw))
    plan, issues = verifier.verify(raw, pack)
    trace["verifier_issues"] = issues
    trace["final_plan"] = plan
    trace["pack"] = pack
    return plan, trace


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", default="llm", choices=["baseline", "llm"])
    ap.add_argument("--backend", default="claude-cli", choices=["claude-cli", "anthropic-api"])
    ap.add_argument("--model", default="sonnet", help="claude-cli alias (sonnet/opus/haiku) or API model id")
    ap.add_argument("--effort", default=None, choices=[None, "low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--no-cache", action="store_true")
    ap.add_argument("--cache-models", nargs="*", default=[],
                    help="also accept cached answers from these models (e.g. keep finished sonnet cases)")
    ap.add_argument("--order", default="priority", choices=["priority", "file"],
                    help="priority: cases where the model adds most go first, so a usage-limit stop leaves "
                         "only simpler cases on the baseline. Affects order only, never decisions.")
    ap.add_argument("--split", default="scored", choices=["scored", "sample"])
    ap.add_argument("--cases", nargs="*", help="subset of case_ids")
    ap.add_argument("--out", default=str(REPO_ROOT / "output.csv"))
    ap.add_argument("--run-id", default=None)
    args = ap.parse_args(argv)

    ds = load()
    ids = args.cases or (ds.scored_ids if args.split == "scored" else ds.sample_ids)
    if args.order == "priority":
        def need(cid):
            pk = build_pack(ds, cid)
            q = ds.requests[cid]["question"]
            return -(3 * bool(pk["comparisons"]) + 2 * bool(pk["video_segments"]) + 2 * bool(pk["reference_deliveries"])
                     + 2 * (ds.requests[cid]["objective"] != "cost_per_outcome") + len(q) / 300)
        ids = sorted(ids, key=need)
    run_id = args.run_id or f"{args.mode}-{args.split}-{time.strftime('%Y%m%dT%H%M%S')}"
    tdir = HERE / "traces" / run_id
    tdir.mkdir(parents=True, exist_ok=True)

    backend = None if args.mode == "baseline" else make_backend(
        args.backend, args.model, args.effort, use_cache=not args.no_cache, cache_models=args.cache_models)

    def one(cid):
        plan, trace = run_case(ds, cid, args.mode, backend)
        (tdir / f"{cid}.json").write_text(json.dumps(trace, ensure_ascii=False, default=str), encoding="utf-8")
        m = trace.get("llm", {})
        print(f"  {cid}: {len(plan['allocations'])} allocs, unalloc {plan['unallocated_budget_usd']}, "
              f"repairs {len(trace['verifier_issues'])}"
              + (f", {m.get('latency_s')}s{' cached' if m.get('cached') else ''}"
                 f"{', FALLBACK: ' + str(m.get('error')) if m.get('fallback') else ''}" if m else ""), flush=True)
        return cid, plan, trace

    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        results = {cid: (plan, trace) for cid, plan, trace in ex.map(one, ids)}

    order_file = list(args.cases or (ds.scored_ids if args.split == "scored" else ds.sample_ids))
    rows = [writer.row(cid, results[cid][0]) for cid in order_file]
    writer.write(args.out, rows)
    summary = {"run_id": run_id, "mode": args.mode, "backend": args.backend if backend else None,
               "model_arg": args.model if backend else None, "effort": args.effort, "n_cases": len(ids),
               "verifier_repairs": sum(len(t["verifier_issues"]) for _, t in results.values()),
               "fallbacks": sum(1 for _, t in results.values() if t.get("llm", {}).get("fallback")),
               "cached": sum(1 for _, t in results.values() if t.get("llm", {}).get("cached")),
               "reviews": sum(1 for _, t in results.values() if t.get("llm", {}).get("calls") == 2),
               "calls": [{"case_id": c, **{k: t["llm"].get(k) for k in ("model", "usage", "latency_s", "cached", "error")}}
                         for c, (_, t) in results.items() if "llm" in t]
                        + [{"case_id": c, "kind": "review", "model": t["llm"].get("model"), "usage": t["llm"].get("review_usage"),
                            "latency_s": t["llm"].get("review_latency_s"), "cached": False, "error": t["llm"].get("review_error")}
                           for c, (_, t) in results.items() if t.get("llm", {}).get("calls") == 2]}
    from agent.llm import Backend
    summary["usage_limit_hit"] = Backend.limit_hit
    (tdir / "_run_summary.json").write_text(json.dumps(summary, indent=1, default=str))
    if Backend.limit_hit:
        print(f"USAGE LIMIT: {Backend.limit_hit} -- rerun the same command after the reset; finished cases come from cache")
    print(f"wrote {len(rows)} rows -> {args.out}; traces -> {tdir}; "
          f"repairs {summary['verifier_repairs']}; fallbacks {summary['fallbacks']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
