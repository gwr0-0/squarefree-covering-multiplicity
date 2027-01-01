"""One placement-independent weight on the final S6d prefix. Python 3.11+, NumPy."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod

import numpy as np

from check13 import Q, SUPPORTS, residual

WEIGHTS = (146405, 146405, 85215, 12617, 130597, 130597, 0, 81383, 81383,
           96560, 80248, 64441, 145402, 64441, 47104, 44247, 43038)
THETA = (4, 4, 4, 12, 12, 12, 12, 28, 28)


def coefficients():
    d = [q-t for q, t in zip(Q[:-1], THETA, strict=True)]
    rays = Counter()
    constant = 0
    for j, t in enumerate(THETA):
        by_subset = [[0]*8 for _ in range(1 << j)]
        for bits in range(1 << j):
            m = 1 << bits.bit_count()
            scale = prod(d[j+1:])*prod(d[i]-1 for i in range(j) if not (bits >> i & 1))
            # m divides 256, the maximum number of subsets at any stage.
            scores = [scale*(256//m)*max(0, 4*(m*(1+a)-1)-t) for a in range(8)]
            s = bits
            while True:
                for a in range(8):
                    by_subset[s][a] += scores[a]
                if not s:
                    break
                s = (s-1) & bits
        for row in by_subset:
            constant += row[0]
            diff = tuple(v-row[0] for v in row)
            g = gcd(*diff)
            if g:
                rays[tuple(v//g for v in diff)] += g
    return 256*prod(d), constant, rays


def verify():
    groups = residual()
    points = []
    weights = []
    for key, w in zip(sorted(groups), WEIGHTS, strict=True):
        points.extend(groups[key])
        weights.extend([w]*len(groups[key]))
    w = np.array(weights, dtype=np.int64)
    u = np.array(points)
    # After concentration, each prefix coordinate uses three representatives.
    reps = ((0, 1, 2), (0, 4, 5), (0, 4, 8))
    n = np.zeros((1, len(points)), dtype=np.int8)
    for subset in SUPPORTS[:-1]:
        opts = np.array(list(product(*(reps[i] for i in subset))))
        hits = (u[None, :, subset] == opts[:, None, :]).all(axis=2)
        n = (n[:, None, :]+hits[None, :, :]).reshape(-1, len(points))
    if n.shape != (19683, 109) or min(weights) < 0 or not sum(weights):
        raise ValueError("enumeration")
    den, constant, rays = coefficients()
    mass = sum(weights)
    bound = constant*mass
    for row, scale in rays.items():
        if not all(0 <= a <= b for a, b in zip(row, row[1:])) or max(row)*mass >= 2**63:
            raise ValueError("arithmetic bound")
        scores = np.array(row, dtype=np.int64)
        # The seventh pattern may be any one residual point.
        value = scores[n] @ w + (np.diff(scores)[n]*w).max(axis=1)
        bound += int(value.max())*scale
    ratio = Fraction(bound, den*mass)
    if ratio >= Fraction(999, 1000) or len(rays) != 62:
        raise ValueError(ratio)
    print("PASS n=12: 62 rays x 19683 configurations, upper bound", ratio)


if __name__ == "__main__":
    verify()
