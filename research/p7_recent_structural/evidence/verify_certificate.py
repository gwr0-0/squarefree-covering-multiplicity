#!/usr/bin/env python3
"""Verify certificate_n37.json exactly.

The only external input is the accepted SCAL (r=3) implication for a box
with side lengths q_i: if a singleton-free 3-admissible family covers
prod_i [q_i], then for every 1<=c_i<=q_i, U_n(q,c)>=1.  This script verifies
the rational c, its range, the exact rational U_37(c), and U_37(c)<1.
"""
import json, math, sys
from fractions import Fraction as F
sys.path.insert(0, __file__.rsplit('/',1)[0])
from scalar import exact_U

def primes_from(start,n):
    ps=[]; x=start
    while len(ps)<n:
        if all(x%d for d in range(2,int(x**0.5)+1)): ps.append(x)
        x+=1
    return ps

d=json.load(open(__file__.rsplit('/',1)[0]+'/certificate_n37.json'))
n=d['n']; qexpected=[p-4 for p in primes_from(7,n)]
assert d['q']==qexpected, 'stored q does not match p_i-4'
c=[F(s) for s in d['c_rational']]
assert len(c)==n
for i,(ci,qi) in enumerate(zip(c,qrequired:=qexpected),1):
    assert F(1)<=ci<=F(qi), (i,ci,qi)
u=exact_U(qexpected,c)
assert u==F(d['U_numerator'],d['U_denominator']), 'stored U mismatch'
assert u<1, 'U is not below 1'
print('range c_i in [1,q_i]: PASS')
print('n =',n)
print('exact U_n(c) =',u.numerator,'/',u.denominator,'=',float(u))
print('U_n(c) < 1: PASS')
# prefixes are also below 1 (the sequence of stage terms is nonnegative)
for m in [13,20,33,36]:
    um=exact_U(qexpected[:m],c[:m])
    assert um<=u<1
    print('prefix',m,'U = %.12f'%float(um),'< U_n < 1: PASS')
print('CERTIFICATE PASS (conditional on SCAL)')
