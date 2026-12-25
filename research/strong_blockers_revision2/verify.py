"""Reproduce the finite checks in this package. Python 3.10+, standard library."""
from hashlib import sha256
from pathlib import Path
from subprocess import run
import sys

base = Path(__file__).resolve().parent
names = ("power", "rate", "stability", "stack")
expected_files = {"transversals.tex", "output/pdf/transversals.pdf", "verify.py",
                  "README.md", "RESPONSE.md"}
expected_files.update(f"checks/{name}_checks.{ext}" for name in names for ext in ("py", "txt"))

def main():
    if not __debug__:
        raise SystemExit("Run without optimization.")
    seen = set()
    for row in (base / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, filename = row.split("  ", 1)
        if filename not in expected_files or filename in seen:
            raise SystemExit(f"Unexpected manifest entry: {filename}")
        seen.add(filename)
        if sha256((base / filename).read_bytes()).hexdigest() != digest:
            raise SystemExit(f"SHA-256 mismatch: {filename}")
    if seen != expected_files:
        raise SystemExit(f"Missing from manifest: {expected_files - seen}")
    print(f"Verified {len(seen)} file digests.", flush=True)
    for name in names:
        program = base / "checks" / f"{name}_checks.py"
        result = run([sys.executable, "-I", "-B", str(program)],
                     cwd=program.parent, capture_output=True, check=True)
        if result.stderr or result.stdout != program.with_suffix(".txt").read_bytes():
            raise SystemExit(f"Output mismatch: {name}")
        print(f"{name} output matches.", flush=True)
    print("FINITE CHECKS: PASS")

if __name__ == "__main__":
    main()
