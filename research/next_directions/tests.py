"""Small exact tests of the new local inequalities, not a proof for unbounded n."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod
from random import Random
from collections import Counter

if not __debug__:
    raise SystemExit("Enable assertions")

C, B, r = Q('.27185'), Q('2.008'), Q('.354')
a = 1-B*C
k = a*r*(2-r)
stats = Counter()

def test(weights, edges):
    n = len(weights)
    mu = [[Q(w,sum(row)) for w in row] for row in weights]
    delta = C/n
    pairs = list(combinations(range(n),2))
    def forbidden(i,x,j,y):
        return ((i,x,j,y) if i<j else (j,y,i,x)) in edges
    values = [range(len(row)) for row in weights]
    for i,j in pairs:
        assert sum(mu[i][x]*mu[j][y] for x,y in product(values[i],values[j]) if forbidden(i,x,j,y)) <= delta
    full = frozenset(range(n))
    table, Z = {},{}
    for m in range(n+1):
        for parts in combinations(range(n),m):
            L = frozenset(parts)
            table[L] = []
            for row in product(*(values[i] for i in parts)):
                f = dict(zip(parts,row))
                if not any(forbidden(i,f[i],j,f[j]) for i,j in combinations(parts,2)):
                    table[L].append((f,prod((mu[i][f[i]] for i in parts),start=Q(1))))
            Z[L] = sum(w for _,w in table[L])
            assert Z[L] >= Q('.815')**m
            assert sum(Z[L-{i}] for i in L) <= B*m*Z[L]
    L=full
    z={i:Z[L-{i}] for i in L}
    R={i:Z[L]/z[i] for i in L}
    d={(i,x,j):sum((mu[j][y] for y in values[j] if forbidden(i,x,j,y)),Q(0))
       for i in L for x in values[i] for j in L-{i}}
    # t uses direct conditional counts, independently of the pair formula.
    t, u, P, O, D = {},{},{},{},{}
    for i in L:
        O[i]=Q(0)
        for x in values[i]:
            hits=[(w,[j for j in L-{i} if forbidden(i,x,j,f[j])]) for f,w in table[L-{i}]]
            t[i,x]=sum((w for w,js in hits if js),Q(0))/z[i]
            O[i]+=mu[i][x]*sum(w*max(len(js)-1,0) for w,js in hits)
            for j in L-{i}:
                K=L-{i,j}
                u[i,x,j]=sum((w for f,w in table[K] if all(not forbidden(i,x,h,f[h]) for h in K)),Q(0))/Z[K]
                P[i,x,j]=sum((w for w,js in hits if j in js),Q(0))
        for j in L-{i}:
            D[i,j]=delta*Z[L-{i,j}]-sum(mu[i][x]*P[i,x,j] for x in values[i])
            assert D[i,j]>=0
        assert O[i]+sum(D[i,j] for j in L-{i}) == delta*sum(Z[L-{i,j}] for j in L-{i})-z[i]*(1-R[i])
        stats['overlap positive']+=int(O[i]>0)
    # Direct sum over the individual edges for both directions.
    for i,x,j,y in edges:
        for h,b,l,f in [(i,x,j,y),(j,y,i,x)]:
            K=L-{h,l}
            rho=z[h]/Z[K]
            tx,sy=t[h,b],t[l,f]
            ux,vy=u[h,b,l],u[l,f,h]
            dx,ey=d[h,b,l],d[l,f,h]
            assert a*tx <= rho*tx <= 1-ux+dx
            gx,gy=1-max(0,k-a*tx),1-max(0,k-a*sy)
            G=2-k+dx*ey/k-gx*vy-gy*ux
            assert G>=0
            assert G>= (rho-a)*tx-dx and G>=vy*(1-gx)-ey
            stats['directed incidences']+=1
            if Q('.334')<=tx<=Q('.374') and rho>a+Q('.0005'):
                assert Q('.000167')*vy <= (1+Q('.000167')/Q('.094'))*G+dx*ey/Q('.094')
                stats['inside band']+=1
    # Exercise the low-ratio inequality for variable admissible lower bounds
    # and widths. The actual fixed threshold is usually empty at small n.
    alpha=min([R[i] for i in L]+[1-delta*sum(Z[L-{i,j}] for j in L-{i})/z[i] for i in L]
              +[z[i]/Z[L-{i,j}] for i in L for j in L-{i}])
    assert alpha>=a
    for level in sorted(set(R.values())):
        H={i for i in L if R[i]<=level}
        if len(H)<2:
            continue
        eta=level-alpha
        WH=sum(z[i] for i in H)
        X=delta*sum(Z[L-{i,j}] for i,j in combinations(H,2))/WH
        qmass=Q(0)
        tpmass=Q(0)
        for i in H:
            for x in values[i]:
                for f,w in table[L-{i}]:
                    count=sum(1 for j in H-{i} if forbidden(i,x,j,f[j]) and
                              (d[i,x,j],i) < (d[j,f[j],i],j))
                    qmass+=mu[i][x]*w*int(count>0)
                    tpmass+=mu[i][x]*w*count*t[i,x]
        assert qmass>=WH*(X-eta)
        assert qmass*qmass<=WH*tpmass
        assert max(Q(0),alpha*tpmass/WH-eta)**2<=delta*X*X
        assert max(Q(0),alpha*max(Q(0),X-eta)**2-eta)**2<=delta*X*X
        stats['low sets']+=1
        stats['strictly positive truncated X']+=int(X>eta)
        stats['orientation active']+=int(tpmass>0)
    stats['systems']+=1

rng=Random(2527)
for n in range(3,7):
    for _ in range(36):
        weights=[[rng.randrange(1,11),rng.randrange(11,41),rng.randrange(50,105)] for i in range(n)]
        edges=set()
        for i,j in combinations(range(n),2):
            positions=list(product(range(3),repeat=2))
            rng.shuffle(positions)
            room=C/n
            for x,y in positions:
                mass=Q(weights[i][x]*weights[j][y],sum(weights[i])*sum(weights[j]))
                if mass<=room and rng.random()<.75:
                    edges.add((i,x,j,y))
                    room-=mass
        test(weights,edges)
# A disjoint triangle of edge events. All three ratios attain the same
# first union bound. The masses s(1-s) are just below C/3.
s=Q(1,10)
assert s*(1-s)<C/3
test([[1,9]]*3,{(0,0,1,1),(1,0,2,1),(0,1,2,0)})
# Inserting 0 into part 0 fails exactly when part 1 samples its first atom.
test([[1,9],[35,65],[1,9]],{(0,0,1,0),(0,1,2,0)})
assert all(stats[key]>0 for key in ('overlap positive','inside band','strictly positive truncated X','orientation active'))
for key in sorted(stats):
    print(key,stats[key])
print("PASS. Finite diagnostics with variable widths for the low sets.")
