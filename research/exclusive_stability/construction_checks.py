"""Exact tests. Python 3.10+ standard library only."""
from fractions import Fraction as F
from itertools import combinations,product
from math import comb,prod

if not __debug__:
    raise SystemExit("Assertions required")

def symmetric(n,u):
    return (1-u)**n + sum(comb(n,k)*(1-u)**(n-k)*(u*(k-1)/(n-1))**k
                          for k in range(2,n+1))

def star(n,d):
    h=F(1)
    z=F(1)
    for _ in range(n):
        assert h>0
        z*=h
        h-=d/h
    return z

def finite(n,u):
    d=2*u*(1-u)/(n-1)
    new=symmetric(n,u)
    old=star(n,d)
    assert new<old
    def enclose(v):
        lo,hi=0,10**9
        while hi-lo>1:
            mid=(lo+hi)//2
            if F(mid,10**9)**n < v:lo=mid
            else:hi=mid
        assert F(lo,10**9)**n<v<=F(hi,10**9)**n
        return (lo,hi)
    print("n",n,"c",n*d,"root intervals scaled by 10^9",enclose(new),enclose(old))

def exhaustive(n,l,u,d0=None):
    # For positive prefix length take rational d, then use rational u
    # yielding a possibly smaller tail budget and verify the factorization.
    assert n-l>=2
    m=n-l
    d=d0 if d0 is not None else (F(2,5*n) if l else 2*u*(1-u)/(n-1))
    h=F(1)
    prefix=[]
    for _ in range(l):
        prefix.append(h)
        h-=d/h
    mu=[]
    for i in range(n):
        row={j:d/prefix[j] for j in range(min(l,i))}
        if i<l:
            row[i]=prefix[i]
        else:
            row.update({j:h*u/(m-1) for j in range(l,n) if i!=j})
            row[i]=h*(1-u)
        assert sum(row.values())==1
        mu.append(row)
    # The symbol i in part i denotes the ordinary value.
    def bad(i,x,j,y):
        return (x==j and y==j) or (x==i and y==i)
    for i,j in combinations(range(n),2):
        p=sum(mu[i][x]*mu[j][y] for x in mu[i] for y in mu[j] if bad(i,x,j,y))
        assert p==(d if i<l else h*h*2*u*(1-u)/(m-1))
        assert p<=d
        if d0 is not None:assert p==d
    z=F(0)
    visited=0
    for xs in product(*mu):
        visited+=1
        if not any(bad(i,xs[i],j,xs[j]) for i,j in combinations(range(n),2)):
            z+=prod(mu[i][x] for i,x in enumerate(xs))
    assert z==prod(prefix)*h**m*symmetric(m,u)
    assert star(n,d)==prod(prefix)*h**m*star(m,d/(h*h))
    return visited

for n in (3,5,10,16):
    finite(n,F(3,20))
print("symmetric assignments",sum(exhaustive(n,0,F(3,20)) for n in range(2,7)))
print("prefix assignments",sum(exhaustive(n,l,F(1,32)) for n in range(3,7)
                                for l in range(1,n-1)))
print("saturated hybrid assignments",sum(exhaustive(n,1,u,d)
      for n,u,d in [(4,F(30,149),F(21,170)),(5,F(920,4283),F(437,4720)),(6,F(20,83),F(7,90))]))
for c in map(F,('.25','.272','.28','.2815','17/60','.2835')):
    assert c<F(3,8)  # c_* > 3/8 since 1 < e < 3
    # h is the larger root of 2x(1-x)=c
    lo,hi=500000000,1000000000
    while hi-lo>1:
        mid=(lo+hi)//2
        x=F(mid,10**9)
        if 2*x*(1-x)>c: lo=mid
        else: hi=mid
    f=lambda m:2*F(m,10**9)*(1-F(m,10**9))
    assert f(lo)>c>=f(hi)
    print(c,"h scaled by 10^9",lo,hi)
print("PASS")
