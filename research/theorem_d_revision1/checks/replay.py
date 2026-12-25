"""Replay all four finite checkers and compare their saved output. Python 3.11+."""
from difflib import unified_diff
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise SystemExit("Run without optimization. The checkers require assertions.")
    for stem in ("checks", "order_checks", "rounding_checks", "confirm"):
        command = [sys.executable, "-B", str(ROOT / (stem + ".py"))]
        if stem == "checks":
            command.append("--scan")
        result = subprocess.run(command, cwd=ROOT, stdout=subprocess.PIPE, check=True)
        expected = (ROOT / (stem + ".txt")).read_bytes()
        if result.stdout != expected:
            diff = unified_diff(expected.decode().splitlines(True),
                                result.stdout.decode().splitlines(True),
                                fromfile="archive", tofile="replay")
            sys.stderr.writelines(diff)
            raise SystemExit(f"{stem}: output differs. Inspect the diff.")
        print(f"{stem}: output matches", flush=True)
    print("PASS: finite checks and diagnostic output only")


if __name__ == "__main__":
    main()
