"""Python 3.10+, standard library. Floating point proposes parameters only.
Exact guards reconstruct the entire partition, blank probability, signs and ceilings.
"""
from fractions import Fraction as Q
from math import sqrt, isqrt
if not __debug__:
    raise SystemExit('Enable assertions')
N = 4096
SCALE = 10**14
def propose(w,t,b,factor):
    a=1-b*w
    y=b*b*w/2
    h=(1-b*(1-t))/y+1+a/2
    z=sqrt(h*h-2*a)
    M=factor*3*a/(z*(h+z))
    k=sqrt(2*a*M*(3+M))-M*(1+a/2)
    s=(k+M*(1-a/2))*b*w/a
    d=(k+M*(1+a/2))*(b*w/a)**2/2
    return M,k,s,d

def gate(w,t,b,m,k,s,d):
    # Lower bound on the quintic by a quadratic on 0<=x<=1/2.
    y=b*b*w/2
    h=(b-1)-((1-b)+b*t)*m
    q0=(2-k)*k
    q1=2*(1-k)*s+3*w
    q2=-2*(1-k)*d-s*s
    q3=2*s*d
    q4=-d*d
    p0=h*k-y*q0
    p1=h*s-y*(q1-q0)
    p2=-h*d-y*(q2-q1)
    p3=y*(q2-q3)
    p4=y*(q3-q4)
    p5=y*q4
    zero=p2*0
    v=p2+min(zero,p3)/2+min(zero,p4)/4+min(zero,p5)/8
    if type(w) is Q:
        assert all(type(e) is Q for e in (h,p0,p1,p2,p3,p4,p5,v))
    return v>=0 and p0>=0 and (p1>=0 or 4*p0*v>=p1*p1)

def trial(c,t):
    w=c*t*t
    best=2.
    for factor in ([1.] if t<.80 else [1.,1.04,1.08,1.12,1.16,1.20,1.25,1.30,1.40]):
        lo,hi=1.,min(best,1.+t)
        for _ in range(40):
            mid=(lo+hi)/2
            if mid*(1-t)>=1:
                hi=mid
                continue
            if gate(w,t,mid,*propose(w,t,mid,factor)):
                hi=mid
            else:
                lo=mid
        if hi < best and hi*(1-t)<1 and gate(w,t,hi,*propose(w,t,hi,factor)):
            best=hi
            sel=factor
    if best+1.e-8>=2:
        return None
    b=Q(int((best+1.e-8)*10**12),10**12)
    m,_,_,_=propose(w,t,float(b),sel)
    return b, Q(round(m*10**16),10**16)

def certify(c,t,candidate):
    if candidate is None:
        return Q(2)
    b,m=candidate
    assert all(type(v) is Q for v in (c,t,b,m))
    assert 0<t<=1 and 1<b<2 and 0<m
    w=c*t*t
    a=1-b*w
    assert 0<a<1
    D=Q(isqrt(int(2*a*m*(3+m)*10**32)),10**16)
    k=D-m*(1+a/2)
    assert 0<k<1
    assert D*D<=2*a*m*(3+m)
    s=(D-m*a)*b*w/a
    d=D*(b*w/a)**2/2
    assert 0<d<2*s and k+s/2<1
    assert gate(w,t,b,m,k,s,d)
    return b

def budget(c,base,n=N):
    assert 0<c<=Q(563,2000) and 0<base<1
    schedule=[]
    for j in range(2,n+1):
        schedule.append((j,trial(float(c),j/n)))
    assert len(schedule)==n-1
    left=Q(1,n)
    first=c*left**2/(1-2*c*left**2)
    total=direct=0
    assert n>1
    for j,(index,data) in enumerate(schedule,2):
        right=Q(index,n)
        assert index==j and left==Q(j-1,n) and right-left==Q(1,n)
        b=certify(c,right,data)
        direct+=int(b==2)
        inc=(b-1)*(right-left)*(1/left+1/right)/2
        units=-(-inc.numerator*SCALE//inc.denominator)
        assert units-1<SCALE*inc<=units
        total+=units
        left=right
    assert left==1
    loss=first+Q(total,SCALE)
    y=(1-base)/(1+base)
    threshold=2*sum(y**(2*j+1)/(2*j+1) for j in range(5))
    print(f'c={c} N={n} global B=2 on {direct} noninitial intervals')
    print(f'loss <= {loss} ({float(loss):.12f}), target lower {threshold} ({float(threshold):.12f})')
    assert type(loss) is Q and type(threshold) is Q and loss<threshold
    print(f'PASS base={base}')
if __name__=='__main__':
    for c,target in [('.272','.827'),('.28','.818'),('.2815','.816')]:
        budget(Q(c),Q(target))
