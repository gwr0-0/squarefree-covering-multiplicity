#!/usr/bin/env python3
"""Arithmetic checks for the round-2 all-n structural bounds.

The theorem proofs and adversarial audits are in REPORT.md and evidence/.
This script checks the finite arithmetic, the exact univariate Hall optima,
the 292-box boundary example, and the polynomial counterexample.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent


def primes_first(count: int):
    out = []
    x = 2
    while len(out) < count:
        ok = True
        d = 2
        while d * d <= x:
            if x % d == 0:
                ok = False
                break
            d += 1
        if ok:
            out.append(x)
        x += 1
    return out


P = [p for p in primes_first(50) if p >= 7]
Q = [p - 4 for p in P]
assert Q[:14] == [3, 7, 9, 13, 15, 19, 25, 27, 33, 37, 39, 43, 49, 55]


def tau(q, i, n):
    return sum(q[j] - q[j - 1] == 2 for j in range(i, n))


def U(q, i, n):
    return 4 * (i - 1) + tau(q, i, n)


def O(q, n):
    return [max(0, q[i - 1] - U(q, i, n)) for i in range(1, n + 1)]


def delta(Ovec):
    p = sum(v > 0 for v in Ovec)
    return 2 if p == 1 else 1 if p == 2 else 0


expected = {
    13: ([0] * 12 + [1], 3),
    14: ([0] * 12 + [1, 3], 5),
    15: ([0] * 12 + [0, 2, 1], 4),
    16: ([0] * 12 + [0, 2, 1, 3], 6),
    17: ([0] * 12 + [0, 2, 1, 3, 3], 9),
    18: ([0] * 12 + [0, 1, 0, 2, 2, 1], 6),
    19: ([0] * 12 + [0, 1, 0, 2, 2, 1, 3], 9),
    20: ([0] * 12 + [0, 1, 0, 2, 2, 1, 3, 3], 12),
}
for n, (want, want_sum) in expected.items():
    av = O(Q[:n], n)
    assert av == want, (n, av, want)
    assert sum(av) + delta(av) == want_sum, (n, sum(av) + delta(av), want_sum)
print("residual-slack / support-propagation vectors: PASS")

# Exact univariate Hall rivals (n=13).  The optimizer uses only exact
# Fractions and a transversal-matroid greedy; no floating-point optimizer.
with tempfile.TemporaryDirectory() as td:
    save = Path(td) / "opt.json"
    cp = subprocess.run(
        [sys.executable, str(HERE / "univariate_exact_optima.py"), "--ns", "13", "--save", str(save)],
        cwd=HERE, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    assert cp.returncode == 0, cp.stdout
    text = cp.stdout
    assert "exact optimum W_I = 232349258055163/585482039517375" in text
    assert "exact optimum W_R = 975063299389447/2341928158069500" in text
print("univariate Hall exact optima: PASS")

# The 292-box support example.
cp = subprocess.run(
    [sys.executable, str(HERE / "univariate_verify_support.py"),
     str(HERE / "evidence" / "downset_cpsat_support.json")],
    cwd=HERE, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
)
assert cp.returncode == 0, cp.stdout
assert "all-used degree PASS" in cp.stdout
assert "downward closure PASS" in cp.stdout
assert "assignment loads" in cp.stdout and "PASS" in cp.stdout
assert "W>1/4 PASS" in cp.stdout
D = json.load(open(HERE / "evidence" / "boxes_avoid_allused_n13.json"))
S = json.load(open(HERE / "evidence" / "downset_cpsat_support.json"))
assert len(D["boxes"]) == 292 and len(D["q"]) == 13
q = D["q"]
boxes = [(tuple(b["dir"]), tuple(b["pattern"])) for b in D["boxes"]]
assert len(boxes) == 292
assert len(set(boxes)) == 292
assert set(tuple(x) for x in D["support"]) == set(tuple(x) for x in S["selected"])
assert Counter(len(T) for T, a in boxes) == {2: 272, 3: 20}
assert all(len(T) == len(a) for T, a in boxes)
assert all(set(T) <= set(range(1, 14)) for T, a in boxes)
# box-level all-used values
for i in range(1, 14):
    seen = {a[T.index(i)] for T, a in boxes if i in T}
    assert seen == set(range(q[i - 1])), (i, len(seen), q[i - 1])
# containment avoidance
for (T1, a1), (T2, a2) in combinations(boxes, 2):
    a = {i: v for i, v in zip(T1, a1)}
    b = {i: v for i, v in zip(T2, a2)}
    if set(a) < set(b):
        assert any(b[i] != a[i] for i in a), ("containment", (T1, a1), (T2, a2))
    if set(b) < set(a):
        assert any(a[i] != b[i] for i in b), ("containment", (T1, a1), (T2, a2))
# explicit hole
hole = tuple(D["hole"])
assert not any(all(hole[i - 1] == v for i, v in zip(T, a)) for T, a in boxes)
# H_13 (distinct coordinate-13 values hit by high-arity boxes)
H13 = {a[T.index(13)] for T, a in boxes if len(T) >= 3 and 13 in T}
assert len(H13) == 4, H13
# no low-load 2-orientation
u = [(z - 1) // 2 for z in q]
base = [0] * 13
pair_dirs = {T for T, a in boxes if len(T) == 2}
triples = sorted({T for T, a in boxes if len(T) == 3})
assert len(pair_dirs) == 68
assert len(triples) == 5
for T in pair_dirs:
    for i in T:
        base[i - 1] += 1
has_low_orientation = False
for choice in product(range(3), repeat=len(triples)):
    loads = base[:]
    for T, k in zip(triples, choice):
        pair = combinations(T, 2)
        R = list(pair)[k]
        for i in R:
            loads[i - 1] += 1
    if all(loads[i] <= u[i] for i in range(13)):
        has_low_orientation = True
        break
assert not has_low_orientation
# roof failure point: not covered by A or G
y = tuple(D.get("roof_failure", (1, 3, 2, 3, 3, 1, 2, 3, 2, 9, 9, 5)))
assert len(y) == 12
A = [(T, a) for T, a in boxes if 13 not in T]
G = []
for T, a in boxes:
    if 13 in T and len(T) >= 3:
        G.append((tuple(i for i in T if i != 13),
                  tuple(v for i, v in zip(T, a) if i != 13)))
assert not any(all(y[i - 1] == v for i, v in zip(T, a)) for T, a in A)
assert not any(all(y[i - 1] == v for i, v in zip(T, a)) for T, a in G)
# capacity = 4 * support-weight = sum over all boxes 1/Q_T
Wcap = sum(Fraction(1, prod(q[i - 1] for i in T)) for T, a in boxes)
assert Wcap == Fraction(927119145609652, 585482039517375)
assert Fraction(D["4W"]) == Wcap
print("292-box Hall-negative family (all-used, containment, hole, H13, no low-load 2-orientation, roof failure, capacity): PASS")

# Polynomial/local counterexample and residual-coupling table.
cp = subprocess.run(
    [sys.executable, str(HERE / "evidence" / "verify_polynomial_counterexample.py")],
    cwd=HERE / "evidence", text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
)
assert cp.returncode == 0, cp.stdout
assert "COUNTEREXAMPLE CHECKS PASS" in cp.stdout
cp = subprocess.run(
    [sys.executable, str(HERE / "evidence" / "residual_coupling_checks.py")],
    cwd=HERE / "evidence", text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
)
assert cp.returncode == 0, cp.stdout
assert "ALL CHECKS PASS" in cp.stdout
print("polynomial counterexample and residual-coupling checks: PASS")

print("PASS all-n structural round-2 arithmetic and boundary checks")
