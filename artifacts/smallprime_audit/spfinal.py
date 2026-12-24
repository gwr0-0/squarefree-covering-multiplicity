"""Combine the exact finite DP and analytic tail into one all-n certificate."""
from fractions import Fraction as F
from decimal import Decimal, localcontext
import time
import spcert
import sptail

N = 100000
Kmax = 80

t0 = time.time()
ps = spcert.primes_from_11(N)
UH, S = spcert.interval_U_upper(ps, Kmax=Kmax)
UL, S2 = spcert.interval_U_lower(ps, Kmax=Kmax)
assert S == S2
O = spcert.truncation_bound(ps, Kmax=Kmax)
T = sptail.tail_upper(ps, N)
U_upper = F(UH, S)
U_lower = F(UL, S)
total = U_upper + O + T
print("N", N, "last_prime", ps[-1], "Kmax", Kmax)
print("U_N_upper   =", U_upper)
print("U_N_lower   =", U_lower)
print("truncation  =", O)
print("tail        =", T)
print("total_upper =", total)
print("total < 1   =", total < 1)
print("float total =", float(total))
with localcontext() as ctx:
    ctx.prec = 80
    print("decimal total =", Decimal(total.numerator) / Decimal(total.denominator))
print("seconds", time.time() - t0)
