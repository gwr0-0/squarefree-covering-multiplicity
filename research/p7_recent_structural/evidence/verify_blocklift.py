#!/usr/bin/env python3
"""Exact checks for the paired-block lifting obstruction.

Only Python standard library. Path-relative archive copy: run from the
repository root:
    python3 research/p7_recent_structural/evidence/verify_blocklift.py

Contents
1. q_i = p_i - 4 arithmetic: L_i=(q_i-1)/2 >= i for the first 200 coordinates.
2. The 1-box-per-pair cover of [2]^4 and its 2x2 block lift to [4]^4.
3. Random block-lifted 4-admissible families on the actual q-vector; the
   greedy construction in the proof yields an actual uncovered point.  Every
   point is rechecked against every actual box.
"""
import itertools
import random

# first 210 primes >= 7; enough for the arithmetic checks and n=21.
def primes_upto(m):
    sieve = bytearray(b"\x01") * (m + 1)
    sieve[0:2] = b"\x00\x00"
    for j in range(2, int(m ** 0.5) + 1):
        if sieve[j]:
            sieve[j * j:: j] = bytearray(len(sieve[j * j:: j]))
    return [j for j in range(2, m + 1) if sieve[j]]

P = [x for x in primes_upto(2200) if x >= 7][:200]
Q = [p - 4 for p in P]

# ---------------------------------------------------------------- part 1
print("part 1: q_i = p_i - 4 arithmetic")
assert len(Q) >= 100
bad = [(i + 1, P[i], Q[i]) for i in range(len(Q)) if (Q[i] - 1) // 2 < i + 1]
assert not bad, bad[:5]
for i in (0, 1, 2, 3, 4, 11, 12, 13, 20, 36, 37, 99, 199):
    print(f"  i={i+1:>3} p_i={P[i]:>4} q_i={Q[i]:>4} (q_i-1)/2={(Q[i]-1)//2:>3} >= i={i+1}")
print("  PASS: (q_i-1)/2 >= i for all i<=200; hence > i-1.")

# ---------------------------------------------------------------- part 2
# 2-CNF / pair cover of [2]^4 with exactly one box per pair direction.
# A box on pair (i,j) fixes the pair to the tuple in GADGET.
GADGET = {
    (0, 1): (0, 0),
    (0, 2): (0, 0),
    (0, 3): (1, 0),
    (1, 2): (1, 1),
    (1, 3): (0, 1),
    (2, 3): (0, 1),
}
pairs = list(itertools.combinations(range(4), 2))
assert set(pairs) == set(GADGET)


def covers(point, boxes):
    """boxes: list of (direction tuple, pattern tuple), actual boxes."""
    for dirn, pat in boxes:
        if all(point[i] == pat[k] for k, i in enumerate(dirn)):
            return True
    return False


# boxes of [2]^4 with one box per pair
b2 = [(pr, GADGET[pr]) for pr in pairs]
miss2 = [x for x in itertools.product((0, 1), repeat=4) if not covers(x, b2)]
print("\npart 2a: one-box-per-pair cover of [2]^4")
print("  24-point binary gadget, boxes=6, uncovered=", len(miss2))
assert not miss2

# lift each binary value to a 2-element block {2a,2a+1} -> [4]^4
b4 = []
for (i, j), (a, c) in GADGET.items():
    for u in (2 * a, 2 * a + 1):
        for v in (2 * c, 2 * c + 1):
            b4.append(((i, j), (u, v)))
assert len(b4) == 24
dir_count = {}
for d, _ in b4:
    dir_count[d] = dir_count.get(d, 0) + 1
assert max(dir_count.values()) == 4 and len(dir_count) == 6
miss4 = [x for x in itertools.product(range(4), repeat=4) if not covers(x, b4)]
print("  block lift to [4]^4: boxes=", len(b4), "per-pair max=", max(dir_count.values()),
      "uncovered=", len(miss4))
assert not miss4
print("  PASS: [4]^4 is covered (max multiplicity 4).")
print("  This is exactly the q=4 boundary where L_i=2 is not > i-1 at i=3.")

# ---------------------------------------------------------------- part 3
# Generic paired blocks for the actual q_i:
# blocks of coordinate i: {2r,2r+1} for r=0..L_i-1, and singleton {q_i-1}.
def block_of(q, value):
    """return (block_id, block_size, frozenset of values) for the chosen partition"""
    if value == q - 1:
        return (q // 2, 1, frozenset([q - 1]))
    r = value // 2
    return (r, 2, frozenset([2 * r, 2 * r + 1]))


def pattern_weight(qs, dirn, patterns):
    """patterns: list of tuples of values; weight = number of actual boxes
    after expanding to the block product.  Returns total actual boxes."""
    # For general blocks (size 1 or 2) the lift cost of a *block pattern* is
    # product of block sizes.  Here random patterns are generated directly as
    # block-index patterns; reconstruct their sizes from one representative.
    total = 0
    for pat in patterns:
        w = 1
        for k, i in enumerate(dirn):
            bid = pat[k]
            w *= 2 if bid < (qs[i] - 1) // 2 else 1
        total += w
    return total


# Generate random block-lifted families on n=13 coordinates with cap <= 4
# per direction.  Each direction sees a random set of block patterns whose
# total lift weight is <=4.  We allow all direction sizes, but weight <=4
# forces at least |S|-2 coordinates to use singleton blocks.
def random_family(qs, rng, n_iter=4000, p_dir=0.25, max_dir_len=6,
                  max_two_blocks=2):
    n = len(qs)
    # L_i number of size-2 blocks; singleton block id is L_i
    L = [(q - 1) // 2 for q in qs]
    fam = {}
    for _ in range(n_iter):
        if rng.random() > p_dir:
            continue
        k = rng.randint(2, min(max_dir_len, n))
        dirn = tuple(sorted(rng.sample(range(n), k)))
        budget = 4
        pats = []
        for _try in range(10):
            if budget <= 0:
                break
            # choose at most two coordinates to use a size-2 block; the rest
            # use the singleton block.  Weight is 2**(number of size-2 blocks).
            t = rng.randint(0, min(max_two_blocks, k))
            big = set(rng.sample(range(k), t))
            pat = tuple(
                rng.randrange(L[dirn[pos]]) if pos in big else L[dirn[pos]]
                for pos in range(k)
            )
            w = 2 ** t
            if w <= budget and pat not in pats:
                pats.append(pat)
                budget -= w
        if pats:
            fam[dirn] = pats
    return fam


def greedy_point(fam, qs):
    """Proof algorithm: choose a size-2 block at each coordinate avoiding pair
    patterns consistent with the chosen blocks of earlier coordinates."""
    n = len(qs)
    x = [None] * n
    chosen_block = [None] * n  # block ids
    for k in range(n):
        Lk = (qs[k] - 1) // 2
        forbidden = set()
        # only direction size 2 can be consistent with size-2 blocks at all
        # coordinates (higher arity costs >=8 > 4).
        for j in range(k):
            d = tuple(sorted((j, k)))
            if d not in fam:
                continue
            for pat in fam[d]:
                # map pattern tuple in d order to coordinates
                pos = {c: t for t, c in enumerate(d)}
                bj = pat[pos[j]]
                if bj == chosen_block[j]:
                    forbidden.add(pat[pos[k]])
        # choose the first allowed size-2 block; all blocks < q//2 are size2
        choices = [b for b in range(Lk) if b not in forbidden]
        if not choices:
            return None
        chosen_block[k] = choices[0]
        # choose a representative actual value in the block
        x[k] = 2 * choices[0]
    return tuple(x), tuple(chosen_block)


def expand_family(fam, qs):
    """Expand block patterns to actual boxes (direction, actual values)."""
    out = []
    for dirn, pats in fam.items():
        for pat in pats:
            ranges = []
            for t, i in enumerate(dirn):
                bid = pat[t]
                if bid < (qs[i] - 1) // 2:
                    ranges.append((2 * bid, 2 * bid + 1))
                else:
                    ranges.append((qs[i] - 1,))
            for vals in itertools.product(*ranges):
                out.append((dirn, vals))
    return out


print("\npart 3: random paired-block-lifted families; greedy point is a real hole")
rng = random.Random(20261228)
n = 13
qs = Q[:n]
checks = 0
for trial in range(6):
    fam = random_family(qs, rng, n_iter=400, p_dir=0.5)
    # verify cap <=4 per direction by expanding
    actual = expand_family(fam, qs)
    dc = {}
    for d, _ in actual:
        dc[d] = dc.get(d, 0) + 1
    assert max(dc.values()) <= 4, max(dc.values())
    pt = greedy_point(fam, qs)
    assert pt is not None
    x, _ = pt
    assert all(0 <= x[i] < qs[i] for i in range(n))
    assert not covers(x, actual), "greedy point unexpectedly covered"
    checks += 1
    print(f"  trial {trial}: directions={len(fam)} actual_boxes={len(actual)} "
          f"max_per_dir={max(dc.values())} greedy_point_uncovered=yes")
print(f"  PASS: {checks} random families, every greedy point rechecked as an actual hole.")

# Repeat at larger n where the arithmetic margin is larger; random directions
# touched are fewer than the full 2^n list, so restrict to first 60 directions.
print("\npart 3b: n=21 paired blocks, sparse random families")
n = 21
qs = Q[:n]
rng = random.Random(7)
for trial in range(3):
    fam = random_family(qs, rng, n_iter=300, p_dir=0.4)
    actual = expand_family(fam, qs)
    dc = {}
    for d, _ in actual:
        dc[d] = dc.get(d, 0) + 1
    assert max(dc.values()) <= 4
    x, _ = greedy_point(fam, qs)
    assert x is not None and not covers(x, actual)
    print(f"  trial {trial}: directions={len(fam)} actual_boxes={len(actual)} "
          f"max_per_dir={max(dc.values())} greedy_point_uncovered=yes")
print("  PASS")

# ---------------------------------------------------------------- part 4
# Driver counting: at a compressed coordinate k, if there are u uncompressed
# driver coordinates among the earlier coordinates and c compressed earlier
# coordinates, at most 2(2^u-1) + c*2^u size-2 blocks of k can be forbidden.
print("\npart 4: driver counting table (u = number of earlier uncompressed drivers)")
print(" k  q_k  #size2  u=0: k-1?  u=1: 2+2(k-2)  u=2: 6+4(k-3)")
for k, q in enumerate(Q[:13], start=1):
    Lk = (q - 1) // 2
    print(f"{k:>3} {q:>5} {Lk:>7}   {k-1:>5}          "
          f"{2 + 2 * max(k - 2, 0):>5}       {6 + 4 * max(k - 3, 0):>5}")
print("Only u=0 is uniformly below #size2; u=1 exceeds #size2 at k=5,6,8,11,12 "
      "and ties at k=3,4,7,9,10,13.")

# ---------------------------------------------------------------- part 5
# Exact union-bound capacity of the block-index subbox for u drivers, after
# excluding singleton directions (size-1 directions are forbidden in Q_n).
# For a driver subset D and paired subset A with |A|=a<=2, the block-pattern
# weight is 2^a, so a direction can hold at most 4/2^a expanded block patterns.
from fractions import Fraction
from itertools import combinations

qs = Q[:13]
ms = [(x - 1) // 2 for x in qs]


def block_subbox_capacity(u):
    tot = Fraction(0)
    drivers = list(range(u))
    paired = list(range(u, 13))
    for ds in range(u + 1):
        for D in combinations(drivers, ds):
            qD = 1
            for d in D:
                qD *= qs[d]
            for a in range(0, min(2, len(paired)) + 1):
                for A in combinations(paired, a):
                    if ds + a < 2:
                        continue  # singleton direction in the original Q_n
                    mden = 1
                    for i in A:
                        mden *= ms[i]
                    w = 2 ** a
                    tot += Fraction(4, w) / (qD * mden)
    return tot


print("\npart 5: exact union-bound capacity of the block-index subbox")
print("  (directions of size 1 excluded; each direction uses its full budget)")
for u in range(4):
    c = block_subbox_capacity(u)
    print(f"  u={u}: capacity = {c} = {float(c):.9f} > 1")
print("  In particular the all-paired subbox has capacity 2.308>1, yet Theorem A")
print("  proves no block-lifted cover.  The obstruction is structural, not capacity.")

# Same capacity with the single uncompressed driver placed at each coordinate d.
def block_subbox_capacity_driver1(d):
    tot = Fraction(0)
    paired = [i for i in range(13) if i != d]
    for ds in range(2):
        for D in combinations([d], ds):
            qD = qs[d] if D else 1
            for a in range(0, min(2, len(paired)) + 1):
                for A in combinations(paired, a):
                    if ds + a < 2:
                        continue
                    mden = 1
                    for i in A:
                        mden *= ms[i]
                    tot += Fraction(4, 2 ** a) / (qD * mden)
    return tot


drv_caps = [(d + 1, block_subbox_capacity_driver1(d)) for d in range(13)]
lo = min(drv_caps, key=lambda x: x[1])
hi = max(drv_caps, key=lambda x: x[1])
print("  u=1 driver position scan (n=13):")
print(f"    minimum at d={lo[0]}: {lo[1]} = {float(lo[1]):.9f}")
print(f"    maximum at d={hi[0]}: {hi[1]} = {float(hi[1]):.9f}")
assert all(c > 1 for _, c in drv_caps)
print("  Every driver placement still has capacity > 1.")

# ---------------------------------------------------------------- part 6
# Explicit tightness examples for u=1 (driver coordinate 1, paired coords 2..).
# A pattern below is a tuple of block ids, in the listed direction order.
# We check: (i) each direction's lifted weight <=4, (ii) every size-2 block of
# coordinate 5 is matched by one of the patterns for some chosen early blocks.
print("\npart 6: explicit u=1 tightness examples (greedy cannot be extended)")

# driver coordinate 1 chosen at value 0; coords 2,3,4 in size-2 block 0.
x1 = 0
early_blocks = {2: 0, 3: 0, 4: 0}
# direction -> list of block patterns (block ids in direction order)
ex1 = {
    (1, 5): [(x1, 0), (x1, 1)],
    (2, 5): [(early_blocks[2], 2)],
    (1, 2, 5): [(x1, early_blocks[2], 3)],
    (3, 5): [(early_blocks[3], 4)],
    (1, 3, 5): [(x1, early_blocks[3], 5)],
    (4, 5): [(early_blocks[4], 6)],
}


def pattern_lift_weight(direction, pattern):
    # paired coordinates have size-2 blocks; the driver has singleton blocks.
    # all coordinates in these examples other than the driver are paired.
    return 2 ** len(direction)  # since every listed coordinate except 1 is paired
    # note: below we use an explicit driver test to avoid hard-coding 1.


def lift_weight(direction, pattern, driver_set={1}):
    w = 1
    for c in direction:
        if c not in driver_set:
            w *= 2
    return w


for direction, pats in ex1.items():
    total = sum(lift_weight(direction, p) for p in pats)
    assert total <= 4, (direction, total)
    print(f"  direction {direction}: {len(pats)} patterns, lifted weight {total}")
# Every size-2 block of coordinate 5 (m_5=7) is matched.
matched = set()
for direction, pats in ex1.items():
    pos5 = direction.index(5)
    for p in pats:
        # check compatibility with chosen driver/early blocks
        ok = True
        for t, c in enumerate(direction):
            if c == 5:
                continue
            chosen = x1 if c == 1 else early_blocks[c]
            if p[t] != chosen:
                ok = False
        if ok:
            matched.add(p[pos5])
assert matched == set(range(7)), matched
print("  matched size-2 blocks of coordinate 5:", sorted(matched), "(all 7)")

# Example 2: driver coordinate 1 placed last, after paired coords 2..13 have
# chosen size-2 blocks (all chosen block id 0).  Block its three values.
x_blocks = {i: 0 for i in range(2, 14)}
ex2 = {
    (1, 2): [(0, x_blocks[2]), (1, x_blocks[2])],
    (1, 3): [(2, x_blocks[3])],
}
for direction, pats in ex2.items():
    total = sum(lift_weight(direction, p) for p in pats)
    assert total <= 4, (direction, total)
    print(f"  driver-last direction {direction}: {len(pats)} patterns, lifted weight {total}")
forbidden_driver = set()
for direction, pats in ex2.items():
    for p in pats:
        forbidden_driver.add(p[0])
assert forbidden_driver == {0, 1, 2}, forbidden_driver
print("  driver values blocked at last-coordinate step:", sorted(forbidden_driver), "(all 3)")

# Driver-placement table for n=13, processing in increasing coordinate order.
# At the driver step with u=1, all earlier coords are paired; a driver value
# is matched by directions {d} U S' with 1<=|S'|<=2 only, so at most
# 2(d-1)+C(d-1,2) values can be forbidden.  If the driver is at coordinate d,
# paired coordinates k>d use (B)=2k-2.
print("  driver position table (n=13):")
Q13 = Q[:13]
M13 = [(q - 1) // 2 for q in Q13]
for d in range(1, 14):
    later_bad = [k for k in range(d + 1, 14) if 2 * k - 2 >= M13[k - 1]]
    driver_bound = 2 * (d - 1) + (d - 1) * (d - 2) // 2
    print(f"    d={d:>2} q_d={Q13[d-1]:>2} driver-step bound={driver_bound:>3} "
          f"paired k>d with (B)>=m_k: {later_bad}")
print("  Every placement has either a paired step where (B)>=m_k or a driver step")
print("  whose bound exceeds q_d (or both).  These are counting obstructions only,")
print("  not cover exclusions; the explicit ex1/ex2 show the counts are realisable.")
print("ALL CHECKS PASS")
