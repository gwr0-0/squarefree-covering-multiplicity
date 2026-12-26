"""Replay archived research checks, separately from the squarefree checkpoint.

By default replay the revised 0.2815 proof. Python 3.11+, standard library.
Run from any directory. No network or archive writes.
"""
import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1] / "research"
CURRENT = "overlap_02815_followup/revision"
COUNTING = "checks/power_checks checks/rate_checks checks/stability_checks checks/stack_checks"
REFEREE = "strong_blockers_revision2_referee"
COUNT_PACKAGES = {
    "strong_blockers_revision4": COUNTING,
    "strong_blockers_revision3_referee": "independent_first_round_checks independent_second_round_checks",
    "strong_blockers_revision3_followup": "flow_replay recovery_replay",
}
PACKAGES = {
    CURRENT: "constants counting crosscheck finite old_limit",
    **COUNT_PACKAGES,
    "strong_blockers_revision3": COUNTING,
    "strong_blockers_revision2": COUNTING,
    REFEREE: "phase1_checks phase2_independent_checks",
    "overlap_02815_followup": (
        "independent_theorem1 independent_counting independent_finite_enumeration "
        "independent_old_limit check_slack"
    ),
    "joint_slack": "constants counting replay finite",
    "blocker_tails": "constants finite",
    "exclusive_stability": "construction_checks stability_checks",
    "literature_counts": "check_label check_full",
    "literature_wide": "check",
    "literature_github": "check",
    "overlap_02815": "constants counting crosscheck finite old_limit",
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
        command = [sys.executable, "-B", str(script)]
        if stem == "independent_counting":
            # The referee's generator is separate. Replay only the fixed certificate.
            command.extend(["--verify", "independent_certificate.json"])
        if name == REFEREE:
            # These scripts write a JSON file beside their source. Run copies.
            with tempfile.TemporaryDirectory() as tmp:
                copy = shutil.copyfile(script, Path(tmp) / script.name)
                output = subprocess.check_output([sys.executable, "-I", "-B", str(copy)], cwd=tmp)
        else:
            output = subprocess.check_output(command, cwd=folder)
        if name in ("theorem_d_revision1", "horizon/review"):
            if not output.rstrip().splitlines()[-1].startswith(b"PASS"):
                raise SystemExit(f"Missing PASS in {name}/{stem}")
        else:
            output_name = stem.split("/")[-1]
            if name == "overlap_02815_followup":
                output_name = output_name.removeprefix("independent_")
            if not script.with_suffix(".txt").is_file():
                output_name = output_name.removeprefix("check_")
            expected = script.with_name(output_name + ".txt")
            if output != expected.read_bytes():
                sys.stdout.buffer.write(output)
                raise SystemExit(f"Output differs from {expected}. Inspect any platform differences.")
        print(f"[PASS] {name}/{stem}", flush=True)


def main():
    if not __debug__ or sys.flags.optimize:
        raise SystemExit("Assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--all", action="store_true", help="replay all registered research packages")
    scope.add_argument("--counts", action="store_true",
                       help="replay Revision 4, the Revision 3 review and its follow-up checks")
    args = parser.parse_args()
    selected = PACKAGES if args.all else COUNT_PACKAGES if args.counts else [CURRENT]
    for name in selected:
        replay(name)
    print(f"Replayed {sum(len(PACKAGES[n].split()) for n in selected)} programs in {len(selected)} packages.")
    print("RESEARCH REPLAY: PASS")


if __name__ == "__main__":
    main()
