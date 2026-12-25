"""Exact checks for the n=12 structural restriction. Python 3.11+, standard library."""
from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from math import prod
from pathlib import Path

GRID = tuple(product(range(3), range(7), range(9)))
Q = (13, 15, 19, 25, 27, 33, 37, 39, 43)
K = (1, 1, 1, 2, 2, 2, 2, 3, 3)
DEN = tuple(q - 4 * (2**k - 1) for q, k in zip(Q, K, strict=True))
D = prod(DEN)
H, A, B, C = 599983000, 10768117160, 42200018620, 26594870400


def coefficients():
    h = a = b = c = overlap = 0
    for j, k in enumerate(K):
        # Per surviving tail subset T. The largest coordinate j is implicit.
        alpha = [0] * (1 << j)
        beta = [0] * (1 << j)
        for mask in range(1 << j):
            m = 1 << mask.bit_count()
            g = 4 * prod(DEN[j + 1:]) * prod(
                DEN[i] - 1 for i in range(j) if not (mask >> i & 1)
            )
            h += g * max(0, m - 2**k)
            if m >= 2**k:
                a += g * m
                bucket = alpha
            elif 2*m == 2**k:
                b += g * m
                bucket = beta
            else:
                if 4*m == 2**k:
                    c += g * m
                continue
            sub = mask
            while True:
                bucket[sub] += g
                if sub == 0:
                    break
                sub = (sub - 1) & mask
        overlap += sum(min(5*x, y) for x, y in zip(alpha, beta))
    return h, a, b, c, overlap


def shapes():
    patterns = [v for v in combinations_with_replacement(range(8), 4)
                if sum(x.bit_count() for x in v) == 4]

    def image(v, perm):
        return tuple(sorted(sum(((mask >> i) & 1) << perm[i] for i in range(3))
                            for mask in v))
    for t, u in product(patterns, repeat=2):
        if (t, u) == min((image(t, p), image(u, p)) for p in permutations(range(3))):
            yield t + (0,)*3, u + (0,)*5


def normalize(t, u, edges):
    # Assign endpoint names of each colour in first-occurrence order.
    images = []
    for order in permutations(edges):
        names = [{}, {}]
        new = []
        for edge in order:
            for labels, colors, v in zip(names, (t, u), edge):
                if v not in labels:
                    labels[v] = next(i for i, c in enumerate(colors)
                                     if c == colors[v] and i not in labels.values())
            new.append((names[0][edge[0]], names[1][edge[1]]))
        images.append(tuple(sorted(new)))
    return min(images)


def groups(t, u, edges):
    # Used endpoints are singletons. Untouched values with equal masks share a weight.
    return [[i if any(e[j] == i for e in edges) else 10 + v
             for i, v in enumerate(colors)] for j, colors in enumerate((t, u))]


def expand(t, u, edges, values):
    yid, zid = groups(t, u, edges)
    ids = {}
    w = {}
    for i, j, k in GRID:
        if ((t[j] | u[k]) >> i) & 1 or (j, k) in edges:
            w[i, j, k] = 0
        else:
            index = ids.setdefault((i, yid[j], zid[k]), len(ids))
            w[i, j, k] = values[index]
    if len(ids) != len(values) or min(values) < 0:
        raise ValueError("invalid table")
    return w


def gap5(w, remaining):
    plane = [Counter() for _ in range(3)]
    line = [Counter() for _ in range(3)]
    for p, v in w.items():
        for i in range(3):
            plane[i][p[i]] += v
            line[i][p[:i]+p[i+1:]] += v
    planes = sum(max(d.values()) for d in plane)
    lines = sum(max(d.values()) for d in line)
    excess = joint = 0
    for p, weight in w.items():
        e = sum(line[i][p[:i]+p[i+1:]] for i in range(3)) - weight
        excess = max(excess, e)
        joint = max(joint, 5*e + sum(plane[i][p[i]] for i in range(3)))
    peak = max(w.values())
    mass = sum(w.values()) - remaining * max(line[0].values()) - 4*peak
    return (5*(D-H)*mass - (5*A-D)*planes - 5*(B-D)*excess - D*joint
            - 5*(A+B)*(lines+peak) - 20*C*peak)


def key(t, u, edges):
    return ''.join(map(str, t[:4]+u[:4])) + ''.join(f"{y}{z}" for y, z in edges)


def check(data):
    seen = set()
    counts = Counter()
    margins = []
    def visit(t, u, edges):
        code = key(t, u, edges)
        if code in seen:
            return
        seen.add(code)
        row = data[code]
        if row != '-':
            w = expand(t, u, edges, [int(v) for v in row.split(',')])
            gap = gap5(w, 4-len(edges))
            if gap <= 0:
                raise ValueError((code, gap))
            margins.append(gap)
            counts[len(edges)] += 1
        else:
            if len(edges) >= 4:
                raise ValueError("unclosed branch")
            yid, zid = groups(t, u, edges)
            for y, z in product(set(yid), set(zid)):
                pair = (yid.index(y), zid.index(z))
                if pair not in edges:
                    visit(t, u, normalize(t, u, edges+(pair,)))
    roots = list(shapes())
    if len(roots) != 326:
        raise ValueError("shape count")
    for t, u in roots:
        if key(t, u, ()) != '11112222':
            visit(t, u, ())
    if seen != set(data):
        raise ValueError("unused rows")
    if len(margins) != 1243 or len(seen) != 1380:
        raise ValueError("certificate counts")
    print("tables by yz count:", [counts[i] for i in range(5)])
    print("checked", len(margins), "positive gaps, minimum 5*gap =", min(margins))
    print("PASS n=12 remaining shape 11112222 out of 326")


if __name__ == "__main__":
    h, a, b, c, overlap = coefficients()
    if (h, a, b, c) != (H, A, B, C):
        raise ValueError("coefficient mismatch")
    print("D H A B C overlap:", D, H, A, B, C, overlap)
    if overlap < D:
        raise ValueError("insufficient common budget")
    rows = Path(__file__).with_name("weights.txt").read_text(encoding="ascii").splitlines()
    data = dict(row.split() for row in rows)
    if len(data) != len(rows):
        raise ValueError("duplicate certificate key")
    check(data)
