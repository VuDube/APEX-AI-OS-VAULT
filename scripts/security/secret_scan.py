#!/usr/bin/env python3
"""Secret scanner for APEX-AI-OS.

Detects credential-like patterns that must never be committed. Run modes:

  default      scans the whole repository EXCEPT quality/tests/fixtures/
               (fixtures may contain clearly-labelled fake tokens used by unit
               tests) and .git
  --all        scans everything, including fixtures
  --paths f1 f2 ...   scan only the given paths (used by unit tests)

Exit codes: 0 = clean, 1 = findings, 2 = usage error.

This is a heuristic scanner. It complements — never replaces — GitHub's push
protection and secret scanning. Review any finding manually: patterns can
produce false positives (documentation examples) and true secrets can evade
any pattern set.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("github-token-classic", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,255}\b")),
    ("github-fine-grained-pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{22,255}\b")),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("aws-secret-style", re.compile(r"(?i)\baws.{0,20}['\"][A-Za-z0-9/+=]{40}['\"]")),
    ("openai-style-key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("anthropic-style-key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("private-key-block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("password-assignment", re.compile(
        r"(?i)\b(password|passwd|secret|api[_-]?key|token)\b\s*[:=]\s*['\"]"
        r"(?!FAKE|EXAMPLE|placeholder|<[^>]*>|\$\{)[^'\"]{8,}['\"]")),
]

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv"}
DEFAULT_EXEMPT = {"quality/tests/fixtures"}


def scan_text(text: str, source: str) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for name, pattern in PATTERNS:
            m = pattern.search(line)
            if m:
                redacted = (m.group(0)[:6] + "…REDACTED") if len(m.group(0)) > 8 else "…REDACTED"
                findings.append({
                    "rule": name,
                    "path": source,
                    "line": str(lineno),
                    "excerpt": redacted,
                })
    return findings


def iter_files(base: Path, include_fixtures: bool) -> list[Path]:
    files: list[Path] = []
    for f in sorted(base.rglob("*")):
        if not f.is_file():
            continue
        rel = f.relative_to(base).as_posix()
        if any(part in SKIP_DIRS for part in f.parts):
            continue
        if not include_fixtures and any(rel.startswith(ex) for ex in DEFAULT_EXEMPT):
            continue
        # binary heuristics: skip files with NUL bytes in the first 1 KiB
        with f.open("rb") as fh:
            head = fh.read(1024)
        if b"\x00" in head:
            continue
        files.append(f)
    return files


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="APEX secret scanner")
    ap.add_argument("--repo-root", default=".")
    ap.add_argument("--all", action="store_true", help="include fixtures dir")
    ap.add_argument("--paths", nargs="*", help="scan only these paths (relative to repo root)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    base = Path(args.repo_root).resolve()
    if not base.is_dir():
        print(f"error: {base} is not a directory", file=sys.stderr)
        return 2

    findings: list[dict[str, str]] = []
    if args.paths:
        for p in args.paths:
            path = base / p
            if not path.is_file():
                print(f"error: path not found: {p}", file=sys.stderr)
                return 2
            findings.extend(scan_text(path.read_text(encoding="utf-8", errors="replace"), p))
    else:
        for f in iter_files(base, include_fixtures=args.all):
            rel = f.relative_to(base).as_posix()
            findings.extend(scan_text(f.read_text(encoding="utf-8", errors="replace"), rel))

    if args.json:
        print(json.dumps({"clean": not findings, "findings": findings}, indent=2))
    else:
        for f in findings:
            print(f"FINDING [{f['rule']}] {f['path']}:{f['line']} — {f['excerpt']}")
        print(f"\n{len(findings)} finding(s)"
              + ("" if findings else " — repository is clean under heuristic rules"))
    return 0 if not findings else 1


if __name__ == "__main__":
    sys.exit(main())
