"""Recompute the uniform counting bound with a shifted grid and a different selector.
Python 3.10+, standard library. Floats only propose witnesses. Every gate is rational.
"""
from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Enable assertions")

def propose(t):
    # candidate search via fixed point iteration, without a monotonicity claim
    b = 1.
    for _ in range(500):
        w = .272*t*t
        a = 1-b*w
        y = b*b*w/2
        den = 1+y-b*(1-t)
        if not den>y:
            return None
        r = y/den
        k = a*r*(2-r)
        rhs = (1+a*r*r+y*(2-k))/(1+(1-t)*a*r*r)
        if rhs-b < 1.e-11:
            return Q(int(b*10**10)+100,10**10),Q(round(r*10**10),10**10)
        b=rhs
        if b>=2:
            break
    return None

def certify(T):
    v=propose(float(T))
    if v:
        b,r=v
        w=Q(34,125)*T**2
        a=1-b*w
        k=a*r*(2-r)
        if (1<b<2 and 0<a<1 and 0<r<1 and w<=k*(2-k)
            and 1+(1-T)*a*r*r-b*w*(2-k)/2 >= (1+a*r*r)/b):
            return b
    return Q(2)

def logminus(z,terms=24):
    assert 0<z<1
    v=(1-z)/(1+z)
    low=sum(2*v**(2*j+1)/(2*j+1) for j in range(terms))
    return low,low+2*v**(2*terms+1)/((2*terms+1)*(1-v*v))

def main():
    # Use a nonuniform partition t_j = 1 - (1-j/N)^2.
    N=24001
    R=10**15
    c=Q(34,125)
    left=1-Q(N-1,N)**2
    total=c*left**2/(1-2*c*left**2)
    direct=0
    for i in range(2,N+1):
        right=1-Q(N-i,N)**2
        b=certify(right)
        direct+=int(b==2)
        # Integral of 1/t is bounded by its trapezoid (convexity).
        inc=(b-1)*(right-left)*(1/left+1/right)/2
        total+=Q((R*inc.numerator+inc.denominator-1)//inc.denominator,R)
        left=right
    assert left==1
    assert total<Q('.20089')<logminus(Q(409,500))[0]
    x=1-2*c
    lo,hi=logminus(x)
    low,high=-Q(1,2)+x*lo/(4*c), -Q(1,2)+x*hi/(4*c)
    assert -logminus(Q('.84292'))[0]<low<high<-logminus(Q('.84293'))[1]
    print('nonuniform intervals',N,'direct B=2',direct)
    print('log loss upper bound',total)
    print('PASS: base 0.818 and 0.84292 < G(0.272) < 0.84293')
if __name__=='__main__':
    main()
