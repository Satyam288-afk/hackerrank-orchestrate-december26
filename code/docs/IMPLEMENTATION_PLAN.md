# IMPLEMENTATION PLAN

## Design principle

Split the work by what can be verified:

- **Deterministic code** for anything with a provably correct answer: retrieval of the case subgraph, cutoff filtering, arithmetic (CPO, rates, projections, test cost), cap/limit/budget enforcement, JSON/CSV contract.
- **LLM** for semantic judgement the data forces on us: which snapshot is authoritative given its measurement definition, whether an A/B arm is contaminated, whether a peer benchmark is comparable, which breakdown matters, what case-specific rules the question imposes, creative interpretation, and writing grounded rationale and test designs.
- **Verifier between them**: the LLM can only cite IDs present in the evidence pack, and can never move money past a cap.

## Architecture

```
code/
  main.py                  CLI: run all requests → ../output.csv, traces/, usage log
  agent/
    data.py                load SQLite/CSV/briefs once; typed records
    tools.py               agent tools (below); every call logged to the trace
    evidence.py            build EvidencePack for a case: cutoff-aware, flags pending/late/superseded
    metrics.py             CPO, rates, Wilson CI, projections, net value, test cost/timing
    creative.py            cached VLM descriptions of images + video keyframes at segment bounds
    planner.py             LLM call(s) with structured output → Plan (pydantic)
    verifier.py            hard constraints + repair loop; computes unallocated deterministically
    writer.py              CSV serialisation (compact JSON, LF, UTF-8)
  evaluation/
    main.py                evaluator → evaluation.md (one verdict per case) + metrics
    usage_report.md
  traces/                  one JSONL per case: tool calls, pack, LLM I/O, verifier actions
  prompts/                 system + planner prompts (versioned)
```

### Tools exposed to the planner

1. `get_request_and_brief(case_id)`
2. `list_scopes(case_id)` — eligibility, caps, dimensions (language, OS, region…)
3. `get_deliveries(scope_ids)`
4. `get_outcomes(delivery_ids, as_of)` — all snapshots with flags: `after_cutoff`, `pending`, `settles_after_deadline`, definition text
5. `get_secondary(delivery_ids, as_of)`
6. `get_ad_limits(case_id, as_of)` — full version timeline + the deterministic "active" candidate
7. `get_ab_tests(delivery_ids)` — arms, assignment text, pooled results
8. `get_video_segments(delivery_ids)` and `inspect_creative(ad_id)` (cached VLM notes, timestamps)
9. `compute(...)` — CPO / rate / projection / test-cost calculator, so the model never does arithmetic in its head

**Retrieval strategy.** Because a case's evidence is a closed, small subgraph (2–20 deliveries), the default is to **prefetch the full pack** in one deterministic step (cheap, complete, no missed evidence) and let the model request creative inspection or calculations on demand. A free-roaming tool loop is a comparison arm (E2), not the default — it costs more turns and can only lose evidence.

### Planner output (structured)

Per case the model returns: chosen authoritative report per (delivery, metric) with reason; per-(ad, scope) status (fund / test / do-not-fund + why); allocations; creative recs; comparisons; evidence refs with detail; rationale; "what would change the plan". The verifier then:

- drops/flags IDs not in the pack; rejects ineligible or foreign scopes;
- clamps each allocation to `min(scope cap, active ad limit, remaining budget)`; enforces whole-block rules when the question states them;
- recomputes every reported metric from the cited records and overwrites model-written numbers that disagree (logged);
- sets `meets_limit` from the numbers; sets `unallocated = budget − Σ allocations`;
- if a hard violation exists, sends a one-shot correction message to the model; otherwise falls back to a deterministic safe plan (never crashes a row).

### Creative inspection

Offline, once: describe all 121 images and keyframes of 92 videos (frames at every segment boundary + 1 fps for the first 5 s), store JSON keyed by media path with timestamps, copy, CTA, on-screen text, product visibility. Planner sees only the notes for the case's ads. This bounds VLM cost to ~221 calls **[est]** and makes runs reproducible.

## Evaluation (first-class)

1. **Contract checks** (all 500): header, row count, case coverage, JSON arrays of objects, compact single-line JSON, LF.
2. **Constraint checks**: budget reconcile, Σ ≤ budget, scopes eligible + owned by case, allocations ≤ active caps, no negative values, no future-dated evidence cited, all cited IDs exist.
3. **Metric fidelity**: recompute every `decision_metrics_json` value from cited reports.
4. **Sample agreement** (37 cases): allocation set exact/Jaccard, $ error, unallocated error, metric value match, `meets_limit` agreement. Split 25 dev / 12 held-out to measure overfitting to the samples.
5. **LLM-judge rubric** per case (evidence / reasoning / decision, with cited failure reasons) using a different prompt and ideally a different model from the planner; spot-checked by hand for judge calibration.
6. **Adversarial suite**: mutated packs (remove reports, make results pending, drop eligibility, zero budget, tight caps, conflicting snapshots, contaminated arm) with expected invariants.

`evaluation/evaluation.md` = one verdict per scored case + aggregate table.

## Experiments planned (to be logged in EXPERIMENT_LOG.md only when run)

| ID | Arm | Question |
|---|---|---|
| E0 | Deterministic heuristic only (fill min(cap,limit) for best settled CPO passing limit) | Baseline floor; how far do rules get? |
| E1 | Prefetched pack + single LLM call + verifier | Main system |
| E2 | Tool-loop agent (model fetches) + verifier | Does autonomy beat prefetch? |
| E3 | E1 without verifier | How many constraint errors does the verifier prevent? |
| E4 | E1 ± creative notes | Does multimodal inspection change creative/compliance cases? |
| E5 | Model size comparison | Cheapest model meeting quality bar |

## Priorities & timeline (24 h)

| Hours | Deliverable |
|---|---|
| 0–1 | Decide LLM provider; venv; ffmpeg; log.txt |
| 1–4 | data/evidence/metrics/verifier/writer + E0 baseline → valid 500-row output.csv (**first safe submission**) |
| 4–6 | Evaluator v1 (contract, constraints, sample agreement) |
| 6–10 | Planner (E1) on samples; iterate on failures |
| 10–12 | Creative cache (VLM) |
| 12–15 | Full 500 run; LLM-judge; evaluation.md; usage_report.md |
| 15–19 | Ablations E2–E5 on samples + a stratified 60-case subset |
| 19–22 | Final run, audit, packaging |
| 22–24 | Buffer, interview prep doc |
