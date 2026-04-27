---
description: Run risk preflight and enforce bounded edits.
argument-hint: <task>
---

Use the `safe-change-operator` workflow for this task: `$ARGUMENTS`.

Required steps:
1. Propose candidate files and run:
   - `python skills/safe-change-operator/scripts/risk_scan.py --task "$ARGUMENTS" --paths <candidate files...>`
2. Create a scope contract:
   - modify,
   - read-only,
   - excluded.
3. Create a verification contract with concrete commands.
4. Execute smallest coherent diff.
5. End with a safety report:
   - changed files,
   - verification evidence,
   - residual risk,
   - rollback notes.
