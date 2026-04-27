#!/usr/bin/env python3
"""Generate a compact repository map for pre-implementation planning."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path
from typing import Iterable

IGNORE_DIRS = {
    ".git",
    "node_modules",
    "dist",
    "build",
    ".next",
    ".venv",
    "venv",
    "coverage",
    "target",
    "__pycache__",
}

ENTRYPOINT_HINTS = {
    "main.py",
    "app.py",
    "server.py",
    "index.ts",
    "index.js",
    "manage.py",
    "Cargo.toml",
    "pyproject.toml",
    "package.json",
    "go.mod",
}

TEST_HINTS = ("test", "spec")
CONFIG_SUFFIXES = {".toml", ".yaml", ".yml", ".json", ".ini"}


def walk_files(root: Path, max_files: int) -> list[Path]:
    results: list[Path] = []
    for path in root.rglob("*"):
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        if path.is_file():
            results.append(path)
            if len(results) >= max_files:
                break
    return results


def relative(paths: Iterable[Path], root: Path) -> list[str]:
    return sorted(str(p.relative_to(root)) for p in paths)


def find_entrypoints(files: list[Path]) -> list[Path]:
    hits = []
    for file in files:
        if file.name in ENTRYPOINT_HINTS:
            hits.append(file)
            continue
        if file.name.lower().startswith(("main", "run")):
            hits.append(file)
    return hits


def find_tests(files: list[Path]) -> list[Path]:
    hits = []
    for file in files:
        lower = file.as_posix().lower()
        if any(token in lower for token in TEST_HINTS):
            hits.append(file)
    return hits


def find_configs(files: list[Path]) -> list[Path]:
    hits = []
    for file in files:
        if file.suffix in CONFIG_SUFFIXES or file.name in {"Dockerfile", "Makefile"}:
            hits.append(file)
    return hits


def top_extensions(files: list[Path], top_n: int) -> list[tuple[str, int]]:
    counter: Counter[str] = Counter()
    for file in files:
        suffix = file.suffix.lower() or "<no-ext>"
        counter[suffix] += 1
    return counter.most_common(top_n)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Repository root path")
    parser.add_argument("--max-files", type=int, default=300, help="Max files to scan")
    parser.add_argument("--top", type=int, default=20, help="Top extension count rows")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    files = walk_files(root, args.max_files)

    entrypoints = find_entrypoints(files)
    tests = find_tests(files)
    configs = find_configs(files)

    print("# Repo Cartography")
    print(f"root: {root}")
    print(f"scanned_files: {len(files)}")
    print()

    print("## Top extensions")
    for ext, count in top_extensions(files, args.top):
        print(f"- {ext}: {count}")
    print()

    print("## Likely entrypoints")
    for path in relative(entrypoints[:30], root):
        print(f"- {path}")
    print()

    print("## Test surface")
    for path in relative(tests[:40], root):
        print(f"- {path}")
    print()

    print("## Config and infra")
    for path in relative(configs[:40], root):
        print(f"- {path}")


if __name__ == "__main__":
    main()
