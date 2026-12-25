"""A second exact checker. Python 3.10+, standard library.
Only witness proposals come from counting.trial. The partition, polynomial
tests, logarithm bound and summation are separate from the first checker.
"""
from fractions import Fraction as F
from math import isqrt, comb
from counting import trial
if not __debug__:
    raise SystemExit("Enable assertions")

def bernstein(p,strict,depth=0):
    """Given Bernstein coefficients on one interval, check by half subdivision."""
    if min(p)>0 or (not strict and min(p)==0):
        return depth
    assert depth < 25 and p[0]>=0 and p[-1]>=0
    left,right=[p[0]],[p[-1]]
    while len(p)>1:
        p=[(a+b)/2 for a,b in zip(p,p[1:])]
        left.append(p[0])
        right.append(p[-1])
    return max(bernstein(left,strict,depth+1),bernstein(right[::-1],strict,depth+1))

def checkpoly(f,degree,strict=False):
    # Newton interpolation from f(i/2), i=0,...,d in X=2x.
    p=[f(F(i,2)) for i in range(degree+1)]
    coeff=[F(0)]*(degree+1)
    cur=[F(1)]
    for j in range(degree+1):
        for h,u in enumerate(cur):
            coeff[h]+=p[0]*u
        p=[b-a for a,b in zip(p,p[1:])]
        cur=[(a-j*b)/(j+1) for a,b in zip([0]+cur,cur+[0])]
    bc=[sum(coeff[j]*comb(h,j)/comb(degree,j) for j in range(h+1))
        for h in range(degree+1)]
    assert all(type(v) is F for v in bc)
    assert bc[0]==f(F(0)) and bc[-1]==f(F(1,2))
    return bernstein(bc,strict)

def verify(c,T,b,m):
    assert 1<b<2 and m>0
    w=c*T**2
    a=1-w*b
    assert 0<a<1
    z=F(isqrt((2*a*m*(3+m)*10**32).__floor__()),10**16)
    def A(x):
        return 1-b*w*(1-2*x)
    def K(x):
        v=(A(x)-a)/a
        return z*(1+v/2-v*v/8)-m*(1+A(x)/2)
    def g(x):
        return 2*A(x)*m*(3+m)-(K(x)+m*(1+A(x)/2))**2
    def h(x):
        return (b*(1+(1-T)*m)-1-m)*K(x)-b*b*w*(1-x)*((2-K(x))*K(x)+3*w*x)/2
    return max(checkpoly(K,2,True),checkpoly(lambda x:1-K(x),2,True),checkpoly(g,4),checkpoly(h,5))

def check(c,base,N=5003):
    assert 0<c<=F(563,2000)
    scale=10**16
    total=0
    count=depth=0
    # First interval: bound the integrand by a linear function.
    start=c/(N*N-2*c)
    for j in range(N,1,-1):
        T=F(j,N)
        b,m=trial(float(c),float(T))
        depth=max(depth,verify(c,T,b,m))
        # log(j/(j-1)) <= z+z^3/(3*(1-z^2/4)*4), z=2/(2j-1).
        z=F(2,2*j-1)
        inc=(b-1)*(z+z**3/(12-3*z*z))
        q,r=divmod(inc.numerator*scale,inc.denominator)
        total+=q+int(r>0)
        count+=1
    assert count==N-1
    loss=start+F(total,scale)
    # Geometric power series -log(1-y).
    y=1-base
    bound=sum(y**j/j for j in range(1,12))
    assert loss<bound
    print(f'c={c}, N={N}, max subdivision depth={depth}, base={base}')
    print(f'loss <= {loss} ({float(loss):.12f}) < {bound}')
if __name__=='__main__':
    for c,base in [(272,827),(280,818),(F(563,2),816)]:
        check(F(c,1000),F(base,1000))
    print("SECOND CERTIFICATE PASS")
