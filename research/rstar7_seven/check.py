"""Check the seven-pattern reduction on the standard grid. Python 3.11+, NumPy."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod
import lzma
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from research.rstar7_alphabets import check as alph
from check_shapes import GRID, K, Q, size
from artifacts.joint_prefix.check import groups, key, normalize

SPLIT = '11110026'
STAR = '11110222'


def canonical(colors, points):
    """Fix used endpoints and preserve both masks and equality of unused endpoints."""
    candidates = []
    for order in permutations(points):
        maps = ({}, {})
        image = []
        for x, j, k in order:
            for table, row, v in zip(maps, colors, (j, k), strict=True):
                if v not in table:
                    table[v] = next(i for i, a in enumerate(row)
                                    if a == row[v] and i not in table.values())
            image.append((x, maps[0][j], maps[1][k]))
        for table, row in zip(maps, colors, strict=True):
            if len(set(table.values())) != len(table) or any(
                    row[i] != row[j] for i, j in table.items()):
                raise ValueError('invalid renaming')
        candidates.append(tuple(sorted(image)))
    return min(candidates)


def join(previous):
    # Join two surviving sets with the same prefix, then check all other faces.
    blocks = defaultdict(list)
    for s in previous:
        blocks[s[:-1]].append(s[-1])
    for start, ends in blocks.items():
        for pair in combinations(sorted(ends), 2):
            s = start + pair
            if all(s[:i]+s[i+1:] in previous for i in range(len(start))):
                yield s


def configurations(blocked):
    """Group equal slices in each coordinate. Keep actual labelled residual points."""
    grid = np.ones((3, 7, 9), dtype=bool)
    for p in blocked:
        grid[p] = False
    points = np.argwhere(grid)
    reps = []
    labels = []
    for i in range(3):
        _, idx, inv = np.unique(np.moveaxis(grid, i, 0), axis=0,
                                return_index=True, return_inverse=True)
        reps.append(sorted(map(int, idx)))
        labels.append(idx[inv[points[:, i]]])
    if reps[0] != [0, 1, 2]:
        raise ValueError('expected three distinct slices')
    blocks, group = np.unique(np.stack(labels, axis=1), axis=0, return_inverse=True)
    n = np.zeros((1, len(points)), dtype=np.int8)
    for support in ((0,), (1,), (2,), (1, 2), (0, 2), (0, 1)):
        opts = np.array(list(product(*(reps[i] for i in support))))
        matches = (points[None, :, support] == opts[:, None, :]).all(axis=2)
        n = (n[:, None, :]+matches[None, :, :]).reshape(-1, len(points))
    if len(n) != prod(map(len, reps))**3:
        raise ValueError('pattern enumeration')
    return points, len(blocks), group, n


def block_gap(f, rays, n, w, mass):
    if mass == 0 or max(7*a+6*b+4*c for a, b, c in rays)*mass >= 2**63:
        raise ValueError('score bound')
    linear = n @ w
    one = np.maximum(n-1, 0) @ w
    three = np.maximum(n-3, 0) @ w
    peak0 = (np.equal(n, 0)*w).max(axis=1)
    peak1 = (((n >= 1) & (n < 3))*w).max(axis=1)
    peak3 = ((n >= 3)*w).max(axis=1)
    gap = f*mass
    for (a, b, c), scale in rays.items():
        gain = np.maximum(np.maximum(a*peak0, (a+b)*peak1), (a+b+c)*peak3)
        gap -= scale*int((a*linear + b*one + c*three + gain).max())
    return gap


def joint_test(blocked):
    """Keep the two actual x allocations. Test both orders on the same 225 cells."""
    points, size, group, n = configurations(blocked)
    if (len(points), size, len(n)) != (116, 25, 91125):
        raise ValueError('joint prefix')
    allocations = [(a, b, 4-a-b) for a in range(5) for b in range(5-a)]
    best = {}
    lines = (HERE/'joint.txt').read_text(encoding='ascii').splitlines()
    if len(lines) != 5:
        raise ValueError('joint tables')
    for line in lines:
        reverse, row = line.split()
        if reverse not in ('0', '1'):
            raise ValueError('tail order')
        swap = reverse == '1'
        q = (Q[1], Q[0])+Q[2:] if swap else Q
        f, _, abc, scales = alph.coefficients(q, K)
        den = prod(u-4*(2**k-1) for u, k in zip(q, K, strict=True))
        d, e = q[0]-4, q[1]-4
        rays = {tuple(map(int, r)): g for r, g in zip(abc.reshape(3, -1).T, scales, strict=True)}
        # Only the two empty earlier subsets are removed. Keep the pair row.
        rays[0, 1, 0] -= 4*den//d
        rays[1, d-1, 0] -= 4*den//(d*e)
        if den % (d*e) or min(rays.values()) < 0:
            raise ValueError('joint coefficients')
        values = list(map(int, row.split(',')))
        if len(values) != size or min(values) < 0 or max(values) > 10000000:
            raise ValueError('joint weights')
        w = np.array(values, dtype=np.int64)[group]
        mass = int(w.sum())
        gap = block_gap(f, rays, n, w, mass)
        first, second = {}, {}
        for a in allocations:
            m = 4*(n[:len(n)//3]-(points[:, 0] == 0))+np.array(a)[points[:, 0]]
            one = np.maximum(m-4, 0) @ w
            gain = np.minimum(m, 4)
            first[a] = (den//d)*int((one + (gain*w).max(axis=1)).max())
            value = m @ w + (d-1)*one + ((4+(d-1)*gain)*w).max(axis=1)
            second[a] = (den//(d*e))*int(value.max())
        for a, b in product(allocations, repeat=2):
            pair = (b, a) if swap else (a, b)
            cost = 1-Fraction(gap-first[a]-second[b], den*mass)
            if pair not in best or cost < best[pair]:
                best[pair] = cost
    if len(best) != 225 or max(best.values()) >= 1:
        raise ValueError('incomplete two-coordinate test')
    print('Joint allocations', len(best), 'maximum cost', max(best.values()))


def block_checks(rows, blocked, params):
    f, _, abc, scales = params
    den = prod(q-4*(2**k-1) for q, k in zip(Q, K, strict=True))
    rays = {tuple(map(int, r)): g for r, g in zip(abc.reshape(3, -1).T, scales, strict=True)}
    adaptive = set(rows) != {None}
    if adaptive:
        expected = {(a, b, 4-a-b) for a in range(5) for b in range(5-a)}
        if set(rows) != expected or den % 9:
            raise ValueError('allocation census')
        rays[0, 1, 0] -= 4*den//9
    if min(rays.values()) < 0:
        raise ValueError('coefficient sign')
    points, size, group, n = configurations(blocked)
    ratios = []
    for allocation, row in rows.items():
        values = list(map(int, row[1:].split(',')))
        if row[0] != 'b' or len(values) != size or not 0 <= min(values) <= max(values) <= 10000000:
            raise ValueError('block weights')
        w = np.array(values, dtype=np.int64)[group]
        mass = int(w.sum())
        gap = block_gap(f, rays, n, w, mass)
        if adaptive:
            # In the first third of the array the x plane is x=0.
            m = 4*(n[:len(n)//3]-(points[:, 0] == 0))+np.array(allocation)[points[:, 0]]
            fees = np.maximum(m-4, 0) @ w + (np.minimum(m, 4)*w).max(axis=1)
            gap -= (den//9)*int(fees.max())
        if gap <= 0:
            raise ValueError(('block gap', allocation, gap))
        ratios.append(1-Fraction(gap, den*mass))
    return max(ratios)


def verify(root, data, params):
    t = tuple(map(int, root[:4]))+(0,)*3
    u = tuple(map(int, root[4:]))+(0,)*5
    # For STAR the proposition being excluded has at most two yz lines.
    target = 2 if root == STAR else 4
    surviving = set()
    seen = set()
    done = set()
    verified = set()
    gaps = []
    counts = Counter()
    depths = []
    ratios = []
    allocations = defaultdict(dict)
    for label, row in data.items():
        if row.startswith('b'):
            if label.count(':') == 2:
                prefix, a = label.rsplit(':', 1)
                allocation = tuple(map(int, a))
            else:
                prefix, allocation = label, None
            if allocation in allocations[prefix]:
                raise ValueError('duplicate allocation')
            allocations[prefix][allocation] = row

    def table(code, blocked, lines, points):
        if code in verified:
            return
        row = data[code]
        values = list(map(int, row[1:].split(',')))
        if len(values) != len(GRID) or min(values) < 0 or max(values) > alph.M:
            raise ValueError(('weight range', code))
        w = np.array(values, dtype=np.int64).reshape(3, 7, 9)
        if any(w[p] for p in blocked):
            raise ValueError(('support', code))
        gap = alph.margin(w, lines, points, row[0], params)
        if gap <= 0:
            raise ValueError(('nonpositive gap', code, gap))
        verified.add(code)
        counts[row[0]+str(4-points)] += 1
        gaps.append(gap)

    def visit(edges):
        code = key(t, u, edges)
        if code in seen:
            return
        seen.add(code)
        y, z = groups(t, u, edges)
        if data.get(code) == '-':
            if len(edges) >= target:
                raise ValueError('line depth')
            verified.add(code)
            counts['branches'] += 1
            children = set()
            for j, k in product(range(7), range(9)):
                if (j, k) in edges:
                    continue
                pair = y.index(y[j]), z.index(z[k])
                if pair in edges:
                    raise ValueError('used endpoint pair')
                children.add(normalize(t, u, edges+(pair,)))
            for child in sorted(children):
                visit(child)
            return

        blocked = {(x, j, k) for x, j, k in GRID
                   if (t[j] | u[k]) >> x & 1 or (j, k) in edges}
        if code in data:
            table(code, blocked, target-len(edges), 4)
            return
        if len(edges) != target:
            raise ValueError(('missing branch', code))
        free = sorted(set(GRID)-blocked)
        if len(free) < 4:
            raise ValueError('cannot fill')
        candidates = ((p,) for p in free)
        for depth in range(1, 5):
            left = set()
            for points in candidates:
                rep = canonical((y, z), points)
                label = code+':'+''.join(''.join(map(str, p)) for p in rep)
                if label in allocations:
                    if depth != 4:
                        raise ValueError('block test on partial points')
                    if label not in done:
                        rows = allocations[label]
                        ratios.append(block_checks(rows, blocked | set(rep), params))
                        for a in rows:
                            suffix = '' if a is None else ':'+''.join(map(str, a))
                            verified.add(label+suffix)
                        counts['adaptive' if len(rows) > 1 else 'block'] += len(rows)
                        done.add(label)
                elif label in data:
                    table(label, blocked | set(rep), 0, 4-depth)
                else:
                    left.add(points)
            if code == SPLIT+'40414445':
                depths.append(len(left))
            if not left:
                return
            if depth == 4:
                if root != SPLIT or code != SPLIT+'40414445':
                    raise ValueError(('unresolved quadruple', code, min(left)))
                # Check labelled quadruples before making any further identifications.
                for s in left:
                    if not {(0, 4, 2), (0, 4, 3)} <= set(s) or (2, 0, 2) in s:
                        raise ValueError(('exceptional quadruple', s))
                surviving.update(left)
                return
            candidates = join(left)

    visit(())
    if verified != set(data):
        raise ValueError(('unused rows', root, len(set(data)-verified)))
    if root == SPLIT:
        # The four z endpoints of the yz star can now be permuted together.
        colors = ((0, 0, 0, 0, 1, 2, 2), (0, 0, 2, 3, 0, 0, 1, 1, 1))
        reps = {canonical(colors, s) for s in surviving}
        if depths != [120, 833, 1195, 480] or len(reps) != 29:
            raise ValueError('split census')
        print('Split quadruples', len(surviving), 'labelled,', len(reps), 'orbits')
        special = ((0, 4, 2), (0, 4, 3), (0, 4, 6), (0, 4, 7))
        fixed = {(x, j, k) for x, j, k in GRID
                 if (t[j] | u[k]) >> x & 1 or (j == 4 and k in (0, 1, 4, 5))}
        joint_test(fixed | set(special))
        reps.remove(special)
        if len(reps) != 28 or any(sum(y == 4 and x == 0 for x, y, z in s) > 3 for s in reps):
            raise ValueError('remaining split cases')
        counts['joint'] += 5
        print('Remaining split orbits', len(reps))
        print('Pairs after 042 and 043', ' '.join(
            ''.join(''.join(map(str, p)) for p in s[2:]) for s in sorted(reps)))
    print(root, len(data), 'rows', dict(sorted(counts.items())), 'min', min(gaps))
    if ratios:
        print(root, 'maximum block cost', max(ratios))
    return counts


def main():
    _, partial, _, _ = alph.allowed_roots()
    if not {STAR, SPLIT} <= partial or not all(sum(size(r)) == 7 for r in partial):
        raise ValueError('S6f input')
    data = {r: {} for r in partial}
    with lzma.open(HERE/'seven.xz', 'rt', encoding='ascii') as src:
        for line in src:
            code, row = line.split()
            rows = data[code[:8]]
            if code in rows:
                raise ValueError('duplicate row')
            rows[code] = row
    params = alph.coefficients(Q, K)
    totals = Counter()
    for r in sorted(data):
        totals.update(verify(r, data[r], params))
    print('Verified', totals.total()-totals['branches'], 'integer weight tables')
    print('Remaining seven-pattern roots', SPLIT, STAR)
    print('PASS Q13: four effective xy patterns required')


if __name__ == '__main__':
    main()
