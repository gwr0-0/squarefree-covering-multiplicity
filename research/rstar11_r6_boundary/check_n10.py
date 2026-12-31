"""Independent exact p=11,r=6,n=10 census. Python 3.11+, NumPy >= 2.0.
Only input is the adjacent tables.xz. No optimizer or generation code required.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from math import factorial, prod
from pathlib import Path
import lzma
import numpy as np

if not __debug__:
    raise SystemExit('This verifier requires assertions. Run without -O.')

Q = (5, 7, 11)
M = 10_000
SHA = '0a7441328dd9872d8bf4978221c6e7b1b8650107d31c1676fd2975849314cc00'


def coefficients():
    primes = tuple(i for i in range(11, 44) if all(i % j for j in range(2, i)))
    assert primes == (11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
    assert tuple(p - 6 for p in primes[:3]) == Q
    ts = (1, 2, 2, 2, 4, 4, 4)
    ds = tuple(p - 6*t for p, t in zip(primes[3:], ts, strict=True))
    assert min(ds) > 0
    D = prod(ds)
    H = A = B = C = 0
    for j, t in enumerate(ts):
        # D times each probability divided by d_j, multiplied by 6.
        for bits in product(range(2), repeat=j):
            g = 6 * prod(ds[j+1:]) * prod(ds[i]-1 for i in range(j) if not bits[i])
            m = 1 << sum(bits)
            if m >= t:
                H += g*(m-t)
                A += g*m
            elif 2*m == t:
                B += g*m
            else:
                assert 4*m == t
                C += g*m
    assert (D, H, A, B, C) == (193947611, 5919720, 195333414, 315827640, 154068480)
    print('D,H,A,B,C =', D, H, A, B, C)
    return D-H, A, B, C


F, A, B, C = coefficients()
assert 0 < F < A
# NumPy only computes line/plane totals, E, and the expression inside the
# yz-deletion maximum. Even the conservative bound below fits signed int64.
assert 100 * max(F, A, B, C) * prod(Q) * M < 2**63


def sides():
    """Place six labelled incidences in nonempty columns. Merge equal
    columns only up to permutation, never removing repeated masks."""
    levels = {()}
    for _ in range(6):
        nxt = set()
        for masks in levels:
            for bit in (1, 2, 4, 8, 16):
                nxt.add(tuple(sorted((*masks, bit))))
                for i, m in enumerate(masks):
                    if not m & bit:
                        nxt.add(tuple(sorted(masks[:i] + (m | bit,) + masks[i+1:])))
        levels = nxt
    bucket = defaultdict(list)
    for masks in sorted(levels):
        degree = tuple(sum((m >> i) & 1 for m in masks) for i in range(5))
        assert sum(degree) == 6
        bucket[degree].append(masks)
    assert len(levels) == 2990
    return bucket


def representatives(masks, neighbours):
    # Transpositions within a group preserve both pair lists and all known yz.
    seen = set()
    for i, m in enumerate(masks):
        key = m, frozenset(neighbours[i])
        if key not in seen:
            seen.add(key)
            yield i


def visit(stream, y, z, known, stats):
    k = len(known)
    tag = stream.read(2)
    assert len(tag) == 2
    if tag == b'\xff\xff':
        assert k < 6
        stats['split', k] += 1
        rows, cols = defaultdict(set), defaultdict(set)
        for i, j in known:
            rows[i].add(j)
            cols[j].add(i)
        children = [(i, j) for i, j in product(representatives(y, rows),
                                               representatives(z, cols))
                    if (i, j) not in known]
        # Check every labelled continuation by actual transpositions, without
        # deriving its representative from the signature routine above.
        def swap(u, a, b):
            return b if u == a else a if u == b else u

        def image(i, j):
            for a, b in children:
                if y[a] != y[i] or z[b] != z[j]:
                    continue
                mapped = {(swap(r, i, a), swap(c, j, b)) for r, c in known}
                if mapped == known:
                    return True
            return False

        for i, j in product(range(7), range(11)):
            if (i, j) not in known:
                assert image(i, j)
                stats['labelled edges'] += 1
        return min(visit(stream, y, z, known | {edge}, stats) for edge in children)

    stats['table', k] += 1
    data = tag + stream.read(2 * prod(Q) - 2)
    w = np.frombuffer(data, dtype='<u2').astype(np.int64).reshape(Q)
    assert 0 < w.max() <= M
    for j, mask in enumerate(y):
        for i in range(5):
            if mask & (1 << i):
                assert not w[i, j, :].any()
    for j, mask in enumerate(z):
        for i in range(5):
            if mask & (1 << i):
                assert not w[i, :, j].any()
    for i, j in known:
        assert not w[:, i, j].any()

    lx, ly, lz = (w.sum(axis=i) for i in range(3))
    L = int(lx.max() + ly.max() + lz.max())
    # The centre has coefficient two and all other line points have one.
    E = int((lx[None, :, :] + ly[:, None, :] + lz[:, :, None] - w).max())
    px = w.sum(axis=(1, 2))
    py = int(w.sum(axis=(0, 2)).max())
    pz = int(w.sum(axis=(0, 1)).max())
    X = max(A*int(px[i]) + (6-k)*max(0, int((F*lx - A*w[i]).max()))
            for i in range(5))
    gap = F*(int(w.sum()) - 6*M) - X - A*(py+pz) - (A+B)*(L+M) - B*E - 4*C*M
    assert gap > 0, (y, z, known, gap)
    return gap


def main():
    path = Path(__file__).with_name('tables.xz')
    assert sha256(path.read_bytes()).hexdigest() == SHA
    degs = [p for p in product(range(7), repeat=5) if sum(p) == 6]
    rows = Counter(tuple(sorted(zip(u, v))) for u, v in product(degs, repeat=2))
    assert len(degs) == 210 and len(rows) == 614 and sum(rows.values()) == 44100
    bucket = sides()
    assert set(bucket) == set(degs)
    stats = Counter()
    least = {}
    with lzma.open(path, 'rb') as stream:
        for row in sorted(rows):
            e0 = sum(r*s for r, s in row)
            t = min(11*r + 7*s - r*s for r, s in row)
            r, s = zip(*row)
            count = len(bucket[r])*len(bucket[s])
            orbit = factorial(5) // prod(factorial(n) for n in Counter(row).values())
            assert orbit == rows[row]
            stats['labelled pairs'] += orbit * count
            if e0 + t >= 20:
                gap = F*(241+e0+t) - 173*A - 46*B - 4*C
                assert gap > 0
                stats['uniform'] += count
                least['uniform'] = min(least.get('uniform', gap*M), gap*M)
                continue
            for Y, Z in product(bucket[r], bucket[s]):
                gap = visit(stream, (0,)*(7-len(Y))+Y, (0,)*(11-len(Z))+Z, set(), stats)
                least['table'] = min(least.get('table', gap), gap)
        assert not stream.read(1)
    print('ordered degree pairs, simultaneous orbits =', sum(rows.values()), len(rows))
    print('uniform roots =', stats['uniform'])
    print('table counts at depths 0..6 =', [stats['table', k] for k in range(7)])
    print('split counts at depths 0..6 =', [stats['split', k] for k in range(7)])
    assert stats['labelled pairs'] == 2990**2 == 8940100
    assert stats['labelled edges'] == 6130
    assert [stats['table', k] for k in range(7)] == [113727, 69, 84, 296, 131, 113, 58]
    assert [stats['split', k] for k in range(7)] == [12, 11, 28, 13, 12, 6, 0]
    assert stats['uniform'] == 30991
    assert stats['table', 0] + stats['split', 0] == 113739
    print('minimum gaps at scale', M, '=', least)
    holes = (min(least.values())+M-1)//M
    assert least == {'uniform': 1382535690000, 'table': 1016300144395}
    assert holes == 101630015
    print('uncovered points >=', holes)
    print('PASS p=11 r=6 no cover through n=10')


if __name__ == '__main__':
    main()
