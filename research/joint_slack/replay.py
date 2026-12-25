"""Second rational calculation sharing only the numerical B,M proposal.
Uses a different partition, rational approximation grid and integral bound.
"""
from fractions import Fraction as F
from math import isqrt
from counting import proposal

if not __debug__:
    raise SystemExit("Assertions required")

def check(c,j,n):
    t=F(j,n)
    B,M=proposal(float(c),float(t))
    w=c*t*t
    a=1-B*w
    assert type(B) is type(M) is F and 1<B<2 and M>0 and 0<a<1
    def key(r):
        # Binary rational square-root lower bound.
        u=2*r*M*(3+M)
        return F(isqrt(int(u*2**128)),2**64)-M*(1+r/2)
    k=key(a)
    beta=(key(F(1))-k)/(1-a)
    assert type(beta) is F and beta>=0
    g=2-k+beta*a
    invC=max(w/(2-k),w*B/(B*g-beta))
    assert invC>0 and (2-k)*invC>=w and (B*g-beta)*invC>=B*w
    for r in [a,F(1)]:
        K=g-beta*r
        assert type(K) is F and 1<K<2
        assert (2-K+M+M*r/2)**2<=2*r*M*(3+M)
        assert (2-K+invC+2*M+2*M*r)**2<=16*r*M*(1+M)
    H=1+(1-t)*M
    assert H>B*w*(2-k)/2
    points=[]
    for i in range(1,12,2):
        f=F(i,12)
        p=H-B*w*(2-k)/2+w*k*f/(2*a)
        q=(1+M)*f/B+w*k*f/(2*a)
        # Check the envelope directly in the original row inequality.
        A=min(q/p,f/(B*a))
        assert A*B*a==f or H*A-(1+M)*f/B==w*(B*(2-k)*A+k*f*(1-A)/a)/2
        points.append(A)
    E=2*(1-sum(points)/6)
    assert 2*(H-(1+M)/B)>=w*(B*g-beta*E)
    # log(j/(j-1)) = 2 atanh(1/(2j-1)); geometric upper tail.
    v=F(1,2*j-1)
    return (B-1)*2*(v+v**3/(3*(1-v*v)))

def run(c,b):
    n=5003
    scale=10**14
    total=0
    for j in range(2,n+1):
        val=check(c,j,n)
        assert type(val) is F and val>0
        upper=int(val*scale)+1
        assert upper-1<=val*scale<upper
        total+=upper
    loss=c/(n*n-2*c)+F(total,scale)
    low=sum((1-b)**i/i for i in range(1,12))
    assert loss<low
    print('PASS',c,b,'loss',loss,'log lower',low,flush=True)

for c,b in [(F(17,60),'.815'),(F('.2815'),'.817'),(F('.28'),'.819'),(F('.272'),'.8275'),(F('.25'),'.8475')]:
    run(c,F(b))
