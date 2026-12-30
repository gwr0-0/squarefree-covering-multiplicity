#!/usr/bin/env python3
"""Independent exact verifier for an r=6, n=7, p1=11 partial box family.

Enumerates every point of q=(5,7,11,13,17,23,25), verifies admissibility,
counts holes and the coverage histogram, and computes the frozen-prefix
pattern maxima S and its exact union-bound values.  No search code is imported.
"""
import collections
import hashlib
import json
import sys
from fractions import Fraction
from math import prod
from pathlib import Path
import numpy as np

Q = [5, 7, 11, 13, 17, 23, 25]
R = 6
N = prod(Q)
STRIDE = [1]
for z in Q[:-1]:
    STRIDE.append(STRIDE[-1] * z)
QNEW = [31, 35, 37, 41, 47, 53, 55, 59]


def require(ok, msg):
    if not ok:
        raise SystemExit("FAIL: " + msg)


def top_patterns(digits):
    S = 0
    n = len(Q)
    for sm in range(1, 1 << n):
        cols = [i for i in range(n) if (sm >> i) & 1]
        code = np.zeros(len(digits), dtype=np.int64)
        mul = 1
        for i in cols:
            code += digits[:, i].astype(np.int64) * mul
            mul *= Q[i]
        S += int(np.bincount(code).max())
    return S


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("best_base.json")
    expected = int(sys.argv[2]) if len(sys.argv) > 2 else None
    raw = path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    d = json.loads(raw)
    require(d.get("q") == Q, "q mismatch")
    require(int(d.get("r", -1)) == R, "r mismatch")
    boxes = []
    for row in d["boxes"]:
        require(isinstance(row, list) and len(row) == 2, "malformed box")
        m, k = int(row[0]), int(row[1])
        require(0 <= m < (1 << 7), "mask out of range")
        require(m.bit_count() >= 2, "singleton direction")
        size = prod(Q[i] for i in range(7) if (m >> i) & 1)
        require(0 <= k < size, "code outside direction")
        boxes.append((m, k))
    require(len(set(boxes)) == len(boxes), "duplicate box")
    cnt = collections.Counter(m for m, _ in boxes)
    require(len(cnt) == 120, "expected all 120 non-singleton directions")
    require(min(cnt.values()) == R and max(cnt.values()) == R,
            "expected exactly six boxes in every non-singleton direction")

    cov = np.zeros(N, dtype=np.uint8)
    marks = 0
    for m, code in boxes:
        z = code
        fixed = []
        for i in range(7):
            if (m >> i) & 1:
                fixed.append((i, z % Q[i]))
                z //= Q[i]
        require(z == 0, "mixed-radix overflow")
        base = sum(v * STRIDE[i] for i, v in fixed)
        offs = np.array([base], dtype=np.int64)
        for i in range(7):
            if not ((m >> i) & 1):
                offs = (offs[:, None] + STRIDE[i] * np.arange(Q[i], dtype=np.int64)).ravel()
        cov[offs] += 1
        marks += int(offs.size)
    holes = int((cov == 0).sum())
    hist = np.bincount(cov, minlength=8).tolist()
    print("boxes", len(boxes), "directions", len(cnt), "max/dir", max(cnt.values()))
    print("N", N, "marks", marks, "holes", holes,
          "fraction", holes / N)
    print("hist", hist, "min", int(cov.min()), "max", int(cov.max()))
    print("sha256", sha)
    if expected is not None:
        require(holes == expected, "hole count mismatch")

    rem = np.arange(N, dtype=np.int64)[cov == 0]
    digits = np.zeros((holes, 7), dtype=np.uint8)
    for i in range(7):
        digits[:, i] = (rem // STRIDE[i]) % Q[i]
    S = top_patterns(digits)
    print("S", S, "S/M", S / holes)
    P = Fraction(1)
    sinv = Fraction(0)
    for t, q in enumerate(QNEW, 1):
        P *= 1 + Fraction(1, q)
        sinv += Fraction(1, q)
        U = 6 * (Fraction(S, holes) * (P - 1) + (P - 1 - sinv))
        pure = 6 * Fraction(S, holes) * sinv
        print("t", t, "n", 7 + t, "all-direction union bound", float(U),
              "pure single-new-layer bound", float(pure))
    print("PASS independent exact enumeration of r=6,n=7 base")


if __name__ == "__main__":
    main()
