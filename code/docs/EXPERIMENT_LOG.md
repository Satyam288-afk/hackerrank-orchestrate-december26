# EXPERIMENT LOG

Rule: an entry is added only after the experiment has actually run, with the command, the commit, and the raw numbers.

## 2026-12-12 — Phase 0: data reconnaissance (analysis, not a model experiment)

- Measured the entity graph, cutoff leakage (54/4,481 outcome rows after `as_of`), pending rows (62 outcome, 77 secondary), multi-snapshot pairs (167), multi-version ad limits (194), A/B structure (98 comparisons × 2 arms).
- Sample-plan policy probe: 37/37 reconcile; 50/59 allocations equal `min(scope cap, active ad limit)`; 0 exceed caps; 26/37 leave budget unallocated.
- Decision: prefetch the full per-case evidence pack (the subgraph is small and closed) rather than open-ended retrieval; keep compliance judged on point estimates of settled counts, as the samples do.

_No model experiments run yet._

## 2026-12-12 — E0: deterministic baseline (no LLM)

Command: `python3 code/main.py --mode baseline` (scored) and `--split sample`; evaluated with `python3 code/evaluation/main.py`.
Policy: eligible scopes of the case only; confirmed primary > 0; confirmed secondary meeting the limit; greedy by outcomes per dollar; per-allocation cap = min(active ad limit, remaining shared scope cap, remaining budget).

| Run | Contract | Hard constraint fails | Sample alloc exact | Sample unalloc exact | Metric-value recall | Creative/comparison presence match | Scored spend rate |
|---|---|---|---|---|---|---|---|
| E0a (best ad per scope) | pass | 0 | 35/37 (94.6%) | 94.6% | 0.969 | 81.1% / 81.1% | 86.6% |
| E0b (shared scope cap, multi-ad fill) | pass | 0 | **37/37** | 100% | 0.969 | 81.1% / 81.1% | 87.8% |

Evaluator sanity check: scoring `dataset/sample_output.csv` against itself gives 100% on every metric and 0 constraint failures.

Findings:
- Both E0a misses (case_16, case_26) had the same cause: scope `max_spend_usd` is a *shared market cap*; an ad limit caps one ad, and the leftover scope room goes to the next qualifying ad. The same bug existed in the verifier (it checked caps per ad, not per scope total) — fixed in verifier and evaluator.
- **Caveat:** the samples were used to find this fix, so 37/37 is no longer a held-out estimate for allocations. The fix applies the data's own cap rules and is not tuned to particular cases.
- E0 produces no creative recommendations, comparisons, or substantive rationale (misses all 7 sample cases that need them).
- Diagnostic regex over scored questions (measurement only, not used for decisions): 189/500 contain explicit rules E0 ignores (40 minimum-outcome thresholds, 20 whole-block rules, 20 projection formulas, 44 contribution terms, 27 test-pricing, 33 conditional-test, 57 reference deliveries); 266 involve the creative. Scored spend rate (87.8%) above sample (75.6%) is consistent with E0 overspending where those rules bind.
- Decision: E0b is the safe submission and the fallback. The LLM planner must beat it on those 189 rule-bearing cases and on creative/comparison/rationale quality without regressing allocations, which the verifier and sample agreement will check.

## 2026-12-12 — E1 pilot: LLM planner on 3 sample cases (claude-cli backend, Sonnet)

Command: `python3 code/main.py --mode llm --backend claude-cli --model sonnet --split sample --cases case_01 case_02 case_26 --workers 2`
Model served: `claude-sonnet-5-5` via Claude Code CLI on a Pro subscription (actual extra cost $0; API-equivalent $0.309 for 3 cases).
Cases chosen to cover: A/B + creative + pending result (case_01), eligibility trap with 20 deliveries (case_02), shared scope cap (case_26).

| Case | Input tok | Output tok | Latency | Alloc exact | Metric recall | Creative / comparison presence | Arithmetic checks | Verifier repairs |
|---|---|---|---|---|---|---|---|---|
| case_01 | 12,028 | 4,336 | 28.0 s | yes | 1.000 | match / match | 6/6 | 0 |
| case_02 | 20,557 | 3,732 | 21.9 s | yes | 0.889 | match / match | 5/5 | 0 |
| case_26 | 24,413 | 3,221 | 19.3 s | yes | 1.000 | match / match | 4/4 | 0 |
| mean | ~19,000 | ~3,760 | ~23 s | 3/3 | 0.963 | | | |

Qualitative: the model restated the question's rules correctly (e.g. request budget $180 vs brief $580), identified the source of case_02's misleading "30 requests" (ineligible 18–24 scope), explained why case_01's pending Seattle result cannot count (settles after the deadline), and gave the spending order case_26 asked for. Rationales are more specific than the worked ones.

Failure modes found and fixed (fixes verified offline on the cached outputs, no new calls):
1. **Leakage:** all 3 plans cited a report published after `as_of` (only to say it was unusable, values not used). Fix: the rendered prompt now excludes every snapshot, limit version, comparison and segment published after `as_of`. Verified: 0 post-cutoff report/limit IDs across all 537 rendered prompts; late citations are also dropped in post-processing.
2. **Thin citations** (11 vs 23–26 in worked plans). Fix: deterministic completion cites the scope, primary/secondary reports and active limit behind every metric row and allocation. Now 19–30 refs per case.
3. **Missing metric row** (case_02 recall 0.889). Fix: code adds a computed row for any eligible cell the model omitted, never overriding the model's rows. Recall 1.0 on all three after the fix.
4. **Creative is generic:** the model correctly refused to describe pixels it was not given, but the worked case_01 names the "Order ahead in the app" phone shot at 00:03–00:04. Needs the planned creative-notes cache (video frames at segment bounds + images). Open.

Caveat: n = 3, and two of the three were used to tune E0, so this shows the pipeline works end to end, not that E1 beats E0. The comparison that matters is the 189 rule-bearing scored cases plus the remaining samples.

Projection for a full scored run (estimate from n = 3): ~9.5M input + ~1.9M output tokens; ~25 s per case, about 70 min with 3 workers. Whether this fits Pro usage limits in one window is unknown; to be measured on the 37-case sample run.

## 2026-12-13 — E1 on all 37 samples, error analysis, prompt v2/v3

Command: `python3 code/main.py --mode llm --model sonnet --split sample --workers 3` (run id `e1-sample`), Sonnet 5.5 via claude-cli on Pro.
Usage: 37 calls, 672,438 input + 114,139 output tokens (18.2k / 3.1k per case), API-equivalent $3.25, actual $0; latency mean 18.7 s, max 26.0 s; 0 fallbacks, 0 verifier repairs.

| Metric (n = 37) | E0b baseline | E1 (prompt v1) |
|---|---|---|
| Contract / hard constraint fails | pass / 0 | pass / 0 |
| Allocation exact | 37/37 (tuned on these) | 34/37 |
| Unallocated exact | 100% | 94.6% |
| Metric-value recall | 0.969 | 0.953 |
| Creative-presence match | 81.1% | **94.6%** |
| Comparison-presence match | 81.1% | **100%** |

The three E1 misses were reasoning errors, and E0 was right in all three:
- case_04: skipped ad_16 (cheapest passing ad). The reason it gave on rerun: it read "choose the pickup ad" as a creative filter.
- case_28: treated a requested what-if ("would a second substitution still pass?") as a funding gate and funded nothing.
- case_25: applied a reviewer's stricter reading (94% at floor = fail) instead of the request's `>=` operator.

Changes (general rules, not case-specific):
- Prompt v2: request operator/limit governs over third-party readings; what-if and stress calculations are reported, never gates unless the question says so; report actual settled secondary values.
- `unfunded_candidates` field: a reason for every eligible, passing cell not funded.
- Oversight check + one review call: code flags qualifying cells neither funded nor explained (and arithmetic mismatches) and sends that feedback once.
- Prompt v3: narrow candidates only by explicit rules or stated creative requirements, not descriptive wording.

Spot checks: v2 on {case_04, case_28, case_25, case_01, case_02, case_26} → 5/6 exact (case_28, case_25 fixed; no regressions on the other three); review not triggered. v3 on case_04 → exact.

**Caveat (overfitting):** all three rules were derived from sample errors, so the samples can no longer estimate generalisation for these behaviours. The rules are phrased as general policy, but the real test is the scored set, where I will compare E1 against E0 case by case and review every disagreement. v3 has only been run on case_04; a full 37-case rerun is needed to confirm no regressions.

Creative inspection, step 1 (no model): 28 distinct videos (6–54 s) → 546 frames in 47 timestamp-labelled contact sheets (20 s, bundled ffmpeg). Visual check of the Starbucks sheet confirms the "Order ahead in the app" phone shot at about 00:02–00:04 (caption from 00:03), matching the worked answer's 00:03–00:04 citation. 52 distinct images; 3 referenced image files are missing from `dataset/media/` and will be reported as uninspected. Step 2 (`agent/describe.py`, vision descriptions) is written but not run.

## 2026-12-13 — Creative inspection (vision pass) and E2 (prompt v3 + creative notes) on 37 samples

Vision pass (`python3 -m agent.describe`, Sonnet 5.5 via claude-cli, Read tool only): 44 calls, 0 errors; 28 videos (shot timelines with verbatim on-screen text from 47 contact sheets) and 60 images. Three ads looked "missing" because they are carousels with newline-separated image paths; fixed, so all 221 ads resolve to inspected creative (115 image, 92 video, 6 carousel, 8 text-only). Known limitation: shot boundaries are accurate to about ±1 s (Starbucks "Order ahead" caption reported at 00:03.50; frames show 00:03.00).

E2 run `e2-sample`: the first attempt hit the Pro session limit after 23 cases (14 fell back to the baseline, so that run's agreement was not counted). After the reset the 14 were rerun; the 23 successes came from cache.

| Metric (n = 37) | E0b | E1 (v1) | **E2 (v3 + creative notes)** |
|---|---|---|---|
| Hard constraint fails / fallbacks / repairs | 0 / – / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| Allocation exact | 37/37 (tuned) | 34/37 | **37/37** |
| Metric-value recall | 0.969 | 0.953 | 0.961 |
| Creative-presence match | 81.1% | 94.6% | 89.2% |
| Comparison-presence match | 81.1% | 100% | 100% |
| Arithmetic mismatches | – | 0 | 0 |
| Tokens per case (in / out) | – | 18.2k / 3.1k | 22.1k / 3.5k |

Creative-presence mismatches in E2: two where the model added a defensible creative note (case_09 a "keep" description; case_17 noticed from the image that the ad shows a Parbhani street address, so it cannot run in Nashik), and two real gaps (case_636, case_637: a proposed copy test with no matching creative entry). Prompt v4 adds: every proposed creative test also gets a creative entry quoting the current element and its replacement. Spot check v4 on {case_636, case_637, case_01}: 3/3 exact allocations; both copy edits now quote the exact sentence; case_01 now proposes opening with the "Order ahead in the app" phone shot (the worked answer's idea), citing the real timestamp.

Qualitative: creative recommendations now cite real frames and pair them with segment engagement (case_01: viewers drop 1180→690 in 0–3 s while CTA clicks peak at 3–4 s on the phone shot).

Caveat unchanged: rules v2–v4 came from sample errors; the scored set is the real test.

Operational finding: one Pro usage window covered roughly 110 model calls of this size in this session (planner + vision + development traffic share it). A 500-case scored run at ~22k/3.5k tokens per case would need several windows.

## 2026-12-13 — Token budget analysis and compact rendering

- Fixed CLI overhead measured with two tiny calls: ~560 input tokens without a schema, ~1,050 with `--json-schema` (2 turns on a trivial prompt). Real planner calls show 1 API iteration each, so the ~22k input tokens per case are genuine prompt content (JSON with many IDs and numbers is about 1.7 chars/token).
- Prompt composition (scored set, chars): creative notes 20%, delivery snapshots 14%, cells 7%, reference deliveries 6%, system prompt ~36% (cached across calls).
- Compact rendering: column-header tables instead of repeated keys, measurement definitions deduplicated (D1, D2, ...), each distinct media file described once (M1, M2, ...). User prompt mean 15.4k → 11.8k chars (−24%), max 27.7k. All 537 packs parse; leakage scan still 0/537.
- Not yet validated for decision quality (cache invalidated; needs a sample rerun).
- Budget: ~110 calls fit one Pro window in this session; ~15 h remain; 500 Sonnet calls would need 4–5 windows. Options: compact rendering (done), a lighter model (Haiku 5.5) if quality holds, or routing.

## 2026-12-13 — E3: compact prompt on 37 samples; evaluator report validated

E3 (`e3-sample`, Sonnet 5.5, compact table rendering + prompt v4): 0 fallbacks, 0 repairs.

| n = 37 | E2 | **E3** |
|---|---|---|
| Allocation exact | 37/37 | **37/37** |
| Metric-value recall | 0.961 | **0.976** |
| Creative-presence match | 89.2% | **97.3%** |
| Comparison-presence match | 100% | 100% |
| Input tokens / case | 22,088 | **15,646 (−29%)** |
| Output tokens / case | 3,487 | 3,515 |
| API-equivalent cost (37) | $3.94 | $2.82 |

Evaluator report (`evaluation/report.py`) validated against a known-bad run: on E1 it flags exactly the three wrong allocations (case_04/25/28, REVIEW: differs from the baseline) plus case_30 (FAIL: an "analyzed" comparison with no recorded test), and passes the rest. On E3 it flags one FAIL (case_34, same failure: an observational within-video contrast labelled "analyzed"). Fix: prompt rule (analyzed only for recorded tests) + verifier drops any analyzed comparison not in the evidence (logged as a repair).

Scored-run preparation: usage-limit circuit breaker (stop calling after the first limit error; finished cases are cached, so a rerun resumes), and priority ordering (A/B, video segments, peer references, non-CPO objectives and long questions first) so a limit stop leaves only simpler cases on the baseline.

## 2026-12-13 — Scored run part 1 (Sonnet) and Haiku check

- `scored-final` part 1 (Sonnet 5.5, priority order): 96 cases answered before the Pro session limit for Sonnet; the circuit breaker then skipped the remaining 404 (baseline rows). Only repairs: model cited media labels (M1, M2) as evidence; post-processing now maps them back to the ads that use the media (no extra calls).
- A Haiku call still worked after the Sonnet limit hit, so the limit was model-specific in this session.
- Haiku 5.5 on 10 varied samples (case_01/02/03/04/16/25/26/28/34/636) vs Sonnet E3 on the same 10: allocations exact 10 vs 10, creative-presence match 10 vs 10, comparison-presence match 10 vs 10, 0 arithmetic mismatches; 3 harmless repairs (cited section names). Output tokens ~10.8k per case (about 3x Sonnet, mostly thinking); latency 43 s vs ~20 s. n = 10 is a sanity check, not a full comparison.
- Decision (user): finish the remaining 404 scored cases with Haiku, keeping the 96 Sonnet answers via `--cache-models sonnet`. The final run is therefore mixed-model; each trace and the usage report record the model per case.

## 2026-12-13 — Final scored run: evaluation and disagreement review

Final `output.csv` regenerated by the agent from cache (run `final-scored`): 500 rows, 96 answered by Sonnet 5.5 and 404 by Haiku 5.5, 0 fallbacks; the oversight review fired on 10 cases.

Deterministic evaluation (`evaluation/main.py`, `evaluation/report.py`):
- Contract PASS; 0 hard constraint failures; spend rate 89.7%; 5 cases fund nothing.
- First pass: PASS 334 / REVIEW 165 / FAIL 1. Of the REVIEWs, 78 were only cosmetic citation drops (Haiku cited section names such as "ad_limits"); these are now recorded as notes, not REVIEW. The FAIL was an invented ad ID for a brand-new creative; the verifier now sets it to null as the output spec requires (recommendation kept).
- After those fixes: PASS 405 / REVIEW 95 / FAIL 0.

Disagreement review (agent vs rules-only baseline, 92 cases at first): 43 same total but different ads or split, 26 agent spends less, 19 agent spends more, 4 agent funds nothing. Spot checks show question-driven reasons: whole-block bookings, projection formulas, net-value comparisons, creative approval requirements, signed counts replacing cumulative snapshots, and bounded pending audits (case_642: worst case 2/100 = 2% still meets ≤ 2%).

**Baseline blind spot found:** 80 eligible scopes in 73 scored cases have no scope cap (none in the 37 samples). The baseline treated a missing cap as closed and funded nothing (e.g. case_38, "Which creative earns the next $145?"). A missing cap means no scope-level limit, so the budget and any ad limits bind. Fixed in the baseline (samples still 37/37). Disagreements fall to 71; verdicts PASS 426 / REVIEW 74 / FAIL 0.

Lesson: the sample set did not cover a structural case that appears in 15% of scored requests. Reviewing disagreements between two independent methods surfaced it; sample agreement alone never would have.

## 2026-12-13 — Claim checks for comparisons, proposed tests and citations

Gap found: the evaluator checked limits fully but only checked that "analyzed" tests existed, not whether findings' numbers matched the records. Added `evaluation/claims.py` (deterministic, no model calls) and wired it into `evaluation.md`.

Calibration on the 37 worked plans: started with 2 flags (a relative "50% lift", a plan citing the ad limit instead of the scope); after accepting relative differences and scope-or-limit citations, 0 flags. Further false positives removed on the scored run, each a general rule: report IDs written as "5270/5271", superseded snapshot counts cited to explain the snapshot choice, funnel rates (orders per install), numbers stated in the A/B record or the question, dates ("2025-12-21/24") and lists of segment clicks ("50/83/66").

Real issues found and fixed deterministically in the verifier (post-processing, no model calls; output regenerated from cache):
- 37 analyzed comparisons listed descriptive arm labels instead of the recorded arm IDs → normalised.
- 3 proposed tests had the wrong "budget left after rollout" and 1 had fits_budget inconsistent with its numbers → recomputed from the final rollout.

Final claim-check results on 500 scored rows: 493 of 494 quoted numbers in 95 analyzed findings trace to the records (1 approximate "about 20%" flagged); 14 findings on confounded or contaminated tests, all acknowledge it; 7 of 167 proposed tests lack a secondary-metric condition in their decision rule (flagged, not fixed); 583 funded placements, 0 missing citations. Verdicts: PASS 420 / REVIEW 80 / FAIL 0.
