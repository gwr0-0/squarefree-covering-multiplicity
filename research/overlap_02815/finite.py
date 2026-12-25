"""Exact checks in small nonuniform spaces. Python 3.10+, standard library.
These tests are independent of the counting certificate.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from random import Random

if not __debug__:
    raise SystemExit("Enable assertions")

C = Q(563,2000)
totals = Counter()

def params(n):
    X = Q(1,n)
    return 1-2*C*(1-2*X), Q('.37345')+Q('.565')*X-Q('.4')*X*X

def weight(t,a,k):
    return min(Q(1),(1-k+a*t)/(1-a*t/2))

def test_system(profile,relations):
    n=len(profile)
    coords=tuple(range(n))
    vals=[tuple(range(len(row))) for row in profile]
    mu=[tuple(Q(t,sum(row)) for t in row) for row in profile]
    a,k=params(n)
    def bad(i,x,j,y):
        if j<i:
            return (y,x) in relations[j,i]
        return (x,y) in relations[i,j]
    def ok(f,i,x):
        return not any(bad(i,x,j,y) for j,y in f.items())
    degree={(i,x,j):sum((mu[j][y] for y in vals[j] if bad(i,x,j,y)),Q())
            for i in coords for x in vals[i] for j in coords if j!=i}
    budget=max(sum(mu[i][x]*degree[i,x,j] for x in vals[i]) for i,j in combinations(coords,2))
    assert budget<=C/n
    F=frozenset(coords)
    rows={}
    z={}
    for m in range(n+1):
        for I in combinations(coords,m):
            S=frozenset(I)
            rows[S]=[]
            for r in product(*(vals[i] for i in I)):
                totals['subset assignments']+=1
                totals['full assignments']+=int(m==n)
                f=dict(zip(I,r))
                if not any(bad(i,f[i],j,f[j]) for i,j in combinations(I,2)):
                    rows[S].append((f,prod((mu[i][f[i]] for i in I),start=Q(1))))
            z[S]=sum((w for _,w in rows[S]),Q())
            assert z[S]>0 and sum(z[S-{i}] for i in S)<=2*m*z[S]
            assert all(z[S]>=(1-2*(m-1)*budget)*z[S-{i}] for i in S)
            for c,b in [(Q('.272'),Q('.827')),(Q('.28'),Q('.818')),(C,Q('.816'))]:
                if budget<=c/n:
                    assert z[S]>=b**m
            totals['subsets']+=1
    # Direct blocked/unique counts under P_{S-i}. Keep all weights unnormalized.
    directed=Counter()
    unique=Counter()
    t={}
    integral=Q()
    for i in coords:
        for x in vals[i]:
            blocked=Q()
            for f,r in rows[F-{i}]:
                J=[j for j,y in f.items() if bad(i,x,j,y)]
                if not J or not r: continue
                blocked+=r
                totals['N=1' if len(J)==1 else 'N=2' if len(J)==2 else 'N>=3']+=1
                for j in J:
                    directed[i,x,j,f[j]]+=r
                    if len(J)==1:
                        unique[i,x,j,f[j]]+=r
            t[i,x]=blocked/z[F-{i}]
            integral+=blocked*mu[i][x]*weight(t[i,x],a,k)
    rhs=Q()
    cap=Q()
    for i,j in combinations(coords,2):
        K=F-{i,j}
        for x,y in relations[i,j]:
            ma=mb=both=Q()
            for f,r in rows[K]:
                A,B=ok(f,i,x),ok(f,j,y)
                ma+=r*A
                mb+=r*B
                both+=r*(A and B)
            u,v,rho=(q/z[K] for q in (ma,mb,both))
            d,e=degree[i,x,j],degree[j,y,i]
            assert directed[i,x,j,y]==mu[j][y]*mb
            assert directed[j,y,i,x]==mu[i][x]*ma
            assert unique[i,x,j,y]==mu[j][y]*both
            assert unique[j,y,i,x]==mu[i][x]*both
            tx,sy=t[i,x],t[j,y]
            assert a*tx<=1-u+d and a*sy<=1-v+e
            wt,ws=weight(tx,a,k),weight(sy,a,k)
            upper=(wt*(v+rho)+ws*(u+rho))/2
            assert upper<=(wt*(v+min(u,v))+ws*(u+min(u,v)))/2<=2-k+3*d*e/k
            rhs+=mu[i][x]*mu[j][y]*z[K]*upper
            totals['forbidden points']+=1
            totals['rho!=uv']+=int(rho!=u*v and mu[i][x]*mu[j][y]>0)
            totals['rho<min']+=int(rho<min(u,v) and mu[i][x]*mu[j][y]>0)
        cap+=z[K]*((2-k)*budget+3*budget**2/k)
    assert integral<=rhs<=cap
    totals['systems']+=1

def abstract():
    # Maximal u,v,rho give the largest left side for each fixed t,s,d,e.
    for n in (2,3,10,134,1000000):
        a,k=params(n)
        p=2*k/3
        T=[Q(0),p/(2*a),p/a,Q('.7'),Q(1)]
        D=[Q(0),k/3,p,Q('.1'),Q('.7'),Q(1)]
        for t,s,d,e in product(T,T,D,D):
            u,v=min(Q(1),1-a*t+d),min(Q(1),1-a*s+e)
            wt,ws=weight(t,a,k),weight(s,a,k)
            assert t*wt>=t-Q('.084')*(1-t)
            rho=min(u,v)
            val=(wt*(v+rho)+ws*(u+rho))/2
            assert val<=2-k+3*d*e/k
            totals['abstract tuples']+=1
            totals['equality in (5)']+=int(val==2-k+3*d*e/k)
            totals['violations if no overlap discount']+=int(wt*v+ws*u>2-k+3*d*e/k)
            totals['violations with 2.99/k']+=int(val>2-k+Q('2.99')*d*e/k)

def main():
    abstract()
    rng=Random(2815)
    for n in range(2,7):
        for j in range(20):
            rows=[[rng.randrange(0,7),rng.randrange(8,20),rng.randrange(70,100)] for _ in range(n)]
            edges={}
            for i,l in combinations(range(n),2):
                remaining=C/n
                cells=list(product(range(3),repeat=2))
                rng.shuffle(cells)
                edges[i,l]=set()
                for x,y in cells:
                    mass=Q(rows[i][x]*rows[l][y],sum(rows[i])*sum(rows[l]))
                    if mass<=remaining and rng.randrange(4):
                        remaining-=mass
                        edges[i,l].add((x,y))
            test_system(rows,edges)
    # All possible 3-part binary relations for skew weights, filtered by actual mass.
    rows=[[1,10]]*3
    cells=list(product(range(2),repeat=2))
    good=[]
    for mask in range(16):
        r={(x,y) for p,(x,y) in enumerate(cells) if mask>>p & 1}
        if sum(Q(rows[0][x]*rows[1][y],121) for x,y in r)<=C/3:
            good.append(r)
    for triple in product(good,repeat=3):
        test_system(rows,dict(zip(combinations(range(3),2),triple)))
    for name in sorted(totals):
        print(name,totals[name])
    assert min(totals.values())>0 and totals['systems']==100+len(good)**3
    print("FINITE CHECKS PASS")

if __name__=='__main__':
    main()
