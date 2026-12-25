"""Direct exact checks of the new scalar and subset estimates. Python 3.10+."""
from random import Random
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as F
from math import prod
if not __debug__:
    raise SystemExit('Assertions required')
rng=Random(17060)
c=F(17,60)
a=1-2*c
M,k,b,C=map(F,('.08','.3647','.38','5.6'))
counts=Counter()

def weight(t):
    return max(F(),1+M-M/t) if t else F()

def scalar(r,t,s,u,v,rho,d,e):
    assert a<=r<=1 and min(u,v)>=rho>=0
    assert r*t<=1-u+d and r*s<=1-v+e
    lhs=(weight(t)*(v+rho)+weight(s)*(u+rho))/2
    cap=2-k-b*(r-a)+C*d*e
    assert lhs<=cap
    counts['scalar']+=1
    counts['needs_de']+=int(lhs>cap-C*d*e)
    return lhs

def test(mu,E):
    n=len(mu)
    coords=range(n)
    pairs=list(combinations(coords,2))
    delta=c/n
    space=[range(len(row)) for row in mu]
    assert all(sum(row)==1 and min(row)>=0 for row in mu)
    for i,j in pairs:
        assert sum(mu[i][x]*mu[j][y] for x,y in E[i,j])<=delta
    # Enumerate the full product. Ignore restrictions incident to deleted
    # coordinates; their original independent weights sum to one.
    z=F()
    zi=Counter()
    zij=Counter()
    free=Counter()
    joint=Counter()
    old=Counter()
    edges=[(i,j,e) for (i,j),e in E.items() if e]
    for p in product(*space):
        counts['assignments']+=1
        mass=prod(mu[i][x] for i,x in enumerate(p))
        if not mass:
            continue
        bad=[(i,j) for i,j,e in edges if (p[i],p[j]) in e]
        if not bad:
            z+=mass
        for i in coords:
            if all(i in edge for edge in bad):
                zi[i]+=mass
                for x in space[i]:
                    hits=sum((x,p[j]) in E[i,j] if i<j else (p[j],x) in E[j,i]
                             for j in coords if j!=i)
                    if not hits:
                        free[i,x]+=mass
                    if hits>=3:
                        counts['triple']+=1
        for i,j in pairs:
            if all(i in edge or j in edge for edge in bad):
                zij[i,j]+=mass
                for h,l in [(i,j),(j,i)]:
                    for x in space[h]:
                        if not any((x,p[v]) in E[h,v] if h<v else (p[v],x) in E[v,h]
                                   for v in coords if v!=h and v!=l):
                            old[i,j,h,x]+=mass
                for x,y in E[i,j]:
                    if all(((x,p[v]) not in E[i,v] if i<v else (p[v],x) not in E[v,i])
                           and ((y,p[v]) not in E[j,v] if j<v else (p[v],y) not in E[v,j])
                           for v in coords if v!=i and v!=j):
                        joint[i,j,x,y]+=mass
    assert z>=F('.815')**n and sum(zi.values())<=2*n*z
    assert all(z>=(1-2*(n-1)*delta)*zi[i] for i in coords)
    t={(i,x):1-free[i,x]/zi[i] for i in coords for x in space[i]}
    lhs=[zi[i]*sum(mu[i][x]*t[i,x]*weight(t[i,x]) for x in space[i]) for i in coords]
    directs=Counter()
    caps={}
    for i,j in pairs:
        oldz=zij[i,j]
        r=min(zi[i],zi[j])/oldz
        for x,y in E[i,j]:
            amount=mu[i][x]*mu[j][y]*oldz
            u,v,rho=old[i,j,i,x]/oldz,old[i,j,j,y]/oldz,joint[i,j,x,y]/oldz
            d=sum(mu[j][h] for g,h in E[i,j] if g==x)
            e=sum(mu[i][g] for g,h in E[i,j] if h==y)
            scalar(r,t[i,x],t[j,y],u,v,rho,d,e)
            directs[i,j]+=amount*weight(t[i,x])*(v+rho)/2
            directs[j,i]+=amount*weight(t[j,y])*(u+rho)/2
            counts['rho_ne_uv']+=int(amount>0 and rho!=u*v)
        caps[i,j]=delta*oldz*(2-k-b*(r-a)+C*delta)
        assert directs[i,j]+directs[j,i]<=caps[i,j]
    for i in coords:
        assert zi[i]-(1+M)*z<=lhs[i]<=sum(directs[i,j] for j in coords if j!=i)
    for mask in range(1,1<<n):
        H=[i for i in coords if mask>>i&1]
        inside=sum(val for (i,j),val in caps.items() if i in H and j in H)
        cross=delta*sum(zij[i,j] for i,j in pairs if (i in H)!=(j in H))
        assert sum(lhs[i] for i in H)<=inside+cross
        counts['subsets_H']+=1
    counts['systems']+=1

for n in (3,4,5,6,7,8,9,10):
    pairs=list(combinations(range(n),2))
    for kind in range(3):
        q=F(1,6) if kind!=2 else F(1,50)
        mu=[[q,1-q] for i in range(n)]
        E={p:set() for p in pairs}
        for i,j in pairs:
            if kind==0 or (kind==1 and not i):
                E[i,j].add((0,0))
            if kind==2:
                h=rng.randrange(4)
                if h<3:
                    E[i,j].add([(0,1),(1,0),(0,0)][h])
        test(mu,E)
for n in [3,4,5]:
    for _ in range(20):
        mu=[[F(1,20),F(rng.randrange(0,6),20)] for i in range(n)]
        for row in mu:
            row.append(1-sum(row))
        E={}
        for i,j in combinations(range(n),2):
            cells=list(product(range(3),repeat=2))
            rng.shuffle(cells)
            res=c/n
            E[i,j]=set()
            for x,y in cells:
                cost=mu[i][x]*mu[j][y]
                if cost<=res and rng.randrange(2):
                    E[i,j].add((x,y))
                    res-=cost
        test(mu,E)
print('systems',dict(counts),flush=True)
assert counts['triple'] and counts['rho_ne_uv']
for i in range(25000):
    r=a+(1-a)*F(rng.randrange(101),100)
    t,s=[F(rng.randrange(101),100) for _ in range(2)]
    U,V=[q*r*F(rng.randrange(101),100) for q in (t,s)]
    if i%2:
        U=V=min(U,V)
    scalar(r,t,s,1-U,1-V,1-max(U,V),r*t-U,r*s-V)
assert counts['needs_de']
print('including scalar stress',dict(counts))
print('PASS')
