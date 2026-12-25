"""Replay archived research checks, separately from the squarefree checkpoint.

Python 3.11+, standard library. Run from any directory. No network or file writes.
"""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1] / "research"
CURRENT = "overlap_02815"
PACKAGES = {
    CURRENT: "constants counting crosscheck finite old_limit",
    "pair_0272": "constants activation second_check finite",
    "next_directions": "constants tests star_test",
    "harmonic_followup": "check_constants check_finite",
    "transversal_revision1": "checks/pair checks/oriented checks/scale",
    "route_assessment": "check",
    "second_order_revision1": "constants deletion_checks revision_checks",
    "theorem_d_revision1": "checks/replay",
    "stroud_implications": "fourth recheck",
    "horizon/review": "check audit",
}


def replay(name):
    folder = ROOT / name
    manifests = [] if name == "horizon/review" else ["SHA256SUMS"]
    if name == "transversal_revision1":
        manifests.append("NOTES.sha256")
    for manifest in manifests:
        for line in (folder / manifest).read_text(encoding="utf-8").splitlines():
            expected, filename = line.split("  ", 1)
            if hashlib.sha256((folder / filename).read_bytes()).hexdigest() != expected:
                raise SystemExit(f"Hash mismatch in {name}/{filename}")
    for stem in PACKAGES[name].split():
        script = folder / (stem + ".py")
        output = subprocess.check_output([sys.executable, "-B", str(script)], cwd=folder)
        if name in ("theorem_d_revision1", "horizon/review"):
            if not output.rstrip().splitlines()[-1].startswith(b"PASS"):
                raise SystemExit(f"Missing PASS in {name}/{stem}")
        else:
            expected = script.with_name(script.stem.removeprefix("check_") + ".txt")
            if output != expected.read_bytes():
                sys.stdout.buffer.write(output)
                raise SystemExit(f"Output differs from {expected}. Inspect any platform differences.")
        print(f"[PASS] {name}/{stem}", flush=True)


def main():
    if not __debug__ or sys.flags.optimize:
        raise SystemExit("Assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="include earlier research packages")
    args = parser.parse_args()
    for name in PACKAGES if args.all else [CURRENT]:
        replay(name)
    print("RESEARCH REPLAY: PASS")


if __name__ == "__main__":
    main()
