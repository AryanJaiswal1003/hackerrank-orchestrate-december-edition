# HackerRank Orchestrate — December Edition

An evidence-grounded marketing decision agent built for HackerRank's December 2026 Orchestrate challenge, **Are the Campaigns Working?** The agent interprets a client request, retrieves campaign evidence available at the decision cutoff, plans an allocation, and checks the resulting decision against structural and semantic obligations.

This is a project by **Aryan Jaiswal**. It is an independent implementation, not an official HackerRank project. This private repository includes the local challenge inputs, generated decisions, reports, traces, development history, and release archives where they passed credential screening. Credentials, local credential configuration, caches, and Git internals remain excluded.

## The problem

Each request asks how to use a remaining campaign budget while satisfying a business objective and a protected secondary metric. A decision may also depend on placement eligibility, capacity, indivisible reservations, signed terms, creative content, or an A/B comparison. Historical evidence must be available by the request's `as_of` date; pending measurements must not be presented as settled results.

The agent produces a structured record with allocations, unallocated budget, decision metrics, creative recommendations, comparisons, evidence references, and a rationale. A valid allocation is only part of a complete decision: requested explanations and comparisons also need supporting evidence.

## Architecture

```mermaid
flowchart TD
    R[Marketing request and decision cutoff] --> B[Retrieve campaign brief and account conditions]
    B --> I[Interpret request into typed decision contract]
    I --> C[Compile constraints and obligations]
    C --> E[Retrieve eligible placements and dated evidence]
    E --> M[Inspect media and comparison evidence when needed]
    M --> S[Plan allocation and calculate metrics]
    S --> V[Structural verification and obligation audit]
    V -->|Decision inputs need repair| S
    V -->|Explanation needs repair| X[Targeted synthesis]
    X --> V
    V --> O[Decision record, verdict, trace and usage report]
```

The implementation combines model-assisted interpretation with deterministic data access, calculations, planning, and checks:

- **LangGraph controller** (`code/agent/`) coordinates retrieval, interpretation, planning, evaluation, and bounded repair. It retrieves the campaign brief before semantic extraction.
- **Data and evidence** (`code/data_access/`, `code/agent/briefs.py`) load the applicable campaign archive, effective account conditions, delivery and outcome reports, secondary metrics, comparisons, and media references.
- **Typed contracts** (`code/schemas/`, `code/agent/constraint_compiler.py`) represent obligations and constraints before selecting an allocation path.
- **Planning and calculation** (`code/planning/`, `code/optimization/`, `code/computation/`) handle allocation modes, eligibility, budget reconciliation, financial terms, protected metrics, and counterfactual calculations.
- **Evaluation and repair** (`code/evaluation/`) check structural validity and obligation completion separately. Decision-critical repairs can trigger replanning; narrative-only gaps do not automatically change allocations.
- **Independent checks** (`independent_verification/`) contain synthetic optimizer, evidence, counterfactual, output-consistency, and adversarial evaluator checks. These are local checks, not HackerRank's official scoring system.
- **Batch execution** (`code/evaluation/run_agent_batch.py`) records checkpoints and source, prompt, request, and configuration fingerprints so incompatible runs are not silently resumed.

Text and vision calls are configured for **OpenAI `gpt-4o-mini`** by default. The provider and model settings are explicit; API credentials must be supplied locally. The project does not depend on HackerRank MCP for campaign inference.

## Project layout

For a module-by-module navigation guide, execution commands, and the history of the preserved runs, see [Project map and operating guide](docs/PROJECT_MAP.md). The existing runtime and submission paths are preserved.

```text
code/
  agent/          orchestration, request interpretation and media analysis
  computation/    metric and counterfactual calculations
  data_access/    archive and request access
  evaluation/     structural and obligation checks, batch reports
  optimization/   allocation and constraint utilities
  planning/       placement selection and allocation plans
  prompts/        controller and evaluator prompts
  providers/      model provider integration
  schemas/        typed requests, contracts and output models
  scripts/        diagnostics and release utilities
  tests/          project regression tests
independent_verification/  independent synthetic and adversarial checks
independent_audit/         audit reports, calibration and risk register
dataset/                   challenge inputs, media and output contract
code/traces/               development and scored run checkpoints
release_snapshots/         preserved historical release snapshot
docs/                      project map and original challenge documentation
```

## Setup and execution

1. Use a compatible Python environment and install dependencies:

   ```bash
   python -m venv .venv
   # Activate .venv using the command for your operating system.
   python -m pip install -r code/requirements.txt
   ```

2. The private project checkout includes the participant-facing inputs under `dataset/`. If they are unavailable, obtain them from the [official challenge](https://www.hackerrank.com/contests/hackerrank-orchestrate-december26/challenges/are-the-campaigns-working), preserving the expected archive layout.
3. Copy `.env.example` to `.env` and set the required provider credentials locally. Never commit the populated `.env` file.
4. From the repository root, run a single complete-agent request when its input and credentials are available:

   ```bash
   python code/main.py --case case_01
   ```

   Or run a complete agent-backed batch with a **new** run ID:

   ```bash
   python code/main.py --agent-batch dataset/marketing_requests.csv --out output.csv --run-id my-run --workers 2
   ```

Model-backed runs make external API calls and may incur charges. Results can vary between executions. The full batch is intentionally separate from the default deterministic entry point; use `--agent-batch` for complete-agent inference. Before using `--resume`, ensure the input, source, prompts, and configuration match the recorded provenance.

Run local checks with:

```bash
python -m pytest -q code/tests
python -m unittest discover -s independent_verification -t . -v
```

Some project tests require the original challenge dataset and its expected paths. Historical artifacts are retained in the private repository; reproducing model-backed results also requires provider credentials and may incur charges. Model responses can differ between runs.

## Findings and validation

On 13 December 2026, the locally selected `agent-release-20261213-v5c` run completed **500/500 requests with zero runtime errors**. Its internal evaluator recorded **442 PASS, 56 PARTIAL, and 2 FAIL**, with 63 unresolved material obligations. These are local evaluator results, not official HackerRank scores or proof that every PASS decision is correct.

The preceding v4 candidate, re-evaluated under the same final local evaluator, recorded 381 PASS, 117 PARTIAL, and 2 FAIL. The independent synthetic harness passed 49 tests; evaluator calibration passed 21/21 expectations; and 18/18 complex diagnostic checks were reported true. A bounded 20-case production adapter reported 20/20 passes for output consistency, brief retrieval, and funded-placement checks, while its reference optimizer agreed in 16/20 cases. Four optimizer discrepancies remained subject to a documented difference in minimum-CPA spending semantics; they should not be presented as resolved independent proofs of optimality.

The two v5c FAIL cases remained material limitations: one had an unresolved numeric signed-term obligation without matching retrieved numeric evidence, and one lacked an explicit qualitative account-condition explanation in the selected output. A later targeted diagnostic addressed the latter, but its output was not mixed into the selected run. Missing evidence was not replaced with invented values.

The selected local archive passed 14/14 structural submission-preflight checks. A separate archive validator produced two credential-pattern false positives involving an empty configuration placeholder and a source-code expression; those warnings were examined but the validator did not pass cleanly. The current coding session's complete exported trace was unavailable before that session closed. The project was locally promoted; no submission receipt or official score is claimed.

## Lessons and future work

- Improve source-bound evaluator checks so comparison arms, creative claims, citations, and counterfactuals are verified against the right underlying records, not merely populated fields.
- Resolve the minimum-CPA objective semantics and validate joint continuous, discrete, bundle, and portfolio constraints against an independently specified reference model.
- Strengthen explanations of unallocated funds, qualitative account restrictions, pending measurements, and the conditions that would change a recommendation.
- Improve trace provenance for cached media and model responses, and make full-run cost accounting explicit when provider usage is unavailable.
- Expand dataset-independent synthetic regression coverage and add portable fixtures so more checks can run without the participant archive.
- Improve credential scanning to distinguish literal secrets from empty placeholders and source expressions without suppressing real findings.

## Data and responsible use

This private repository contains challenge data and generated case-level outputs. Use and share the official inputs in accordance with the challenge's terms, and review the repository's contents before changing its visibility. Marketing allocation recommendations are experimental and require human review before real spending. No API key is intentionally included; configure your own credentials locally.

The `.gitignore` rules exclude local credentials, caches, new generated outputs, runtime traces, and staging files. Some historical outputs, traces, and transcripts were intentionally committed earlier and remain tracked: ignore rules do not remove files already in Git or erase repository history. Review tracked files before pushing subsequent changes.
