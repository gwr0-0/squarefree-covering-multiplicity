"""Exact slack checks for full sets. Reuse only the referee's list of inputs."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from itertools import product, combinations
from math import prod

if not __debug__:
    raise RuntimeError("Use Python without -O")
with redirect_stdout(StringIO()):
    from independent_finite_enumeration import seen_specs

C = Q(563, 2000)
counts = Counter()

def check(mu, edges):
    n = len(mu)
    parts = range(n)
    mass = Counter()
    for i,x,j,y in edges:
        mass[i,j] += mu[i][x] * mu[j][y]
    if any(n * r > C for r in mass.values()):
        return
    counts['systems'] += 1
    counts['empty_edge_set'] += int(not edges)
    counts['positive_budget'] += int(any(mass.values()))
    pts = [[(i,x) for x,r in enumerate(row) if r] for i,row in enumerate(mu)]
    adj = {p:set() for row in pts for p in row}
    for i,x,j,y in edges:
        if mu[i][x] * mu[j][y]:
            adj[i,x].add((j,y))
            adj[j,y].add((i,x))
    # Weight of each valid assignment with precisely the listed parts deleted.
    def valid(*omit):
        for a in product(*(pts[i] for i in parts if i not in omit)):
            if all(q not in adj[p] for p,q in combinations(a,2)):
                yield frozenset(a), prod((mu[i][x] for i,x in a), start=Q(1))
    a = 1 - 2*C*(1-Q(2,n))
    k = Q(37345,100000) + Q(565,1000)/n - Q(2,5)/n**2
    w = {}
    left = triple = Q(0)
    for i in parts:
        old = list(valid(i))
        for p in pts[i]:
            dist = Counter()
            for ass,r in old:
                N = len(ass & adj[p])
                dist[N] += r
                counts['positive_triple_visits'] += int(N >= 3)
            z = sum(dist.values())
            t = 1 - dist[0]/z
            w[p] = min(Q(1), (1-k+a*t)/(1-a*t/2))
            factor = mu[i][p[1]] * w[p]
            left += factor * (z-dist[0])
            triple += factor * sum(r*max(0,N-2) for N,r in dist.items())/2
    true = cap = uv = nesting = Q(0)
    for i,x,j,y in edges:
        r = mu[i][x]*mu[j][y]
        if not r:
            continue
        p,q = (i,x),(j,y)
        old = dict(valid(i,j))
        z = sum(old.values())
        A = {s for s in old if not s & adj[p]}
        B = {s for s in old if not s & adj[q]}
        def prob(event):
            return sum((old[s] for s in event), Q(0))/z
        u,v = prob(A),prob(B)
        def rhs(joint):
            return r*z*(w[p]*(v+joint)+w[q]*(u+joint))/2
        true += rhs(prob(A & B))
        cap += rhs(min(u,v))
        uv += rhs(u*v)
        nesting += r*z*(w[p]+w[q])*min(prob(A-B),prob(B-A))/2
    assert true-left == triple >= 0
    assert cap-true == nesting >= 0
    assert n >= 4 or triple == 0
    counts['both_positive'] += int(triple > 0 and nesting > 0)
    counts['triple_positive'] += int(triple > 0)
    counts['nesting_positive'] += int(nesting > 0)
    counts['uv_fails'] += int(uv < left)
    return left,true,cap,uv

for profile,edges in sorted(seen_specs):
    check([[Q(*x) for x in row] for row in profile],edges)
print(len(seen_specs), 'inputs', dict(counts))
assert counts['systems'] == 656 and counts['uv_fails'] == 7
for q in [Q(1,10),Q(1,100),Q(3,10)]:
    L,R,H,U = check([[q,1-q]]*3,[(i,0,j,0) for i,j in combinations(range(3),2)])
    assert L == R == H > 0 and U == (1-q/2)*L
    print('triangle', q, 'L =', L, 'uv/L =', U/L)
print('SLACK PASS')
# Additional examples, separate from the 656 systems above.
for n in range(2,10):
    q = Q(1,10)
    L,R,H,U = check([[q,1-q]]*n,[(i,0,j,0) for i,j in combinations(range(n),2)])
    u = (1-q)/(1+(n-3)*q)
    assert L == R == H > 0 and U == (1+u)*L/2
    print('clique', n, 'q =', q, 'uv/L =', U/L)
# Pure star: the centre can be blocked three times, insertion events nested.
q = Q(1,4)
L,R,H,U = check([[q,1-q]]*4,[(0,0,j,0) for j in (1,2,3)])
assert L < R == H
print('star: R-L =', R-L, 'cap-R =', H-R)
# On the third part, the rare values conflict with distinct atoms.
L,R,H,U = check([[q,1-q]]*2 + [[q,q,1-2*q]],[(0,0,1,0),(0,0,2,0),(1,0,2,1)])
assert L == R < H
print('split: R-L =', R-L, 'cap-R =', H-R)
print('ADDITIONAL CHECKS PASS')
