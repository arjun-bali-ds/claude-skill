# Risk Playbook

Use this playbook when risk level is medium/high.

## Medium Risk (score 5-8)

- Confirm scope in one sentence before editing.
- Run at least one targeted verification command.
- Mention one fallback or rollback step.

## High Risk (score 9+)

- Ask at least one clarification question before editing.
- Use smallest-diff strategy and checkpoint after each major file.
- Run full relevant test suite or strongest available substitute.
- Provide explicit rollback instructions (commit hash, file revert, or migration rollback).

## Suggested Verification Patterns

- Unit: targeted package/module tests
- Integration: endpoint/service contract checks
- Static: lint/type checks
- Runtime: smoke test for touched code path
