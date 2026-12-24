"""Finite part of the p1=7, r=3 all-n certificate.

Schedule (n-independent), q_i = p_i - 3 with p_i the primes starting at 7:

    k_i = max(0, floor(log2(q_i/6)))
    c_i = q_i / (q_i - 3(2^{k_i}-1))          (raw)
    c'_i = min(17/10, c_i)                    (capped schedule)
    delta'_i = 1 - 1/c'_i

For K ~ Poisson-binomial with P(B_i=1)=c'_i/q_i,

    U_n(c') = sum_j c'_j E[(3(2^{K_{j-1}}-1)/q_j - delta'_j)_+].

This module computes a rigorous upper bound for U_N(c') by a fixed-point
integer interval recurrence for the distribution of K, truncated at
Kmax, plus an explicit Chernoff bound for the discarded mass K>Kmax.
Only integer arithmetic is used for the DP (no floating point).
"""
from math import isqrt

DEFAULT_N = 200000
DEFAULT_KMAX = 40
DEFAULT_SBITS = 256

# rational constants
SEVENTEEN_TENTHS = (17, 10)


def sieve(limit):
    bs = bytearray(b"\x01") * (limit + 1)
    bs[:2] = b"\x00\x00"
    i = 2
    while i * i <= limit:
        if bs[i]:
            bs[i * i::i] = b"\x00" * (((limit - i * i) // i) + 1)
        i += 1
    return [i for i in range(2, limit + 1) if bs[i]]


def primes_from_7(n):
    """The first n primes p_1=7,11,13,... (standard order)."""
    # p_n(overall) < n (log n + log log n) for n >= 6; add slack.
    import math
    if n < 6:
        lim = 100
    else:
        x = float(n)
        lim = int(n * (math.log(x) + math.log(math.log(x)) + 2.0)) + 1000
    while True:
        ps = sieve(lim)
        out = [p for p in ps if p >= 7][:n]
        if len(out) == n:
            return out
        lim = int(lim * 1.2) + 1000


def k_of_q(q):
    """max(0, floor(log2(q/6))) for integer q, exactly."""
    a = q // 6
    if a < 1:
        return 0
    return a.bit_length() - 1


def smooth_schedule(ps):
    """Return arrays: q, k, capped flag, denominators, probabilities, deltas.

    All are exact integers / rationals described by pairs.
    """
    qs = [p - 3 for p in ps]
    ks = []
    capped = []
    ds = []          # denominator of c_i / etc
    probs = []       # (num, den): P(B_i=1) = c_i'/q_i
    deltas = []      # (num, den): delta_i'
    for q in qs:
        k = k_of_q(q)
        t = 3 * ((1 << k) - 1)
        den = q - t
        assert den > 0
        ks.append(k)
        if 10 * q > 17 * den:             # raw c = q/den > 17/10
            capped.append(True)
            ds.append(den)
            probs.append((17, 10 * q))    # 17/(10 q)
            deltas.append((7, 17))        # 1 - 10/17
        else:
            capped.append(False)
            ds.append(den)
            probs.append((1, den))        # c/q = 1/den
            deltas.append((t, q))         # 1 - den/q
    return qs, ks, capped, ds, probs, deltas


def interval_U_upper(ps, Kmax=DEFAULT_KMAX, sbits=DEFAULT_SBITS):
    """Compute integers (UH, S=2^sbits) with UH/S >= sum_{j<=N} U_j^{(K<=Kmax)}.

    The recurrence tracks an upper bound H[k] >= S * P(K=k), and replaces
    every multiplication by its exact rational value followed by ceiling
    division.  This is a genuine directed upper bound; no rounding can
    make the stored value smaller than the true tail probability.
    """
    S = 1 << sbits
    H = [0] * (Kmax + 1)
    H[0] = S
    UH = 0
    for p in ps:
        q = p - 3
        k = k_of_q(q)
        t = 3 * ((1 << k) - 1)
        den = q - t
        if 10 * q > 17 * den:               # capped: c'=17/10
            D = 10 * q
            ssum = 0
            for K in range(Kmax + 1):
                w = 51 * ((1 << K) - 1) - 7 * q
                if w > 0:
                    ssum += H[K] * w
            TU = (ssum + D - 1) // D
            a_p, b_p = 17, 10 * q
        else:                                # raw: c'=q/den, delta=3(2^k-1)/q
            D = den
            ssum = 0
            for K in range(k + 1, Kmax + 1):
                ssum += H[K] * (3 * ((1 << K) - (1 << k)))
            TU = (ssum + D - 1) // D
            a_p, b_p = 1, den
        UH += TU
        # convolution with p=a_p/b_p, all operations rounded up
        om = b_p - a_p
        HH = [0] * (Kmax + 1)
        HH[0] = (H[0] * om + b_p - 1) // b_p
        for K in range(1, Kmax + 1):
            HH[K] = (H[K] * om + H[K - 1] * a_p + b_p - 1) // b_p
        H = HH
    return UH, S


def interval_U_lower(ps, Kmax=DEFAULT_KMAX, sbits=DEFAULT_SBITS):
    """Analogous directed *lower* bound (optional sanity check)."""
    S = 1 << sbits
    H = [0] * (Kmax + 1)
    H[0] = S
    UL = 0
    for p in ps:
        q = p - 3
        k = k_of_q(q)
        t = 3 * ((1 << k) - 1)
        den = q - t
        if 10 * q > 17 * den:
            D = 10 * q
            ssum = 0
            for K in range(Kmax + 1):
                w = 51 * ((1 << K) - 1) - 7 * q
                if w > 0:
                    ssum += H[K] * w
            TL = ssum // D
            a_p, b_p = 17, 10 * q
        else:
            D = den
            ssum = 0
            for K in range(k + 1, Kmax + 1):
                ssum += H[K] * (3 * ((1 << K) - (1 << k)))
            TL = ssum // D
            a_p, b_p = 1, den
        UL += TL
        om = b_p - a_p
        HH = [0] * (Kmax + 1)
        HH[0] = (H[0] * om) // b_p
        for K in range(1, Kmax + 1):
            HH[K] = (H[K] * om + H[K - 1] * a_p) // b_p
        H = HH
    return UL, S


def truncation_bound(ps, Kmax=DEFAULT_KMAX, sbits=256):
    """Rigorous rational upper bound for the sum of all terms with K>Kmax.

    For theta=3/2, A = (17/10)(2^{1+theta}-1) and P_N = prod_i (1+A/q_i):

      sum_{j<=N} c_j (3/q_j) E[2^{K_{j-1}} 1_{K_{j-1}>Kmax}]
        <= P_N * 2^{-theta Kmax} * 3*(17/10)* sum_{i<=N} 1/q_i.

    Everything is bounded with integer/rational arithmetic: A is replaced
    by a rational upper bound A_hi from tail_bound.alpha_bounds().
    """
    from fractions import Fraction
    import tail_bound as TB
    alo, ahi = TB.alpha_bounds()
    # Decimal product with outward rounding (multiplication only)
    from decimal import Decimal, Context, ROUND_CEILING, localcontext
    with localcontext() as ctx:
        ctx.prec = 120
        ctx.rounding = ROUND_CEILING
        C = Context(prec=120, rounding=ROUND_CEILING)
        P = Decimal(1)
        Sq = Decimal(0)
        a_hi_d = C.divide(Decimal(ahi.numerator), Decimal(ahi.denominator))
        for p in ps:
            q = Decimal(p - 3)
            P = C.multiply(P, C.add(Decimal(1), C.divide(a_hi_d, q)))
            Sq = C.add(Sq, C.divide(Decimal(1), q))
        # 2^{-theta Kmax} with theta=3/2, Kmax even: 2^{-3Kmax/2}
        assert (3 * Kmax) % 2 == 0
        two = Decimal(1) / (Decimal(2) ** ((3 * Kmax) // 2))
        O = C.multiply(C.multiply(C.multiply(P, two), Decimal("5.1")), Sq)
        return O


if __name__ == "__main__":
    import sys, time
    from fractions import Fraction
    N = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_N
    Kmax = int(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_KMAX
    t0 = time.time()
    ps = primes_from_7(N)
    qs, ks, capped, ds, probs, deltas = smooth_schedule(ps)
    UH, S = interval_U_upper(ps, Kmax=Kmax)
    UL, S2 = interval_U_lower(ps, Kmax=Kmax)
    print("N", N, "last prime", ps[-1], "Kmax", Kmax, "time", time.time() - t0)
    print("U_upper_partial =", Fraction(UH, S))
    print("U_lower_partial =", Fraction(UL, S))
    print("capped count", sum(capped), "raw c in [1,1.7):", sum(not c for c in capped))
    print("max k", max(ks), "max threshold")
    O = truncation_bound(ps, Kmax=Kmax)
    print("truncation_upper =", O)
    print("U_upper_total   =", Fraction(UH, S) + Fraction(O))
    print("U_upper_total < 1 ?", Fraction(UH, S) + Fraction(O) < 1)
