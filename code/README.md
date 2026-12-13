# Campaign budget allocation agent

An evidence-grounded agent that decides, for each marketing request, which ads to fund, in which placements, and how much, and that recommends creative edits or A/B tests where the evidence calls for them. Deterministic code handles everything with a provably correct answer (retrieval, cutoffs, arithmetic, caps, budget, output format). A Claude model handles the judgement the data forces: case-specific rules in the question, which report counts, whether a test isolates a change, what a creative shows, and the rationale. A verifier sits between them.

## Setup

Requires Python 3.10+ and the kickoff `dataset/` folder at the repository root (next to `code/`).

```bash
python3 -m venv .venv && .venv/bin/pip install -r code/requirements.txt
```

Model access (only needed for cases not already in the shipped cache), either:
- **Claude Code CLI** (default backend): install Claude Code and sign in with `claude auth login`. The agent finds the CLI via `$CLAUDE_CLI`, `PATH`, or `~/.local/bin/claude`.
- **Anthropic API**: set `ANTHROPIC_API_KEY` (see `.env.example`) and pass `--backend anthropic-api --model claude-sonnet-5-5`.

## Reproduce `output.csv`

From the repository root:

```bash
.venv/bin/python code/main.py --model haiku --cache-models sonnet --workers 4 --run-id final-scored
```

This writes `output.csv` at the repository root and a trace per case under `code/traces/final-scored/`. With the shipped `code/.llm_cache/`, every case is a cache hit, so the command makes **no model calls** and reproduces the submitted file byte for byte. `--cache-models sonnet` accepts the 94 answers Sonnet produced before its usage limit (for unchanged prompts); every other case uses Haiku. Without the cache, the same command calls the models.

Other commands:

```bash
.venv/bin/python code/main.py --mode baseline                      # deterministic baseline, no model
.venv/bin/python code/main.py --split sample --out sample_pred.csv # the 37 sample requests
(cd code && ../.venv/bin/python -m agent.describe)                 # creative vision pass (cached in .creative_cache/)
```

## Evaluate

```bash
.venv/bin/python code/evaluation/main.py --pred output.csv                         # contract + constraints
.venv/bin/python code/evaluation/main.py --pred sample_pred.csv --split sample     # + agreement with worked plans
.venv/bin/python code/evaluation/claims.py --pred output.csv                       # comparison and citation claim checks
.venv/bin/python code/evaluation/report.py --run code/traces/final-scored --pred output.csv   # evaluation/evaluation.md
.venv/bin/python code/evaluation/usage.py --run code/traces/final-scored           # evaluation/usage_report.md
```

## How it works

```
request ─► evidence pack (code) ─► planner (Claude) ─► completion + verifier (code) ─► CSV row + trace
              │                         ▲      │
              └─ creative notes (vision, cached once per media file)   └─ oversight check ─► one review call if needed
```

1. **Evidence pack** (`agent/evidence.py`). A case's evidence is a closed subgraph: case → its scopes → their deliveries → outcome / secondary reports, ad limits, A/B arms, video segments, plus peer or named reference deliveries. The pack applies the provable rules: only records published by `as_of` are visible; NULL counts with `settles_on` are pending (and we record whether they settle before the deadline); the active ad limit is the latest version effective and reported by `as_of`; only eligible scopes of the case can be funded. Per (ad, scope) it computes spend, qualifying outcomes, cost per outcome, the secondary rate from its counts, and whether it meets the limit. Anything ambiguous (several snapshots, several limit versions) is flagged, not silently decided.
2. **Creative inspection** (`agent/creative.py`, `agent/describe.py`). Frames from each of the 28 videos (every second for 10 s, then every 2 s, plus each engagement segment's midpoint) are tiled into timestamp-labelled contact sheets. A vision model describes each sheet and each image once (shot timeline with verbatim on-screen text, product visibility, people, CTA). Carousel ads (several images) are handled. The notes are cached and shipped.
3. **Planner** (`agent/planner.py`, `prompts/planner_system.md`). One structured call per case. The prompt contains the pack in compact column-table form (nothing published after `as_of`), the creative notes, and the rules-only baseline plan as a constraint-safe reference. The model restates the question's own rules, chooses authoritative snapshots, decides, justifies every qualifying ad it does not fund, and lists every derived number as an arithmetic expression.
4. **Checks and repair** (`agent/planner.py`, `agent/verifier.py`). Code re-evaluates each expression; flags qualifying ads that were neither funded nor explained and, if so, sends the model one review message; adds metric rows and citations from the records behind each decision; then the verifier enforces eligibility, per-ad limits, shared scope caps and the budget, computes `unallocated_budget_usd` itself, drops unknown or post-cutoff citations, drops "analyzed" comparisons that are not recorded tests, normalises analyzed arms to the recorded arm IDs, recomputes a proposed test's budget-left and fits-budget fields from the final rollout, and nulls invented ad IDs. If a model call fails, the case gets the deterministic baseline plan.

### How comparisons are used

- **Completed A/B tests** from `ab_tests.sqlite` visible at `as_of` are reported with both arms' primary and secondary results and the counts behind them. A specific creative element gets credit only when the arms differ in that element alone and assignment was clean; contaminated arms (refills under a label, separately recorded scopes, ineligible users) are called out. Pooling across deliveries in an arm happens only when they share a design.
- **Peer and past benchmarks** are used only when goal, audience and measurement window are comparable.
- **Proposed tests** name the arms, what varies, what is held fixed, and the result on both metrics that would change the plan. When the request gives prices, the cost of both arms plus fees is compared with the budget left after rollout (`fits_budget`); when it gives a result date, delivery plus reporting time is checked (`fits_deadline`). Every proposed creative test also gets a creative recommendation quoting the current element and its exact replacement.
- Observational contrasts (e.g. two segments of one video) inform creative recommendations, never "analyzed" findings.

### How the evaluator reviews decisions

`evaluation/main.py` checks the output contract (header, 500 unique case IDs, JSON arrays of objects, compact JSON, LF) and hard constraints per case (eligible scopes of the case only, campaign ads only, per-ad limits, shared scope caps, budget reconcile, cited IDs exist, no post-cutoff citations), and, for sample cases, agreement with the worked plans. `evaluation/report.py` writes one verdict per scored case in `evaluation/evaluation.md`:

- **Evidence**: brief and the case's own scopes retrieved; nothing published after `as_of` cited; all cited IDs exist.
- **Reasoning**: model arithmetic re-evaluated; reported secondary values match the cited counts (or a declared snapshot override); creative recommendations point at real ads; proposed tests carry cost and deadline checks when the question gives prices or a date; analyzed comparisons exist in the evidence.
- **Decision**: limits, caps and budget respected; no funding of a placement whose settled secondary fails or is unsettled; any difference from the rules-only baseline flagged for review, since it should trace to a rule in the question.

`evaluation/claims.py` checks that comparisons and citations support the claims: every analyzed A/B finding's quoted dollar amounts, rates and counts are recomputed from the arm records (recorded test and arm IDs, arm deliveries retrieved, a stated caveat when a test is confounded or contaminated); every proposed test has two arms, what varies, what is held fixed and a decision rule on both metrics, with consistent budget fields; every funded placement cites its scope or limit and the reports behind its numbers. It was calibrated on the 37 worked plans (0 flags).

PASS = no issue, REVIEW = worth a human look, FAIL = a hard rule broken. The report was validated on a run with known errors: it flagged exactly the wrong cases and passed the rest.

## Results

- 37 sample requests (Sonnet, final prompt): 37/37 allocations match the worked plans, comparison presence 100%, creative presence 97.3%, 0 constraint failures. These samples were also used to develop the rules, so they are not a held-out estimate.
- 500 scored requests: contract PASS, 0 hard constraint failures, 420 PASS / 80 REVIEW / 0 FAIL. Claim checks: 493 of 494 numbers quoted in 95 A/B findings trace to the records; all 14 findings on confounded or contaminated tests say so; 7 of 167 proposed tests lack a secondary-metric condition in their decision rule; all 583 funded placements cite their evidence. 71 cases differ from the rules-only baseline, mostly where the question imposes a rule the baseline cannot read.
- Full experiment history: `docs/EXPERIMENT_LOG.md`. Design notes: `docs/RESEARCH.md`, `docs/IMPLEMENTATION_PLAN.md`, `docs/INTERVIEW_PREPARATION.md`.

## Cost and nondeterminism

- Usage for the submitted run is in `evaluation/usage_report.md` (model calls, tokens and API-equivalent cost per model); actual cost $0 on a Claude Pro subscription.
- Model outputs are not deterministic (sampling cannot be fixed on these models). Reproducibility comes from the content-addressed cache (`code/.llm_cache/`, key = backend, model, effort, system prompt, user prompt, schema): reruns with the cache reproduce the submission exactly. Without it, plans can differ in wording and, rarely, in a decision; the verifier still guarantees every hard constraint.
- The submitted run is mixed-model (94 Sonnet, 406 Haiku) because of subscription usage limits; each trace records which model answered. Haiku matched Sonnet on a 10-case sample check; that is a small check, not a full comparison.

## Layout

```
main.py                    entry point
agent/                     data, evidence, baseline, planner, llm backends, verifier, writer, creative, describe
prompts/planner_system.md  planner system prompt
evaluation/                main.py, report.py, usage.py, evaluation.md, usage_report.md
traces/final-scored/       one trace per scored case (evidence retrieved, model output, repairs, final plan)
traces/e3-sample/, traces/haiku-sample10/   sample-run traces used in the experiments
.llm_cache/                cached model answers (reproduces output.csv with no calls)
.creative_cache/           creative_notes.json (vision descriptions), video_index.json
docs/                      research, plan, experiment log, interview preparation
```
