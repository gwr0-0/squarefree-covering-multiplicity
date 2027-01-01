"""Verify the dimension-13 alphabet obstructions. Python 3.11+, NumPy, lzma."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
import lzma
from math import gcd, prod
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "rstar7_n13"))
import check_shapes as base
from check13 import SUPPORTS, residual
from artifacts.joint_prefix.check import groups, key, normalize

M = 10000
Q = base.Q
TESTS = {
    "Y8": (8, 9, Q, base.K),
    "Z10": (7, 10, Q, base.K),
    "Q15_15": (7, 9, (15, 15)+Q[2:], base.K),
    "Q14_16": (7, 9, (14, 16)+Q[2:], base.K),
    "Q13_17": (7, 9, (13, 17)+Q[2:], base.K),
    "U14_15": (7, 9, (14, 15)+Q[2:], base.K),
    "U13_16": (7, 9, (13, 16)+Q[2:], base.K),
    "skip43": (7, 9, Q[:7]+Q[8:]+(55,), (1,)*3+(2,)*4+(3,)*3),
}


@cache
def coefficients(q, k):
    den = tuple(n-4*(2**s-1) for n, s in zip(q, k, strict=True))
    if min(den) <= 0:
        raise ValueError("denominators")
    rays = Counter()
    h = 0
    for j, step in enumerate(k):
        vals = [[0, 0, 0] for _ in range(1 << j)]
        for bits in range(1 << j):
            m = 1 << bits.bit_count()
            g = 4*prod(den[j+1:])*prod(den[i]-1 for i in range(j) if not bits >> i & 1)
            h += g*max(0, m-2**step)
            regime = max(0, step-bits.bit_count())
            if regime > 2:
                continue
            s = bits
            while True:
                vals[s][regime] += g
                if not s:
                    break
                s = (s-1) & bits
        for row in vals:
            scale = gcd(*row)
            if scale:
                rays[tuple(a//scale for a in row)] += scale
    totals = tuple(sum(r[i]*g for r, g in rays.items()) for i in range(3))
    if not 0 < totals[0] < prod(den)-h:
        raise ValueError("deletion bound")
    # For these grids P <= 123 M, E <= 20 M. Including three line
    # charges and one extra point fits in 160 M per coefficient.
    if max(map(sum, rays))*160*M >= 2**63:
        raise ValueError("unsafe ray")
    abc = np.array(list(rays), dtype=np.int64).T.reshape(3, -1, 1, 1, 1)
    return prod(den)-h, totals, abc, tuple(rays.values())


def margin(w, rem, points, method, params):
    f, (a0, b0, c0), (a, b, c), scales = params
    total = f*(int(w.sum())-points*M)
    planes = sum(w.sum(axis=tuple(j for j in range(3) if i != j), keepdims=True)
                 for i in range(3))
    lines = [w.sum(axis=i, keepdims=True) for i in range(3)]
    excess = sum(lines)-w
    raw = a*planes + b*excess
    if method == 'r':
        total -= (a0+b0)*(sum(int(l.max()) for l in lines)+M)+4*c0*M
        cost = [sum(sorted((f*int(t)-a0*int(v) for t, v in zip(lines[0][0].flat, wi.flat)),
                           reverse=True)[:rem]) for wi in w]
        maxima = raw.max(axis=(2, 3))
        return a0*total - sum(g*max(a0*int(v)+int(x)*z for v, z in zip(row, cost))
                              for row, g, x in zip(maxima, scales, a.ravel(), strict=True))
    if method != 's' or rem:
        raise ValueError("method")
    # S6d, without a first-stage allocation. All points have weight <= M.
    linear = [(a+b)*line for line in lines]
    through = [value+c*w for value in linear]
    best = 0
    for mask in range(8):
        charge = 0 if mask else c*M
        for i in range(3):
            if mask >> i & 1:
                charge = charge + through[i]
                continue
            cap = (1, 3, 3)[i]
            opt = a*int(lines[i].max()) + b*cap*M
            for k in range(3):
                if k != i:
                    aligned = through[i] if mask >> k & 1 else linear[i]
                    opt = np.maximum(opt, aligned.max(axis=k+1, keepdims=True))
            charge = charge + opt
        best = np.maximum(best, charge)
    maxima = (raw+best).max(axis=(1, 2, 3))
    return total - (a0+b0+c0)*M - sum(g*int(v) for g, v in zip(scales, maxima, strict=True))


def last_case(tables, params, den, alternate=False):
    """Block concentration on the last two prefixes. Keep the four x4 entries."""
    f, _, abc, scales = params
    rays = Counter()
    for row, g in zip(abc.reshape(3, -1).T, scales, strict=True):
        rays[tuple(map(int, row))] = g
    rays[0, 1, 0] -= 4*den//9
    if min(rays.values()) < 0 or den % 9:
        raise ValueError("first ray")
    points = []
    weights = []
    blocks = residual()
    reps = ((0, 1, 2), (0, 4, 5), (0, 4, 8))
    if alternate:
        reps = (reps[0], reps[1], (0, 1, 4, 7, 8))
        blocks = {}
        for x, y, z in base.GRID:
            if x == 0 and y < 4 or x == 1 and z < 4:
                continue
            if y == 4 and (z in (0, 4, 5, 6) or x == 0 and z in (1, 2, 3, 7)):
                continue
            k = tuple(max(r for r in alphabet if r <= v)
                      for alphabet, v in zip(reps, (x, y, z)))
            blocks.setdefault(k, []).append((x, y, z))
        for a, (full,) in tables.items():
            if len(full) != 189 or min(full) < 0 or max(full) > 1000000:
                raise ValueError("alternate weights")
            w0 = np.array(full, dtype=np.int64).reshape(3, 7, 9)
            values = []
            for k in sorted(blocks):
                v, = {int(w0[p]) for p in blocks[k]}
                values.append(v)
            tables[a] = [values]
    for i, key in enumerate(sorted(blocks)):
        points.extend(blocks[key])
        weights.extend([i]*len(blocks[key]))
    u = np.array(points, dtype=np.int64)
    n = np.zeros((1, len(points)), dtype=np.int8)
    for support in SUPPORTS[:-1]:
        opts = np.array(list(product(*(reps[i] for i in support))))
        hits = (u[None, :, support] == opts[:, None, :]).all(axis=2)
        n = (n[:, None, :]+hits[None, :, :]).reshape(-1, len(points))
    if n.shape != ((91125, 110) if alternate else (19683, 109)):
        raise ValueError("pattern enumeration")
    gaps = []
    ratios = []
    special = tables.get("special")

    def tail(values):
        if len(values) != len(blocks) or min(values) < 0 or not 0 < max(values) <= 300000:
            raise ValueError("block weights")
        w = np.array(values, dtype=np.int64)[weights]
        mass = int(w.sum())
        # The incremental charge of the seventh pattern depends only
        # on whether the old count was 0, 1 to 2, or at least 3.
        linear = n@w
        one = np.maximum(n-1, 0)@w
        three = np.maximum(n-3, 0)@w
        peaks = [(cond*w).max(axis=1) for cond in (n == 0, (n >= 1) & (n < 3), n >= 3)]
        bound = 0
        for (a, b, c), scale in rays.items():
            if scale == 0:
                continue
            if (7*a+6*b+4*c)*mass >= 2**63:
                raise ValueError("score overflow")
            gain = np.maximum.reduce([a*peaks[0], (a+b)*peaks[1], (a+b+c)*peaks[2]])
            scores = a*linear + b*one + c*three + gain
            bound += scale*int(scores.max())
        return w, f*mass-bound

    def counts(n):
        for v in combinations_with_replacement(range(n), 4):
            yield tuple(v.count(i) for i in range(n))

    def ordered(n, sizes):
        # Each block can be relabelled in decreasing order of the count.
        for v in counts(n):
            if all(list(v[i:j]) == sorted(v[i:j], reverse=True)
                   for i, j in zip(sizes, sizes[1:])):
                yield v

    @cache
    def line_triples():
        lines = np.zeros((1, len(points)), dtype=np.int8)
        for support in SUPPORTS[3:6]:
            opts = np.array(list(product(*(range((3, 7, 9)[j]) for j in support))))
            hits = (u[None, :, support] == opts[:, None, :]).all(axis=2)
            lines = (lines[:, None, :]+hits[None, :, :]).reshape(-1, len(points))
        if len(lines) != 35721:
            raise ValueError("line enumeration")
        return 4*lines

    def direct_cost(t, w):
        # Three counts and three line indicators contribute at most 24.
        m = line_triples() + t.astype(np.int8)
        return int((np.maximum(m-4, 0)@w + (np.minimum(m, 4)*w).max(axis=1)).max())

    # The first third of the pattern tuples has x=0.
    single = n[:len(n)//3]-(u[:, 0] == 0)
    misses = []
    census = direct = 0
    for a in counts(3):
        rows = [tail(v) for v in tables[a]]
        # With only the x counts retained, concentrate y,z and the three lines.
        m = 4*single + np.array(a)[u[:, 0]]
        block = []
        for w, slack in rows:
            scores = np.maximum(m-4, 0)@w + (np.minimum(m, 4)*w).max(axis=1)
            by_yz = scores.reshape(3, len(reps[2]), -1).max(axis=2)
            block.append(by_yz)
        if len(rows) == 1:
            w, slack = rows[0]
            gap = slack - (den//9)*int(block[0].max())
            if gap <= 0:
                raise ValueError((a, gap))
            gaps.append(gap)
            ratios.append(1-Fraction(gap, den*int(w.sum())))
            continue
        # Keep the y,z block totals. Jensen averages over both lists.
        for y in ordered(7, (0, 4, 5, 7)):
            for z in ordered(9, (0, 4, 8, 9)):
                census += 1
                b = np.array([sum(y[:4]), y[4], sum(y[5:])])
                c = np.array([sum(z[:4]), sum(z[4:8]), z[8]])
                gap = max(144*slack-den*int(b@cost@c)
                          for (_, slack), cost in zip(rows, block, strict=True))
                if gap <= 0:
                    direct += 1
                    # All three count vectors are known. Try every line triple.
                    t = np.array(a)[u[:, 0]] + np.array(y)[u[:, 1]] + np.array(z)[u[:, 2]]
                    for w, slack in rows:
                        gap = slack-(den//9)*direct_cost(t, w)
                        if gap > 0:
                            break
                    if gap <= 0:
                        misses.append((a, y, z))
                        continue
                gaps.append(gap)
    if special is None:
        if misses or len(ratios) != 15:
            raise ValueError("incomplete single-table census")
        print("Last prefix", len(ratios), "allocations, upper bound", max(ratios))
    else:
        if (misses != [((1, 3, 0), (0, 0, 0, 0, 0, 4, 0), (0, 0, 0, 0, 4, 0, 0, 0, 0))]
                or len(special) != 189 or not 0 <= min(special) <= max(special) <= M):
            raise ValueError(("remaining cases", misses))
        w = np.array(special, dtype=np.int64).reshape(3, 7, 9)
        v = w[tuple(u.T)]
        if w.sum() != v.sum():
            raise ValueError("last support")
        # S6d for the remaining stages. Subtract the first coefficient.
        abcs = np.array(list(rays), dtype=np.int64).T.reshape(3, -1, 1, 1, 1)
        a0, b0, c0 = params[1]
        adjusted = f, (a0, b0-4*den//9, c0), abcs, tuple(rays.values())
        slack = margin(w, 0, 0, 's', adjusted)
        if (len(ratios), census, direct) != (13, 2584, 40):
            raise ValueError("allocation census")
        a, y, z = misses[0]
        t = np.array(a)[u[:, 0]] + np.array(y)[u[:, 1]] + np.array(z)[u[:, 2]]
        gap = slack-(den//9)*direct_cost(t, v)
        if gap <= 0:
            raise ValueError(("special", gap))
        gaps.append(gap)
        print("Last prefix", len(ratios), "simple allocations, direct checks", direct,
              "special gap", gap)
    return gaps


def allowed_roots():
    # S6f: take the complement of the direct exclusions, then enforce
    # closure under every one-pattern extension, including on partial roots.
    with lzma.open(base.HERE/"tables.xz", "rt", encoding="ascii") as src:
        excluded = {row.split()[0] for row in src if len(row.split()[0]) == 8}
    universe = {base.canonical(s, t) for s, t in product(base.masks(), repeat=2)}
    live = set()
    for r in sorted(universe-excluded, key=lambda r: -sum(base.size(r))):
        if all(s in live for s in base.extensions(r)):
            live.add(r)
    full = {r for r in live if base.size(r) == (4, 4)}
    if (len(live), len(full)) != (91, 82):
        raise ValueError("check S6f first")
    yield full
    yield live-full
    for start in (0, 4):
        def allowed(r):
            for i in range(start, start+4):
                s = r[:i]+'0'+r[i+1:]
                if base.canonical(s[:4], s[4:]) not in live:
                    return False
            return True
        yield {r for r in full if allowed(r)}


def canonical_points(edges, points):
    # Only needed on the root 11112222. All used endpoints are fixed.
    out = []
    for order in permutations(points):
        names = [{v: v for v in side} for side in zip(*edges)]
        new = []
        for x, y, z in order:
            for table, v, width in zip(names, (y, z), (7, 9), strict=True):
                if v not in table:
                    table[v] = next(j for j in range(width)
                                    if (v < 4) == (j < 4) and j not in table.values())
            new.append((x, names[0][y], names[1][z]))
        if any(len(set(d.values())) != len(d) for d in names):
            raise ValueError("endpoint identification")
        out.append(tuple(sorted(new)))
    return min(out)


def check(label, data, roots):
    ny, nz, q, k = TESTS[label]
    params = coefficients(q, k)
    shape = (3, ny, nz)
    grid = tuple(product(*(range(n) for n in shape)))
    done = set()
    gaps = []
    types = Counter()

    def verify_row(code, removed, rem, pts):
        if code in done:
            return
        done.add(code)
        row = data[code]
        v = list(map(int, row[1:].split(',')))
        if len(v) != len(grid) or min(v) < 0 or max(v) > M:
            raise ValueError("weights")
        w = np.array(v, dtype=np.int64).reshape(shape)
        if any(w[p] for p in removed):
            raise ValueError("support")
        gap = margin(w, rem, pts, row[0], params)
        if gap <= 0:
            raise ValueError((label, code, gap))
        gaps.append(gap)
        types[row[0]] += 1

    visited = set()

    def visit(t, u, edges):
        code = key(t, u, edges)
        if code in visited:
            return
        visited.add(code)
        if data.get(code) == '-':
            done.add(code)
            if len(edges) >= 4:
                raise ValueError("branch depth")
            y, z = groups(t, u, edges)
            for j, l in product(sorted(set(y)), sorted(set(z))):
                pair = (y.index(j), z.index(l))
                if pair not in edges:
                    visit(t, u, normalize(t, u, edges+(pair,)))
            return
        used = {(x, y, z) for x, y, z in grid if ((t[y] | u[z]) >> x & 1) or (y, z) in edges}
        if code in data:
            verify_row(code, used, 4-len(edges), 4)
            return
        if len(edges) != 4 or not code.startswith('11112222') or shape != (3, 7, 9):
            raise ValueError(("missing", code))
        left = {()}
        free = sorted(set(grid)-used)
        if len(free) < 4:
            raise ValueError("fill")
        for size in range(1, 5):
            rest = set()
            for pts in combinations(free, size):
                if not all(s in left for s in combinations(pts, size-1)):
                    continue
                rep = canonical_points(edges, pts)
                tag = code+':'+''.join(''.join(map(str, p)) for p in rep)
                if tag in data:
                    verify_row(tag, used | set(rep), 0, 4-size)
                else:
                    rest.add(pts)
            left = rest
            if len(left) < size+1:
                break
            free = sorted({p for s in left for p in s})
        if size == 4 and left:
            alternate = label == 'Q13_17' and code == '1111222240444546'
            if alternate:
                expected = ((0, 4, 1), (0, 4, 2), (0, 4, 3), (0, 4, 7))
                if {canonical_points(edges, p) for p in left} != {expected}:
                    raise ValueError("alternate prefix")
            elif (label not in ("skip43", "Q13_17") or code != "1111222244454647" or
                    left != {tuple((0, 4, z) for z in range(4))}):
                raise ValueError(("unclosed", code, sorted(left)[:2]))
            weights = {}

            def read(suffix):
                tag = code+(':041042043047:' if alternate else ':040041042043:')+suffix
                if not data[tag].startswith('x'):
                    raise ValueError("allocation table")
                done.add(tag)
                types['x'] += 1
                return list(map(int, data[tag][1:].split(',')))

            for i in range(5):
                for j in range(5-i):
                    a = (i, j, 4-i-j)
                    name = ''.join(map(str, a))
                    if label == 'skip43' or alternate:
                        weights[a] = [read(name)]
                    else:
                        count = {'130': 5, '040': 8}.get(name, 1)
                        weights[a] = [read(name+str(k)) for k in range(count)]
            if label == 'Q13_17' and not alternate:
                weights['special'] = read('special')
            den = prod(n-4*(2**s-1) for n, s in zip(q, k, strict=True))
            gaps.extend(last_case(weights, params, den, alternate))

    for r in sorted(roots):
        visit(tuple(map(int, r[:4]))+(0,)*(ny-4), tuple(map(int, r[4:]))+(0,)*(nz-4), ())
    if done != set(data):
        raise ValueError(("unused", label, len(set(data)-done)))
    print(label, len(roots), "roots", len(data), "rows", dict(types), "min", min(gaps), flush=True)
    return sum(types.values())


def main():
    full, partial, y, z = allowed_roots()
    print("Larger y", sorted(y), "larger z", sorted(z))
    with lzma.open(HERE/"extra.xz", "rt", encoding="ascii") as src:
        data = {s: {} for s in TESTS}
        for row in src:
            label, code, table = row.split()
            if code in data[label]:
                raise ValueError("duplicate key")
            data[label][code] = table
    sets = {'Y8': y, 'Z10': z, 'U14_15': partial, 'U13_16': partial}
    total = sum(check(label, rows, sets.get(label, full)) for label, rows in data.items())
    if total != 9798:
        raise ValueError("table count")
    print("Verified", total, "weight tables")
    print("PASS Q13: first eleven primes required, at least 27 of 28 classes")


if __name__ == "__main__":
    main()
