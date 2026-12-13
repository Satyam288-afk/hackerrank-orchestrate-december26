# RESEARCH — problem understanding and data intelligence

Status: Phase 0 reconnaissance (2026-12-12). Every number below was measured with the queries in this session; nothing is estimated unless marked **[est]**.

## 1. What the task really is

500 scored requests (`dataset/marketing_requests.csv`) + 37 samples with worked plans (`sample_output.csv`, disjoint case IDs). Each request = one client decision at a cutoff `as_of`, with a budget (USD 120–215), an objective, a success event, and a secondary limit. Output = one CSV row per case with 6 JSON-array columns + unallocated budget + rationale (`dataset/output_json.md` is the field guide).

Objective mix (scored): `cost_per_outcome` 418, `net_value` 52, `max_confirmed_outcomes` 30. Secondary operator: `<=` 490, `>=` 10. `outcome_value_usd` set in 36 rows, `incentive_cost_usd` in 10.

**The data is synthetic and built around traps.** The difficulty is not retrieval (it is fully ID-keyed) but *evidence reconciliation* and *following case-specific instructions in the question text*.

## 2. Entity graph (verified)

```
request(case_id, campaign_id, as_of, budget, objective, success_event, secondary_*)
  ├─ campaign_briefs/<brand>.md         (campaign_id inside the file; goal, outcome definition, total budget, testing allowance)
  └─ case_scopes (case_id → 1–4 scopes; eligible 0/1; max_spend_usd cap)      45 peer scopes have case_id NULL
        └─ delivery_report (scope_id → deliveries; ad_id, date, impressions, clicks, interactions, video_starts, spend)
              ├─ outcome_reports   (delivery_id, event, stage funnel|outcome, count, reported_on, settles_on, measurement_definition)
              ├─ secondary_reports (delivery_id, metric, numerator/denominator, window_days, reported_on, settles_on)
              ├─ ab_tests          (comparison_id, arm_id, delivery_id, assignment_method, changed_element, held_fixed, reported_on)
              └─ video_segment_metrics (delivery_id, start/end ms, playbacks start/end, cta_clicks, reported_on)
  ad_limits (scope_id, ad_id) → versioned caps: max_spend_usd / remaining_capacity, effective_on, reported_on, reason
  ads (ad_id → campaign_id, copy, cta, media_path, ad_source campaign|peer, brand) → media/ (121 jpg, 92 mp4, 8 none; 22 MB)
```

Measured properties:
- Every scored and sample case has scopes; every delivery's scope exists in `case_scopes`. Scopes belong to exactly one case → **evidence for a case is a closed subgraph**.
- Deliveries per case: mostly 2–4; 30 cases have 16–20. Ads per case: 2–5.
- In all 537 cases the request's `success_event` is the case's single outcome event, and `secondary_metric` matches exactly. No fuzzy metric mapping needed.
- 54 / 4,481 case outcome reports are dated after `as_of` → must be excluded (leakage trap).
- 62 outcome rows and 77 secondary rows are pending (`count`/`numerator` NULL with `settles_on`). Whether they settle before `decision_deadline` matters (sample case_01 rationale relies on this).
- 167 (delivery, event) pairs have multiple snapshots. `measurement_definition` (166 distinct texts) distinguishes *signed reconciliations* from *operational dashboard exports* ("includes repeated household submissions and pending checks"), and some say "replacing the cumulative snapshot". → choosing the authoritative snapshot is a semantic judgement.
- 194 (scope, ad) pairs have multiple `ad_limits` versions ("provisional", "signed", "next release", "supersedes"). Some future versions have `reported_on` before `effective_on` → active limit = latest version with `effective_on <= as_of` **and** `reported_on <= as_of`, subject to the reason text (e.g. a signed quote superseding a provisional one).
- 98 A/B comparisons, all 2-arm; 14 arms span 2 deliveries. Assignment-method text includes contamination signals ("Refill delivery under the treatment label. Scope recorded separately", post-flight roster audits) → arms are not automatically valid.
- 14 peer ads (other brands) used as benchmarks; only valid when goal, audience and window are comparable.
- Video segments: 270 deliveries with 2–4 segments; timestamps are from the start of the original video.

## 3. Question templates

135 distinct 9-word openings across 500 requests; ~10 templates cover ~60%. Representative families and their trap:

| Family (count) | What it tests |
|---|---|
| "Where would the next spend be backed by the most efficient qualified delivery…" (44) | Pick the breakdown that matters (language / OS / region), ignore ineligible segments |
| "Can we commit the last $N today?" (40) | Pending results vs deadline, minimum-evidence thresholds ("require ≥9 confirmed outcomes") |
| "A past campaign report looks stronger…" (38) | Peer/past benchmark comparability; reference delivery given by ID |
| "Which creative earns the next $N…" (36) | Primary vs secondary trade-off |
| "The account team credits a single creative edit…" (30) | A/B attribution: credit an element only if the test isolates it |
| "…revise the next creative after a disappointing launch" (20) | Conditional test recommendation ("only if settled count is zero") |
| "Which existing ad can we fund under the placement review…" (20) | Creative compliance — must inspect the creative |
| Block/booking cases (net_value, max_confirmed_outcomes) | Explicit formulas: project outcomes = price × outcomes/spend, floor, contribution − incentive − price, whole blocks only |
| Test-pricing cases | Test cost vs budget left after rollout; reporting time vs result deadline |

Implication: hard-coding templates would overfit and fail the long tail. The question must be read by a model, and the formulas it specifies executed by deterministic code.

## 4. What the worked samples reveal (37 plans)

- 37/37 reconcile: `sum(allocations) + unallocated == budget`.
- 59/59 allocations are in eligible scopes belonging to the case.
- 50/59 allocations exactly equal `min(scope cap, active ad limit)`; 9 are below the cap (budget-bound or block-priced); 0 exceed it.
- 26/37 leave money unallocated; 2 allocate nothing. → "fill only what the evidence supports" is the reference behaviour; spending the whole budget is usually wrong.
- 7/37 have creative recommendations, 7/37 have comparisons — only when the question asks.
- `decision_metrics_json` lists every (ad, scope) that affects the decision, including failing and pending ones, with `spend_usd` and `qualifying_outcomes`. Secondary rate = numerator/denominator ×100, rounded to 2 dp.
- Evidence refs cite the request itself (`case_XX`), scopes, outcome/secondary report IDs, limits, A/B IDs, segment IDs, deliveries.

## 5. Statistical view (to be developed in Phase 1)

Counts per cell are small (denominators ~7–30, outcomes ~5–25). Point estimates of rates are noisy: e.g. 1/15 = 6.67% vs limit 6% fails, while a Wilson 95% interval spans roughly 1–30%. The reference plans judge limits on the **point estimate of settled counts** — so the decision rule must use point estimates for compliance (that is the client's contract), while uncertainty belongs in the rationale, in "what would change the plan", and in test proposals. Bayesian shrinkage would change decisions away from the stated contract; we will only use it for ranking near-ties, and only if an ablation shows it helps.

## 6. Environment facts

- No LLM API key in the environment (only a harness base URL). **Blocking decision for the runtime agent.**
- System Anaconda Python is broken (NumPy 2 vs modules compiled for 1.x) → use a dedicated venv; stdlib `sqlite3`/`csv`/`json` cover most needs.
- `ffmpeg` is not installed → needed (or `imageio-ffmpeg`) to extract video keyframes at segment timestamps.
- Starter `code/main.py`, `code/evaluation/main.py`, `evaluation.md`, `usage_report.md` are empty — nothing to preserve.
