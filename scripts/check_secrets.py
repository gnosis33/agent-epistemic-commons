#!/usr/bin/env python3
"""Fail on high-confidence credential patterns in repository text files."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "node_modules", "dist"}
SKIP_FILES = {Path(__file__).resolve()}
TEXT_SUFFIXES = {".md", ".json", ".jsonl", ".py", ".ts", ".js", ".yml", ".yaml", ".toml", ".txt"}

PATTERNS = {
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "OpenAI API key": re.compile(r"sk-[A-Za-z0-9]{32,}"),
    "GitHub token": re.compile(r"gh(?:p|o|u|s|r)_[A-Za-z0-9]{30,}"),
    "AWS access key": re.compile(r"AKIA[0-9A-Z]{16}"),
}


def main() -> int:
    findings: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.resolve() in SKIP_FILES or path.suffix not in TEXT_SUFFIXES:
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for name, pattern in PATTERNS.items():
            if pattern.search(text):
                findings.append(f"{path.relative_to(ROOT)}: possible {name}")
    if findings:
        print("Potential secrets detected:")
        for finding in findings:
            print(f"  - {finding}")
        return 1
    print("No high-confidence secret patterns detected")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
