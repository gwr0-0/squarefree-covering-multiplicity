"""Exact gates for STABILITY.md and the counting construction. Python >= 3.10."""
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("Enable assertions")

c, B, r = F('.27185'), F('2.008'), F('.354')
a = 1-B*c
k = a*r*(2-r)
D = (1+a*r*r)/B - 1 + B*c*(2-k)/2
b = B*c/2*(2-k-c/k)
d0, s0 = F('.00000227'), F('.00151')
eps = F('.0005')
lo, hi = F('.334'), F('.374')
A, lam = F('.094'), lo*eps
x0 = F('.036')

assert 1 > a > F('.454') and 0 < k < 1
assert 0 < D < F('.00000161') and b > F('.193')
assert 0 < c*D/b < d0 < s0*s0
assert (1-B*c*(2-k)/2)/(1+a*r*r) > F('.497')
assert hi-r == r-lo == F('.02')
assert k-a*hi > A > 0
assert eps < x0 and 2*F('.454')*(x0-eps) > s0
assert F('.454')*(x0-eps)**2 > eps+s0*x0
assert (2*x0+d0)/F('.454') < F('.159')
outside = F('.00000161')/(F('.454')*F('.02')**2)
assert lo/(1-lo)*(F('.497')-outside) > F('.244')
assert lam == F('.000167')
assert 2*(1+lam/A)*D < F('.079')*lam
assert B*c*d0/A < F('.079')*lam
assert F('.159')+F('.079') < F('.244')

# Previous c* is bounded above by .27184916979702098 in harmonic_followup.
assert c > F('.27184916979702098')
print('a =', a, 'k =', k)
print('D =',D,'b =', b)
print('cD/b =',c*D/b)
print('band > 0.244, low < 0.159, high < 0.079')
print('Stability gates PASS')

# G(c) = exp(-1/2 - (1-2c) log(1-2c)/(4c)).
# Certify comparison with .84302 and .84303 by bounding logarithms.
def minus_log(z):
    assert 0 < z <= 1
    u = (1-z)/(1+z)
    lower = sum(2*u**(2*j+1)/(2*j+1) for j in range(24))
    return lower, lower+2*u**49/(49*(1-u*u))

def bracket(c):
    s = 1-2*c
    l,h = minus_log(s)
    return -F(1,2)+s*l/(4*c), -F(1,2)+s*h/(4*c)

for t in (F('.27184916979702097'),F('.27184916979702098'),c):
    low, high = bracket(t)
    assert -minus_log(F('.84302'))[0] < low <= high < -minus_log(F('.84303'))[1]
print('0.84302 < G(c) < 0.84303 at the old and new coefficients')

assert (B-1)/2*(c/F('.271849')-1) < F('.000002')
assert F('.204473')+F('.000002') < minus_log(F('.815'))[0]
print('Interpolation remainder PASS')
