# Grok activation for this repository

Run this in the actual checkout where the participant code is being edited.
Do not assume a local Cursor checkout, HackerRank Pair workspace, or remote
filesystem shares these files.

```text
You are working in the HackerRank Orchestrate December 2026 repository.

1. Establish the real Git root and read AGENTS.md, problem_statement.md,
   SUBMISSION.md, agent_trace_instructions.md, and code/README.md.
2. Use orchestrate-governor for this task, then load the relevant shared skills
   from .agents/skills/.
3. Verify the skills without printing secrets:
      python code/scripts/verify_skills.py --json
      grok --version
      grok inspect --json
   Confirm the expected names are project-scoped and enabled. If the CLI or
   remote checkout is unavailable, report discovery as UNVERIFIED.
4. Run a non-destructive audit of the allocation-mode path. Inspect the actual
   request, contract, constraints, evidence, solver dispatch, and evaluator.
   Do not use case IDs, worked outputs, or a lookup table as production logic.
5. Preserve gpt-4o-mini, the participant dataset, and existing user changes.
   Do not generate output.csv, upload, submit, or print .env credentials in
   this skill-installation task.
6. Use real tests and append the required turn to log.txt. Report evidence
   with implemented, verified, failed, blocked, and not-run states.
```

If Grok runs in HackerRank Pair or another remote checkout, copy the project
`.agents/skills/` directory, `AGENTS.md`, `GROK_START.md`, and verifier into
that checkout, then repeat the commands there. Files existing in this local
checkout are not proof that the remote harness loaded them.
