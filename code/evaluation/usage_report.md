# Token usage and cost report

Run: `final-scored` (the run that produced the submitted `output.csv`), 500 scored requests.

## Providers and models

- Provider: Anthropic, called through the Claude Code CLI (`claude -p`) signed in to a Claude Pro subscription.
- `claude-sonnet-5-5`: planner for 94 requests (run first, in priority order, until the subscription's Sonnet session limit) and the one-off creative vision pass.
- `claude-haiku-5-5`: planner for the other 406 requests.
- No other models or providers were used.

## Usage

Input tokens = uncached input + cache writes + cache reads, as reported by the API for each call. "API-equivalent cost" is the `total_cost_usd` the CLI reports at Anthropic list prices; the actual out-of-pocket cost was **$0** because the calls ran on the Pro subscription.

| Component / model | Calls | Input tokens | of which cache writes | of which cache reads | Output tokens | Total tokens | API-equivalent cost |
|---|---|---|---|---|---|---|---|
| planner · claude-haiku-5-5 | 411 | 6,911,618 | 3,349,404 | 3,561,112 | 3,962,190 | 10,873,808 | $2.69 |
| planner · claude-sonnet-5-5 | 99 | 1,207,805 | 682,315 | 525,286 | 324,830 | 1,532,635 | $5.91 |
| vision · claude-sonnet-5-5 | 44 | 399,251 | 223,435 | 175,614 | 88,097 | 487,348 | $1.79 |
| **Total** | 554 | 8,518,674 | 4,255,154 | 4,262,012 | 4,375,117 | 12,893,791 | $10.39 |

## Per request

- Requests in the run: 500
- Model calls: 554 (1.11 per request, vision pass included)
- Average tokens per request: 25,788 (17,037 input, 8,750 output)
- Estimated total cost at API list prices: $10.39; per request: $0.0208
- Actual cost: $0 (Claude Pro subscription).

## Per-model planner averages

- `claude-haiku-5-5`: 411 calls, 16,817 input and 9,640 output tokens per call, $0.0065 per call API-equivalent (list price $0.10 / $0.50 per M input/output)
- `claude-sonnet-5-5`: 99 calls, 12,200 input and 3,281 output tokens per call, $0.0597 per call API-equivalent (list price $2.00 / $10.00 per M input/output)

## Notes

- Development runs (sample evaluations, ablations, spot checks) are excluded; they are recorded in `docs/EXPERIMENT_LOG.md`.
- Regenerating `output.csv` from the shipped cache makes no model calls.
- The deterministic baseline, verifier and evaluator use no model calls.
