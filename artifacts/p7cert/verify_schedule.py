#!/usr/bin/env python3
"""Independent structural checks for the p1=7,r=3 certificate.

* schedule definitions / cap / range, using exact integers;
* sign thresholds of the per-stage coefficients;
* exact rational U_n for small n, compared with the interval DP;
* monotonicity of U_n (trivial, verified on small exact values);
* Kmax stability and an independent float64 cross-check.
"""
from fractions import Fraction as F
from math import isqrt

from certify import (primes_from_7, k_of_q, interval_U_upper,
                     interval_U_lower, truncation_bound)


def schedule_exact(p):
    q = p - 3
    k = k_of_q(q)
    t = 3 * ((1 << k) - 1)
    den = q - t
    raw = F(q, den)
    cap = raw > F(17, 10)
    c = F(17, 10) if cap else raw
    d = 1 - 1 / c
    return q, k, den, raw, c, d, cap


def exact_U(ps):
    """Exact rational U_n for the capped schedule."""
    P = [F(1)]
    U = F(0)
    for p in ps:
        q, k, den, raw, c, d, cap = schedule_exact(p)
        for K, pk in enumerate(P):
            val = F(3) * ((1 << K) - 1) / q - d
            if val > 0:
                U += c * val * pk
        # exact Poisson-binomial update
        pr = c / q
        Q = [F(0)] * (len(P) + 1)
        for K, pk in enumerate(P):
            Q[K] += pk * (1 - pr)
            Q[K + 1] += pk * pr
        P = Q
    return U


def float_U(ps, Kmax=60):
    """Float64 evaluation, totally independent of the integer DP."""
    P = [0.0] * (Kmax + 1)
    P[0] = 1.0
    U = 0.0
    for p in ps:
        q, k, den, raw, c, d, cap = schedule_exact(p)
        c = float(c); d = float(d); qq = float(q)
        for K in range(Kmax + 1):
            val = 3.0 * (2.0 ** K - 1.0) / qq - d
            if val > 0:
                U += c * val * P[K]
        pr = float(c) / qq
        Q = [0.0] * (Kmax + 1)
        Q[0] = P[0] * (1 - pr)
        for K in range(1, Kmax + 1):
            Q[K] = P[K] * (1 - pr) + P[K - 1] * pr
        P = Q
    return U


if __name__ == "__main__":
    N = 200000
    ps = primes_from_7(N)
    bad = 0
    lo_c, hi_c = F(10), F(0)
    lo_d, hi_d = F(1), F(0)
    ncap = 0
    for p in ps:
        q, k, den, raw, c, d, cap = schedule_exact(p)
        assert q >= 4
        if q >= 6:
            assert 6 * (1 << k) <= q < 6 * (1 << (k + 1))
        else:
            assert k == 0
        assert den > 0
        assert F(1) <= c <= F(17, 10)
        assert c <= q
        assert 0 <= d <= F(7, 17)
        assert (cap == (raw > F(17, 10)))
        assert (c == min(raw, F(17, 10)))
        assert d == 1 - 1 / c
        if cap:
            ncap += 1
        lo_c = min(lo_c, c); hi_c = max(hi_c, c)
        lo_d = min(lo_d, d); hi_d = max(hi_d, d)
        # positivity threshold: for uncapped, coefficient >0 iff K>k;
        # for capped, iff K> floor(log2(1+delta*q/3)).
        if not cap:
            for K in range(0, 70):
                assert ((F(3) * ((1 << K) - 1) / q - d) > 0) == (K > k)
        else:
            # integer threshold k': 2^K > 1 + delta q/3 = 1 + 7q/51
            kk = 0
            while 51 * (1 << (kk + 1)) <= 51 + 7 * q:
                kk += 1
            # kk = floor(log2(1 + 7q/51)); positivity iff K > kk
            for K in range(0, 70):
                assert ((F(3) * ((1 << K) - 1) / q - d) > 0) == (K > kk)
    print("schedule checks on", N, "primes: OK")
    print("min/max c' =", float(lo_c), float(hi_c),
          " min/max delta' =", float(lo_d), float(hi_d), " capped count =", ncap)

    # exact rational small-n check vs interval DP
    for n in (15, 30):
        psn = ps[:n]
        ex = exact_U(psn)
        UH, S = interval_U_upper(psn, Kmax=40)
        UL, _ = interval_U_lower(psn, Kmax=40)
        print("n", n, "exact U =", float(ex), " in interval:",
              F(UL, S) <= ex <= F(UH, S), " width ~",
              float(F(UH - UL, S)))
        assert F(UL, S) <= ex <= F(UH, S)

    # exact monotonicity for small n
    prev = F(0)
    for n in range(1, 16):
        u = exact_U(ps[:n])
        assert u >= prev
        prev = u
    print("exact U_n monotone for n<=15: OK")

    # float64 cross-check at N
    fl = float_U(ps[:N])
    UH, S = interval_U_upper(ps, Kmax=60)
    print("float U_N =", repr(fl), " interval upper =", float(F(UH, S)),
          " difference =", float(F(UH, S)) - fl)

    # Kmax stability of the finite certificate
    for Kmax in (40, 60):
        UH, S = interval_U_upper(ps, Kmax=Kmax)
        O = truncation_bound(ps, Kmax=Kmax)
        print("Kmax", Kmax, " U_partial_upper", float(F(UH, S)),
              " truncation", O, " sum<1", F(UH, S) + F(O) < 1)
