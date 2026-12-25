"""Independent small-system diagnostics for the post-review count. Standard library."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
from math import prod
import json

if not __debug__:
    raise SystemExit("Enable assertions")

# The two rational bounds on c* are justified in check_constants.py.
LOW = Q('0.27184916979702097')
HIGH = Q('0.27184916979702098')
HALF_LOW = Q('0.26978904939721249')
BASE = Q(163,200)


def all_masses(weights, masks):
    # Forbidden mask bit 2*x+y for part values x,y in {0,1}.
    n = len(weights)
    z = []
    for S in range(1 << n):
        coords = [i for i in range(n) if S >> i & 1]
        pairs = [(i,j,masks[i,j]) for i,j in combinations(coords, 2) if masks[i,j]]
        good = 0
        for values in product(range(2), repeat=len(coords)):
            a = dict(zip(coords, values))
            if all(not ((m >> (2*a[i]+a[j])) & 1) for i,j,m in pairs):
                good += prod(weights[i][a[i]] for i in coords)
        z.append(Q(good, prod(sum(weights[i]) for i in coords)))
    return z


def pair_mass(w, i, j, mask):
    return Q(sum(w[i][x]*w[j][y] for x,y in product(range(2),repeat=2)
                 if mask >> (2*x+y) & 1), sum(w[i])*sum(w[j]))


def test(w, masks):
    n = len(w)
    c = n*max(pair_mass(w, i, j, m) for (i,j),m in masks.items())
    assert c <= LOW
    z = all_masses(w, masks)
    for S, mass in enumerate(z):
        m = S.bit_count()
        assert mass >= BASE**m
        deleted = [z[S ^ (1<<i)] for i in range(n) if S >> i & 1]
        assert sum(deleted) <= Q('2.00793263698202144')*m*mass
        if c <= HALF_LOW:
            assert all(2*mass >= d for d in deleted)
    # One formula differentiates the Bernoulli mixture over all subsets.
    # The other takes the sum of single-deletion probabilities.
    for t in (Q(1,3), Q(3,4), Q(1)):
        def prob(m, k):
            return t**k*(1-t)**(m-k)
        def deriv(k):
            plus = k*prob(n-1,k-1) if k else 0
            minus = (n-k)*prob(n-1,k) if k<n else 0
            return plus-minus
        Z = sum(v*prob(n, S.bit_count()) for S,v in enumerate(z))
        direct = sum(v*deriv(S.bit_count()) for S,v in enumerate(z))
        W = sum((n-S.bit_count())*v*prob(n-1,S.bit_count())
                for S,v in enumerate(z) if S < (1<<n)-1)
        assert t*direct == n*Z-W
        assert Z > 0 and direct <= 0
    return len(z)-1


def main():
    rows = json.loads(Path(__file__).with_name('designs.json').read_text())
    counts = [0,0,0]
    pairs = list(combinations(range(3), 2))
    for design in rows.values():
        w = design['weights']
        allowed = []
        for i,j in pairs:
            masses = [3*pair_mass(w,i,j,m) for m in range(16)]
            assert not any(LOW < p <= HIGH for p in masses)
            # On these nine designs, the old cubic and the new threshold
            # accept exactly the same pair masks, not just the same totals.
            assert all(((2*p)**3+(2*p)**2+2*p <= 1) == (p<=LOW) for p in masses)
            allowed.append([m for m,p in enumerate(masses) if p <= LOW])
        size = prod(map(len,allowed))
        assert size == design['legal']
        counts[0] += size
        for row in product(*allowed):
            counts[1] += test(w,dict(zip(pairs,row)))
            counts[2] += int(any(row))
    assert counts[:2] == [1801,12607]
    print("Nine weight sets. Legal systems, nonempty subsets, systems with edges:", counts)
    # At n >= 9 the plain union estimate with the worst allowed pair masses
    # no longer guarantees existence. Only the strip examples saturate all budgets closely.
    # A strip uses one rare value of one endpoint and both values of the other.
    for n in (9,10,11):
        for style in ('strips','small blocks','mixed'):
            rare, total = (1, 6 if n == 9 else 7) if style == 'small blocks' else (271849,10**6*n)
            w = [[rare,total-rare] for _ in range(n)]
            masks = {(i,j): (1 if style == 'small blocks' or (style=='mixed' and (j-i)%3==1)
                            else 3 if (i+j)%2 else 5) for i,j in combinations(range(n),2)}
            print(n, style, test(w, masks), "nonempty subsets")
    print("PASS. Finite diagnostics only.")


if __name__ == '__main__':
    main()
