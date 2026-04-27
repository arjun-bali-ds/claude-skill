#!/usr/bin/env python3
"""Task + file-path heuristic risk scoring for safer code edits."""

from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass
class RiskResult:
    score: int
    factors: list[str]


def score_task(task: str) -> RiskResult:
    factors: list[str] = []
    score = 1
    t = task.lower()

    keyword_weights = {
        "auth": 3,
        "security": 3,
        "payment": 3,
        "migration": 3,
        "database": 2,
        "refactor": 2,
        "api": 2,
        "deploy": 2,
        "config": 1,
        "performance": 1,
    }

    for keyword, weight in keyword_weights.items():
        if keyword in t:
            score += weight
            factors.append(f"task keyword: {keyword} (+{weight})")

    return RiskResult(score=score, factors=factors)


def score_paths(paths: list[str]) -> RiskResult:
    factors: list[str] = []
    score = 0

    path_rules = {
        "auth": 3,
        "security": 3,
        "migrations": 3,
        "schema": 2,
        "docker": 2,
        "infra": 2,
        "ci": 2,
        "package-lock": 1,
        "pyproject.toml": 1,
        "package.json": 1,
    }

    for path in paths:
        p = path.lower()
        for token, weight in path_rules.items():
            if token in p:
                score += weight
                factors.append(f"path signal: {token} in {path} (+{weight})")

    if len(paths) >= 8:
        score += 2
        factors.append("wide scope (8+ files) (+2)")
    elif len(paths) >= 4:
        score += 1
        factors.append("medium scope (4+ files) (+1)")

    return RiskResult(score=score, factors=factors)


def level(score: int) -> str:
    if score >= 9:
        return "high"
    if score >= 5:
        return "medium"
    return "low"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", required=True, help="Natural language task summary")
    parser.add_argument("--paths", nargs="*", default=[], help="Candidate files to edit")
    args = parser.parse_args()

    task_result = score_task(args.task)
    path_result = score_paths(args.paths)
    total = task_result.score + path_result.score

    print("# Safe Change Risk Scan")
    print(f"task: {args.task}")
    print(f"paths_considered: {len(args.paths)}")
    print(f"risk_score: {total}")
    print(f"risk_level: {level(total)}")
    print()
    print("## Factors")

    factors = task_result.factors + path_result.factors
    if not factors:
        print("- no elevated risk signals detected")
    else:
        for factor in factors:
            print(f"- {factor}")


if __name__ == "__main__":
    main()
