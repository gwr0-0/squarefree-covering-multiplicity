"""p=11 r=6 n=11 limitation of the three-coordinate comparison.
Python 3.11+ and the standard library. See LIMIT.md for the order reduction.
"""
from fractions import Fraction as F
from itertools import product
from math import prod

if not __debug__:
    raise SystemExit('Run without -O to enable the certificate checks.')

TAIL = (13, 17, 23, 25, 31, 35, 37, 41)
DENSITY = 1800
SCALE = 24*DENSITY


def distributions():
    xy = {(0, j) for j in range(6)}
    xz = {(1, k) for k in range(6)}
    yz = {(6, k) for k in range(5, 11)}
    xyz = {(0, 6, k) for k in range(5)} | {(1, 0, 6)}
    assert all(len(d) == 6 for d in (xy, xz, yz, xyz))
    grid = list(product(range(5), range(7), range(11)))
    residual = {(i, j, k) for i, j, k in grid if (i, j) not in xy
                and (i, k) not in xz and (j, k) not in yz and (i, j, k) not in xyz}
    big = range(2, 5)
    low, high = range(5), range(6, 11)
    groups = [
        list(product(big, range(6), [5])),
        list(product(big, range(6), low)),
        list(product(big, range(6), high)),
        list(product(big, [6], low)),
        list(product([1], range(6), high)),
    ]
    assert list(map(len, groups)) == [18, 90, 90, 15, 30]
    assert set().union(*groups) == residual | {(1, 0, 6)}
    assert len(residual) == 242
    # Each row chooses a group with probabilities proportional to its entries,
    # then a uniform point there. The three line rows use only two coordinates.
    laws = [(1, 10, 9, 0, 0), (0, 0, 2, 3, 0), (0, 0, 0, 0, 1),
            (1, 0, 0, 0, 0), (3, 0, 0, 2, 5)]
    results = []
    for group in groups:
        values = set()
        for u in group:
            scores = [F(0) for _ in range(6)]
            for t, pool in enumerate(groups):
                counts = [0]*6
                for v in pool:
                    dx, dy, dz = [int(a == b) for a, b in zip(u, v)]
                    s = dx + dy + dz
                    for k, val in enumerate((s, max(s-1, 0), dy*dz, dx*dz, dx*dy, dx*dy*dz)):
                        counts[k] += val
                for k, row in enumerate((laws[0], *laws)):
                    scores[k] += F(counts[k]*row[t], len(pool)*sum(row))
            p, e, lx, ly, lz, m = scores
            v = lx+ly+lz+m
            values.add((p+v, e+v, 4*m))
        assert len(values) == 1
        a, b, c = values.pop()
        assert 1 >= a-b >= (b-c)/2 >= c/4 >= 0
        assert all((s*DENSITY).denominator == 1 for s in (a, b, c))
        results.append((a, b, c))
    return results


def g(x, abc):
    a, b, c = abc
    if x <= 1:
        return 1-x+a
    for lo, hi, left, right in ((1, 2, a, b), (2, 4, b, c), (4, 8, c, 0)):
        if x <= hi:
            return ((hi-x)*left+(x-lo)*right)/(hi-lo)
    return F(0)


def verify():
    classes = distributions()
    # Each tuple keeps its own q and threshold ell=q-d.
    options = [sorted({(v, q) for v in (0, 6, 18, q-1) if v < q}) for q in TAIL]
    assert prod(map(len, options)) == 36864
    costs = {}
    for ell, _ in set().union(*options):
        for k in range(len(TAIL)):
            m = 1 << k
            v = tuple(SCALE*6*m*g(F(ell+6, 6*m), abc) for abc in classes)
            assert all(x.denominator == 1 for x in v)
            costs[ell, k] = tuple(map(int, v))
    best = [F(100)]*len(classes)
    for assignment in product(*options):
        den, counts = 1, [1]
        total = [0]*len(classes)
        for ell, q in sorted(assignment):
            d = q-ell
            total = [s*d for s in total]
            for k, weight in enumerate(counts):
                for i, v in enumerate(costs[ell, k]):
                    total[i] += weight*v
            den *= d
            counts = [(d-1)*x+y for x, y in zip(counts+[0], [0]+counts, strict=True)]
        assert sum(counts) == den
        for i, value in enumerate(total):
            if value*best[i].denominator < best[i].numerator*den*SCALE:
                best[i] = F(value, den*SCALE)
    for abc, value in zip(classes, best, strict=True):
        print('scaled a,b,c =', tuple(int(x*DENSITY) for x in abc), 'minimum =', value)
    assert min(best) == F(4506625895, 4460795053) > 1
    print('PASS n=11 limitation for the specified three-coordinate test')


if __name__ == '__main__':
    verify()
