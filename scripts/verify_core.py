#!/usr/bin/env python3
"""Verify the curated checkpoint without rerunning heavy certificate generation."""

from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def check_manifest() -> None:
    manifest = ROOT / "MANIFEST.sha256"
    if not manifest.exists():
        raise AssertionError("MANIFEST.sha256 is missing")
    lines = manifest.read_text(encoding="utf-8").splitlines()
    for line in lines:
        if not line.strip():
            continue
        digest, rel = line.split("  ", 1)
        path = ROOT / rel
        if not path.is_file():
            raise AssertionError(f"manifest file missing: {rel}")
        got = sha256(path)
        if got != digest:
            raise AssertionError(f"manifest hash mismatch: {rel}\n got {got}\n exp {digest}")
    print(f"[PASS] manifest integrity: {len(lines)} files")


def check_witness_hashes() -> None:
    expected = {
        "artifacts/lns8/best_family8.json":
            "ee653a3552581b1eef0c154146479e6b0585161d4007948c641d4b54781a7a5c",
        "artifacts/lns8/best_family8.init8":
            "d1f005bdb2c8b7d32f7e4311704140060841d1d1001f4792a941f35aed0cd085",
        "artifacts/p7r5n5/best_p7r5_n5_84.init":
            "bf547594f49ec8cd51dde38f61e670ac7c00a1e2fe2148c49c26ba85c09ff68c",
    }
    for rel, want in expected.items():
        got = sha256(ROOT / rel)
        if got != want:
            raise AssertionError(f"witness hash mismatch for {rel}: {got} != {want}")
        print(f"[PASS] witness hash: {rel}")


def run(label: str, cmd: list[str], *, cwd: Path = ROOT) -> str:
    print(f"[RUN ] {label}")
    cp = subprocess.run(
        cmd,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    if cp.returncode != 0:
        print(cp.stdout)
        raise AssertionError(f"{label} exited with status {cp.returncode}")
    print(f"[PASS] {label}")
    return cp.stdout


def need(text: str, fragments: list[str], label: str) -> None:
    for fragment in fragments:
        if fragment not in text:
            print(text)
            raise AssertionError(f"{label}: expected output fragment not found: {fragment!r}")


def main() -> None:
    try:
        import numpy as np
    except Exception as exc:
        raise SystemExit(
            "NumPy is required. Activate the virtual environment and run "
            "`python3 -m pip install -r requirements.txt`.\n"
            f"Import error: {exc}"
        )

    print(f"repository = {ROOT}")
    print(f"python = {sys.version.split()[0]}")
    print(f"numpy = {np.__version__}")
    check_manifest()
    check_witness_hashes()

    out = run(
        "p=5 n=8 structural/CRT JSON verifier",
        [
            sys.executable,
            "artifacts/lns8/verify_json8_structural.py",
            "artifacts/lns8/best_family8.json",
            "artifacts/lns8/best_family8.init8",
        ],
    )
    need(out, [
        "JSON rows=255",
        "total non-singleton boxes=741",
        "OK structural/CRT JSON verification",
    ], "p5 structural")

    out = run(
        "p=5 n=8 free-box independent exact verifier",
        [sys.executable, "artifacts/lns8/ref8zero/check_free.py"],
    )
    need(out, [
        "PASS independent NumPy exact free-box coverage check",
        "holes = 0 / 74547200",
        "maximum coverage = 7",
    ], "p5 free")

    out = run(
        "p=5 n=8 full-box independent exact verifier",
        [sys.executable, "artifacts/lns8/ref8zero/check_full_slab.py"],
    )
    need(out, [
        "PASS independent NumPy exact full-B slab coverage check",
        "holes full = 0 / 1078282205",
        "maximum coverage on B = 8",
    ], "p5 full")

    out = run(
        "p=7 n=5 free-box exact verifier",
        [
            sys.executable,
            "artifacts/p7r5n5/verify_pure.py",
            "free",
            "artifacts/p7r5n5/best_p7r5_n5_84.init",
        ],
    )
    need(out, ["N=16128 holes=0 boxes=84 max=4 min=1"], "p7 free")

    out = run(
        "p=7 n=5 full-box exact verifier",
        [
            sys.executable,
            "artifacts/p7r5n5/verify_pure.py",
            "full",
            "artifacts/p7r5n5/best_p7r5_n5_84.init",
        ],
    )
    need(out, ["N=323323 holes=0 boxes=109 max=5 min=1"], "p7 full")

    out = run(
        "exact rational U_10^(4) value",
        [sys.executable, "artifacts/p7r4dist/exact_n10.py"],
    )
    need(out, [
        "U_10 exact = 928138856/940355325",
        "U_10 < 1 : True",
    ], "exact n=10")

    out = run(
        "exact rational U_11^(4) value at best-found schedule",
        [sys.executable, "artifacts/p7r4dist/exact_n11.py"],
    )
    need(out, [
        "U_11 = 110644325768/105354624375",
        "U_11 > 1 : True",
    ], "exact n=11")

    out = run(
        "exact p=11 r=5 scalar value at n=27",
        [sys.executable, "research/rstar11/exact_scalar_n27.py"],
    )
    need(out, [
        "U_27 exact = 9224808540600476000032135714485240785/9241270098272022648973448437524848448",
        "sign LESS",
    ], "exact p=11 n=27")

    out = run(
        "current staircase certificate identities",
        [sys.executable, "verify_certificates2.py"],
        cwd=ROOT / "artifacts/staircase_more",
    )
    need(out, [
        "all 35 records: exact sum equality and TOTAL < 1 : PASS",
        "r*_infty(p) >= 46 for every prime p >= 167",
    ], "current staircase")

    out = run(
        "parent staircase JSON readability (audit dependency; old envelope not used)",
        [sys.executable, "verify_certificates.py"],
        cwd=ROOT / "artifacts/prime_staircase",
    )
    need(out, ["all 17 records: exact sum equality and TOTAL < 1 : PASS"], "parent staircase")

    print()
    print("Not rerun here: full p7 no-3 and shifted no-4 analytic-tail generators.")
    print("They are preserved with their logs under artifacts/p7cert and artifacts/smallprime_audit.")
    print("CHECKPOINT VERIFICATION: PASS")


if __name__ == "__main__":
    main()
