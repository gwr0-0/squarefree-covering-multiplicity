#!/usr/bin/env python3
"""Exact weighted-prefix obstruction for B_11(7). Python 3.11+, standard library."""

from fractions import Fraction
from itertools import product
from math import prod

GRID = tuple(product(range(3), range(7), range(9)))
Q = (13, 15, 19, 25, 27, 33, 37, 39)
K = (1, 1, 1, 2, 2, 2, 2, 3)
DEN = tuple(q - 4 * (2**k - 1) for q, k in zip(Q, K, strict=True))
D = prod(DEN)


def coefficients(kinks, denominators):
    """Sum over all preceding tail bit strings, stage by stage."""
    a = b = c = h = Fraction(0)
    for j, (k, d_j) in enumerate(zip(kinks, denominators, strict=True)):
        t = 2**k
        probability = Fraction(0)
        for bits in product((0, 1), repeat=j):
            m = 2**sum(bits)
            p = Fraction(prod(1 if bit else d - 1 for bit, d in zip(bits, denominators)),
                         prod(denominators[:j]))
            probability += p
            factor = 4 * p / d_j
            h += factor * max(m - t, 0)
            if m >= t:
                a += factor * m
            elif 2 * m == t:
                b += factor * m
            elif 4 * m == t:
                c += factor * m
        if probability != 1:
            raise AssertionError("probabilities do not sum to one")
    return a, b, c, h


# For each x, rows index y < 4 and y >= 4. Columns index consecutive z blocks.
# The split with z=0 shared needs an additional zero on the x=2 plane.
TABLES = (
    ((4,), (((0, 0), (100, 61)), ((0, 100), (0, 97)), ((68, 87), (100, 42)))),
    ((3,), (((0, 0), (100, 77)), ((0, 100), (0, 97)), ((82, 100), (100, 42)))),
    ((3, 4), (((0, 0, 0), (100, 100, 68)), ((0, 93, 100), (0, 100, 91)),
              ((81, 0, 100), (100, 0, 41)))),
)


def weights(case):
    cuts, table = TABLES[case]
    w = {}
    for x, y, z in GRID:
        value = table[x][int(y >= 4)][sum(z >= cut for cut in cuts)]
        if case == 1 and x == 2 and z == 0:
            value = 0
        forbidden = ((x == 0 and y < 4) or (x == 1 and z < (4 if case == 0 else 3))
                     or (x == 2 and (case, z) in ((1, 0), (2, 3))))
        if not 0 <= value <= 100 or (forbidden and value):
            raise AssertionError((case, x, y, z, value))
        w[x, y, z] = value
    return w


def statistics(w):
    def peak(indices):
        sums = {}
        for point, weight in w.items():
            key = tuple(point[i] for i in indices)
            sums[key] = sums.get(key, 0) + weight
        return max(sums.values())

    planes = [peak([i]) for i in range(3)]
    lines = [peak([j for j in range(3) if j != i]) for i in range(3)]
    excess = max(sum(weight * max(0, sum(a == b for a, b in zip(point, center)) - 1)
                     for point, weight in w.items()) for center in GRID)
    return sum(w.values()), planes, lines, excess, max(w.values())


def main():
    a, b, c, h = (v * D for v in coefficients(K, DEN))
    if (D, a, b, c, h) != (1672295625, 652763096, 2641729924, 1463333760, 33853384):
        raise AssertionError("tail coefficients")
    print(f"D={D} A={a} B={b} C={c} H={h}")

    def gap(mass, planes, lines, excess, peak):
        return ((D - h) * mass - a * planes - (a + b) * (lines + peak)
                - b * excess - 4 * c * peak)

    # e is at least the xy/xz intersection count. The lower bound is
    # increasing in e since D-H>A. Sort only by a common permutation of x.
    if not D - h > a > 0:
        raise AssertionError("monotonicity")
    degrees = [u for u in product(range(5), repeat=3) if sum(u) == 4]
    exceptions = set()
    positive = []
    for r, s in product(degrees, repeat=2):
        pairs = list(zip(r, s))
        e0 = sum(i * j for i, j in pairs)
        t = min(9 * i + 7 * j - i * j for i, j in pairs)
        margin = gap(109 + e0, 99 - max(0, t - e0), 19, 18, 1)
        if margin <= 0:
            exceptions.add(tuple(sorted(pairs)))
        else:
            positive.append(margin)
    if len(positive) != 213 or exceptions != {
        ((0, 0), (0, 4), (4, 0)), ((0, 1), (0, 3), (4, 0))
    }:
        raise AssertionError(exceptions)
    print(f"uniform cases={len(positive)}/225 min gap={min(positive)}")
    for case, expected in enumerate((130307409844, 601553709176, 769574496724)):
        total, planes, lines, excess, peak = statistics(weights(case))
        mass = total - 4 * (lines[0] + peak)
        margin = gap(mass, sum(planes), sum(lines), excess, peak)
        if margin != expected or margin <= 0:
            raise AssertionError((case, margin))
        print(f"case={case} W={total} P={planes} L={lines} E={excess} M={peak} gap={margin}")
    # Limitation recorded in RETRACTIONS.md. This tests just one extension.
    a12, b12, c12, h12 = coefficients(K + (3,), DEN + (43 - 4 * (2**3 - 1),))
    total, planes, lines, excess, peak = statistics(weights(0))
    direct = ((1 - h12) * (total - 4 * (lines[0] + peak)) - a12 * sum(planes)
              - (a12 + b12) * (sum(lines) + peak) - b12 * excess - 4 * c12 * peak)
    if direct != Fraction(-3537712424548, 5016886875):
        raise AssertionError(direct)
    print(f"n=12 direct extension case 0 gap/D={direct}")
    print("PASS weighted prefix p=7 r=4 n=11")


if __name__ == "__main__":
    main()
