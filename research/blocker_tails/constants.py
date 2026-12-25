"""Rational checks for APPLICATION.md, Python 3.10+, no dependencies."""
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("Assertions required")
def q(s):
    if not isinstance(s, (int, str)):
        raise TypeError(s)
    return F(s)
c,a,M,lam,k0,k,b=map(q,('.2835','.433','.08','.15','.366','.3655','.3825'))
assert 1-2*c==a and c-F(17,60)==F(1,6000)
def w(t): return max(0,1+M-M/t)
def K(r): return k0+b*(r-a)
p=q('.6')
theta=lam*a*p/2
assert theta==q('.019485') and F(1,2)-theta-3*lam>=0
assert w(p)*(1+lam*a*p)<1
for r,h in [(a,q('.34')),(F(1),q('.225'))]:
    P=lam*a*r/2
    rhs=K(r)+M*(1+r/2)+P*(1+M)*h*h
    diff=4*M*(r*(3+M)/2+P*(2*(1+M)*h-M))-rhs*rhs
    print('axis',r,'squared gap',diff)
    assert diff>0 and rhs>0 and K(r)<1
    assert r*(3+M)/2 > M/(p*p)
    assert M/p+r*(3+M)*p/2-M*(1+r/2)>K(r)
assert F(1,2)-theta-lam>=q('.33') and F(3,2)+theta+lam<=q('1.7')
assert 40*q('.05')>=q('1.7')
assert q('.37')*(1+lam*a*p)+1<2-K(1)
assert 2-(F(3,2)-lam*q('.05'))*q('.4')==q('1.403')<2-K(1)
assert w(F(1,2))*(1+lam*a/2)<=q('.95')
assert a/2-q('.05')==q('.1665')
assert min(q('.33')*q('.37')*q('.1665'),q('.05')*q('.6'))>q('1.7')**2/160
assert 40*c/23000<k0-k
L=c*k/2
def cap(f):return min(f/(2*a),f*((1+M)/2+L/a)/(a+2*L+L*f/a))
bounds=[96228,288684,468657,634543,789867,935604]
for j,d in enumerate(bounds):
    assert d-1<=10**6*cap(F(2*j+1,12))<d
E=2-F(sum(bounds),3*10**6)
assert E==F(2786417,3000000)>q('.9288')
g=2-k+b*a
gap=1-M-c*(2*g-b*q('.9288'))
assert 2*g>=b and gap==F(96907,2000000000)>0
print('midpoint lower',E,'final gap',gap)
print('application PASS')
D=q('1.54')
l=q('.93')
assert D*a*M>q('.23')**2 and M<D*a*q('.35')**2
assert l*l*M/D>q('.2')**2 and 2*(1+M)*q('.2')>M
assert q('.23')*(1-l)**2/l>q('.001')
x=p/q('.35')
assert x>1 and q('.23')*(x-1)**2/x>q('.001')
assert M/D<q('.228')**2
assert q('.075')*a*((1+M)*l*l*M/D-M*l*q('.228'))>q('.001')
assert 4*D*M<(q('.584')-q('.001')+M*F(3,2))**2
assert q('.37')*(1+lam*a*p)+1<2-q('.584') and q('1.403')<2-q('.584')
print('uniform gap PASS')
