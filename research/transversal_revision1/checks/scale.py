"""Exact arithmetic in WEIGHTED.md, Section 4. Python 3.11+ standard library."""
from fractions import Fraction as Q
if not __debug__:
    raise SystemExit("Run with Python assertions enabled.")
c = Q(253,1000)
w = 4*c
t = w/10000
eps = w-1
E = 2*(w-1) + eps*w
assert E == Q('0.036144') and w+E == Q('1.048144')
assert t*w < Q('0.000103') and t < (2*Q('0.0051'))**2
h = (1-Q('0.000103')-3*E)/2
assert h > Q('0.445')
lower = Q('0.445')**2/(Q('0.445')+w+E)
upper = (Q('0.0051')+eps)*w*w + 3*E
assert lower > Q('0.132') > Q('0.126') > upper
print('c=0.253 left >',lower,'right <',upper)
eps = Q('0.04')
h = ((1+eps)**2 - 3*eps)/2
assert h == Q('0.4808') and h*h/(h+1) < 4*eps
print('c=0.26 fixed substitution left <=',h*h/(h+1),'right >=',4*eps)
print('PASS')
