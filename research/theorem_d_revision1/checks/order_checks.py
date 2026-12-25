"""Small exhaustive permutation tests of Proposition 2. Python 3.11+ standard
library, with checks.py in the same directory. No scalar comparison is used.
"""
from collections import Counter
from fractions import Fraction
from math import prod
from itertools import permutations
from checks import primes


def final_credit(order, r, start=0, real=False):
    # None denotes an infinite credit after a nonpositive residual.
    credit=Fraction(start) if real else start
    for v in order:
        a=v-r-credit
        if a<=0:
            return None
        credit += r/a if real else r//a
    return credit


def full_period(order,r):
    # Build actual classes by grouping at the time of processing.
    # Independently verify all residues of the complete period.
    retained={}
    classes=[(v,a) for v in order for a in range(r)]
    for u in order:
        remaining=list(range(r,u))
        for v,old in retained.items():
            count=min(len(remaining),r//len(old))
            for a in remaining[:count]:
                for b in old:
                    z=a+u*((b-a)*pow(u,-1,v)%v)
                    assert z%u==a and z%v==b
                    classes.append((u*v,z))
            del remaining[:count]
        if not remaining:
            break
        retained[u]=remaining
    period=prod(order)
    assert len(set(classes))==len(classes)
    assert max(Counter(d for d,a in classes).values())<=r
    hit=bytearray(period)
    for d,a in classes:
        assert 0<=a<d and period%d==0
        hit[a::d]=bytes([1])*(period//d)
    holes=hit.count(0)
    assert (holes==0)==(final_credit(order,r) is None)
    print('order:',order,'budget:',r,'classes:',len(classes),'period:',period,'holes:',holes)
    return holes


def test():
    assert final_credit([31,43],21)==3
    assert final_credit([43,31],21)==2
    for order,r in [((19,13,17,23),10),((17,23,29,19,31),13)]:
        assert full_period(order,r)==0
        assert full_period(tuple(sorted(order,reverse=True)),r)>0
    full=partial=implications=0
    for p in [2,3,5,7,11,13,17,19,23,29]:
        P=[v for v in primes(2*p) if v>=p]
        best=p
        for r in range(1,p):
            wins=0
            for perm in permutations(P):
                full+=1
                wins+=final_credit(perm,r) is None
            if wins:
                best=min(best,r)
            # All integer cutoffs, which includes the one in the proof.
            for j in range(1,len(P)+1):
                prepay=sum(r//(v-p) for v in P[j:])
                highest=final_credit(P[j-1::-1],r,prepay,True)
                for perm in permutations(P[:j]):
                    partial+=1
                    val=final_credit(perm,r,prepay,True)
                    assert highest is None or (val is not None and val<=highest)
                if wins:
                    implications+=1
                    assert highest is None or highest>=p-r
        print('p =',p,'number of primes =',len(P),'minimum over orders =',best)
    print('integer permutations:',full,'real comparisons:',partial,
          'implications at successful budgets and cutoffs:',implications)
    print('PASS: finite checks only')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    test()
