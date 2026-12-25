"""Exact comparisons in PROOF.md. Python 3.10+, standard library."""
from fractions import Fraction as Q
if not __debug__:
    raise SystemExit("Enable assertions")
c,B,r,beta = Q('.272'), Q(2), Q('.35'), Q('.15')
a = 1-B*c
k = a*r*(2-r)
L,h = 1-a,1-a*B
D=(1+a*r*r)/B - 1 + B*c*(2-k)/2
b=B*c/2*(2-k-c/k)
assert (a,k,L,h)==tuple(map(Q,['.456','.26334','.544','.088']))
assert D==Q('.00030152') and b>634*D
s=Q('.021')
assert c/635 < s*s
assert 0 < 2*beta < r < k/a < 1
assert 2*L*beta < 1-k
assert (2*a*r+L*beta)**2 < 4*(a+L/2)*a*r*r
C=1/k+1/(2*k*(1-k))
assert c*C < 2-k and 2-k-beta*L>0
# Tangent at p. For each nonempty prefix of relative size f,
# eta >= slope*f+constant, so mean deficiency >= .064(f-.41)_+.
p = Q('.16')
z = 2*a*p-s
assert z>0
slope = z*c/a/(2+6*a*p-s)
constant = (z*(L-c/a)-2*a*p*p)/(2+6*a*p-s)
u,v,w = Q('.41'), Q('.9'), Q('.064')
assert 0 < -constant/slope < u < v < 1
assert slope/(a+slope+constant)>w
J=2*w*((v**3-u**3)/3-u*(v*v-u*u)/2)
R=J+2*h*(1-v)-L*(1-v)**2-h*h-h/635
assert R > Q('.0155') and beta*c*Q('.0155')/2>D
print('D',D,'b',b,'C',C)
print('slope',slope,'constant',constant)
print('J',J,'R',R,'gain lower',beta*c*Q('.0155')/2)
print('PASS: 0.272')
