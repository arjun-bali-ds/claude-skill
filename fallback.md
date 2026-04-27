# Fallback Skill Bundle (`CLAUDE.md` template)

Use this file when users cannot (or do not want to) install skills via a plugin/marketplace flow.

## How to use

1. Copy this file into any target repository.
2. Rename it to `CLAUDE.md`.
3. Start Claude Code from that repository.

---

When working in this repo, apply the following behavior by default:

## 1) Repo cartography before edits

- Before making changes, build a compact map of the repository:
  - likely entrypoints
  - test surface
  - config/deploy/infrastructure files
  - likely files for this task (`required`, `probable`, `avoid`)
- If available, run:
  - `python skills/repo-cartographer/scripts/map_repo.py --max-files 400 --top 25`
- Ask focused clarification questions if key unknowns remain.

## 2) Safe change operation

- Before editing, perform a risk preflight:
  - `python skills/safe-change-operator/scripts/risk_scan.py --task "<task>" --paths <candidate files...>`
- Create a scope contract:
  - files to modify
  - files read-only
  - files excluded
- Create a verification contract before coding:
  - concrete commands/checks with pass/fail criteria

## 3) Bounded execution + report

- Implement the smallest coherent diff first.
- If scope expands, state it explicitly and re-run risk thinking.
- End with a short safety report:
  - what changed
  - what was verified (with commands)
  - residual risks
  - rollback notes

## 4) Risk tightening rules

Treat auth, schema/data migration, build, deployment, and CI pipeline changes as high-risk:

- ask at least one clarifying question if ambiguity exists
- prefer incremental edits
- run stronger verification before completion

For minor docs/typo fixes, keep the process lightweight.
