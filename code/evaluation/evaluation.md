# Evaluation report

Run `final-scored` -> `output.csv`; 500 cases (scored).

## How each case is reviewed

- **Evidence**: brief and the case's own scopes retrieved; only deliveries of those scopes plus named or peer references; nothing published after `as_of` cited; every cited ID exists in the evidence.
- **Reasoning**: every model computation re-evaluated by code; reported secondary values checked against the cited counts; creative recommendations tied to inspected media; proposed tests carry cost and deadline checks when the question gives prices or a result date; analyzed comparisons exist in the evidence.
- **Decision**: eligibility, per-ad limits, shared scope caps and budget reconcile; no funding of a placement whose settled secondary fails or is unsettled; any difference from the rules-only baseline is flagged, because it should be explained by a rule in the question.
- **Claim checks** (`evaluation/claims.py`): every analyzed A/B finding is checked against the arm records (recorded test and arm IDs, arm deliveries retrieved, every quoted $ amount, % rate and count recomputed from the evidence, and a stated caveat when the test is confounded or contaminated); every proposed test needs two arms, what varies, what is held fixed and a decision rule on both metrics, with budget fields consistent; every funded placement must cite its scope or limit and the reports behind its numbers.
- **Verdict**: PASS = no issue; REVIEW = soft issue for a human look (most often a justified departure from the baseline); FAIL = a hard constraint or evidence rule broken.

## Summary

| PASS | REVIEW | FAIL | model fallbacks | differs from baseline | verifier repairs |
|---|---|---|---|---|---|
| 420 | 80 | 0 | 0 | 71 | 141 |

## Claim checks

| Check | Checked | Flagged |
|---|---|---|
| Analyzed A/B findings: quoted numbers traced to the arm records | 494 numbers in 95 findings | 1 numbers in 1 findings |
| Confounded or contaminated tests acknowledged in the finding | 14 | 0 |
| Proposed tests complete (arms, varied, held fixed, rule on both metrics, budget fields) | 167 | 7 |
| Funded placements cite the scope or limit and the reports behind them | 583 | 0 |

## Verdicts

### case_36 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 1 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-16
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_37 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-15
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $100 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_38 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-20
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_41 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 1 comparisons at cutoff 2026-12-12
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; rejected_eligible_area_claim_rate <= 8% respected

### case_43 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 1 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-03-24
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected

### case_44 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-16
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_46 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-11
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'; drop evidence ref with unknown source_id 'D2'

### case_47 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-04-10
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_47 to recorded IDs ['arm_01', 'arm_02']

### case_48 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-01-16
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; qualified_demo_no_show_rate <= 20% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_48 to recorded IDs ['arm_01', 'arm_02']

### case_49 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 4 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-22
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected

### case_50 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-27
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $115 of $166 allocated within limits; kit_eligibility_rejection_rate <= 12% respected

### case_52 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 3 scopes, 4 deliveries, 0 reference, 1 comparisons at cutoff 2026-05-22
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected

### case_54 — REVIEW
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-03-26
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_41', 'scope_336'), 89), (('ad_42', 'scope_336'), 71)]; agent [(('ad_41', 'scope_336'), 150)]) -- check the question rule that justifies it

### case_55 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-19
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $60 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_57 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-03-15
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; number_transfer_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_58 — PASS
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 3 scopes, 4 deliveries, 0 reference, 1 comparisons at cutoff 2026-08-28
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_sandbox_publish_failure_rate <= 10% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'; drop evidence ref with unknown source_id 'D2'

### case_59 — REVIEW
- **Evidence**: ok: brief campaign_briefs/chagee.md; 2 scopes, 3 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-24
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_102', 'scope_340'), 135)]; agent [(('ad_101', 'scope_340'), 135)]) -- check the question rule that justifies it

### case_60 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 3 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-23
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected

### case_61 — REVIEW
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-17
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_63', 'scope_1087'), 140)]; agent [(('ad_64', 'scope_1087'), 140)]) -- check the question rule that justifies it

### case_62 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-07
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $62 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected

### case_63 — REVIEW
- **Evidence**: ok: brief campaign_briefs/att.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-03-13
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_28', 'scope_345'), 83), (('ad_29', 'scope_345'), 62)]; agent [(('ad_28', 'scope_345'), 131)]) -- check the question rule that justifies it

### case_64 — REVIEW
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-27
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_131', 'scope_1089'), 120)]; agent [(('ad_132', 'scope_1089'), 120)]) -- check the question rule that justifies it

### case_65 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-09
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected

### case_67 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-19
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_68 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-09-27
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D2'; drop evidence ref with unknown source_id 'D3'

### case_70 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 1 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-09-23
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected

### case_71 — REVIEW
- **Evidence**: ok: brief campaign_briefs/jbl.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-07-16
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_201', 'scope_1094'), 150)]; agent [(('ad_200', 'scope_1094'), 150)]) -- check the question rule that justifies it

### case_72 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-11-21
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D3'

### case_73 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-10
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'measurement_definitions'

### case_74 — PASS
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-05
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected

### case_75 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-15
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; qualified_demo_no_show_rate <= 20% respected

### case_76 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-11
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; approved_poster_share_of_qr_entries >= 88% respected

### case_77 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-08-22
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_77 to recorded IDs ['arm_01', 'arm_02']

### case_78 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 3 deliveries, 4 reference, 1 comparisons at cutoff 2026-09-25
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_78 to recorded IDs ['arm_01', 'arm_02']

### case_80 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-10-24
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected

### case_81 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-17
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_82 — REVIEW
- **Evidence**: ok: brief campaign_briefs/cursor.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-06
- **Reasoning**: question gives a result date but the proposed test has no deadline check
- **Decision**: differs from rules-only baseline (baseline [(('ad_135', 'scope_1381'), 72), (('ad_136', 'scope_1382'), 53)]; agent [(('ad_135', 'scope_1381'), 72), (('ad_136', 'scope_1382'), 38)]) -- check the question rule that justifies it

### case_83 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-22
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $77 of $155 allocated within limits; dealer_no_show_rate <= 18% respected

### case_85 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-10-17
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_85 to recorded IDs ['arm_01', 'arm_02']

### case_86 — REVIEW
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-05-07
- **Reasoning**: computation 'ad_208 expected outcomes at $160': 160/7.836 = 20.42, model said 20.4
- **Decision**: ok: $160 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_86 to recorded IDs ['arm_01', 'arm_02']

### case_87 — PASS
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 1 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-06-02
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $65 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_88 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-27
- **Reasoning**: ok: 15 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $149 of $166 allocated within limits; kit_eligibility_rejection_rate <= 12% respected

### case_89 — PASS
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-05-16
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_case_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_89 to recorded IDs ['arm_01', 'arm_02']

### case_90 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 3 scopes, 6 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-19
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_91 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-07
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $147 of $174 allocated within limits; two_channel_publication_failure_rate <= 12% respected

### case_93 — REVIEW
- **Evidence**: ok: brief campaign_briefs/apple.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-11-06
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_215', 'scope_1108'), 155)]; agent [(('ad_214', 'scope_1108'), 155)]) -- check the question rule that justifies it

### case_94 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 4 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-22
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected

### case_99 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-20
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'; drop evidence ref with unknown source_id 'D2'

### case_100 — PASS
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-05
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected

### case_101 — REVIEW
- **Evidence**: ok: brief campaign_briefs/chagee.md; 2 scopes, 3 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-24
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_101', 'scope_1113'), 135)]; agent [(('ad_102', 'scope_1113'), 135)]) -- check the question rule that justifies it

### case_102 — PASS
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 1 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-06-02
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_103 — REVIEW
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-15
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_54', 'scope_1115'), 130)]; agent [(('ad_55', 'scope_1115'), 108)]) -- check the question rule that justifies it

### case_106 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-07-18
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D3'

### case_107 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 4 deliveries, 4 reference, 1 comparisons at cutoff 2026-03-27
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected

### case_109 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-07
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $67 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected

### case_111 — PASS
- **Evidence**: ok: brief campaign_briefs/github.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-15
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; workflow_verification_failure_rate <= 12% respected

### case_112 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-11-20
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected

### case_113 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-07
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $109 of $174 allocated within limits; two_channel_publication_failure_rate <= 12% respected

### case_114 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-07-01
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; substitution_rate <= 10% respected

### case_115 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-17
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_116 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 3 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-23
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected

### case_117 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 3 scopes, 6 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-12
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; rejected_eligible_area_claim_rate <= 8% respected

### case_118 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-04
- **Reasoning**: ok: 4 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $77 of $155 allocated within limits; invalid_estimate_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_119 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-13
- **Reasoning**: ok: 3 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $65 of $130 allocated within limits; qualified_demo_no_show_rate <= 20% respected

### case_121 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-09-23
- **Reasoning**: ok: 17 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $122 of $184 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected

### case_122 — REVIEW
- **Evidence**: ok: brief campaign_briefs/chagee.md; 2 scopes, 3 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-22
- **Reasoning**: question gives test prices but the proposed test has no cost estimate
- **Decision**: ok: $139 of $176 allocated within limits; paid_pickup_cancellation_rate <= 8% respected

### case_123 — PASS
- **Evidence**: ok: brief campaign_briefs/chagee.md; 2 scopes, 3 deliveries, 2 reference, 1 comparisons at cutoff 2026-07-25
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; paid_pickup_cancellation_rate <= 8% respected

### case_124 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-04
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $72 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected

### case_126 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-02-06
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected

### case_127 — REVIEW
- **Evidence**: ok: brief campaign_briefs/att.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-03-13
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_197', 'scope_1122'), 145)]; agent [(('ad_196', 'scope_1122'), 145)]) -- check the question rule that justifies it

### case_128 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 3 deliveries, 4 reference, 1 comparisons at cutoff 2026-12-19
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_129 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-18
- **Reasoning**: ok: 4 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $70 of $140 allocated within limits; failed_guide_delivery_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_131 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-20
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_132 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-18
- **Reasoning**: ok: 4 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_133 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-17
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; qualified_demo_no_show_rate <= 20% respected

### case_134 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 1 comparisons at cutoff 2026-12-12
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; rejected_eligible_area_claim_rate <= 8% respected

### case_135 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-09
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_138 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-09
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $181 allocated within limits; rejected_eligible_area_claim_rate <= 8% respected

### case_139 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 1 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-03-24
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $80 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected

### case_140 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-08
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected

### case_141 — PASS
- **Evidence**: ok: brief campaign_briefs/chagee.md; 2 scopes, 3 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-26
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; paid_pickup_cancellation_rate <= 8% respected

### case_142 — PASS
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-09
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_143 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-04
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected

### case_145 — REVIEW
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-09-25
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_93', 'scope_389'), 125)]; agent [(('ad_92', 'scope_389'), 125)]) -- check the question rule that justifies it

### case_147 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-17
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; qualified_demo_no_show_rate <= 20% respected

### case_148 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-20
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $60 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_149 — PASS
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-25
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_sandbox_publish_failure_rate <= 10% respected

### case_150 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-17
- **Reasoning**: ok: 13 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $97 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_151 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-21
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'; drop evidence ref with unknown source_id 'baseline_plan'

### case_152 — PASS
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-17
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_case_return_rate <= 10% respected

### case_153 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-13
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $153 of $196 allocated within limits; qualified_demo_no_show_rate <= 20% respected

### case_155 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-19
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_156 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-17
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $97 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_157 — REVIEW
- **Evidence**: ok: brief campaign_briefs/puma.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-16
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_97', 'scope_1141'), 130)]; agent [(('ad_98', 'scope_1141'), 130)]) -- check the question rule that justifies it

### case_158 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-17
- **Reasoning**: ok: 13 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_160 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-13
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; rejected_eligible_area_claim_rate <= 8% respected

### case_161 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 3 scopes, 4 deliveries, 4 reference, 1 comparisons at cutoff 2026-09-26
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected

### case_162 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-24
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; dealer_no_show_rate <= 18% respected

### case_164 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-29
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected

### case_165 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-06
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected

### case_166 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-02-07
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_166 to recorded IDs ['arm_01', 'arm_02']

### case_168 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-03-11
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $72 of $145 allocated within limits; number_transfer_failure_rate <= 10% respected

### case_169 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-22
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_170 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-10-25
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_171 — REVIEW
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-18
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_67', 'scope_1151'), 145)]; agent [(('ad_68', 'scope_1151'), 145)]) -- check the question rule that justifies it

### case_172 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-22
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $77 of $155 allocated within limits; dealer_no_show_rate <= 18% respected

### case_173 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-19
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_175 — PASS
- **Evidence**: ok: brief campaign_briefs/github.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-14
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; workflow_verification_failure_rate <= 12% respected

### case_176 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-03-28
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected

### case_177 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-16
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_178 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-22
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_179 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-20
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'request'

### case_180 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-20
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_182 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-13
- **Reasoning**: ok: 15 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $133 of $196 allocated within limits; qualified_demo_no_show_rate <= 20% respected

### case_183 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-19
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_184 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 1 comparisons at cutoff 2026-04-25
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; dealer_no_show_rate <= 18% respected

### case_188 — REVIEW
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-15
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_33', 'scope_1156'), 150)]; agent [(('ad_34', 'scope_1156'), 118)]) -- check the question rule that justifies it

### case_189 — REVIEW
- **Evidence**: ok: brief campaign_briefs/github.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-13
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_140', 'scope_415'), 130)]; agent [(('ad_139', 'scope_415'), 130)]) -- check the question rule that justifies it
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_190 — PASS
- **Evidence**: ok: brief campaign_briefs/chagee.md; 3 scopes, 4 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-26
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; paid_pickup_cancellation_rate <= 8% respected

### case_191 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 2 scopes, 2 deliveries, 6 reference, 0 comparisons at cutoff 2026-07-15
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $75 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected

### case_192 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-07-16
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected

### case_193 — PASS
- **Evidence**: ok: brief campaign_briefs/chagee.md; 3 scopes, 4 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-26
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; paid_pickup_cancellation_rate <= 8% respected

### case_195 — PASS
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-05
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected

### case_196 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-07-04
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; substitution_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_196 to recorded IDs ['arm_01', 'arm_02']

### case_197 — REVIEW
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-24
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_75', 'scope_417'), 69), (('ad_76', 'scope_417'), 86)]; agent [(('ad_76', 'scope_417'), 142)]) -- check the question rule that justifies it

### case_198 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-07-05
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; substitution_rate <= 10% respected

### case_199 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-18
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'

### case_200 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-07-04
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; substitution_rate <= 10% respected

### case_201 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-03-25
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $115 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected

### case_202 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-18
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_205 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-15
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected

### case_207 — REVIEW
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-25
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_131', 'scope_1394'), 70), (('ad_132', 'scope_1395'), 50)]; agent [(('ad_131', 'scope_1394'), 70), (('ad_132', 'scope_1395'), 35)]) -- check the question rule that justifies it

### case_208 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-03-14
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; number_transfer_failure_rate <= 10% respected

### case_209 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-15
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; target_company_share_of_booked_demos >= 80% respected

### case_210 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-06
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $62 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected

### case_211 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-19
- **Reasoning**: ok: 16 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'request case_211'

### case_212 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-18
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $112 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_213 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-10
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected

### case_214 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 3 scopes, 6 deliveries, 6 reference, 0 comparisons at cutoff 2026-11-20
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D2'

### case_215 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-07-04
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; substitution_rate <= 10% respected

### case_216 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 3 deliveries, 4 reference, 1 comparisons at cutoff 2026-03-26
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected

### case_217 — PASS
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-29
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_sandbox_publish_failure_rate <= 10% respected

### case_218 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-07-05
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; substitution_rate <= 10% respected

### case_219 — PASS
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 3 scopes, 4 deliveries, 4 reference, 1 comparisons at cutoff 2026-06-05
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_221 — REVIEW
- **Evidence**: ok: brief campaign_briefs/github.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-11
- **Reasoning**: proposed test missing: secondary metric in decision rule, primary metric in decision rule
- **Decision**: differs from rules-only baseline (baseline [(('ad_139', 'scope_1396'), 75), (('ad_140', 'scope_1397'), 55)]; agent [(('ad_139', 'scope_1396'), 75), (('ad_140', 'scope_1397'), 40)]) -- check the question rule that justifies it

### case_222 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-12-19
- **Reasoning**: ok: 4 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_224 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-14
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_225 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-19
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $75 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_226 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-26
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; dealer_no_show_rate <= 18% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'; drop evidence ref with unknown source_id 'reference_evidence'

### case_227 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-17
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $77 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_228 — REVIEW
- **Evidence**: ok: brief campaign_briefs/lovable.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-02-06
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_199', 'scope_1174'), 145)]; agent [(('ad_198', 'scope_1174'), 145)]) -- check the question rule that justifies it
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_228 to recorded IDs ['arm_01', 'arm_02']

### case_229 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-13
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; rejected_eligible_area_claim_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'measurement_definitions'

### case_231 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-22
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_232 — PASS
- **Evidence**: ok: brief campaign_briefs/chagee.md; 2 scopes, 3 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-22
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $67 of $135 allocated within limits; paid_pickup_cancellation_rate <= 8% respected

### case_233 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-03-11
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $171 of $215 allocated within limits; number_transfer_failure_rate <= 10% respected

### case_234 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-07
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected

### case_235 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-13
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $65 of $130 allocated within limits; qualified_demo_no_show_rate <= 20% respected

### case_236 — REVIEW
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-06-04
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_12', 'scope_1179'), 130)]; agent [(('ad_13', 'scope_1179'), 105)]) -- check the question rule that justifies it

### case_237 — REVIEW
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-11
- **Reasoning**: ok: 4 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_21', 'scope_1181'), 135)]; agent [(('ad_23', 'scope_1181'), 135)]) -- check the question rule that justifies it

### case_238 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-14
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_240 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-10
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected

### case_241 — REVIEW
- **Evidence**: ok: brief campaign_briefs/postman.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-02-20
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_210', 'scope_1186'), 140)]; agent [(('ad_211', 'scope_1186'), 140)]) -- check the question rule that justifies it

### case_242 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-16
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'campaign_21 / case_242'

### case_243 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-21
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_244 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-02-21
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_245 — REVIEW
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-15
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_34', 'scope_449'), 150)]; agent [(('ad_33', 'scope_449'), 150)]) -- check the question rule that justifies it

### case_246 — REVIEW
- **Evidence**: ok: brief campaign_briefs/cursor.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-10-08
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_207', 'scope_1190'), 125)]; agent [(('ad_206', 'scope_1190'), 125)]) -- check the question rule that justifies it

### case_247 — REVIEW
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-27
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_131', 'scope_451'), 53), (('ad_132', 'scope_451'), 67)]; agent [(('ad_132', 'scope_451'), 107)]) -- check the question rule that justifies it

### case_249 — REVIEW
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 3 scopes, 6 deliveries, 4 reference, 1 comparisons at cutoff 2026-06-05
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_193', 'scope_792'), 130)]; agent [(('ad_192', 'scope_792'), 130)]) -- check the question rule that justifies it

### case_250 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-01-16
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; qualified_demo_no_show_rate <= 20% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_250 to recorded IDs ['arm_01', 'arm_02']

### case_251 — PASS
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-05-08
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_251 to recorded IDs ['arm_01', 'arm_02']

### case_253 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-16
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_254 — PASS
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-05
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $80 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected

### case_255 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-10
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected

### case_256 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-11-18
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $95 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected

### case_257 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-17
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected

### case_258 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-10-22
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $105 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected

### case_260 — REVIEW
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-19
- **Reasoning**: proposed test missing: secondary metric in decision rule
- **Decision**: ok: $60 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_261 — REVIEW
- **Evidence**: ok: brief campaign_briefs/ikea.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-28
- **Reasoning**: proposed test missing: secondary metric in decision rule
- **Decision**: ok: $95 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected

### case_263 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-07
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $67 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected

### case_264 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-18
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_265 — PASS
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-14
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $110 of $150 allocated within limits; eligible_case_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_266 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-14
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $100 of $130 allocated within limits; qualified_demo_no_show_rate <= 20% respected

### case_267 — REVIEW
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-21
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_46', 'scope_1194'), 120)]; agent [(('ad_47', 'scope_1194'), 120)]) -- check the question rule that justifies it

### case_268 — REVIEW
- **Evidence**: ok: brief campaign_briefs/github.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-11-13
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_203', 'scope_1196'), 130)]; agent [(('ad_202', 'scope_1196'), 130)]) -- check the question rule that justifies it
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_268 to recorded IDs ['arm_01', 'arm_02']

### case_270 — PASS
- **Evidence**: ok: brief campaign_briefs/chagee.md; 3 scopes, 6 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-25
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; paid_pickup_cancellation_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'

### case_272 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-18
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_273 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-20
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_274 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-31
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'; drop evidence ref with unknown source_id 'D2'

### case_275 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-26
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $155 allocated within limits; dealer_no_show_rate <= 18% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'delivery_2211 / ad_78 / ad_77'

### case_276 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-21
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_277 — PASS
- **Evidence**: ok: brief campaign_briefs/github.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-15
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; workflow_verification_failure_rate <= 12% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'; drop evidence ref with unknown source_id 'D2'

### case_281 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-06
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $62 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected

### case_282 — REVIEW
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-15
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_33', 'scope_471'), 150)]; agent [(('ad_34', 'scope_471'), 150)]) -- check the question rule that justifies it

### case_283 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-03-28
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D3'

### case_285 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-21
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_287 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 4 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-23
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'; drop evidence ref with unknown source_id 'D2'

### case_288 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-03-15
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; number_transfer_failure_rate <= 10% respected

### case_289 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-09
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected

### case_290 — PASS
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-06
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $80 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected

### case_291 — REVIEW
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-07
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_127', 'scope_475'), 160)]; agent [(('ad_128', 'scope_475'), 160)]) -- check the question rule that justifies it

### case_293 — REVIEW
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-06-02
- **Reasoning**: 4 secondary values differ from default-snapshot recomputation with no declared snapshot override
- **Decision**: differs from rules-only baseline (baseline [(('ad_12', 'scope_292'), 58), (('ad_13', 'scope_291'), 62)]; agent [(('ad_12', 'scope_292'), 58), (('ad_13', 'scope_291'), 42)]) -- check the question rule that justifies it

### case_294 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-03-14
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; number_transfer_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_294 to recorded IDs ['arm_01', 'arm_02']

### case_295 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-30
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected

### case_296 — REVIEW
- **Evidence**: ok: brief campaign_briefs/bose.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-17
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_123', 'scope_1402'), 155)]; agent [(('ad_124', 'scope_1402'), 155)]) -- check the question rule that justifies it

### case_297 — PASS
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-08
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'request'

### case_298 — PASS
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-13
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $75 of $150 allocated within limits; eligible_case_return_rate <= 10% respected

### case_299 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-10
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected

### case_300 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-10-25
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected

### case_302 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-07-17
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected

### case_303 — PASS
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-15
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_case_return_rate <= 10% respected

### case_304 — REVIEW
- **Evidence**: ok: brief campaign_briefs/bose.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-19
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_123', 'scope_1227'), 155)]; agent [(('ad_124', 'scope_1227'), 155)]) -- check the question rule that justifies it
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'

### case_305 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-01-29
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected

### case_306 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-19
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_307 — REVIEW
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-03-26
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_41', 'scope_480'), 75), (('ad_42', 'scope_480'), 85)]; agent [(('ad_42', 'scope_480'), 151)]) -- check the question rule that justifies it

### case_308 — REVIEW
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-27
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_131', 'scope_482'), 65), (('ad_132', 'scope_482'), 55)]; agent [(('ad_131', 'scope_482'), 112)]) -- check the question rule that justifies it

### case_309 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-08
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; invalid_estimate_rate <= 8% respected

### case_311 — PASS
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-25
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $60 of $120 allocated within limits; first_sandbox_publish_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_312 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-17
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_313 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-07-01
- **Reasoning**: ok: 14 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; substitution_rate <= 10% respected

### case_314 — PASS
- **Evidence**: ok: brief campaign_briefs/github.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-15
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; workflow_verification_failure_rate <= 12% respected

### case_315 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 1 scopes, 2 deliveries, 6 reference, 0 comparisons at cutoff 2026-07-14
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected

### case_316 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 4 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-21
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_317 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-03-14
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; number_transfer_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_317 to recorded IDs ['arm_01', 'arm_02']

### case_318 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-11-07
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; invalid_estimate_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_318 to recorded IDs ['arm_01', 'arm_02']

### case_319 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-04
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; invalid_estimate_rate <= 8% respected

### case_320 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-07-14
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected

### case_322 — PASS
- **Evidence**: ok: brief campaign_briefs/chagee.md; 2 scopes, 3 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-26
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; paid_pickup_cancellation_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'

### case_323 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-29
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected

### case_325 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-23
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'; drop evidence ref with unknown source_id 'D2'

### case_326 — REVIEW
- **Evidence**: ok: brief campaign_briefs/fanout.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-09
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_58', 'scope_1240'), 135)]; agent [(('ad_61', 'scope_1240'), 135)]) -- check the question rule that justifies it
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'

### case_327 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 1 scopes, 2 deliveries, 6 reference, 0 comparisons at cutoff 2026-11-17
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $60 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected

### case_328 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-07-14
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'comparisons'

### case_329 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 3 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-21
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected

### case_330 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-10
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $102 of $135 allocated within limits; rejected_eligible_area_claim_rate <= 8% respected

### case_331 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-11-21
- **Reasoning**: ok: 14 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected
- **Notes**: 3 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'; drop evidence ref with unknown source_id 'D2'; drop evidence ref with unknown source_id 'D3'

### case_332 — REVIEW
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-19
- **Reasoning**: ok: 14 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_46', 'scope_1411'), 70), (('ad_47', 'scope_1412'), 50)]; agent [(('ad_46', 'scope_1411'), 70), (('ad_47', 'scope_1412'), 35)]) -- check the question rule that justifies it

### case_333 — REVIEW
- **Evidence**: ok: brief campaign_briefs/amul.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-19
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_71', 'scope_1414'), 65), (('ad_72', 'scope_1413'), 85)]; agent [(('ad_71', 'scope_1414'), 50), (('ad_72', 'scope_1413'), 85)]) -- check the question rule that justifies it

### case_334 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-10
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $102 of $135 allocated within limits; rejected_eligible_area_claim_rate <= 8% respected

### case_335 — PASS
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-14
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $75 of $150 allocated within limits; eligible_case_return_rate <= 10% respected

### case_336 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-19
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'; drop evidence ref with unknown source_id 'D2'

### case_337 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-02-21
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; failed_guide_delivery_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_337 to recorded IDs ['arm_01', 'arm_02']

### case_339 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-18
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_340 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-07
- **Reasoning**: ok: 14 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected

### case_342 — PASS
- **Evidence**: ok: brief campaign_briefs/chagee.md; 3 scopes, 6 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-25
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; paid_pickup_cancellation_rate <= 8% respected

### case_343 — REVIEW
- **Evidence**: ok: brief campaign_briefs/amazon.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-07-03
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_81', 'scope_500'), 160)]; agent [(('ad_82', 'scope_500'), 160)]) -- check the question rule that justifies it

### case_346 — REVIEW
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-09-25
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_92', 'scope_504'), 125)]; agent [(('ad_93', 'scope_504'), 125)]) -- check the question rule that justifies it

### case_347 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-11-07
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; invalid_estimate_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_347 to recorded IDs ['arm_01', 'arm_02']

### case_348 — REVIEW
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-13
- **Reasoning**: proposed test missing: secondary metric in decision rule
- **Decision**: ok: $150 of $150 allocated within limits; eligible_case_return_rate <= 10% respected

### case_349 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-20
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; intended_audience_share_of_delivered_guides >= 80% respected

### case_350 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-07-05
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; substitution_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'

### case_351 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-07
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; invalid_estimate_rate <= 8% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'creatives M2'; drop evidence ref with unknown source_id 'baseline_plan'

### case_352 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-03-11
- **Reasoning**: ok: 15 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $144 of $215 allocated within limits; number_transfer_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: proposed test available_for_test_usd 45 -> 71 (budget left after rollout)

### case_353 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-10-22
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $105 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected

### case_354 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-17
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; qualified_demo_no_show_rate <= 20% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_355 — REVIEW
- **Evidence**: ok: brief campaign_briefs/github.md; 2 scopes, 4 deliveries, 0 reference, 1 comparisons at cutoff 2026-11-14
- **Reasoning**: proposed test missing: secondary metric in decision rule
- **Decision**: ok: $130 of $130 allocated within limits; workflow_verification_failure_rate <= 12% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_355 to recorded IDs ['arm_01', 'arm_02']

### case_358 — PASS
- **Evidence**: ok: brief campaign_briefs/github.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-13
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; correct_practice_org_share_of_workflow_starts >= 82% respected

### case_359 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-07-18
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected
- **Notes**: 3 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D2'; drop evidence ref with unknown source_id 'D3'; drop evidence ref with unknown source_id 'request'

### case_360 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-20
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_361 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-11-21
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected

### case_362 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-07
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; invalid_estimate_rate <= 8% respected

### case_364 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-21
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_365 — PASS
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-06
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected

### case_366 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-03-11
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $72 of $145 allocated within limits; number_transfer_failure_rate <= 10% respected

### case_367 — PASS
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 2 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-06-03
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $65 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_370 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-03-25
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $80 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected

### case_371 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-26
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; dealer_no_show_rate <= 18% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D2'

### case_372 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 3 scopes, 6 deliveries, 6 reference, 0 comparisons at cutoff 2026-07-17
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected

### case_374 — PASS
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-13
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $170 of $207 allocated within limits; eligible_case_return_rate <= 10% respected

### case_375 — REVIEW
- **Evidence**: ok: brief campaign_briefs/lovable.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-04
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_113', 'scope_1415'), 82), (('ad_114', 'scope_1416'), 63)]; agent [(('ad_113', 'scope_1415'), 82), (('ad_114', 'scope_1416'), 48)]) -- check the question rule that justifies it

### case_376 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-10-23
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_376 to recorded IDs ['arm_01', 'arm_02']

### case_377 — PASS
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-06-06
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_378 — PASS
- **Evidence**: ok: brief campaign_briefs/chagee.md; 2 scopes, 3 deliveries, 2 reference, 1 comparisons at cutoff 2026-07-25
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; paid_pickup_cancellation_rate <= 8% respected

### case_379 — REVIEW
- **Evidence**: ok: brief campaign_briefs/cursor.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-10-08
- **Reasoning**: ok: 4 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_207', 'scope_1268'), 125)]; agent []) -- check the question rule that justifies it

### case_380 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-11
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; approved_poster_share_of_qr_entries >= 85% respected

### case_382 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-10-23
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; first_attempt_assigned_test_link_share >= 95% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'; drop evidence ref with unknown source_id 'reference_evidence'

### case_383 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 2 deliveries, 6 reference, 0 comparisons at cutoff 2026-11-17
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected

### case_384 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-09-27
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'baseline_plan'

### case_385 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-15
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $65 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_386 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 2 deliveries, 6 reference, 0 comparisons at cutoff 2026-10-21
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected

### case_387 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-07-04
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; substitution_rate <= 10% respected

### case_388 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-11-19
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_388 to recorded IDs ['arm_01', 'arm_02']

### case_389 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-15
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; target_company_share_of_booked_demos >= 75% respected

### case_390 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 1 scopes, 2 deliveries, 6 reference, 0 comparisons at cutoff 2026-07-14
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $75 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected

### case_391 — REVIEW
- **Evidence**: ok: brief campaign_briefs/amazon.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-07-03
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_220', 'scope_1275'), 160)]; agent [(('ad_221', 'scope_1275'), 160)]) -- check the question rule that justifies it

### case_392 — REVIEW
- **Evidence**: ok: brief campaign_briefs/postman.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-18
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_24', 'scope_1421'), 80), (('ad_25', 'scope_1422'), 60)]; agent [(('ad_24', 'scope_1421'), 80), (('ad_25', 'scope_1422'), 45)]) -- check the question rule that justifies it

### case_393 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-01-30
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_393 to recorded IDs ['arm_01', 'arm_02']

### case_394 — PASS
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 3 scopes, 6 deliveries, 4 reference, 1 comparisons at cutoff 2026-06-05
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_395 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-11-21
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'

### case_396 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-20
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $95 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_397 — REVIEW
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-05-07
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_208', 'scope_1277'), 160)]; agent [(('ad_209', 'scope_1277'), 160)]) -- check the question rule that justifies it

### case_398 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-07
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected

### case_399 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-06-20
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_400 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-20
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_401 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-19
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_402 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-16
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_404 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-16
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_406 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-04
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $72 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected

### case_407 — REVIEW
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-18
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_50', 'scope_1279'), 125)]; agent [(('ad_51', 'scope_1279'), 125)]) -- check the question rule that justifies it

### case_408 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-08
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected

### case_409 — REVIEW
- **Evidence**: ok: brief campaign_briefs/ikea.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-01-29
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_213', 'scope_1281'), 120)]; agent [(('ad_212', 'scope_1281'), 120)]) -- check the question rule that justifies it

### case_411 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-11-20
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected

### case_412 — PASS
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 2 scopes, 4 deliveries, 4 reference, 1 comparisons at cutoff 2026-06-05
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_413 — PASS
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-09
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected

### case_414 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-09-23
- **Reasoning**: ok: 13 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $143 of $184 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected

### case_415 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-12-19
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_415 to recorded IDs ['arm_01', 'arm_02']

### case_416 — REVIEW
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 2 deliveries, 6 reference, 0 comparisons at cutoff 2026-10-21
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_107', 'scope_1429'), 80), (('ad_108', 'scope_1430'), 60)]; agent [(('ad_107', 'scope_1429'), 80), (('ad_108', 'scope_1430'), 45)]) -- check the question rule that justifies it

### case_417 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-22
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_418 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-19
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected

### case_419 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-28
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $95 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected

### case_421 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-18
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_422 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-27
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected

### case_423 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-16
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $70 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected

### case_424 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-08-22
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_424 to recorded IDs ['arm_01', 'arm_02']

### case_425 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-18
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_426 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-09
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $181 allocated within limits; rejected_eligible_area_claim_rate <= 8% respected

### case_427 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-10-09
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_427 to recorded IDs ['arm_01', 'arm_02']

### case_429 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-10-23
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $0 of $140 allocated within limits; first_attempt_assigned_test_link_share >= 94% respected

### case_430 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-17
- **Reasoning**: ok: 13 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $107 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_431 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-20
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; intended_audience_share_of_delivered_guides >= 84% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_432 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-09
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $67 of $135 allocated within limits; rejected_eligible_area_claim_rate <= 8% respected

### case_433 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 4 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-22
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $110 of $140 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_434 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 4 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-18
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected

### case_435 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-07-03
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; substitution_rate <= 10% respected

### case_436 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-17
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $72 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_437 — PASS
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-05-08
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_437 to recorded IDs ['arm_01', 'arm_02']; drop evidence ref with unknown source_id 'request'

### case_438 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-04-10
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_438 to recorded IDs ['arm_01', 'arm_02']

### case_440 — REVIEW
- **Evidence**: ok: brief campaign_briefs/att.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-03-13
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_28', 'scope_556'), 65), (('ad_29', 'scope_556'), 80)]; agent [(('ad_29', 'scope_556'), 138)]) -- check the question rule that justifies it

### case_441 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-20
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $95 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_442 — REVIEW
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-06-02
- **Reasoning**: 4 secondary values differ from default-snapshot recomputation with no declared snapshot override
- **Decision**: differs from rules-only baseline (baseline [(('ad_12', 'scope_294'), 58), (('ad_13', 'scope_293'), 62)]; agent [(('ad_12', 'scope_294'), 58), (('ad_13', 'scope_293'), 42)]) -- check the question rule that justifies it

### case_443 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-16
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected

### case_444 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-11-18
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $95 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_446 — PASS
- **Evidence**: ok: brief campaign_briefs/chagee.md; 2 scopes, 3 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-22
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $122 of $176 allocated within limits; paid_pickup_cancellation_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: proposed test available_for_test_usd 35 -> 54 (budget left after rollout)

### case_447 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-30
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected

### case_448 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-18
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_449 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 4 deliveries, 4 reference, 1 comparisons at cutoff 2026-09-26
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected

### case_450 — PASS
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-08
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; featured_bar_substitution_rate <= 10% respected

### case_451 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-18
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_452 — REVIEW
- **Evidence**: ok: brief campaign_briefs/amul.md; 3 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-21
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_71', 'scope_1296'), 150)]; agent [(('ad_72', 'scope_1297'), 150)]) -- check the question rule that justifies it
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'baseline_plan'

### case_453 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-18
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_454 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-11-06
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; invalid_estimate_rate <= 8% respected

### case_455 — REVIEW
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-11-19
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_216', 'scope_1301'), 120)]; agent [(('ad_217', 'scope_1301'), 120)]) -- check the question rule that justifies it

### case_456 — REVIEW
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 3 deliveries, 4 reference, 1 comparisons at cutoff 2026-03-26
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_195', 'scope_1303'), 160)]; agent [(('ad_194', 'scope_1303'), 160)]) -- check the question rule that justifies it

### case_457 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 2 scopes, 4 deliveries, 0 reference, 1 comparisons at cutoff 2026-05-22
- **Reasoning**: ok: 15 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_457 to recorded IDs ['arm_01', 'arm_02']

### case_458 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-12-19
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_459 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-22
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $110 of $140 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_460 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-20
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_461 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-18
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_462 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-17
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $62 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_463 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-09-24
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $97 of $125 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected

### case_464 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 3 scopes, 6 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-19
- **Reasoning**: ok: 4 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_465 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-04
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $155 allocated within limits; invalid_estimate_rate <= 8% respected

### case_466 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-20
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_467 — PASS
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 2 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-06-03
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_468 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-18
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_469 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-08
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; invalid_estimate_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_470 — REVIEW
- **Evidence**: ok: brief campaign_briefs/chagee.md; 2 scopes, 3 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-24
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_101', 'scope_564'), 135)]; agent []) -- check the question rule that justifies it

### case_471 — PASS
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-05-16
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_case_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_471 to recorded IDs ['arm_01', 'arm_02']

### case_472 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-17
- **Reasoning**: ok: 13 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $97 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_473 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-05
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $77 of $155 allocated within limits; invalid_estimate_rate <= 8% respected

### case_474 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-06-20
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_477 — REVIEW
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-06-04
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_12', 'scope_568'), 73), (('ad_13', 'scope_568'), 57)]; agent [(('ad_12', 'scope_568'), 116)]) -- check the question rule that justifies it

### case_479 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-07-17
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected

### case_480 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-08
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected

### case_481 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-10-25
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'

### case_482 — PASS
- **Evidence**: ok: brief campaign_briefs/chagee.md; 2 scopes, 3 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-22
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $67 of $135 allocated within limits; paid_pickup_cancellation_rate <= 8% respected

### case_483 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-20
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_484 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 4 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-18
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected

### case_485 — PASS
- **Evidence**: ok: brief campaign_briefs/nvidia.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-23
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; failed_guide_delivery_rate <= 8% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'; drop evidence ref with unknown source_id 'D2'

### case_486 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-09-18
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_486 to recorded IDs ['arm_01', 'arm_02']

### case_487 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-27
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $60 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected

### case_488 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 2 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-23
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; dealer_no_show_rate <= 18% respected

### case_490 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-22
- **Reasoning**: ok: 16 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $163 of $204 allocated within limits; dealer_no_show_rate <= 18% respected

### case_491 — REVIEW
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-28
- **Reasoning**: proposed test missing: secondary metric in decision rule
- **Decision**: ok: $120 of $120 allocated within limits; first_sandbox_publish_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_132 copy'

### case_492 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-18
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $77 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_494 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-20
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_495 — PASS
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-25
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_sandbox_publish_failure_rate <= 10% respected

### case_497 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-08
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected

### case_498 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-16
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $72 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_499 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-03-25
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'campaign_09 brief'

### case_500 — PASS
- **Evidence**: ok: brief campaign_briefs/github.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-11
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; workflow_verification_failure_rate <= 12% respected

### case_501 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-09-18
- **Reasoning**: ok: 14 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected

### case_502 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-31
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected

### case_503 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-10-09
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_503 to recorded IDs ['arm_01', 'arm_02']

### case_505 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-07-15
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $110 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected

### case_507 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-08
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; invalid_estimate_rate <= 8% respected

### case_510 — PASS
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-29
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_sandbox_publish_failure_rate <= 10% respected

### case_512 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-17
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $97 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_513 — REVIEW
- **Evidence**: ok: brief campaign_briefs/chagee.md; 2 scopes, 3 deliveries, 2 reference, 0 comparisons at cutoff 2026-07-24
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_102', 'scope_1323'), 135)]; agent []) -- check the question rule that justifies it
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_514 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-09-24
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $62 of $125 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected

### case_515 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-19
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected

### case_516 — REVIEW
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-18
- **Reasoning**: ok: 4 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_09', 'scope_1325'), 125)]; agent [(('ad_11', 'scope_1325'), 125)]) -- check the question rule that justifies it

### case_517 — PASS
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-17
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_case_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'request'

### case_518 — REVIEW
- **Evidence**: ok: brief campaign_briefs/hersheys.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-07
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_128', 'scope_594'), 160)]; agent [(('ad_127', 'scope_594'), 160)]) -- check the question rule that justifies it

### case_519 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 4 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-21
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_520 — REVIEW
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-06-04
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_12', 'scope_596'), 60), (('ad_13', 'scope_596'), 70)]; agent [(('ad_13', 'scope_596'), 123)]) -- check the question rule that justifies it

### case_521 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-26
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; dealer_no_show_rate <= 18% respected

### case_522 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 1 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-09-23
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $62 of $125 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected

### case_523 — REVIEW
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 2 deliveries, 6 reference, 0 comparisons at cutoff 2026-11-17
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_85', 'scope_1439'), 70), (('ad_86', 'scope_1440'), 50)]; agent [(('ad_85', 'scope_1439'), 70), (('ad_86', 'scope_1440'), 35)]) -- check the question rule that justifies it

### case_525 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-10-21
- **Reasoning**: ok: 4 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $70 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected

### case_526 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-15
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $100 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_528 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-10-17
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_528 to recorded IDs ['arm_01', 'arm_02']

### case_529 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-09-24
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $97 of $125 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_531 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-10-24
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected

### case_532 — REVIEW
- **Evidence**: ok: brief campaign_briefs/target.md; 1 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-16
- **Reasoning**: computation 'ad_09 projected contribution per $125 block': 240/1261.56*125*18 = 428, model said 428.02 | computation 'ad_11 minus ad_09 per block': 192/1261.56*125*25-240/1261.56*125*18 = 47.56, model said 47.58
- **Decision**: differs from rules-only baseline (baseline [(('ad_09', 'scope_1441'), 125)]; agent [(('ad_11', 'scope_1441'), 125)]) -- check the question rule that justifies it

### case_533 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-03-24
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected

### case_534 — REVIEW
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-29
- **Reasoning**: proposed test missing: secondary metric in decision rule, primary metric in decision rule
- **Decision**: ok: $120 of $120 allocated within limits; first_sandbox_publish_failure_rate <= 10% respected

### case_535 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-15
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected

### case_536 — REVIEW
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-10-23
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_205', 'scope_1333'), 140)]; agent [(('ad_204', 'scope_1333'), 140)]) -- check the question rule that justifies it

### case_537 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-14
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $100 of $130 allocated within limits; qualified_demo_no_show_rate <= 20% respected

### case_538 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 3 scopes, 6 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-12
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; rejected_eligible_area_claim_rate <= 8% respected

### case_539 — PASS
- **Evidence**: ok: brief campaign_briefs/ikea.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-01-30
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; kit_eligibility_rejection_rate <= 12% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_539 to recorded IDs ['arm_01', 'arm_02']; drop evidence ref with unknown source_id 'ad_limits'

### case_541 — PASS
- **Evidence**: ok: brief campaign_briefs/github.md; 3 scopes, 4 deliveries, 0 reference, 1 comparisons at cutoff 2026-11-14
- **Reasoning**: ok: 14 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; workflow_verification_failure_rate <= 12% respected

### case_542 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-10-25
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected

### case_543 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 3 scopes, 6 deliveries, 6 reference, 0 comparisons at cutoff 2026-11-20
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'reference_evidence'

### case_544 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 2 scopes, 2 deliveries, 6 reference, 0 comparisons at cutoff 2026-07-15
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected

### case_545 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-14
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $65 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_546 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-03-12
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $107 of $145 allocated within limits; number_transfer_failure_rate <= 10% respected

### case_547 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-20
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_548 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-06
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected

### case_550 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 2 scopes, 3 deliveries, 4 reference, 1 comparisons at cutoff 2026-12-19
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_551 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-10
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected

### case_552 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-16
- **Reasoning**: ok: 13 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $105 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_553 — PASS
- **Evidence**: ok: brief campaign_briefs/github.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-15
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; workflow_verification_failure_rate <= 12% respected

### case_554 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-06
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'

### case_555 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-15
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $70 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected

### case_556 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-03-12
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $107 of $145 allocated within limits; number_transfer_failure_rate <= 10% respected

### case_557 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-17
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $62 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_559 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-16
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $62 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_561 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-12-19
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_561 to recorded IDs ['arm_01', 'arm_02']

### case_562 — PASS
- **Evidence**: ok: brief campaign_briefs/ramp.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-01-17
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; qualified_demo_no_show_rate <= 20% respected

### case_565 — PASS
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 2 scopes, 4 deliveries, 0 reference, 1 comparisons at cutoff 2026-08-28
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_sandbox_publish_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_565 to recorded IDs ['arm_01', 'arm_02']

### case_567 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-05
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; invalid_estimate_rate <= 8% respected

### case_568 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 1 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-16
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_569 — REVIEW
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-16
- **Reasoning**: ok: 15 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_50', 'scope_1444'), 125)]; agent [(('ad_51', 'scope_1444'), 125)]) -- check the question rule that justifies it

### case_570 — PASS
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-06-04
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_571 — PASS
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-09
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $67 of $135 allocated within limits; rejected_eligible_area_claim_rate <= 8% respected

### case_572 — PASS
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-27
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_sandbox_publish_failure_rate <= 10% respected

### case_573 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-02-08
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_574 — PASS
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-14
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_case_return_rate <= 10% respected

### case_575 — PASS
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-14
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $110 of $150 allocated within limits; eligible_case_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_576 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-08
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $67 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected

### case_577 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-20
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_578 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-10-21
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $70 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected

### case_579 — PASS
- **Evidence**: ok: brief campaign_briefs/postman.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-02-20
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; failed_guide_delivery_rate <= 8% respected

### case_580 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-07-05
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; substitution_rate <= 10% respected

### case_581 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-18
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_582 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 4 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-23
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected

### case_584 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-03-25
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $115 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected

### case_585 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 2 scopes, 3 deliveries, 6 reference, 0 comparisons at cutoff 2026-07-15
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $110 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected

### case_586 — REVIEW
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-24
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_75', 'scope_638'), 82), (('ad_76', 'scope_638'), 73)]; agent [(('ad_75', 'scope_638'), 139)]) -- check the question rule that justifies it

### case_587 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-11
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected

### case_588 — REVIEW
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 3 deliveries, 4 reference, 1 comparisons at cutoff 2026-09-25
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_219', 'scope_1353'), 125)]; agent [(('ad_218', 'scope_1353'), 125)]) -- check the question rule that justifies it

### case_589 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-17
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected

### case_590 — PASS
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-29
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_sandbox_publish_failure_rate <= 10% respected

### case_591 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-18
- **Reasoning**: ok: 13 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $112 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_592 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-22
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $147 of $204 allocated within limits; dealer_no_show_rate <= 18% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: proposed test available_for_test_usd 34 -> 57 (budget left after rollout); proposed test fits_budget False -> True (cost 56 vs available 57)

### case_593 — PASS
- **Evidence**: ok: brief campaign_briefs/github.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-14
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; workflow_verification_failure_rate <= 12% respected

### case_595 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 3 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-21
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected

### case_596 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 3 scopes, 4 deliveries, 4 reference, 1 comparisons at cutoff 2026-03-27
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected

### case_597 — PASS
- **Evidence**: ok: brief campaign_briefs/target.md; 1 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-16
- **Reasoning**: ok: 3 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $62 of $125 allocated within limits; late_gift_fulfillment_rate <= 6% respected

### case_598 — PASS
- **Evidence**: ok: brief campaign_briefs/dailyobjects.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-13
- **Reasoning**: ok: 15 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $142 of $207 allocated within limits; eligible_case_return_rate <= 10% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: creative recommendation ad 'new_compat_first_M2' not in evidence -> null (new creative idea); creative recommendation ad 'control_current_copy_M2' not in evidence -> null (new creative idea)

### case_599 — PASS
- **Evidence**: ok: brief campaign_briefs/fanout.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-04-09
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $135 of $135 allocated within limits; two_channel_publication_failure_rate <= 12% respected

### case_600 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-15
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected

### case_601 — PASS
- **Evidence**: ok: brief campaign_briefs/starbucks.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-06-06
- **Reasoning**: ok: 13 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected
- **Notes**: 2 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'; drop evidence ref with unknown source_id 'comparisons'

### case_602 — REVIEW
- **Evidence**: ok: brief campaign_briefs/linkedin.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-08-28
- **Reasoning**: 1 secondary values differ from default-snapshot recomputation with no declared snapshot override
- **Decision**: ok: $120 of $120 allocated within limits; first_sandbox_publish_failure_rate <= 10% respected

### case_603 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-19
- **Reasoning**: ok: 14 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_604 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 3 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-05-21
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected

### case_605 — PASS
- **Evidence**: ok: brief campaign_briefs/red-bull.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-17
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $107 of $145 allocated within limits; stock_related_cancellation_rate <= 8% respected

### case_606 — PASS
- **Evidence**: ok: brief campaign_briefs/barnes-and-noble.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-12-20
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; late_gift_delivery_rate <= 8% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_607 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 3 scopes, 4 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-08
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; invalid_estimate_rate <= 8% respected

### case_608 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-03-14
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; number_transfer_failure_rate <= 10% respected

### case_609 — PASS
- **Evidence**: ok: brief campaign_briefs/github.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-11
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $65 of $130 allocated within limits; workflow_verification_failure_rate <= 12% respected

### case_610 — PASS
- **Evidence**: ok: brief campaign_briefs/bose.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-06-19
- **Reasoning**: ok: 10 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; coastal_collection_return_rate <= 8% respected

### case_611 — PASS
- **Evidence**: ok: brief campaign_briefs/cursor.md; 3 scopes, 6 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-09
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; first_exercise_test_failure_rate <= 12% respected

### case_612 — PASS
- **Evidence**: ok: brief campaign_briefs/att.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-03-13
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; number_transfer_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_612 to recorded IDs ['arm_01', 'arm_02']

### case_613 — PASS
- **Evidence**: ok: brief campaign_briefs/lovable.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-02-07
- **Reasoning**: ok: 13 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $145 of $145 allocated within limits; post_publish_verification_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: normalize arms of ab-test_613 to recorded IDs ['arm_01', 'arm_02']

### case_614 — REVIEW
- **Evidence**: ok: brief campaign_briefs/cadbury.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-12-11
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_21', 'scope_1373'), 116), (('ad_23', 'scope_1373'), 19)]; agent [(('ad_21', 'scope_1373'), 116)]) -- check the question rule that justifies it

### case_617 — PASS
- **Evidence**: ok: brief campaign_briefs/nike.md; 2 scopes, 2 deliveries, 4 reference, 0 comparisons at cutoff 2026-09-24
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $125 of $125 allocated within limits; eligible_air_monarch_iv_return_rate <= 10% respected

### case_618 — PASS
- **Evidence**: ok: brief campaign_briefs/samsung.md; 2 scopes, 3 deliveries, 4 reference, 0 comparisons at cutoff 2026-03-24
- **Reasoning**: ok: 13 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $160 of $160 allocated within limits; eligible_fold8_return_rate <= 10% respected

### case_619 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-07-01
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $80 of $160 allocated within limits; substitution_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_620 — PASS
- **Evidence**: ok: brief campaign_briefs/draftkings.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-09-16
- **Reasoning**: ok: 11 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $105 of $140 allocated within limits; install_eligibility_rejection_rate <= 5% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_621 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 1 scopes, 2 deliveries, 6 reference, 0 comparisons at cutoff 2026-11-17
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_88 / ad_91 (delivery_734..737, delivery_1984, delivery_2187)'

### case_622 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 2 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-15
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_624 — PASS
- **Evidence**: ok: brief campaign_briefs/jbl.md; 3 scopes, 6 deliveries, 6 reference, 0 comparisons at cutoff 2026-07-17
- **Reasoning**: ok: 13 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; eligible_soundgear_clips_return_rate <= 10% respected
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'ad_limits'

### case_625 — REVIEW
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-24
- **Reasoning**: ok: 5 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_75', 'scope_1375'), 155)]; agent [(('ad_76', 'scope_1375'), 128)]) -- check the question rule that justifies it

### case_626 — REVIEW
- **Evidence**: ok: brief campaign_briefs/amazon.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-07-03
- **Reasoning**: ok: 14 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_82', 'scope_649'), 160)]; agent [(('ad_81', 'scope_649'), 160)]) -- check the question rule that justifies it
- **Notes**: 1 format/arithmetic correction(s) by the verifier: drop evidence ref with unknown source_id 'D1'

### case_627 — PASS
- **Evidence**: ok: brief campaign_briefs/github.md; 2 scopes, 3 deliveries, 0 reference, 1 comparisons at cutoff 2026-11-13
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; workflow_verification_failure_rate <= 12% respected

### case_628 — PASS
- **Evidence**: ok: brief campaign_briefs/amazon.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-07-01
- **Reasoning**: ok: 12 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $160 allocated within limits; substitution_rate <= 10% respected

### case_629 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 2 deliveries, 5 reference, 0 comparisons at cutoff 2026-04-23
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $77 of $155 allocated within limits; dealer_no_show_rate <= 18% respected

### case_631 — PASS
- **Evidence**: ok: brief campaign_briefs/puma.md; 2 scopes, 3 deliveries, 0 reference, 0 comparisons at cutoff 2026-10-14
- **Reasoning**: ok: 14 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; seven_day_uninstall_rate <= 10% respected

### case_632 — PASS
- **Evidence**: ok: brief campaign_briefs/renault.md; 2 scopes, 3 deliveries, 5 reference, 1 comparisons at cutoff 2026-04-25
- **Reasoning**: ok: 6 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; dealer_no_show_rate <= 18% respected

### case_634 — PASS
- **Evidence**: ok: brief campaign_briefs/apple.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-04
- **Reasoning**: ok: 9 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $155 of $155 allocated within limits; invalid_estimate_rate <= 8% respected

### case_635 — PASS
- **Evidence**: ok: brief campaign_briefs/github.md; 1 scopes, 2 deliveries, 0 reference, 0 comparisons at cutoff 2026-11-11
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $130 of $130 allocated within limits; workflow_verification_failure_rate <= 12% respected

### case_638 — PASS
- **Evidence**: ok: brief campaign_briefs/amul.md; 2 scopes, 4 deliveries, 0 reference, 1 comparisons at cutoff 2026-05-22
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $150 of $150 allocated within limits; invalid_campaign_code_rate <= 10% respected

### case_639 — REVIEW
- **Evidence**: ok: brief campaign_briefs/amul.md; 3 scopes, 4 deliveries, 0 reference, 1 comparisons at cutoff 2026-05-22
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: differs from rules-only baseline (baseline [(('ad_188', 'scope_1455'), 150)]; agent []) -- check the question rule that justifies it

### case_640 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-11-20
- **Reasoning**: ok: 8 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected

### case_641 — PASS
- **Evidence**: ok: brief campaign_briefs/flipkart.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-11-20
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $120 of $120 allocated within limits; first_order_delivery_failure_rate <= 10% respected

### case_642 — REVIEW
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-10-24
- **Reasoning**: ab-test_642: finding quotes values not found in the arm records: ['0 of 98']
- **Decision**: funded ad_191/scope_1462 with pending secondary | differs from rules-only baseline (baseline [(('ad_107', 'scope_1462'), 140)]; agent [(('ad_191', 'scope_1462'), 140)]) -- check the question rule that justifies it

### case_643 — PASS
- **Evidence**: ok: brief campaign_briefs/stripe.md; 2 scopes, 3 deliveries, 6 reference, 1 comparisons at cutoff 2026-10-24
- **Reasoning**: ok: 7 computations re-evaluated, metrics consistent with cited counts
- **Decision**: ok: $140 of $140 allocated within limits; live_mode_misrouting_rate <= 2% respected
