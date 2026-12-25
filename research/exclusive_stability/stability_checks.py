"""Verify identities by direct probability sums. Python 3.10+, standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod,isqrt
from collections import Counter
from random import Random

if not __debug__:
    raise SystemExit("Assertions required")

stats=Counter()
rng=Random(5672000)

def test(mu,edges,s,small):
    n=len(mu)
    idx=range(n)
    ss=F(s)
    c=F(1,8)
    q=c*ss*ss
    # Enclose the analytic induction root by rationals with known direction.
    rad=1-4*q
    scale=10**18
    below=F(isqrt((rad.numerator*scale**2)//rad.denominator),scale)
    above=below+F(1,scale)
    assert below**2<=rad<above**2
    a=(1+above)/2  # stricter RHS in (6) than using the exact root
    coords=tuple(range(n))
    pairs=list(combinations(idx,2))
    assert all(sum(row)==1 and min(row)>0 for row in mu)
    orig=mu
    mu=[[t*ss for t in row]+[1-ss] for row in orig]
    pts=[range(len(row)) for row in mu]
    def bad(i,x,j,y):
        return (x,y) in edges[i,j] if i<j else (y,x) in edges[j,i]
    def hit(i,x,state):
        return sum(bad(i,x,j,y) for j,y in state.items())
    tab={}
    for size in range(4):
        for deleted in combinations(idx,size):
            keep=sorted(set(idx)-set(deleted))
            tv=[]
            for row in product(*(pts[j] for j in keep)):
                stats['assignments']+=1
                state=dict(zip(keep,row))
                p=prod((mu[j][y] for j,y in state.items()),start=F(1))
                if p and not any(bad(i,state[i],j,state[j]) for i,j in combinations(keep,2)):
                    tv.append((state,p))
            z=sum((p for state,p in tv),F(0))
            if deleted and z==0: raise ValueError("zero deletion mass")
            tab[deleted]=z,[(state,p/z) for state,p in tv]
    def Z(*args):return tab[tuple(sorted(args))][0]
    w=[n*Z(i)/sum(Z(j) for j in idx) for i in idx]
    ar=min(Z(*d)/Z(*d,j) for sz in (1,2) for d in combinations(idx,sz) for j in idx if j not in d)
    assert ar>0
    if small:assert ar>=a
    p0={e:sum((orig[e[0]][x]*orig[e[1]][y] for x,y in edges[e]),F(0)) for e in pairs}
    b=sum(p0.values(),F(0))/n
    d=Counter()
    for (i,j) in pairs:
        for x,y in edges[i,j]:
            d[i,x,j]+=mu[j][y]
            d[j,y,i]+=mu[i][x]
    out=Counter()
    for (i,j) in pairs:
        for x,y in edges[i,j]:
            if d[i,x,j]<=d[j,y,i]:
                out[i,x,j]+=mu[j][y]
            else:out[j,y,i]+=mu[i][x]
    U={}
    for i in idx:
        for x in pts[i]:
            for j in idx:
                if i!=j:
                    U[i,x,j]=sum((p for state,p in tab[tuple(sorted((i,j)))][1]
                                 if hit(i,x,state)),F(0))
    sums=Counter()
    for i in idx:
        for x in pts[i]:
            hist=Counter()
            for row,p in tab[i,][1]:hist[hit(i,x,row)]+=p
            t=1-hist[0]
            O=sum((max(k-1,0)*p for k,p in hist.items()),F(0))
            B=L=Bp=J=D=raw=F(0)
            deg=[]
            incoming=[]
            for j in idx:
                if i==j:continue
                r=Z(i)/Z(i,j)
                dj=d[i,x,j]
                f=out[i,x,j]
                B+=dj*U[i,x,j]/r
                Bp+=f*U[i,x,j]/r
                L+=sum((mu[j][y]*U[j,y,i] for y in pts[j] if bad(i,x,j,y)),F(0))/r
                J+=dj-f
                D+=f
                deg.append(dj)
                incoming.append(dj-f)
                raw+=dj/r
            H=D+J-max(deg)
            Hm=J-max(incoming)
            assert t==raw-L-O and B>=H*t and B>=t+O-hist[1] and B-Bp>=Hm*t
            assert H*(H-L-B)<=B
            active=x<len(orig[i])
            xi=min(D,t)
            V=(xi-ss*b*active)**2+D*max(0,t-D)
            for key,v in [('D',D),('H',H),('B',B),('Bp',Bp),('L',L),('O',O),
                          ('t',t),('V',V),('Q',Hm*t),('dt',D*t)]:
                sums[key]+=mu[i][x]*v/n
                sums['w'+key]+=w[i]*mu[i][x]*v/n
    stats['systems']+=1
    stats['unweighted_different']+=int(sums['L']!=sums['B'])
    stats['positive_overlap']+=int(sums['O']>0)
    assert sums['D']==ss**2*b and sums['wL']==sums['wB']
    assert max(0,sums['wH']-2*sums['wL'])**2<=sums['wL']
    assert max(0,sums['H']-(1+1/ar)*sums['L'])**2<=sums['L']/ar
    Y=sums['wL']+sums['wO']
    assert Y>=sums['wBp']+sums['wB']/2
    assert sums['wt']==1-n*Z()/sum(Z(i) for i in idx)
    if small:
        assert max(p0.values())<=c/n
        gap=c*(1-F(1,n))-2*b
        assert sums['wt']<=q/a-a*ss**2*gap-Y
        # Check (6) using the upper enclosure and exact square-root error.
        deficit=F(3,2)*a*(ss**3*b*b+sums['V'])+a*sums['Q']/2-(1+3*ss*b)*Y
        assert max(0,deficit)**2<=F(9,4)*ss**6*b*b*c/n
        stats['small_budget']+=1
        stats['needs_sqrt']+=int(deficit>0)
    if ss==1:
        cells=[(i,x,j,y,mu[i][x]*mu[j][y]) for i,j in pairs for x,y in edges[i,j]]
        if len(cells)<=13:
            best=F(0)
            for mask in range(1<<len(cells)):
                stats['kept_masks']+=1
                label={}
                cost=F(0)
                for k,(i,x,j,y,v) in enumerate(cells):
                    if mask>>k&1:
                        if label.setdefault((i,x),j)!=j or label.setdefault((j,y),i)!=i:break
                        cost+=v
                else:best=max(best,cost)
            e=b-best/n
            assert sums['H']/2<=e<=sums['H']
            assert sums['L']<=2*(1/ar+1/ar**2)*e
            assert (e==0)==(sums['L']==0)
            stats['exact_edits']+=1
            return e,sums['L']

for n in (3,4,5):
    for _ in range(12):
        mu=[]
        for i in range(n):
            row=[F(rng.randrange(1,5),200),F(rng.randrange(1,6),200)]
            mu.append(row+[1-sum(row)])
        edges={}
        for i,j in combinations(range(n),2):
            budget=F(1,8*n)
            cells=list(product(range(3),repeat=2))
            rng.shuffle(cells)
            edges[i,j]=set()
            for x,y in cells:
                mass=mu[i][x]*mu[j][y]
                if mass<=budget and rng.randrange(3)==0:
                    edges[i,j].add((x,y))
                    budget-=mass
        for s in (F(1,4),F(2,3),F(1)):test(mu,edges,s,True)
for u in (F(1,10),F(1,6),F(2,5)):
    e,L=test([[u,1-u],[F(1)],[u,1-u]],{(0,1):{(0,0)},(0,2):{(0,0)},(1,2):{(0,0)}},1,False)
    assert e==(u+u*u)/3 and L==2*u*u/3*(2/(1-u)+1/(1-u*u))
    e,L=test([[u,1-u],[F(1)],[F(1)]],{(0,1):{(0,0)},(0,2):{(0,0)},(1,2):set()},1,False)
    assert e==u/3 and L==2*e/(1-u)
for n in (3,4,5):
    for _ in range(15):
        mu=[[F(i,10),1-F(i,10)] for i in range(1,n+1)]
        edges={p:{cell for cell in ((0,0),(0,1),(1,0)) if rng.randrange(4)==0}
               for p in combinations(range(n),2)}
        test(mu,edges,1,False)
print(dict(stats))
assert all(stats[key]>0 for key in ['unweighted_different','positive_overlap','exact_edits','small_budget'])
print('PASS')
