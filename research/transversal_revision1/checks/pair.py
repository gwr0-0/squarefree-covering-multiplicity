"""Exact finite diagnostics, Python >=3.11 standard library. Run without -O."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations, permutations
from random import Random

if not __debug__:
    raise SystemExit("Run with Python assertions enabled.")

def polynomial(x):
    return x**3 + x**2 + x - 1

lo = Q(54368901269207636, 10**17)
hi = lo + Q(1, 10**17)
assert polynomial(lo) < 0 < polynomial(hi)
assert Q(1, 2) < lo < hi < Q(11, 20)
assert (1-hi) * Q(1,3) * Q(5,3) > Q(1,4)
assert hi/2 < Q(1,4)*(2-Q(1,4))
print('Exact bracket for x:', lo, hi)
for x in (lo, hi, Q(1,2), Q(11,20)):
    a, r = 1-x, x/(1+x)
    k = a*r*(2-r)
    assert (a*r*r + (2-k)*x - 1)*(1+x) == polynomial(x)

# Scalar inequality on a grid, with the true maximizers of the bilinear form
# for the two independent intervals found by taking their endpoints.
for k in (Q(1,10), Q(53,200), Q(1,2), Q(1)):
    for d, e in product([Q(j,24) for j in range(25)], repeat=2):
        p, q = max(0,k-d), max(0,k-e)
        for u,v in product((0,p),(0,q)):
            assert u+v+(1-v)*(p-u)+(1-u)*(q-v) >= k-d*e/k
print('Scalar corner cases:', 4*25*25*4)

counts = Counter()
def verify(masses, edges, name):
    n = len(masses)
    S = tuple(range(n))
    D = [range(len(row)) for row in masses]
    mu = [[Q(e,sum(row)) for e in row] for row in masses]
    def hit(i,x,j,y):
        key = (i,x,j,y) if i < j else (j,y,i,x)
        return key in edges
    def allowed(z):
        return not any(hit(i,z[i],j,z[j]) for i,j in combinations(z,2))
    def delete(T,*ii):
        return tuple(j for j in T if j not in ii)
    def degree(i,x,j):
        return sum((mu[j][y] for y in D[j] if hit(i,x,j,y)),Q())
    mass = {(i,j):sum(mu[i][x]*degree(i,x,j) for x in D[i])
            for i,j in combinations(S,2)}
    delta = max(mass.values())
    premise = polynomial(2*n*delta) <= 0
    counts[name+'.tested'] += 1
    if premise:
        counts[name+'.premise'] += 1
    Z, law, W, R = {}, {}, {}, {}
    for m in range(n+1):
        for T in combinations(S,m):
            raw = []
            for row in product(*(D[i] for i in T)):
                z = dict(zip(T,row))
                if allowed(z):
                    p = Q(1)
                    for i,x in z.items():
                        p *= mu[i][x]
                    raw.append((z,p))
            Z[T] = sum((p for z,p in raw),Q())
            if premise:
                assert Z[T] >= Q(1,2**m)
            if Z[T] == 0:
                return
            law[T] = [(z,p/Z[T]) for z,p in raw]
            for i in T:
                R[T,i] = Z[T]/Z[delete(T,i)]
            W[T] = sum((1/R[T,i] for i in T),Q())
            if premise:
                assert W[T] <= 2*m
                assert all(R[T,i] >= 1-2*(m-1)*delta for i in T)
    # Stress-test the local estimate even far outside the theorem's premise.
    # Rational parameters are legitimate for the whole finite inequality.
    a = min(R[delete(S,i),j] for i,j in permutations(S,2))
    a = min(a, 1-hi)
    r = lo/(1+lo)
    k = a*r*(2-r)
    assert 0 < k < 1
    counts[name+'.positive'] += 1
    if premise:
        assert a == 1-hi
    def blocked(i,x,T):
        return sum((p for z,p in law[T] if any(hit(i,x,j,y) for j,y in z.items())),Q())
    t, g = {}, {}
    lower = W[S] - n*(1+a*r*r)
    integral = Q()
    for i in S:
        for x in D[i]:
            t[i,x] = b = blocked(i,x,delete(S,i))
            g[i,x] = 1-max(k-a*b,0)
            assert g[i,x]*b >= b-a*r*r*(1-b)
            integral += mu[i][x]*b*g[i,x]/R[S,i]
        assert sum(mu[i][x]*(1-t[i,x]) for x in D[i]) == R[S,i]
    pair, bound, qsum = Q(), Q(), Q()
    for i,j in combinations(S,2):
        K = delete(S,i,j)
        q = Z[K]/Z[S]
        qsum += q
        assert q*R[S,i]*R[delete(S,i),j] == 1
        assert q*R[S,j]*R[delete(S,j),i] == 1
        cost, mixed = Q(), Q()
        for x,y in product(D[i],D[j]):
            if not hit(i,x,j,y):
                continue
            u, v = 1-blocked(i,x,K), 1-blocked(j,y,K)
            d, e = degree(i,x,j), degree(j,y,i)
            assert R[delete(S,i),j]*t[i,x] <= 1-u+d
            assert R[delete(S,j),i]*t[j,y] <= 1-v+e
            z = g[i,x]*v+g[j,y]*u
            assert z <= 2-k+d*e/k
            counts['edge_checks'] += 1
            if z > 2-k:
                counts['edges_needing_error'] += 1
                counts['error_at_premise'] += int(premise)
            cost += mu[i][x]*mu[j][y]*z
            mixed += mu[i][x]*mu[j][y]*d*e
        assert mixed <= mass[i,j]**2
        assert cost <= (2-k)*mass[i,j] + mass[i,j]**2/k
        pair += q*cost
        bound += q*((2-k)*delta+delta**2/k)
    assert lower <= integral <= pair <= bound
    assert 2*qsum == sum(W[delete(S,i)]/R[S,i] for i in S)
    if all(W[delete(S,i)] <= 2*(n-1) for i in S):
        assert qsum <= (n-1)*W[S]
        counts['aggregate_step'] += 1
    if lower > 0:
        counts['positive_lower'] += 1
        counts['positive_lower_at_premise'] += int(premise)
    if premise:
        assert bound <= ((2-k)*delta+delta**2/k)*(n-1)*W[S]
        assert ((2-k)*delta+delta**2/k)*(n-1) < (1-a*r*r)/2

def universe(masses):
    return [(i,x,j,y) for i,j in combinations(range(len(masses)),2)
            for x,y in product(range(len(masses[i])),range(len(masses[j])))]

for weights in ([[1,1]]*3, [[1,2],[3,2],[1,3]], [[1,99],[97,3],[2,98]],
                [[3,97],[7,93],[11,89]]):
    pairs = universe(weights)
    for mask in range(1<<len(pairs)):
        verify(weights,{e for i,e in enumerate(pairs) if (mask >> i)&1},'binary')
rng = Random(713)
for i in range(500):
    n = 4 + int(i%5==0)
    weights = [[rng.randrange(1,40) for _ in range(rng.choice((2,2,3)))] for j in range(n)]
    edges = set(rng.sample(universe(weights),rng.randrange(1,11)))
    verify(weights,edges,'larger')
for n in range(2,7):
    # Concentrated edges and masses close to the pair threshold.
    w = [[1,4*n-1]]*n
    verify(w,{(i,0,j,y) for i,j in combinations(range(n),2) for y in range(2)},'stars')
    w = [[1,3]]*n
    verify(w,{(i,0,j,0) for i,j in combinations(range(n),2)},'rectangles')
assert counts['positive_lower'] > 0 and counts['edges_needing_error'] > 0
for key in sorted(counts):
    print(key,counts[key])
print('PASS. Finite diagnostics only. The general proof is in the manuscript.')
