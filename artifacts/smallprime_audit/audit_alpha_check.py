"""Audit: compare alpha used in sptail.py with the value required by the
Chernoff inequality 2^K 1_{K>m} <= 2^{-theta m} 2^{(1+theta)K}.
Correct alpha = cap*(2^{1+theta}-1) = (7/3)*(4*sqrt(2)-1) = (28*sqrt(2)-7)/3.
Current sptail.alpha_bounds returns (14*sqrt(2)-7)/3 = cap*(2^{3/2}-1).
This file is inside the audit directory and modifies nothing else.
"""
from fractions import Fraction as F
import time
import spcert, sptail

N = 100000
Kmax = 80
t0=time.time()
ps = spcert.primes_from_11(N)

# original (as shipped)
a_lo, a_hi = sptail.alpha_bounds()
print("as-shipped alpha interval float:", float(a_lo), float(a_hi))

# corrected value
import math
correct = F(7,3)*(F(4)*F(round(math.sqrt(2)*10**30),10**30)-1)
print("required alpha approx (7/3)(4sqrt2-1):", float(correct))
print("shipped alpha approx (7/3)(2sqrt2-1):", float(F(7,3)*(F(round(math.sqrt(2)*10**30),10**30)*2-1)))

# Compute with shipped alpha
O0 = spcert.truncation_bound(ps, Kmax=Kmax)
T0 = sptail.tail_upper(ps, N)
print("SHIPPED truncation float", float(O0))
print("SHIPPED tail float", float(T0))

# Monkeypatch alpha_bounds to the correct value, with 110-digit sqrt enclosure.
def alpha_bounds_correct(digits=sptail.SQRT2_SCALE_DIGITS):
    scale=10**digits
    m=sptail.isqrt(2*scale*scale)
    s_lo=F(m,scale); s_hi=F(m+1,scale)
    return (F(28)*s_lo-7)/3, (F(28)*s_hi-7)/3
sptail.alpha_bounds = alpha_bounds_correct
O1 = spcert.truncation_bound(ps, Kmax=Kmax)
T1 = sptail.tail_upper(ps, N)
print("CORRECTED truncation float", float(O1))
print("CORRECTED tail float", float(T1))

UH,S = spcert.interval_U_upper(ps,Kmax=Kmax)
UL,S2 = spcert.interval_U_lower(ps,Kmax=Kmax)
U=F(UH,S)
print("finite U_N_upper float", float(U))
print("shipped total float", float(U+O0+T0), "corrected total float", float(U+O1+T1))
print("shipped total<1", U+O0+T0 < 1, "corrected total<1", U+O1+T1 < 1)
print("corrected total decimal approx", float(U+O1+T1))
print("seconds", time.time()-t0)
