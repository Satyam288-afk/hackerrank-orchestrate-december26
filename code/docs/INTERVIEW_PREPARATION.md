# Interview preparation

Everything below refers to code in this repository and experiments recorded in `EXPERIMENT_LOG.md`. Numbers are measured unless marked as estimates.

## 1. Problem formulation

Each request is one constrained decision at a cutoff `as_of`: choose (ad, placement, USD) triples that optimise the client's primary metric (cost per qualifying outcome, outcome count, or net value) subject to hard constraints: eligible placements of this case only, per-ad spend limits, a spend cap shared by all ads in a placement, the budget, and a secondary metric limit judged on settled counts. Unsupported money stays unallocated. Each plan also carries the metrics behind it, creative recommendations, completed or proposed A/B comparisons, citations and a rationale.

What makes it hard is not retrieval but **evidence reconciliation** and **reading the question**. The synthetic data contains traps: reports published after the cutoff (54 rows), pending results (62 outcome, 77 secondary), competing snapshots (167 delivery/event pairs: signed reconciliations vs dashboard exports), versioned limits (194 pairs), contaminated A/B arms, ineligible audiences that look attractive, and questions that impose their own formulas, thresholds and rounding rules (135 distinct question openings).

## 2. System architecture

Deterministic evidence pack → LLM planner (structured output) → deterministic completion, oversight check (one review call if needed) and verifier → CSV row + trace. Creative media is described once by a vision model and cached. A rules-only baseline is both the fallback and a reference the planner sees.

## 3. Agent workflow

1. Build the case's evidence pack (`agent/evidence.py`).
2. Render it compactly, without anything published after `as_of`, with creative notes and the baseline plan (`render_pack`).
3. Planner call: restate the question's rules, choose snapshots, decide, explain unfunded qualifying ads, list each derived number as an expression.
4. Re-evaluate expressions; flag qualifying ads neither funded nor explained → one review call with the feedback.
5. Complete metric rows and citations from the underlying records; verifier enforces hard constraints and computes the unallocated amount.
6. Write the row and a trace (retrieved IDs, model output, repairs, final plan).

## 4. Tools

| Tool | What it does | Deterministic? |
|---|---|---|
| Brief and request retrieval | campaign brief by `campaign_id`, request fields | yes |
| Scope and eligibility | case scopes, eligibility, shared caps, dimensions (language, OS, region) | yes |
| Performance retrieval | deliveries, outcome and secondary snapshots with visibility and pending flags | yes |
| Limit resolution | active ad limit at `as_of` plus full version timeline | yes |
| Comparison retrieval | A/B arms with assignment text, changed element, held-fixed list | yes |
| Creative inspection | frames → contact sheets → vision descriptions; carousel support | vision model, cached |
| Calculator | model writes expressions, code evaluates them (`safe_eval`) | yes |
| Planner | judgement and writing | LLM |
| Verifier | eligibility, caps, budget, citations, comparison and ID hygiene | yes |

## 5. Retrieval strategy

A case's evidence is a closed, small subgraph (2–20 deliveries), so the agent prefetches all of it rather than letting the model search: it cannot miss evidence and costs one call. Retrieval relevance comes from the join keys the problem defines (case → scopes → deliveries → reports), plus peer ads of the campaign and any delivery the question names. Verified: every request's success event and secondary metric match the database names exactly (537/537).

## 6. Metric interpretation

- Primary: spend / qualifying outcomes from the authoritative snapshot of the request's success event. Never clicks, CTR or funnel starts.
- Secondary: numerator / denominator × 100 from settled counts; `meets_limit` uses the request's operator.
- A pending result cannot fund today's decision even if it settles before the deadline; the plan says when it settles.
- The request's operator governs over third-party readings in the question (case_25: 47/50 = 94% passes `>= 94`, although a quoted reviewer called it a fail).

## 7. Statistical methodology

Counts are small (denominators of about 7–30). Compliance is judged on the point estimate of settled counts because that is the client's contract and what the worked plans do; shrinking rates would change decisions away from the stated limit. Uncertainty goes where it belongs: in the rationale ("rests on 1 return in 10 orders"), in "what would change the plan", and in proposed tests with explicit decision rules on both metrics. Credit for a creative element requires an A/B test that isolates it with clean assignment; observational contrasts (two segments of one video) only motivate tests.

## 8. Budget allocation

Greedy by efficiency on the primary metric, subject to: per-ad active limit, remaining shared scope cap, remaining budget. Leftover room in a placement goes to the next qualifying ad (found from two sample misses). An explicit cap of 0 means closed; a missing cap means no scope-level limit (a blind spot found in 73 scored cases, absent from all samples). Question-specific rules (whole blocks, projections with rounding, net value after incentives, minimum evidence thresholds) are applied by the planner and checked by the arithmetic re-evaluation.

## 9. Constraint enforcement

The model never has the last word on money. The verifier drops ineligible scopes, scopes of other cases and peer ads, clamps to per-ad limits and the shared scope cap, keeps the total within budget, and computes `unallocated = budget − Σ allocations`. On 500 scored rows: 0 hard constraint failures and 0 allocation repairs needed (all 100 repairs were cosmetic citation fixes).

## 10. Multimodal creative analysis

28 videos → 546 frames → 47 timestamp-labelled contact sheets; one vision call per sheet set, 60 images described (including carousels). The planner cites exact timestamps and on-screen text and pairs them with segment engagement. Example (case_01): viewers fall from 1,180 to 690 in 0–3 s while CTA clicks peak at 3–4 s on the "Order ahead in the app" phone shot, so the proposed test opens with that shot, matching the worked answer. Example (case_17): the model noticed from the image that an ad shows a Parbhani street address, so it cannot run in Nashik. Limitation: shot boundaries are accurate to about ±1 s.

## 11. Evaluation methodology

- Contract and hard constraints on every row (`evaluation/main.py`).
- Agreement with the 37 worked plans: allocation exactness, unallocated error, metric recall, creative/comparison presence.
- One verdict per scored case across evidence, reasoning and decision (`evaluation/report.py`), validated on a run with known errors (it flagged exactly the 4 bad cases and passed the other 33).
- Disagreement review against an independent rules-only baseline: where two methods disagree is where errors concentrate. This review found the uncapped-scope blind spot.
- Leakage scan: no post-cutoff record ID appears in any of the 537 prompts.
- Claim checks (`evaluation/claims.py`), calibrated on the worked plans (0 flags): 493 of 494 numbers quoted in 95 analyzed A/B findings trace to the arm records; all 14 findings on confounded or contaminated tests acknowledge it; 7 of 167 proposed tests lack a secondary-metric condition in the decision rule; all 583 funded placements cite their evidence. Calibration removed checker false positives (report IDs written as "5270/5271", dates, lists of segment clicks, relative lifts, funnel rates).
- Not done (time): an independent LLM judge on the 71 disagreement cases.

## 12. Experiments

| Run | Setup | Sample alloc exact | Notes |
|---|---|---|---|
| E0a | rules only, best ad per scope | 35/37 | missed shared scope caps |
| E0b | rules only, shared caps | 37/37 | tuned on these samples |
| E1 | Sonnet planner v1 | 34/37 | 3 reasoning errors; creative 94.6%, comparisons 100% |
| E2 | v3 + creative notes | 37/37 | creative now cites real frames |
| E3 | compact prompt | 37/37 | creative 97.3%, input tokens −29% |
| Haiku check | 10 samples | 10/10 | matched Sonnet on all 10; 3x output tokens, 2x latency |
| Final | 500 scored, 94 Sonnet + 406 Haiku | n/a | 0 hard failures; 420 PASS / 80 REVIEW / 0 FAIL |

What they showed: rules alone reproduce allocations on simple cases but write no creative or test content and cannot read question rules (189/500 scored questions contain explicit rules). The LLM added the content and the rule-following; its errors were systematic (inventing filters, treating what-ifs as gates, following a third party's operator) and were fixed with general rules plus a structural oversight check.

## 13. Known limitations

- The samples were used to develop the rules, so sample agreement is optimistic. There is no held-out labelled set.
- The scored run is mixed-model because of subscription limits; Haiku was validated on only 10 samples.
- 71 scored decisions differ from the baseline; spot checks found question-driven reasons, but not all 71 were reviewed by hand or by a judge.
- Vision timestamps are approximate (±1 s).
- Point-estimate compliance on small counts can pass a placement whose true rate is above the limit.

## 14. Failure cases seen

- Inventing a candidate filter from descriptive wording ("the pickup ad") → skipped the cheapest passing ad (case_04).
- Treating a requested what-if as a funding gate (case_28).
- Applying a quoted reviewer's stricter operator (case_25).
- Labelling an observational contrast as an "analyzed" A/B test (case_30, case_34).
- Citing section names or media labels instead of record IDs (cosmetic; repaired).
- Inventing an ad ID for a brand-new creative (now set to null).
- Baseline: treating a missing scope cap as closed (73 scored cases).

## 15. Future improvements

Independent judge on every disagreement with escalation to a stronger model; a held-out labelled set; finer frame sampling around segment boundaries; uncertainty-aware tie-breaking (e.g. Wilson bounds) evaluated as an ablation; batching for API runs; tool-loop agent (E2 in the plan) as a controlled comparison against prefetch.

## Likely questions

**Why this architecture?** Each part does what it is provably good at. Code is exact on retrieval, cutoffs, arithmetic and limits; the model is needed for free-text measurement definitions, question rules and creative content. The verifier means a model mistake can cost quality but never break a hard constraint.

**Why an LLM instead of a deterministic algorithm?** 189 of 500 scored questions impose their own rules in prose, 266 involve the creative, and snapshot authority is decided by free-text definitions. The rules-only baseline shows the ceiling of code alone: right allocations on simple cases, no creative, no tests, no rule-following.

**How do you prevent hallucinated evidence?** The model sees only a closed evidence pack; post-cutoff records are removed; every citation is checked against the pack's IDs; "analyzed" comparisons must be recorded tests; metrics are recomputed from cited records; arithmetic is re-evaluated; creative claims come from cached vision notes, and uninspected media is marked as such.

**How do you guarantee the budget constraint?** The verifier clamps per-ad limits, shared scope caps and the total, and computes the unallocated amount itself; the evaluator re-checks every row (0 failures on 500).

**Incomplete or delayed results?** Pending counts are flagged with their settle date; they never fund today's decision; the plan says when they settle and what result would change it. Bounded pending audits can be used when the worst case still passes (case_642: 2/100 = 2% meets ≤ 2%).

**Good historical ad vs good scaling opportunity?** Efficiency must hold under the client's constraint in the placement where money will go, with room left under the active limits; ads that only win on clicks, in ineligible audiences, or on unsettled secondaries are not scaled. Where evidence is thin, the plan proposes a test with a decision rule instead of spending.

**Evaluating without ground truth?** Hard-constraint checks on every row, arithmetic and metric recomputation, citation existence, leakage scans, and disagreement review against an independent method, where errors concentrate.

**Insufficient evidence?** Leave the money unallocated and propose the comparison that would settle it; 5 scored cases fund nothing.

**Overfitting to the provided requests?** No case IDs, answers or file names in code; the rules are general policies. Honest caveat: they were derived from sample errors, which is why the scored-set disagreement review matters, and it found a blind spot the samples could not show.

**What would you change with another week?** See section 15; first an independent judge on all disagreements and a held-out labelled set.
