"""Upper bounds for the squarefree single-repetition problem. Standard Python 3."""
from fractions import Fraction
from math import isqrt

B = 2**20
S = 10**32
L = 20

def primes(n):
    flags = bytearray([1])*(n+1)
    for i in range(2, isqrt(n)+1):
        if flags[i]:
            flags[i*i::i] = bytes(1+(n-i*i)//i)
    return [i for i in range(7,n+1) if flags[i]]

def up(a,b):
    return (a+b-1)//b

def test(P, skip, cases):
    # a[k] / S bounds Pr(K=k), k<L. h / S bounds E[2^K ; K>=L].
    a = [S]+[0]*(L-1)
    h, moment = 0, S
    cost = [0]*4
    for p in P:
        if p == skip:
            continue
        t = 1 << (p.bit_length()-2)
        if p in (17,19,37,67,71,131,137,257):
            t //= 2
        d = p-t
        for j in range(4):
            w = sum(x * max(0,(1<<(k+j))-t) for k,x in enumerate(a))
            cost[j] += up(w+(h<<j),d)
        h = up((d+1)*h+(a[-1]<<L), d)
        a = [up((d-1)*x+z,d) for x,z in zip(a,[0]+a)]
        moment = up((d+3)*moment,d)

    # On X < p <= 2X with X >= 2^20, sum(1/p) <= 1/10.
    # exp(4/10) < 3/2 since log(3/2) > 2/5.
    ratio = Fraction(3,2)
    tail = Fraction(4,3)*Fraction(1,10)*ratio/(1-ratio/2)*Fraction(moment,B*S)
    charges = [Fraction(v,S)+(4**j)*tail for j,v in enumerate(cost)]
    ceiling = [up(q.numerator*10000,q.denominator) for q in charges]
    print('omit',skip,'upper bounds in units of 1/10000:',ceiling)
    for grid,needed in cases:
        coeff = [1]
        for size in grid:
            coeff = [a*(size-1)+b for a,b in zip(coeff+[0],[0]+coeff)]
        lhs = sum(a*b for a,b in zip(coeff,ceiling))
        print(grid,coeff,lhs,'<',10000*needed)
        if lhs >= 10000*needed:
            raise ArithmeticError('bound too large')

if __name__=='__main__':
    P = primes(B)
    test(P,None,[((1,4),3),((2,2),3),((2,4,6),35)])
    test(P,7,[((2,4,3),14)])
    test(P,11,[((2,4,4),21)])
    test(P,13,[((2,4,4),21)])
    print('PASS')
