"""Rational checks of the fixed constants in two_sided.tex, not of the PNT.
Run with Python 3.11+ (standard library), without -O.
"""
from fractions import Fraction as Q
from math import factorial, isqrt

if not __debug__:
    raise SystemExit("Enable assertions.")


def exp_bound(x, n=36):
    """Enclose exp(x) by the Taylor sum and a geometric majorant."""
    assert 0 <= x < n + 2
    lo = sum(x**j / factorial(j) for j in range(n+1))
    hi = lo + x**(n+1) / factorial(n+1) / (1 - x/(n+2))
    return lo, hi


def log_bound(x, n=60):
    """For x >= 1 use log x = 2 atanh((x-1)/(x+1))."""
    assert x >= 1
    z = (x-1)/(x+1)
    lo = 2 * sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return lo, lo + 2*z**(2*n+1)/((2*n+1)*(1-z*z))


m, k, H = 10**5, 10**6, 10**12
d, eps = Q('0.003'), Q('0.0031')
root = isqrt(H)
assert root**2 == H
# Integral comparison beyond H, using a(x) >= x(1-8/sqrt(H)).
inv = 1/(1-Q(8, root))
assert inv < Q('1.01') and inv*8 < 9
assert Q(2, root)*inv < Q('0.00000202') < Q('0.0000021')
l10 = log_bound(Q(10))[1]
assert 7 + 1 + 17*l10 + Q(1,H) < 48  # gamma < 1
# Integral of {z}^k/z^2, with the interval [m,m*a] handled separately.
a = 1/(1-Q(1,k*k))
extra = (a-1)*5*l10 + a*(Q(1,k-1) + Q(2,k+1) + a-1)
assert extra < Q(1,10**5)
assert d + Q(18,root) + Q(1,m) + Q(1,10**5) < eps
theta = 1000
exp_small = exp_bound(Q(1,1000), 8)[1]
expo = Q(theta**2,2) * exp_small * Q('0.0000021')
assert expo < Q('1.06')
assert exp_bound(Q('1.06'))[1] < 3
assert Q(3,theta) + eps + Q(1,10000) == Q('0.0062')
print("Integral, unary costs and exponential moment: PASS")
# Strict gaps accommodate the small-o terms for sufficiently large primes.
l8_lo,l8_hi = log_bound(Q(8))
assert l8_lo > Q('2.079') and l8_lo-11*eps > Q('2.04')
assert l8_hi < Q('2.08')
Wlo, Whi = Q('2.04'), Q('2.08')
E,F,Qmax = Q('0.034'), Q('0.0062'), Q('7.04')
assert (Q('8.8')+Whi)*eps < E
assert (Q('1.1')+Q(7,8))*eps < F
assert 7 + E < Qmax
assert (Wlo**2-E)/2 > Q('2.05')
amin = Q('2.01')
assert Q('2.05')-E > amin
upper = Q('0.0062')*Whi**2 + 48*F + E
lower = amin**2/(amin+Qmax)
assert upper < Q('0.37') < Q('0.44') < lower
print("Upper comparison:",upper)
print("Lower comparison:",lower)
print("Gap:",lower-upper)
print("PASS: fixed rational inequalities only")
