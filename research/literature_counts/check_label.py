"""Exact finite checks for LABEL_LIMIT.md. Python 3.10+, standard library."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
from random import Random
from collections import Counter
if not __debug__:
    raise SystemExit("assertions required")
R=Random(190762)
S=Counter()
def test(n,mu,C,edges,c):
    I=range(n)
    P=list(combinations(I,2))
    eps=F(1,20)
    assert all(sum(v.values())==1 for v in mu)
    a=[sum((mu[i][x] for x in C[i]),F()) for i in I]
    p=Counter()
    b=Counter()
    ell=Counter()
    for i in I:
        for x in mu[i]:
            if x not in C[i]:ell[i,x[0]]+=mu[i][x]
    for i,x,j,y in edges:
        assert x[0]==j and y in C[j] and x not in C[i]
        p[i,j]+=mu[i][x]*mu[j][y]
        b[i,j,y]+=mu[i][x]
    assert all(p[i,j]+p[j,i]<=c/n for i,j in P)
    S['partially_blocked']+=sum(0<p[i,j]<ell[i,j]*a[j] for i in I for j in I)
    # Any positive feasible g at least a works for the exact change of measure.
    # An iterate gives E[T] <= g-a, not necessarily equality.
    g=[F(1)]*n
    for step in range(4):
        old=g
        g=[1-sum((p[i,j]/old[j] for j in I),F()) for i in I]
        A=sum(1/x for x in g)/n
        assert all(0<x<=old[i] and x>=a[i] and x*x>=1-2*c for i,x in enumerate(g))
        assert A<2 and A-1<=c*(n-1)*A*A/(2*n)
        S['iterates']+=1
    # Measure the fixed point residual separately from the changes of measure.
    # For actual finite iterates g >= 1-sum(p/g), with equality at fixed points.
    means=[1-a[i]-sum((p[i,j]/g[j] for j in I),F()) for i in I]
    assert all(0<=means[i]<=g[i]-a[i] for i in I)
    S['fixed']+=int(all(means[i]==g[i]-a[i] for i in I))
    S['zero_residual']+=sum(g[i]==a[i] for i in I)
    X=[{x:mu[i][x]/g[i] for x in C[i]} for i in I]
    for i in I:X[i][None]=1-a[i]/g[i]
    val=F()
    vsum=F()
    for row in product(*X):
        prob=prod(X[i][row[i]] for i in I)
        if not prob:continue
        S['latent']+=1
        weight=prob
        for i in I:
            T=1-a[i]-sum((b[i,j,row[j]] for j in I),F())
            assert T>=0
            vsum+=prob*(T-means[i])**2
            if row[i] is None:weight*=(T+eps)/(g[i]-a[i])
        val+=weight
    assert vsum**2*(1-2*c)<=c*c
    allowed=[list(v)+[None] for v in mu]
    z=ze=F()
    for row in product(*allowed):
        S['states']+=1
        if any(x and x[0]>=0 and (i,x,x[0],row[x[0]]) in edges for i,x in enumerate(row)):continue
        val0=prod(mu[i].get(row[i],eps) for i in I)
        ze+=val0
        if None not in row:z+=val0
    assert val*prod(g)<=ze
    if all(g[i]>a[i] for i in I):assert val*prod(g)==ze
    if c<=F(1,4):assert 0<z<=ze<=z*(1+2*eps)**n
    S['systems']+=1
for n in (2,3,4,5):
    for trial in range(10):
        mu=[]; C=[]; edges=set()
        for i in range(n):
            row={(j,0):F(R.randrange(1,4),40*n) for j in range(n) if i!=j}
            mass=1-sum(row.values())
            row[-1,0]=mass/3;row[-1,1]=2*mass/3
            mu.append(row);C.append([(-1,0),(-1,1)])
        for i in range(n):
            for j in range(n):
                if i!=j:
                    for y in C[j]:
                        if R.randrange(2) and (trial!=0 or i<j):edges.add((i,(j,0),j,y))
        test(n,mu,C,edges,F(1,4))
# Nontrivial exact fixed point reached in one round, with one ordinary-only part.
test(2,[{(-1,0):F(9,10),(1,0):F(1,10)},{(-1,0):F(1,2),(-1,1):F(1,2)}],
     [[(-1,0)],[(-1,0),(-1,1)]],{(0,(1,0),1,(-1,0))},F(1,4))
test(2,[{(1,0):F(1)},{(-1,0):F(1)}],[[],[(-1,0)]],set(),F(1,4))
print(dict(S))
assert S['fixed'] and S['zero_residual'] and S['partially_blocked']
print('PASS')
