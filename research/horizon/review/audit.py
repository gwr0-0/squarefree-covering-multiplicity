"""Independent upper rounding by completing the positive part. Standard Python 3."""
from fractions import Fraction
from math import isqrt

N = 1048576
D = 10**40
rows = {
    0: [223,2205,20951,96032],
    7: [77,809,7787,53610],
    11:[94,1000,13431,66072],
    13:[107,1151,14630,71519],
}

def get_primes():
    out = []
    for n in range(2,N+1):
        for q in out:
            if q*q>n:
                out.append(n)
                break
            if n%q==0:
                break
        else:
            out.append(n)
    return out[3:]

def ceil(a,b):
    return -(-a//b)

def run(primes,omit):
    # Probabilities for small k and moments of 2^K. No overflow state.
    mass = [D]+[0]*19
    first = second = D
    totals = [0]*4
    for q in primes:
        if q==omit:
            continue
        t = 1
        while t*4<=q:
            t *= 2
        if q in {17,19,37,67,71,131,137,257}:
            t = t//2
        den = q-t
        for j in range(4):
            z = 2**j*first-t*D
            for k,prob in enumerate(mass):
                if 2**(k+j)>=t:
                    break
                z += (t-2**(k+j))*prob
            totals[j] += ceil(z,den)
        for k in range(19,-1,-1):
            mass[k] += ceil((mass[k-1] if k else 0)-mass[k],den)
        first += ceil(first,den)
        second += ceil(3*second,den)
    bounds = [Fraction(totals[j],D) + Fraction(4**(j+1)*second,5*D*N) for j in range(4)]
    for cap,bound in zip(rows[omit],bounds):
        if bound>Fraction(cap,10000):
            raise ArithmeticError((omit,cap,bound))
    print(omit, 'ok', [ceil(b.numerator*10000,b.denominator) for b in bounds])

if __name__=='__main__':
    primes=get_primes()
    for omit in rows:
        run(primes,omit)
    print('PASS')
