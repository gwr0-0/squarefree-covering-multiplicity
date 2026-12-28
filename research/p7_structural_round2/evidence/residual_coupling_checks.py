#!/usr/bin/env python3
"""Exact checks for pair-matrix coupling, support propagation, and the
coordinate-1 residual-union capacity obstruction.

Only the Python standard library is used.  The script is path-relative:
run from anywhere with python3 .work/theory_residual_coupling/coupling_checks.py
The repository root is inferred from this file's location.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def primes_first(count):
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


P = [p for p in primes_first(400) if p >= 7]
Q = [p - 4 for p in P]
assert Q[:14] == [3, 7, 9, 13, 15, 19, 25, 27, 33, 37, 39, 43, 49, 55]


def tau(q, i, n):
    """Twin gaps q[j]-q[j-1]=2 for j=i..n-1, i is 1-based."""
    return sum(q[j] - q[j - 1] == 2 for j in range(i, n))


def U(q, i, n):
    return 4 * (i - 1) + tau(q, i, n)


def Ovec(q, n):
    return [max(0, q[i - 1] - U(q, i, n)) for i in range(1, n + 1)]


def support_delta(O):
    p = sum(v > 0 for v in O)
    if p == 1:
        return 2
    if p == 2:
        return 1
    return 0


# ---------------------------------------------------------------- tables
print("=== residual lower vectors and support-coupling bounds ===")
tables = {}
for n in (13, 14, 15, 16, 17, 18, 19, 20):
    q = Q[:n]
    O = Ovec(q, n)
    d = support_delta(O)
    tables[n] = (O, d)
    pos = [(i + 1, v) for i, v in enumerate(O) if v]
    print("n=%2d  sumO=%2d |P|=%d delta=%d  bound=%2d  P=%s"
          % (n, sum(O), len(pos), d, sum(O) + d, pos))
assert tables[13][0][-1] == 1 and sum(tables[13][0]) == 1 and tables[13][1] == 2
assert sum(tables[14][0]) == 4 and tables[14][1] == 1
assert sum(tables[15][0]) == 3 and tables[15][1] == 1
assert tables[16][1] == 0 and tables[17][1] == 0
assert sum(tables[13][0]) + tables[13][1] == 3
assert sum(tables[14][0]) + tables[14][1] == 5
assert sum(tables[15][0]) + tables[15][1] == 4

# The support-coupling bound is attained already by the residual profile
# N_i=q_i-H_i for the following H vectors (abstract support boxes only).
profiles = {
    13: {1: 1, 2: 1, 13: 1},          # one direction {1,2,13}
    14: {1: 1, 13: 1, 14: 3},        # three boxes in direction {1,13,14}
    15: {1: 1, 14: 2, 15: 1},        # two boxes in direction {1,14,15}
}
for n, Hpos in profiles.items():
    q = Q[:n]
    O = Ovec(q, n)
    H = [Hpos.get(i, 0) for i in range(1, n + 1)]
    assert all(H[i - 1] >= O[i - 1] for i in range(1, n + 1))
    N = [q[i - 1] - H[i - 1] for i in range(1, n + 1)]
    for i in range(1, n + 1):
        assert N[i - 1] <= min(q[i - 1], U(q, i, n))
    assert sum(H) == sum(O) + support_delta(O), (n, H)
    assert sum(H) == sum(O) + support_delta(O)
    print("relaxation profile n=%d: H=%s, N_i<=min(q_i,U_i): PASS"
          % (n, [(i, v) for i, v in Hpos.items()]))

# For n=16..120 the positive set has at least three coordinates.
for n in range(16, 121):
    q = Q[:n]
    assert support_delta(Ovec(q, n)) == 0

# ------------------------------------------------- pair-threshold rule
print("\n=== pair threshold rule and exact decomposition of U_i ===")
for n in (13, 14, 15, 20, 40):
    q = Q[:n]
    for i in range(1, n + 1):
        # U_i = 4 for each earlier coordinate + 1 for each later twin upper end.
        s = 4 * (i - 1)
        for j in range(i + 1, n + 1):
            if q[j - 1] - q[j - 2] == 2:
                s += 1
        assert s == U(q, i, n), (n, i, s, U(q, i, n))
# For every pair i<j: at the earlier endpoint i, the threshold is
# q_j-q_{j-1}+1; at the later endpoint j, it is 1.
for n in (13, 14, 15):
    q = Q[:n]
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            gap = q[j - 1] - q[j - 2]
            assert gap >= 2 and gap % 2 == 0
            threshold_at_i = gap + 1
            threshold_at_j = 1
            assert threshold_at_i == 3 if gap == 2 else threshold_at_i >= 5
            assert threshold_at_j == 1
print("pair decomposition and threshold rule: PASS")

# ------------------------------------------- pair bipartite graph types
print("\n=== per-pair bipartite coupling (exhaustive over <=4 edges) ===")
cells = [(r, c) for r in range(4) for c in range(4)]
max_r3s = 0
max_s = 0
max_s_r30 = 0
has_r3_1_s4 = False
max_r3 = 0
for e in range(5):
    for E in combinations(cells, e):
        rows = [0] * 4
        cols = set()
        for r, c in E:
            rows[r] += 1
            cols.add(c)
        r3 = sum(x >= 3 for x in rows)
        s = len(cols)
        assert r3 <= 1 and s <= 4 and r3 + s <= 5
        max_r3s = max(max_r3s, r3 + s)
        max_s = max(max_s, s)
        max_r3 = max(max_r3, r3)
        if r3 == 0:
            max_s_r30 = max(max_s_r30, s)
        if r3 == 1 and s == 4:
            has_r3_1_s4 = True
assert max_r3s == 5 and max_s == 4 and max_r3 == 1
assert max_s_r30 == 4 and has_r3_1_s4
print("max r3 =", max_r3, " max s =", max_s)
print("max (r3+s) =", max_r3s, "; r3=1,s=4 exists:", has_r3_1_s4)

# Explicit type witnesses: edges (row0,c0),(row0,c1),(row0,c2),(row1,c3).
explicit = [(0, 0), (0, 1), (0, 2), (1, 3)]
rows = [0] * 4
cols = set()
for r, c in explicit:
    rows[r] += 1
    cols.add(c)
assert sum(x >= 3 for x in rows) == 1 and len(cols) == 4
print("twin pair type (r3=1,s=4):", explicit)

# ------------------------ simultaneous realizability of the U_i vector
def slot_values(qi, Ui, groups):
    """Assign slot values 0..qi-1 cyclically so that each group of four
    gets four distinct residues and the union has size min(qi,Ui)."""
    vals = []
    for k in range(Ui):
        vals.append(k % qi)
    for grp in groups:
        if len(grp) == 4:
            got = [vals[k] for k in grp]
            assert len(set(got)) == 4, (qi, Ui, grp, got)
    assert len(set(vals)) == min(qi, Ui), (qi, Ui, len(set(vals)))
    return vals


for n in (13, 14, 15):
    q = Q[:n]
    for i in range(1, n + 1):
        qi = q[i - 1]
        Ui = U(q, i, n)
        groups = []
        k = 0
        for j in range(1, i):
            groups.append(list(range(k, k + 4)))
            k += 4
        for j in range(i + 1, n + 1):
            if q[j - 1] - q[j - 2] == 2:
                groups.append([k])
                k += 1
        assert k == Ui
        slot_values(qi, Ui, groups)
print("slot realizations of min(q_i,U_i) for n=13,14,15: PASS")

# Build explicit pair graphs realizing those strong-slot sets with full
# later-endpoint credit s_ij=4.  This is an abstract pair-family relaxation,
# not a cover.
def build_pair_realization(n):
    q = Q[:n]
    slot_vals = {}
    for i in range(1, n + 1):
        qi = q[i - 1]
        groups = []
        k = 0
        for j in range(1, i):
            groups.append((("earlier", j), list(range(k, k + 4))))
            k += 4
        for j in range(i + 1, n + 1):
            if q[j - 1] - q[j - 2] == 2:
                groups.append((("twin", j), [k]))
                k += 1
        assert k == U(q, i, n)
        vals = slot_values(qi, k, [grp for _, grp in groups])
        slot_vals[i] = {label: [vals[t] for t in grp] for label, grp in groups}
    strong = [set() for _ in range(n)]
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            cols = slot_vals[j][("earlier", i)]
            assert len(set(cols)) == 4
            twin = (q[j - 1] - q[j - 2] == 2)
            if twin:
                a = slot_vals[i][("twin", j)][0]
                aprime = (a + 1) % q[i - 1]
                edges = [(a, cols[0]), (a, cols[1]), (a, cols[2]),
                         (aprime, cols[3])]
                strong[i - 1].add(a)
            else:
                if q[i - 1] >= 4:
                    rr = [0, 1, 2, 3]
                else:
                    rr = [0, 1, 2, 0]
                edges = [(rr[t], cols[t]) for t in range(4)]
            # every later endpoint column is a strong credit
            strong[j - 1].update(cols)
            # verify the four-edge graph and its endpoint counts
            rows = [0] * (q[i - 1])
            colset = set()
            for r, c in edges:
                rows[r] += 1
                colset.add(c)
            assert sum(rows) == len(edges) == 4
            assert len(colset) == 4
            assert sum(x >= 3 for x in rows) == (1 if twin else 0)
    for i in range(1, n + 1):
        target = min(q[i - 1], U(q, i, n))
        assert len(strong[i - 1]) == target, (n, i, len(strong[i - 1]), target)
    return strong


for n in (13, 14, 15, 20, 30):
    build_pair_realization(n)
print("explicit pair-graph realizations of the full strong-slot vector: PASS (n=13,14,15,20,30)")

# ------------------------------------------ capacity of the tail boxes
def cap(qs):
    """4 sum_{|T|>=2} 1/prod(q_i, i in T)."""
    p = F(1)
    s = F(0)
    for x in qs:
        p *= F(x + 1, x)
        s += F(1, x)
    return 4 * (p - 1 - s)


print("\n=== all-direction tail capacities C_i (n=13,14,15) ===")
for n in (13, 14, 15):
    q = Q[:n]
    below = []
    for i in range(n):
        tail = [q[k] for k in range(n) if k != i]
        Ci = cap(tail)
        if Ci < 1:
            below.append((i + 1, Ci))
    print("n=%d, C_i<1 at:" % n, [(i, str(c), float(c)) for i, c in below])
    if n == 13:
        assert len(below) == 1 and below[0][0] == 1
        assert below[0][1] == F(30951598436548, 34742890257075)
    if n == 14:
        assert len(below) == 1 and below[0][0] == 1
        assert below[0][1] == F(33166503453488, 34742890257075)
    if n == 15:
        assert below == []

# ----------------------------------------- explicit local configurations
# For coordinate 1, take all three slices non-overloaded.  For every pair
# {1,j} keep s_j=4 (four distinct columns), so the residual-credit capacities
# U_j are unchanged.  Row degree triples are indexed by the three 1-values.
rowdeg13 = {
    2: (4, 0, 0), 3: (0, 0, 4), 4: (0, 4, 0), 5: (0, 4, 0),
    6: (0, 0, 4), 7: (0, 0, 4), 8: (0, 4, 0), 9: (0, 4, 0),
    10: (4, 0, 0), 11: (4, 0, 0), 12: (0, 4, 0), 13: (0, 0, 4),
}


def union_volume(rowdeg, n):
    """Union of three residual boxes R_a, with distinct columns per pair
    (s=4).  Exact inclusion-exclusion over the three slices."""
    prod = [F(1)] * 7
    for j, c in rowdeg.items():
        if j > n:
            continue
        qj = Q[j - 1]
        fs = [
            F(1) - F(c[0], qj),
            F(1) - F(c[1], qj),
            F(1) - F(c[2], qj),
            F(1) - F(c[0] + c[1], qj),
            F(1) - F(c[0] + c[2], qj),
            F(1) - F(c[1] + c[2], qj),
            F(1) - F(4, qj),
        ]
        for k in range(7):
            prod[k] *= fs[k]
    return prod[0] + prod[1] + prod[2] - prod[3] - prod[4] - prod[5] + prod[6]


print("\n=== local L_1=0 configurations at n=13,14 ===")
for n in (13, 14):
    rd = {j: v for j, v in rowdeg13.items() if j <= n}
    if n == 14:
        rd[14] = (0, 0, 4)
    # pair budgets: each row-degree triple sums to four edges, s=4
    for j, c in rd.items():
        assert sum(c) == 4 and all(0 <= x <= 4 for x in c)
    # residual witnesses at twin upper ends j = 3,5,8,11
    twin_ends = [3, 5, 8, 11]
    for a in range(3):
        assert any(rd[j][a] >= 3 for j in twin_ends if j in rd)
    v = union_volume(rd, n)
    C1 = cap(Q[1:n])  # actual tail sizes q_2,...,q_n
    print("n=%d union volume = %s = %.12f" % (n, v, float(v)))
    print("      C_1          = %s = %.12f" % (C1, float(C1)))
    print("      union < C_1:", v < C1)
    assert v < C1
    if n == 13:
        assert v == F(88527211, 123787755)
    if n == 14:
        assert v == F(959374553, 1361665305)
    # pair-only tail capacity, a weaker subfamily bound
    tail = [Q[k] for k in range(1, n)]
    paircap = 4 * sum(F(1, a * b) for a, b in combinations(tail, 2))
    print("      pair-only capacity =", paircap, "=", float(paircap), "> union:", paircap > v)
    if n == 13:
        assert paircap == F(39963332161112, 53225639956125)
    if n == 14:
        assert paircap == F(5141822604533768, 6440302434691125)
    assert paircap > v

# ------------------------------------------------------ witness calibration
print("\n=== calibration against known witnesses ===")
# p=5, r=3, n=8: free sizes q=p-3.
ps5 = [5, 7, 11, 13, 17, 19, 23, 29]
qs5 = [p - 3 for p in ps5]
D = json.load(open(ROOT / "artifacts/lns8/best_family8.json"))
high5 = [set() for _ in range(8)]
for mask, _mod, pats in D:
    dirs = [i for i in range(8) if (mask >> i) & 1]
    if len(dirs) >= 3:
        for z in pats:
            for i in dirs:
                high5[i].add(z % ps5[i])
L5 = [len(s) for s in high5]
print("p=5,r=3,n=8: q=", qs5, " high-arity L=", L5, " sum=", sum(L5))
assert L5 == [2, 4, 8, 10, 14, 16, 20, 23]
# generalized residual lower vector for r=3.
def general_O(sizes, r):
    n = len(sizes)
    out = []
    for i in range(1, n + 1):
        Ui = r * (i - 1) + sum(r // (sizes[j] - sizes[j - 1] + 1)
                                 for j in range(i, n))
        out.append(max(0, sizes[i - 1] - Ui))
    return out
O5 = general_O(qs5, 3)
print("  generalized residual O=", O5, " sum=", sum(O5),
      " |P|=", sum(v > 0 for v in O5), " delta=", support_delta(O5))
assert sum(O5) == 9 and support_delta(O5) == 0
assert sum(L5) >= sum(O5) + support_delta(O5)

# p=7, r=5, n=5: free sizes q=p-5.
qs7 = [2, 6, 8, 12, 14]
sel = {}
for line in open(ROOT / "artifacts/p7r5n5/best_p7r5_n5_84.init"):
    a = list(map(int, line.split()))
    if a:
        sel[a[0]] = a[1:]
high7 = [set() for _ in range(5)]
for mask, bs in sel.items():
    dirs = [i for i in range(5) if (mask >> i) & 1]
    if len(dirs) >= 3:
        for b in bs:
            if b < 0:
                continue
            x = b
            for i in dirs:
                high7[i].add(x % qs7[i])
                x //= qs7[i]
L7 = [len(s) for s in high7]
print("p=7,r=5,n=5: q=", qs7, " high-arity L=", L7, " sum=", sum(L7))
assert L7 == [2, 5, 8, 7, 12]
O7 = general_O(qs7, 5)
print("  generalized residual O=", O7, " sum=", sum(O7))
assert sum(O7) == 0
assert sum(L7) >= sum(O7)

print("\nALL CHECKS PASS")
