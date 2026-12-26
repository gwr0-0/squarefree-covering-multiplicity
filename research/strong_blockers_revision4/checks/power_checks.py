"""Exact integer flow tests and pointwise checks for POWER.md, Python 3.10+."""
from itertools import product, combinations
from random import Random
from collections import Counter
from fractions import Fraction as Q
from math import prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

stats=Counter()
rng=Random(45011)


def repair(start,cap):
    a=[row[:] for row in start]
    n=len(a)
    assert cap%2==0
    t=cap*(n-1)//2
    initial=sum(abs(sum(row)-t) for row in a)
    moved=0
    rounds=0
    while True:
        D=list(map(sum,a))
        if max(D)==t:
            break
        i=D.index(max(D))
        j=D.index(min(D))
        transfer=min(D[i]-t,t-D[j])
        assert transfer>0
        options=[(i,j)]+[(i,k,j) for k in range(n) if k not in (i,j)]
        assert sum(min(a[s][v] for s,v in zip(path,path[1:])) for path in options)>=D[i]-D[j]+a[j][i]
        left=transfer
        for path in options:
            vol=min(left,min(a[s][v] for s,v in zip(path,path[1:])))
            if vol:
                stats['via_intermediate']+=int(len(path)==3)
                for s,v in zip(path,path[1:]):
                    a[s][v]-=vol
                    a[v][s]+=vol
            left-=vol
        assert left==0
        assert all(sum(a[k])==D[k]+transfer*((k==j)-(k==i)) for k in range(n))
        rounds+=1
        assert rounds<=n-1
        moved+=transfer
    assert 2*moved==initial and all(sum(row)==t for row in a)
    assert all(a[i][j]>=0 and a[i][j]+a[j][i]==cap for i in range(n) for j in range(n) if i!=j)
    change=sum(abs(x-y) for r,b in zip(start,a) for x,y in zip(r,b))
    assert change<=2*initial
    stats['sharp_examples']+=int(initial>0 and change==2*initial)
    stats['instances']+=1


for n in range(2,6):
    pairs=list(combinations(range(n),2))
    for entries in product(range(3),repeat=len(pairs)):
        a=[[0]*n for i in range(n)]
        for (i,j),x in zip(pairs,entries):
            a[i][j],a[j][i]=x,2-x
        repair(a,2)
for n in range(6,26):
    for _ in range(15):
        a=[[0]*n for i in range(n)]
        for i,j in combinations(range(n),2):
            a[i][j]=rng.randrange(101)
            a[j][i]=100-a[i][j]
        repair(a,100)

for vals in product(range(6),repeat=5):
    # J5 = 5 J and loss_num = 5^5 E[(N-1)+]. Check against probabilities
    # represented directly as Fractions to make both rescalings explicit.
    total=sum(vals)
    J5=total-max(vals)
    loss_num=total*5**4-5**5+prod(5-x for x in vals)
    probs=[Q(x,5) for x in vals]
    I=sum(probs)
    J=I-max(probs)
    loss=I-1+prod(1-x for x in probs)
    assert 5*J==J5 and 5**5*loss==loss_num
    if I<=2:
        assert 16*25*loss_num>=J5**2*5**5
        assert loss>=J**2/16
        stats['collision_small']+=1
        stats['collision_positive_J']+=int(J>0)
        # Negative control: dropping 25 would require a 25-fold stronger bound.
        stats['failures_if_factor_25_dropped']+=int(16*loss_num<J5**2*5**5)
        if vals==(1,1,0,0,0):
            assert J==Q(1,5) and loss==Q(1,25)<Q(J5**2,16)
    else:
        assert 2*loss_num>=total*5**4 and loss>=I/2
        stats['collision_large']+=1
    stats['collision_bounds']+=1

for a,g,G in product(range(21),range(10,21),range(10,21)):
    if G<max(a,g):
        continue
    t=Q(max(g-a,0),20)
    q=Q(a,G)
    if t:
        assert q<1 and 1-q>=t
        assert t*t*q/(1-q)<=t
        stats['tilt_bounds']+=1
assert stats['collision_bounds']==6**5
assert stats['collision_small']+stats['collision_large']==6**5
assert 0<stats['failures_if_factor_25_dropped']<=stats['collision_positive_J']
assert all(stats[key]>0 for key in ('collision_large','tilt_bounds','via_intermediate','sharp_examples'))
for k in sorted(stats):
    print(k,stats[k])
print('POWER CHECKS PASS')
