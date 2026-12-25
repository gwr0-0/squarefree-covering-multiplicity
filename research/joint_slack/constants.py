"""Exact all-n comparisons for the recovery-ratio argument. Python 3.10+."""
from fractions import Fraction as Q
if not __debug__:
    raise SystemExit("Assertions required")
c = Q(17,60)
M,k,b,C = map(Q, ('.08','.3647','.38','5.6'))
a = 1-2*c
L = c*k/2
g = 2-k+b*a
for r in (a,Q(1)):
    K = k+b*(r-a)
    assert 0 < K < 1
    axis = 2*r*M*(3+M) - (K+M*(1+r/2))**2
    diagonal = 16*M*r*(1+M) - (K+2*M*(1+r)+1/C)**2
    assert min(axis,diagonal)>0
    print("r, axis gap, diagonal gap:",r,axis,diagonal)
assert 2*c*(1-Q(1,8))<Q(1,2)
assert C*c/9<k
assert C*c<2-k
assert 2*C*c+b<2*g
print("finite-size gaps:",2-k-C*c,2*g-2*C*c-b)
def bound(f):
    return min(f/(2*a), f*((1+M)/2+L/a)/(a+2*L+L*f/a))
ceilings = [96154,288462,468461,634346,789702,935499]
for i,ceiling in enumerate(ceilings):
    f = Q(2*i+1,12)
    assert bound(f)<Q(ceiling,10**6)
    print("f, upper envelope, rounded bound:",f,bound(f),Q(ceiling,10**6))
E = 2-Q(sum(ceilings),3*10**6)
assert E > Q('.929')
gap = 1-M-c*(2*g-b*Q('.929'))
assert gap == Q(371,9000000)>0
print("E lower bound, final gap:",E,gap)
print("PASS c=17/60")
