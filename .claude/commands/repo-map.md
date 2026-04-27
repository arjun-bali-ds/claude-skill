---
description: Build a fast repo map before editing code.
argument-hint: <task>
---

Use the `repo-cartographer` workflow for this task: `$ARGUMENTS`.

Required steps:
1. Restate the task objective in one sentence.
2. Run:
   - `python skills/repo-cartographer/scripts/map_repo.py --max-files 400 --top 25`
3. Produce:
   - repo map (entrypoints, tests, config/infra),
   - candidate files split into `required`, `probable`, `avoid`,
   - 2 implementation paths (smallest vs robust),
   - clarifying questions only if ambiguity blocks safe execution.
4. Do not edit files yet unless user explicitly asks to proceed.
