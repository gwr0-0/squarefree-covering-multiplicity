"""Exact Q13 prefix restrictions. Python 3.11+, lzma and NumPy."""
import lzma
import sys
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, permutations, product
from math import gcd, prod
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from artifacts.joint_prefix.check import GRID, expand, groups, key, normalize

Q = (13, 15, 19, 25, 27, 33, 37, 39, 43, 49)
K = (1, 1, 1, 2, 2, 2, 2, 2, 3, 3)
M = 10000


def coefficients():
    den = tuple(q-4*(2**k-1) for q, k in zip(Q, K, strict=True))
    h = a = b = c = 0
    rays = Counter()
    for j, k in enumerate(K):
        rows = [[0, 0] for _ in range(1 << j)]
        for bits in range(1 << j):
            m = 1 << bits.bit_count()
            g = 4*prod(den[j+1:])*prod(den[i]-1 for i in range(j) if not (bits >> i & 1))
            h += g*max(0, m-2**k)
            if m >= 2**k:
                a += m*g
                rows[bits][0] = g
            elif 2*m == 2**k:
                b += m*g
                rows[bits][1] = g
            elif 4*m == 2**k:
                c += m*g
        # Sum over all successful supersets of a given earlier tail subset.
        for i in range(j):
            for s in range(1 << j):
                if s >> i & 1:
                    for r in (0, 1):
                        rows[s ^ (1 << i)][r] += rows[s][r]
        for x, y in rows:
            d = gcd(x, y)
            if d:
                rays[x//d, y//d] += d
    if sum(x*g for (x, y), g in rays.items()) != a or sum(y*g for (x, y), g in rays.items()) != b:
        raise ValueError("coefficient totals")
    return prod(den)-h, a, b, c, rays


F, A, B, C, RAYS = coefficients()
ALPHA, BETA = np.array(list(RAYS), dtype=np.int64).T.reshape(2, -1, 1, 1, 1)
if max(x+y for x, y in RAYS)*111*M >= 2**63:
    raise ValueError("unsafe arithmetic")


def margin(values, remaining, points):
    if len(values) != len(GRID) or min(values) < 0 or max(values) > M:
        raise ValueError("weight range")
    w = np.array(values, dtype=np.int64).reshape(3, 7, 9)
    lines = [w.sum(axis=i, keepdims=True) for i in range(3)]
    planes = sum(w.sum(axis=tuple(j for j in range(3) if i != j), keepdims=True)
                 for i in range(3))
    excess = sum(lines)-w
    total = F*(sum(values)-points*M) - (A+B)*(M+sum(int(l.max()) for l in lines))-4*C*M
    maxima = (ALPHA*planes + BETA*excess).max(axis=(2, 3))
    # All products involving F, A or the ray scales use Python integers.
    if remaining == 0:
        return A*(total-sum(g*int(m) for g, m in zip(RAYS.values(), maxima.max(axis=1), strict=True)))
    cost = [sum(sorted((F*int(lines[0][0, j, k])-A*int(w[i, j, k])
                        for j in range(7) for k in range(9)), reverse=True)[:remaining])
            for i in range(3)]
    return A*total - sum(g*max(A*int(v)+x*p for v, p in zip(row, cost, strict=True))
                         for ((x, _), g), row in zip(RAYS.items(), maxima, strict=True))


@cache
def image(s, perm):
    return ''.join(sorted(str(sum(1 << perm[i] for i in range(3) if int(a) >> i & 1))
                          for a in s))


def canonical(s, t):
    return min(image(s, p)+image(t, p) for p in permutations(range(3)))


def masks():
    for row in combinations_with_replacement('01234567', 4):
        if sum(int(c).bit_count() for c in row) <= 4:
            yield ''.join(row)


def size(root):
    return tuple(sum(int(c).bit_count() for c in r) for r in (root[:4], root[4:]))


def extensions(root):
    for part, n in enumerate(size(root)):
        if n == 4:
            continue
        for j in range(4*part, 4*part+4):
            for bit in (1, 2, 4):
                if int(root[j]) & bit == 0:
                    new = root[:j]+str(int(root[j]) | bit)+root[j+1:]
                    yield canonical(new[:4], new[4:])


def verify():
    with lzma.open(HERE/"tables.xz", "rt", encoding="ascii") as f:
        rows = [line.split() for line in f]
    data = dict(rows)
    if len(data) != len(rows):
        raise ValueError("duplicate rows")
    seen = set()
    gaps = []
    split = {}

    def table(code, values, remaining, points):
        gap = margin(values, remaining, points)
        if gap <= 0:
            raise ValueError(("margin", code, gap))
        gaps.append(gap)

    def visit(t, u, edges):
        code = key(t, u, edges)
        if code in seen:
            return
        seen.add(code)
        entry = data[code]
        if entry == '-':
            if len(edges) >= 4:
                raise ValueError("invalid branch")
            y, z = groups(t, u, edges)
            reps = {(y.index(y[j]), z.index(z[k])) for j in range(7)
                    for k in range(9) if (j, k) not in edges}
            for pair in reps:
                if pair in edges:
                    raise ValueError("used representative")
                visit(t, u, normalize(t, u, edges+(pair,)))
        elif entry == '*':
            if len(edges) != 4:
                raise ValueError("expected four lines")
            free = {(i, j, k) for i, j, k in GRID if not ((t[j] | u[k]) >> i & 1)
                    and (j, k) not in edges}
            left = []
            for p in sorted(free):
                k = code+':'+''.join(map(str, p))
                if k not in data:
                    left.append(p)
                    continue
                seen.add(k)
                vals = list(map(int, data[k].split(',')))
                if any(v and (u0 == p or u0 not in free) for u0, v in zip(GRID, vals, strict=True)):
                    raise ValueError("support")
                table(k, vals, 0, 3)
            if len(left) >= 4:
                raise ValueError(("unresolved points", left))
            split[code] = len(left)
        else:
            weights = expand(t, u, edges, list(map(int, entry.split(','))))
            table(code, [weights[p] for p in GRID], 4-len(edges), 4)

    roots = {canonical(s, t) for s, t in product(masks(), repeat=2)}
    closed = {k for k in data if len(k) == 8}
    if not closed <= roots:
        raise ValueError("unknown shape")
    for code in sorted(closed):
        visit(tuple(map(int, code[:4]))+(0,)*3, tuple(map(int, code[4:]))+(0,)*5, ())
    if seen != set(data):
        raise ValueError("unused data")
    possible = set()
    for root in sorted(roots, key=lambda k: -sum(size(k))):
        if root not in closed and all(nxt in possible for nxt in extensions(root)):
            possible.add(root)
    full = {k for k in roots if size(k) == (4, 4)}
    if len(full) != 326 or len(full-possible) != 244 or '11112222' not in possible:
        raise ValueError("full roots")
    if Counter(map(size, possible)) != {(4, 4): 82, (3, 4): 1, (4, 3): 8}:
        raise ValueError("unfilled roots")
    print("Direct roots by sizes", Counter(map(size, closed)))
    print("Single-point branches, points left", split)
    print("All roots", len(roots), "rows", len(data), "tables", len(gaps), "minimum", min(gaps))
    print("Remaining full", ' '.join(sorted(possible & full)))
    print("Remaining unfilled", ' '.join(sorted(possible-full)))
    print("PASS Q13: excluded 244/326 full shapes, at least 7 distinct xy,xz patterns")


if __name__ == "__main__":
    verify()
