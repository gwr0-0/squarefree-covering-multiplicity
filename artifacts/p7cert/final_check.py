#!/usr/bin/env python3
"""Final all-n certificate for the p1=7, r=3 no-3-admissible-cover theorem.

Finite interval DP (exact integer fixed point) + certified Chernoff
truncation + analytic tail.  Everything is rational; the final comparison
with 1 is an exact Fraction comparison.
"""
from fractions import Fraction as F
from decimal import Decimal, localcontext, ROUND_CEILING
import time

from certify import (primes_from_7, interval_U_upper, interval_U_lower,
                     truncation_bound, DEFAULT_KMAX)
from tail_bound import tail_upper

N = 200000
KMAX = 60


def dec_print(x, digits=60):
    with localcontext() as ctx:
        ctx.prec = digits
        ctx.rounding = ROUND_CEILING
        d = Decimal(x.numerator) / Decimal(x.denominator)
        return str(d)


if __name__ == "__main__":
    t0 = time.time()
    ps = primes_from_7(N)
    UH, S = interval_U_upper(ps, Kmax=KMAX)
    UL, S2 = interval_U_lower(ps, Kmax=KMAX)
    assert S == S2
    Uhi = F(UH, S)
    Ulo = F(UL, S)
    Odec = truncation_bound(ps, Kmax=KMAX)
    O = F(Odec)
    T = tail_upper(ps, N)
    total = Uhi + O + T
    margin = 1 - total
    print("N =", N, " Kmax =", KMAX, " p_N =", ps[-1], " time =", time.time() - t0)
    print("U_lower_partial =", dec_print(Ulo, 70))
    print("U_upper_partial =", dec_print(Uhi, 70))
    print("truncation_upper =", Odec)
    print("tail_upper       =", dec_print(T, 70))
    print("total_upper      =", dec_print(total, 70))
    print("margin           =", dec_print(margin, 70))
    print("U_upper < 1 ?", Uhi < 1)
    print("total_upper < 1 ?", total < 1)
    print("ALL-N p=7,r=3 CERTIFICATE:", total < 1)
    # also report high-precision (non-directed) float reference
    try:
        f = float(Uhi)
        print("float(U_upper_partial) =", repr(f))
    except Exception as e:
        print("float print failed", e)
