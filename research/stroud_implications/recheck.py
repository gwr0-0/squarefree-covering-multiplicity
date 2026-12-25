"""Direct first-moment and small-probability implementation, standard Python 3."""
from math import isqrt
from fractions import Fraction


def prime_list(n):
    found = [2]
    for u in range(3,n+1,2):
        cut = isqrt(u)
        for q in found:
            if q > cut:
                found.append(u)
                break
            if not u % q:
                break
    return found[3:]


def calc(primes,base,coeff):
    B=1048576
    W=10**38
    vals=[base*2**i for i in range(20)]
    # First and third moments at the current prefix.
    first=cube=W
    mass=[W]+[0]*19
    charge=0
    for p in primes:
        t=max(x for x in vals if 20*x<=9*p)
        free=p-t
        for m,weight in coeff.items():
            # E[(m*2^K-t)+] = m E[2^K] -t + E[(t-m*2^K)+].
            value=m*first-t*W
            assert m*(1<<len(mass)) >= t
            for j,y in enumerate(mass):
                h=t-m*(1<<j)
                if h<=0:
                    break
                value+=h*y
            assert value>=0
            charge-=weight*((-value)//free)
        first-=(-first)//free
        cube-=(-7*cube)//free
        for i in range(len(mass)-1,-1,-1):
            last=mass[i-1] if i else 0
            mass[i]-=(mass[i]-last)//free
    end=sum(coeff.values())*Fraction(12*64*cube,5*B**2*W)
    z=Fraction(charge,W)+end
    print('base',base,'combined bound',z,'ceil x 10^6',-((-10**6*z.numerator)//z.denominator))
    return z


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    P=prime_list(1048576)
    assert len(P)==82022 and P[0]==7 and P[-1]==1048573
    assert calc(P,3,{3:1})<Fraction(867148,10**6)
    assert calc(P,1,{4:1,2:2,1:1})<3
    print('PASS')
