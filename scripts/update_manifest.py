#!/usr/bin/env python3
"""Write MANIFEST.sha256 for tracked checkpoint files (not itself)."""

from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_NAMES = {".DS_Store", "MANIFEST.sha256"}
SKIP_DIRS = {".git", ".venv", ".work", "__pycache__", ".pytest_cache"}


def files():
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.name in SKIP_NAMES or path.suffix in {".pyc", ".pyo"}:
            continue
        yield path, rel


def main():
    lines = []
    for path, rel in files():
        h = hashlib.sha256(path.read_bytes()).hexdigest()
        lines.append(f"{h}  {rel.as_posix()}")
    out = ROOT / "MANIFEST.sha256"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {out.name}: {len(lines)} files")


if __name__ == "__main__":
    main()
