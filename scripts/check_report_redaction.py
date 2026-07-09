#!/usr/bin/env python3
"""Reject obvious sensitive data in report fixtures and documentation."""

from __future__ import annotations

import re
import sys
from pathlib import Path


PATTERNS = {
    "private IPv4 address": re.compile(
        r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|"
        r"172\.(?:1[6-9]|2\d|3[0-1])\.\d{1,3}\.\d{1,3}|"
        r"192\.168\.\d{1,3}\.\d{1,3})\b"
    ),
    "linux home path": re.compile(r"/home/[A-Za-z0-9._-]+"),
    "windows user path": re.compile(r"[A-Za-z]:\\Users\\[A-Za-z0-9._-]+"),
    "token-like assignment": re.compile(
        r"(?i)\b(?:token|secret|password|passwd|api[_-]?key)\b\s*[:=]\s*['\"]?[^'\"\s]{12,}"
    ),
}


ALLOWLIST = (
    "127.0.0.1",
    "localhost",
    "/home/<user>",
    "C:\\Users\\<user>",
)


def scan(path: Path) -> list[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return []

    findings: list[str] = []
    for label, pattern in PATTERNS.items():
        for match in pattern.finditer(text):
            value = match.group(0)
            if value in ALLOWLIST:
                continue
            findings.append(f"{label}: {value}")
    return findings


def main(argv: list[str]) -> int:
    failed = False
    for raw in argv:
        path = Path(raw)
        if not path.exists() or path.is_dir():
            continue
        findings = scan(path)
        if findings:
            failed = True
            print(f"{path}: possible unredacted sensitive data")
            for finding in findings:
                print(f"  - {finding}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
