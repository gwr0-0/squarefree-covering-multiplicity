"""Verify the slice obstruction at dimension 12. Python 3.11+, NumPy."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, prod
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SHAPE = (3, 7, 9)
GRID = tuple(product(*(range(n) for n in SHAPE)))
Q = (13, 15, 19, 25, 27, 33, 37, 39, 43)
K = (1, 1, 1, 2, 2, 2, 2, 3, 3)
DEN = tuple(q - 4*(2**k-1) for q, k in zip(Q, K, strict=True))
D = prod(DEN)


def coefficients():
    """Sum over earlier successes U, keeping the tail subset T of each list."""
    charges = {}
    h = 0
    for j, k in enumerate(K):
        for bits in product((0, 1), repeat=j):
            alive = tuple(i for i, bit in enumerate(bits) if bit)
            g = 4 * prod(DEN[j+1:]) * prod(DEN[i]-1 for i in range(j) if not bits[i])
            h += g * max(0, 2**len(alive) - 2**k)
            regime = max(0, k - len(alive))
            if regime > 2:
                continue
            for size in range(len(alive)+1):
                for subset in combinations(alive, size):
                    row = charges.setdefault((j, subset), [0, 0, 0])
                    row[regime] += g
    first = charges.pop((0, ()))
    totals = tuple(sum(x) for x in zip(first, *charges.values()))
    if (D, h, *totals) != (25084434375, 599983000, 10768117160,
                           42200018620, 26594870400) or first != [0, 4*D//9, 0]:
        raise ValueError("tail coefficients")
    # The score is homogeneous in each triple. Reserve the first stage separately.
    rays = Counter()
    for row in charges.values():
        scale = gcd(*row)
        rays[tuple(x//scale for x in row)] += scale
    rays.setdefault((0, 1, 0), 0)
    return h, totals, rays


H, (A, B, C), RAYS = coefficients()
COEFF = np.array(list(RAYS), dtype=np.int64).T.reshape(3, -1, 1, 1, 1)
B_INDEX = list(RAYS).index((0, 1, 0))


def scores(w):
    """An array indexed by coefficient triple and then by center x,y,z."""
    a, b, c = COEFF
    peak = int(w.max())
    planes = sum(w.sum(axis=tuple(j for j in range(3) if j != i), keepdims=True)
                 for i in range(3))
    lines = [w.sum(axis=i, keepdims=True) for i in range(3)]
    excess = sum(lines) - w
    # through[i] charges a center line. Moving coordinate k changes the line.
    linear = [(a+b)*line for line in lines]
    through = [cost + c*w for cost in linear]
    unaligned = [a*int(line.max()) + b*cap*peak
                 for line, cap in zip(lines, (1, 3, 3), strict=True)]
    best = 0
    for mask in range(8):
        charge = 0 if mask else c*peak
        for i in range(3):
            if mask & (1 << i):
                charge = charge + through[i]
                continue
            opt = unaligned[i]
            for k in range(3):
                if i != k:
                    shifted = through[i] if mask & (1 << k) else linear[i]
                    opt = np.maximum(opt, shifted.max(axis=k+1, keepdims=True))
            charge = charge + opt
        best = np.maximum(best, charge)
    return a*planes + b*excess + best


def gap(w, fixed, allocation):
    values = scores(w)
    upper = sum(int(v)*scale for v, scale in zip(
        values.max(axis=(1, 2, 3)), RAYS.values(), strict=True))
    first = values[B_INDEX]
    if allocation is None:
        upper += (4*D//9) * int(first.max())
    else:
        # All three slices see the same y,z choices for the first stage.
        upper += (D//9) * int(sum(n*s for n, s in zip(allocation, first, strict=True)).max())
    peak = int(w.max())
    upper += (A+B+C)*peak
    return (D-H)*(int(w.sum())-(4-fixed)*peak) - upper


def free_points(edges):
    return tuple((x, y, z) for x, y, z in GRID if (y, z) not in edges
                 and not (x == 0 and y < 4) and not (x == 1 and z < 4))


def canonical(edges, points):
    """Keep every endpoint of the four given edges fixed individually."""
    used = [set(side) for side in zip(*edges)]
    images = []
    for order in permutations(points):
        names = [{i: i for i in side} for side in used]
        image = []
        for x, y, z in order:
            for d, val in enumerate((y, z)):
                if val not in names[d]:
                    names[d][val] = next(i for i in range(SHAPE[d+1])
                                          if (i < 4) == (val < 4)
                                          and i not in names[d].values())
            image.append((x, names[0][y], names[1][z]))
        images.append(tuple(sorted(image)))
    return min(images)


def expand(edges, fixed, text):
    vals = list(map(int, text.split(',')))
    if not 0 <= min(vals) <= max(vals) <= 100000:
        raise ValueError("weight outside the arithmetic bound")
    used_y, used_z = map(set, zip(*edges, *(p[1:] for p in fixed)))
    w = np.zeros(SHAPE, dtype=np.int64)
    ids = {}
    for x, y, z in free_points(edges):
        if (x, y, z) not in fixed:
            group = (x, y if y in used_y else 10 + (y < 4),
                     z if z in used_z else 10 + (z < 4))
            w[x, y, z] = vals[ids.setdefault(group, len(ids))]
    if len(ids) != len(vals):
        raise ValueError("wrong number of weights")
    return w


def appended_cost():
    """Lower bound on a separate uniform charge at prime 53. See BUDGET.md."""
    law = [Fraction(1)]
    for d in DEN + SHAPE:
        law = [stay + (enter-stay)/d
               for stay, enter in zip(law+[Fraction(0)], [Fraction(0)]+law)]
    q = 53-4
    loads = [4*(2**i-1) for i in range(len(law))]
    tests = {0, q-1} | {z for z in loads if z < q}
    return min(sum(p*max(0, z-t) for p, z in zip(law, loads, strict=True))/(q-t)
               for t in tests)


def verify():
    source = HERE.parent / 'joint_prefix' / 'levels.txt'
    roots = set()
    for row in source.read_text(encoding='ascii').splitlines():
        key, h, _ = row.split()
        if len(key) == 16 and int(h) <= 4:
            roots.add(key)
    if len(roots) != 345:
        raise ValueError("input census")
    rows = (HERE / 'tables.txt').read_text(encoding='ascii').splitlines()
    tables = dict(row.split() for row in rows)
    if len(tables) != len(rows):
        raise ValueError("duplicate weight key")
    margins = {}
    relative = {}
    counts = Counter()
    last = set()

    for root in sorted(roots):
        edges = tuple(zip(map(int, root[8::2]), map(int, root[9::2])))
        free = free_points(edges)

        def check(points, allocation=None):
            fixed = canonical(edges, points)
            code = root
            if fixed:
                code += ':' + ''.join(''.join(map(str, p)) for p in fixed)
            if allocation is not None:
                code += ':' + ''.join(map(str, allocation))
            if code in margins:
                return True
            if code not in tables:
                return False
            w = expand(edges, fixed, tables[code])
            margin = gap(w, len(fixed), allocation)
            if margin <= 0:
                raise ValueError((code, margin))
            margins[code] = margin
            mass = int(w.sum()) - (4-len(fixed))*int(w.max())
            relative[code] = Fraction(margin, D*mass)
            counts[4 if allocation is not None else len(fixed)] += 1
            return True

        # Work with actual labelled point sets. Only the table lookup uses symmetry.
        if check(()):
            continue
        singles = [(p,) for p in free if not check((p,))]
        survivors = set(singles)
        for size in range(2, 5):
            new = set()
            for pts in combinations([s[0] for s in singles], size):
                if all(s in survivors for s in combinations(pts, size-1)) and not check(pts):
                    new.add(pts)
            survivors = new
            if not survivors:
                break
        for pts in sorted(survivors):
            last.add((root, pts))
            for a0 in range(5):
                for a1 in range(5-a0):
                    if not check(pts, (a0, a1, 4-a0-a1)):
                        raise ValueError(("unresolved allocation", root, pts, a0, a1))
    if set(margins) != set(tables):
        raise ValueError(("unused tables", len(tables)-len(margins)))
    print("Roots:", len(roots), "tables by depth:", [counts[i] for i in range(5)])
    print("Final labelled cases before allocation:", sorted(last))
    print("Strict integer margins:", len(margins), "minimum:", min(margins.values()))
    print("PASS slice obstruction p=7 r=4 n=12")
    cost = appended_cost()
    if max(relative.values()) >= cost:
        raise ValueError("append-only comparison")
    print("PASS n=13 append-only limitation:", max(relative.values()), "<", cost)


if __name__ == '__main__':
    verify()
