"""Parametric recovery bound. Python 3.10+ standard library.
Floating point proposes B,M only. Exact tests rebuild every other parameter.
"""
from math import sqrt, isqrt
from fractions import Fraction as Q
if not __debug__:
    raise SystemExit("Assertions required")
N=4096
S=10**16
LIMIT=Q(17,60)

def proposal(c,t):
    w=c*t*t
    lo,hi=1.,min(2.,1+t)
    def param(B):
        a=1-B*w
        h=(1-B*(1-t))/(B*B*w/2)+1+a/2
        z=sqrt(h*h-2*a)
        M=3*a/(z*(h+z))
        k=sqrt(2*a*M*(3+M))-M*(1+a/2)
        beta=sqrt(2*M*(3+M))/(1+sqrt(a))-M/2
        L=w*k/2
        d=1+(1-t)*M-B*w*(2-k)/2
        E=2-sum(min(f/(B*a),f*((1+M)/B+L/a)/(d+L*f/a))
                for j in range(6) for f in [(j+.5)/6])/3
        return M,d-(1+M)/B+w*beta*(E-B*a)/2
    for _ in range(38):
        mid=(lo+hi)/2
        if param(mid)[1]>0:
            hi=mid
        else:
            lo=mid
    B=Q(int((hi+1.e-9)*10**12),10**12)
    if B>=2:
        return None
    return B,Q(round(param(float(B))[0]*S),S)

def root(q):
    m=isqrt(q.numerator*S*S//q.denominator)
    assert m*m<=q*S*S<(m+1)**2
    return Q(m,S)

def certify(c,t,pair):
    assert type(c) is type(t) is Q and 0<c<=LIMIT and 0<t<=1
    if pair is None:
        return Q(2)
    B,M=pair
    assert type(B) is type(M) is Q and 1<B<2 and M>0
    w=c*t*t
    a=1-B*w
    assert 0<a<1
    k=root(2*a*M*(3+M))-M*(1+a/2)
    beta=(root(2*M*(3+M))-3*M/2-k)/(1-a)
    g=2-k+beta*a
    C=min(2-k,g-beta/B)/w
    assert k>0 and beta>=0 and C>0 and C*w<=2-k and B*(g-C*w)>=beta
    for r in (a,Q(1)):
        K=k+beta*(r-a)
        assert 0<K<1
        assert (K+M*(1+r/2))**2<=2*r*M*(3+M)
        assert (K+1/C+2*M*(1+r))**2<=16*M*r*(1+M)
    L=w*k/2
    d=1+(1-t)*M-B*w*(2-k)/2
    assert d>0
    def F(f):
        return min(f/(B*a), f*((1+M)/B+L/a)/(d+L*f/a))
    E=2-sum(F(Q(2*i+1,12)) for i in range(6))/3
    assert type(E) is Q and type(d) is Q
    assert d-(1+M)/B+w*beta*(E-B*a)/2>=0
    return B

def verify(c,base,n=N):
    assert type(c) is type(base) is Q and 0<c<=LIMIT and 0<base<1 and n>=2
    schedule=[(j,proposal(float(c),j/n)) for j in range(2,n+1)]
    assert len(schedule)==n-1
    left=Q(1,n)
    total=0
    direct=0
    for index,(j,pair) in enumerate(schedule,2):
        right=Q(j,n)
        assert j==index and left==Q(index-1,n) and right-left==Q(1,n)
        B=certify(c,right,pair)
        direct+=int(B==2)
        inc=(B-1)*(right-left)*(1/left+1/right)/2
        assert type(inc) is Q and inc>0
        units=-(-inc.numerator*S//inc.denominator)
        assert units-1<inc*S<=units
        total+=units
        left=right
    assert left==1
    loss=c/(n*n-2*c)+Q(total,S)
    y=(1-base)/(1+base)
    lower=2*sum(y**i/i for i in range(1,12,2))
    print('c',c,'n_segments',n,'fallback',direct,'loss',loss,'log_lower',lower,flush=True)
    print('decimal diagnostics:',float(loss),float(lower),flush=True)
    assert type(loss) is type(lower) is Q and loss<lower
    print('PASS base',base,flush=True)

if __name__=='__main__':
    for c,b in [(LIMIT,'.815'),(Q('.2815'),'.817'),(Q('.28'),'.819'),(Q('.272'),'.8275'),(Q('.25'),'.8475')]:
        verify(c,Q(b))
