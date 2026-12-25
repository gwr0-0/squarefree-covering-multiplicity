"""Rigorous upper bounds, including all primes beyond X. Python 3 standard library."""
from math import isqrt
from fractions import Fraction

X = 1 << 20
S = 10**30
J = 20


def up(n,d):
    return (n+d-1)//d


def threshold(p,base):
    t = base
    while 2*t*20 <= 9*p:
        t *= 2
    return t


def primes():
    ok = bytearray([1])*(X+1)
    for p in range(2,isqrt(X)+1):
        if ok[p]:
            ok[p*p::p] = bytes(1 + (X-p*p)//p)
    return [p for p in range(7,X+1) if ok[p]]


def assess(base,ms):
    # a[k] bounds S*Pr(K=k), overflow bounds S*E[2^K ; K>=J].
    a = [S]+[0]*(J-1)
    overflow, charge, third = 0,{m:0 for m in ms},S
    ps = primes()
    for p in ps:
        t = threshold(p,base)
        d = p-t
        assert 20*t <= 9*p < 40*t and d > 0
        for m in ms:
            term = sum(x*max(0,(m<<k)-t) for k,x in enumerate(a))
            charge[m] += up(term + m*overflow, d)
        overflow = up((d+1)*overflow+(a[-1]<<J), d)
        a = [up((d-1)*x+z,d) for x,z in zip(a,[0]+a)]
        third = up((d+7)*third,d)
    # Tail threshold q/3, using 2u^3 and a dyadic product bound <= 3.
    tail = Fraction(24,20)*2 * 4**3 * Fraction(third,S*X*X)
    print('base',base,'primes',len(ps),'X',X,'last',ps[-1])
    print('first denominators',[(p,p-threshold(p,base)) for p in ps[:10]])
    print('tail per cell <=',tail)
    if base==3:
        assert all(p-threshold(p,base)>=8 for p in ps if p!=7)
        denom = [p-threshold(p,base) for p in ps]
        # The largest six composite prices are among the first ten primes.
        assert all(d>=25 for d in denom[10:])
        pairs = sorted(Fraction(1,a*b) for i,a in enumerate(denom[:10])
                       for b in denom[:i])
        assert pairs[-6] >= Fraction(1,4*25)
        assert sum(pairs[-6:]) < Fraction(132852,10**6)
        print('largest six pair prices',pairs[-6:],'sum',sum(pairs[-6:]))
    totals={}
    for m in ms:
        finite = Fraction(charge[m],S)
        value = finite+tail
        totals[m]=up(value.numerator*10**6,value.denominator)
        print('m',m,'finite <=',finite,'total <=',totals[m],'/ 1000000')
    return totals


def main():
    x=assess(3,[3])
    y=assess(1,[1,2,4])
    assert x[3] <= 867148
    assert y[1]+2*y[2]+y[4]<3000000
    print('prefix total <=',y[1]+2*y[2]+y[4],'/ 1000000')
    print('PASS')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Use Python without -O')
    main()
