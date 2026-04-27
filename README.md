# High-Impact Coding Agent Skills

This repo contains two production-oriented skills designed to address common agentic coding failure modes without duplicating the typical "just be careful" guidance.

## Quick start (easy mode)

If your environment does not support plugin/marketplace install flows, use [`fallback.md`](fallback.md):

1. Copy `fallback.md` into your project as `CLAUDE.md`.
2. Start Claude Code in that project folder.
3. Chat normally; the guardrails in `CLAUDE.md` will shape behavior.

This is the same idea as a "drop-in policy file" fallback: no special installer required.

## Slash-command style usage (`/something`)

Yes — this is now supported via Claude Code custom commands.

1. Copy this repo's `.claude/commands/` folder into your target project.
2. Start Claude Code in that project.
3. Use:
   - `/repo-map <task>`
   - `/safe-change <task>`

These commands invoke the same workflows as the two skills, but with a simpler UX.

## Skills

### 1) `repo-cartographer`

**Problem targeted:** wrong assumptions and context bloat in unfamiliar repositories.

**What it adds:**
- structured pre-edit repository mapping,
- explicit file-scope classification,
- concrete implementation path tradeoffs.

Helper script:

```bash
python skills/repo-cartographer/scripts/map_repo.py --max-files 400 --top 25
```

### 2) `safe-change-operator`

**Problem targeted:** risky edits without explicit verification and rollback thinking.

**What it adds:**
- preflight risk scoring,
- scope and verification contracts,
- post-change safety report with residual risk.

Helper script:

```bash
python skills/safe-change-operator/scripts/risk_scan.py --task "refactor api auth flow" --paths src/auth.py src/api.py
```

## Why these two first

These skills focus on two high-leverage points where many coding agents still fail:

1. **Before coding**: understanding the right part of the system.
2. **During coding**: constraining risk and proving correctness.

## Next additions

- diff-budget enforcement
- regression triage mode
- test-gap detector
