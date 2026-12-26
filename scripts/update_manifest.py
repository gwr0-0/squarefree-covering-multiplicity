#!/usr/bin/env python3
"""Hash working-tree bytes for Git-tracked paths. Stage new files first."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = "MANIFEST.sha256"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare without writing")
    args = parser.parse_args()

    names = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    lines = []
    for rel in sorted(Path(name.decode("utf-8")) for name in names.split(b"\0") if name):
        if rel.as_posix() == OUT:
            continue
        path = ROOT / rel
        if path.is_symlink() or not path.is_file() or "\n" in str(rel) or "\r" in str(rel):
            raise SystemExit(f"Expected a regular file with a single-line path: {rel!r}")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        lines.append(f"{digest}  {rel.as_posix()}\n")

    manifest = ROOT / OUT
    data = "".join(lines).encode("utf-8")
    if args.check:
        if not manifest.is_file() or manifest.read_bytes() != data:
            raise SystemExit(f"{OUT} does not match the tracked files")
        print(f"Manifest matches all {len(lines)} tracked files other than {OUT}.")
    else:
        manifest.write_bytes(data)
        print(f"wrote {OUT}: {len(lines)} files")


if __name__ == "__main__":
    main()
