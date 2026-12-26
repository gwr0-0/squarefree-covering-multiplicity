#!/usr/bin/env python3
"""Independent exact verifier for the n=9 r=7 witness.

Layer 1 enumerates all 24,330,240 points of the seven-coordinate box.
Layer 2 enumerates all |H|*30*34 = 30,254,220 residual points.  Both use
only exact Boolean enumeration.  Explicit checks are used instead of
bare asserts so that ``python -O`` cannot turn them off.
"""
import collections
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL p=11 r=7 n=9 verification: {message}")


EXPECTED_HASH = "304ef9dba922a5d2bf4ee87255d10fba7b846e1a5120ea29d7b2926bcb806f9c"

path = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else Path(__file__).with_name("best_p11_r7_n9.json")
)
raw = path.read_bytes()
require(hashlib.sha256(raw).hexdigest() == EXPECTED_HASH, "witness hash mismatch")
d = json.loads(raw)
q = [int(z) for z in d["q"]]
r = int(d["r"])
n = len(q)
require(q == [4, 6, 10, 12, 16, 22, 24, 30, 34], f"unexpected q {q}")
require(r == 7 and n == 9, "unexpected r or n")

bx = []
for row in d["boxes"]:
    require(isinstance(row, list) and len(row) == 2, f"malformed box row {row!r}")
    m, k = int(row[0]), int(row[1])
    require(0 <= m < (1 << n), f"mask out of range: {m}")
    require(m.bit_count() >= 2, f"singleton direction in free-box witness: {m}")
    size = 1
    for i in range(n):
        if (m >> i) & 1:
            size *= q[i]
    require(0 <= k < size, f"box id outside direction product: {(m, k)} size={size}")
    bx.append((m, k))
require(len(set(bx)) == len(bx), "duplicate (direction, box) pair")
require(len(bx) == 1848, f"expected 1848 boxes, got {len(bx)}")

cnt = collections.Counter(m for m, _ in bx)
require(len(cnt) == 340, f"expected 340 directions, got {len(cnt)}")
require(max(cnt.values()) <= r, f"direction multiplicity exceeds {r}")

old = [(m, k) for m, k in bx if m < (1 << 7)]
new = [(m, k) for m, k in bx if m >= (1 << 7)]
require(len(old) == 840 and len(new) == 1008, "unexpected old/new box counts")
require(len(set(m for m, _ in old)) == 120, "unexpected old direction count")
require(len(set(m for m, _ in new)) == 220, "unexpected new direction count")
for m, _ in new:
    require(
        ((m >> 7) & 1) + ((m >> 8) & 1) == 1,
        f"new direction must touch exactly one of the last two coordinates: {m}",
    )
    require(m < (1 << 9), f"phantom coordinate bits in mask {m}")

q7 = q[:7]
N7 = math.prod(q7)
st = [1]
for z in q7[:-1]:
    st.append(st[-1] * z)
xx = np.arange(N7, dtype=np.int64)
dig = [(xx // st[i]) % q7[i] for i in range(7)]

cov = np.zeros(N7, dtype=np.uint8)
for m, k in old:
    ok = np.ones(N7, dtype=bool)
    z = k
    for i in range(7):
        if (m >> i) & 1:
            ok &= dig[i] == z % q7[i]
            z //= q7[i]
    require(z == 0, "old box mixed-radix overflow")
    cov[ok] += 1

holes = np.flatnonzero(cov == 0)
NH = len(holes)
print(
    "layer1: N7",
    N7,
    "old boxes",
    len(old),
    "old dirs",
    len(set(m for m, _ in old)),
    "holes",
    NH,
)
require(NH == 29661, f"expected 29661 holes, got {NH}")

H = np.stack([dig[i][holes] for i in range(7)], axis=1).astype(np.int64)
QT = {}
codes = {}
for m, _ in new:
    T = m & 127
    if T in codes:
        continue
    require(T != 0, "new direction has empty projection to the first seven coordinates")
    cols = [i for i in range(7) if (T >> i) & 1]
    code = np.zeros(NH, dtype=np.int64)
    mult = 1
    for i in cols:
        code += H[:, i] * mult
        mult *= q7[i]
    QT[T] = int(mult)
    codes[T] = code

covered = np.zeros((NH, 30, 34), dtype=bool)
for m, k in new:
    T = m & 127
    U = QT[T]
    p = k % U
    match = codes[T] == p
    if m & 128:
        a = k // U
        require(0 <= a < 30, "row index out of range")
        covered[match, a, :] = True
    else:
        b = k // U
        require(0 <= b < 34, "column index out of range")
        covered[match, :, b] = True

rem = int((~covered).sum())
print(
    "layer2: target points",
    NH * 30 * 34,
    "uncovered",
    rem,
    "new boxes",
    len(new),
    "new dirs",
    len(set(m for m, _ in new)),
    "max per dir",
    max(collections.Counter(m for m, _ in bx).values()),
)
print(
    "box counts old/new/total",
    len(old),
    len(new),
    len(bx),
    "total dirs",
    len(cnt),
)
print("sha256", EXPECTED_HASH)
require(rem == 0, f"{rem} uncovered residual points")
print("PASS exact layered enumeration: n=9 free box q=(4,6,10,12,16,22,24,30,34), r=7")
