"""Exact finite part of an all-n scalar distortion certificate for r=4 and
least allowed prime 11.

Work only in q_i = p_i - 4, with p_i the primes >= 11.  The schedule is

  H = 15/2,
  k_i = max(0, floor(log2(q_i/H))),
  c_i = q_i / (q_i - 4(2^k_i - 1)),
  c'_i = min(7/3, c_i).

All arithmetic in the finite DP is integer arithmetic with directed upward
rounding.  This file writes nothing.
"""
from math import isqrt

DEFAULT_N = 100000
DEFAULT_KMAX = 80
DEFAULT_SBITS = 256
CAP_NUM = 7
CAP_DEN = 3
H_NUM, H_DEN = 15, 2


def sieve(limit):
    bs = bytearray(b"\x01") * (limit + 1)
    if limit >= 0:
        bs[0] = 0
    if limit >= 1:
        bs[1] = 0
    i = 2
    while i * i <= limit:
        if bs[i]:
            bs[i * i::i] = b"\x00" * (((limit - i * i) // i) + 1)
        i += 1
    return [i for i in range(2, limit + 1) if bs[i]]


def primes_from_11(n):
    """The first n primes p >= 11."""
    import math
    if n < 6:
        lim = 200
    else:
        x = float(n)
        lim = int(n * (math.log(x) + math.log(math.log(x)) + 3.0)) + 1000
    while True:
        out = [p for p in sieve(lim) if p >= 11][:n]
        if len(out) == n:
            return out
        lim = int(lim * 1.2) + 1000


def k_of_q(q):
    """max(0, floor(log2(q / (15/2)))) for an integer q, exactly."""
    # largest k >= 0 with 15 * 2^k <= 2q
    a = (2 * q) // 15
    if a < 1:
        return 0
    return a.bit_length() - 1


def schedule_rows(ps):
    """Yield exact rows (q,k,capped,den,prob_num,prob_den,delta_num,delta_den,coef)."""
    rows = []
    for p in ps:
        q = p - 4
        k = k_of_q(q)
        den = q - 4 * ((1 << k) - 1)
        assert den > 0
        # raw c=q/den.  capped iff q/den > 7/3 iff 3q > 7den.
        if 3 * q > 7 * den:
            # c' = 7/3; probability = 7/(3q); delta'=4/7.
            rows.append((q, k, True, den, CAP_NUM, CAP_DEN * q, 4, 7, None))
        else:
            # c' = q/den; probability = 1/den; delta=4(2^k-1)/q.
            rows.append((q, k, False, den, 1, den, 4 * ((1 << k) - 1), q, None))
    return rows


def interval_U_upper(ps, Kmax=DEFAULT_KMAX, sbits=DEFAULT_SBITS):
    """Return (UH, S) with UH/S >= sum_{j<=N} truncated stage upper bounds."""
    S = 1 << sbits
    H = [0] * (Kmax + 1)
    H[0] = S
    UH = 0
    for row in schedule_rows(ps):
        q, k, capped, den, pn, pd, dn, dd, _ = row
        if capped:
            # stage term numerator 4[7(2^K-1)-q], denominator 3q.
            D = 3 * q
            ssum = 0
            for K in range(Kmax + 1):
                w = 4 * (7 * ((1 << K) - 1) - q)
                if w > 0:
                    ssum += H[K] * w
            TU = (ssum + D - 1) // D
        else:
            # stage term numerator 4(2^K - 2^k), denominator den.
            D = den
            ssum = 0
            for K in range(k + 1, Kmax + 1):
                ssum += H[K] * 4 * ((1 << K) - (1 << k))
            TU = (ssum + D - 1) // D
        UH += TU
        # Poisson-binomial convolution with p=pn/pd, all rounded upward
        om = pd - pn
        HH = [0] * (Kmax + 1)
        HH[0] = (H[0] * om + pd - 1) // pd
        for K in range(1, Kmax + 1):
            HH[K] = (H[K] * om + H[K - 1] * pn + pd - 1) // pd
        H = HH
    return UH, S


def interval_U_lower(ps, Kmax=DEFAULT_KMAX, sbits=DEFAULT_SBITS):
    """Analogous directed lower bound, for an independent sanity interval."""
    S = 1 << sbits
    H = [0] * (Kmax + 1)
    H[0] = S
    UL = 0
    for row in schedule_rows(ps):
        q, k, capped, den, pn, pd, dn, dd, _ = row
        if capped:
            D = 3 * q
            ssum = 0
            for K in range(Kmax + 1):
                w = 4 * (7 * ((1 << K) - 1) - q)
                if w > 0:
                    ssum += H[K] * w
            TL = ssum // D
        else:
            D = den
            ssum = 0
            for K in range(k + 1, Kmax + 1):
                ssum += H[K] * 4 * ((1 << K) - (1 << k))
            TL = ssum // D
        UL += TL
        om = pd - pn
        HH = [0] * (Kmax + 1)
        HH[0] = (H[0] * om) // pd
        for K in range(1, Kmax + 1):
            HH[K] = (H[K] * om + H[K - 1] * pn) // pd
        H = HH
    return UL, S


def truncation_bound(ps, Kmax=DEFAULT_KMAX):
    """Rigorous upper bound for all dropped K>Kmax stage terms."""
    from fractions import Fraction
    import sptail as TB
    from decimal import Decimal, Context, ROUND_CEILING, localcontext
    alo, ahi = TB.alpha_bounds()
    with localcontext() as ctx:
        ctx.prec = 120
        ctx.rounding = ROUND_CEILING
        C = Context(prec=120, rounding=ROUND_CEILING)
        P = Decimal(1)
        Sq = Decimal(0)
        a_hi_d = C.divide(Decimal(ahi.numerator), Decimal(ahi.denominator))
        for p in ps:
            q = Decimal(p - 4)
            P = C.multiply(P, C.add(Decimal(1), C.divide(a_hi_d, q)))
            Sq = C.add(Sq, C.divide(Decimal(1), q))
        # 2^{-theta Kmax}, theta=3/2.  Kmax even for this certificate.
        assert (3 * Kmax) % 2 == 0
        two = Decimal(1) / (Decimal(2) ** ((3 * Kmax) // 2))
        # term_j <= c'_j*(4/q_j)*2^{K}; sum c'_j*4/q_j <= 4*(7/3)*sum 1/q_i.
        O = C.multiply(C.multiply(C.multiply(P, two), Decimal(28)), Sq)
        O = C.divide(O, Decimal(3))
        return Fraction(O)


if __name__ == "__main__":
    import sys, time
    from fractions import Fraction
    N = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_N
    Kmax = int(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_KMAX
    t0 = time.time()
    ps = primes_from_11(N)
    UH, S = interval_U_upper(ps, Kmax=Kmax)
    UL, S2 = interval_U_lower(ps, Kmax=Kmax)
    print("N", N, "last prime", ps[-1], "Kmax", Kmax, "time", time.time() - t0)
    print("U_upper_partial =", Fraction(UH, S))
    print("U_lower_partial =", Fraction(UL, S))
    rows = schedule_rows(ps)
    print("capped count", sum(r[2] for r in rows), "max k", max(r[1] for r in rows))
    O = truncation_bound(ps, Kmax=Kmax)
    print("truncation_upper =", O)
    tot = Fraction(UH, S) + O
    print("U_upper_total =", tot)
    print("U_upper_total < 1 ?", tot < 1)
