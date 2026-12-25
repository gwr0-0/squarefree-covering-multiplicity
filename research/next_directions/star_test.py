"""Exact finite sanity checks for the construction in COUNTING.md."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod

if not __debug__:
    raise SystemExit("Enable assertions")

for c in (Q(1,4),Q('.27185'),Q('0.49')):
    for n in range(2,9):
        delta = c/n
        # In zero-based part j the retained atom has label j.
        w=[]
        for j in range(n):
            row=[delta/w[i][i] for i in range(j)]
            row.append(1-sum(row))
            assert min(row)>0 and sum(row)==1
            assert row[j]**2 >= 1-2*j*delta
            w.append(row)
        pairs=list(combinations(range(n),2))
        assert all(w[i][i]*w[j][i]==delta for i,j in pairs)
        hits=0
        for x in product(*(range(j+1) for j in range(n))):
            if all((x[i],x[j])!=(i,i) for i,j in pairs):
                hits+=1
                assert x==tuple(range(n))
        assert hits==1
        mass=prod(w[i][i] for i in range(n))
        if c<=Q('.27185'):
            assert mass>=Q('.815')**n
    print(c,'PASS for n=2..8, every tuple')
