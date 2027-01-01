"""Exact lower certificate for the fixed three-coordinate test. Python 3.11+."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path

Q = (13, 15, 19, 25, 27, 33, 37, 39, 43, 49)
GRID = tuple(product(range(3), range(7), range(9)))
SUPPORTS = ((0,), (1,), (2,), (1, 2), (0, 2), (0, 1), (0, 1, 2))


def residual():
    groups = defaultdict(list)
    for x, y, z in GRID:
        if x == 0 and y < 4 or x == 1 and z < 4:
            continue
        if y == 4 and (4 <= z < 8 or x == 0 and z < 4):
            continue
        groups[x, (0 if y < 4 else 4 if y == 4 else 5), (0 if z < 4 else 4 if z < 8 else 8)].append((x, y, z))
    if len(groups) != 17 or sum(map(len, groups.values())) != 109:
        raise ValueError("prefix")
    return groups


def matches(row, u):
    k = hits = 0
    for subset in SUPPORTS:
        pat = row[k:k+len(subset)]
        k += len(subset)
        if any(a not in range((3, 7, 9)[i]) for i, a in zip(subset, pat, strict=True)):
            raise ValueError("pattern")
        hits += pat == tuple(u[i] for i in subset)
    return hits


def costs(hist):
    # numerator of the averaged stage loss before dividing by q-theta
    return {t: tuple(sum(v * max(0, 4*(a+((1 << k)-1)*(1+b))-t)
                         for (a, b), v in hist.items())
                     for k in range(len(Q))) for t in {t for row in OPTIONS for t in row}}


OPTIONS = [sorted(set(range(0, q, 4)) | {q-1}) for q in Q]


def minimum(hist):
    cost = costs(hist)
    best_num, best_den, leaves = 0, 0, 0

    def visit(j, low, counts, value, den):
        nonlocal best_num, best_den, leaves
        for t in OPTIONS[j]:
            if t < low:
                continue
            d = Q[j]-t
            new = value*d + sum(a*b for a, b in zip(counts, cost[t]))
            if j+1 == len(Q):
                leaves += 1
                if not best_den or new*best_den < best_num*den*d:
                    best_num, best_den = new, den*d
            else:
                updated = tuple((d-1)*a+b for a, b in zip(counts+(0,), (0,)+counts))
                visit(j+1, t, updated, new, den*d)

    visit(0, 0, (1,), 0, 1)
    if leaves != 326876:
        raise ValueError(leaves)
    return Fraction(best_num, best_den*sum(hist.values()))


def verify():
    groups = residual()
    lines = Path(__file__).with_name("pairs.txt").read_text(encoding="ascii").splitlines()
    rows = [tuple(map(int, line.split())) for line in lines]
    if len(rows) != 17 or any(len(r) != 25 or r[0] <= 0 for r in rows):
        raise ValueError("mixture")
    total = sum(r[0] for r in rows)
    bounds = []
    for key, orbit in sorted(groups.items()):
        hist = Counter()
        for row in rows:
            for u in orbit:
                hist[matches(row[1:13], u), matches(row[13:], u)] += row[0]
        if sum(hist.values()) != total*len(orbit):
            raise ValueError("mass")
        bound = minimum(hist)
        print(key, len(orbit), bound)
        bounds.append(bound)
    if min(bounds) <= Fraction(10039, 10000):
        raise ValueError(min(bounds))
    print("PASS n>=13: 17 orbits x 326876 schedules, minimum", min(bounds))


if __name__ == "__main__":
    verify()
