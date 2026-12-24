"""Independent re-audit of ../prime_staircase (read-only w.r.t. that directory).

Checks, from scratch (own sieve, own schedule k, own integer DP):
  * exact reproduction of the recorded U_N^+ for two rows;
  * schedule invariants 2^k<=q/H<2^{k+1}, 1<=c<=C<=q, delta=r(2^k-1)/q;
  * the identity U_N^+ + trunc^+ + tail^+ = TOTAL^+ < 1 for all records;
  * truncation^+ equals P_N^+ 2^{-theta Kmax} r C sum 1/q  (exact Fractions);
  * P_N^+ >= product(1+kappa_hi/den), kappa_hi = 4*sqrt(2)_hi-1 (rational);
  * an exact-Fraction brute-force DP for a small prefix confirms that the
    upward-rounded DP is an upper bound, with tiny interval width;
  * float re-evaluation of the tail formula lies inside the recorded interval.
"""
import sys
import json
from fractions import Fraction as F
from math import isqrt

sys.set_int_max_str_digits(2000000)

BASE = "../prime_staircase/"
THETA = F(3, 2)
C_PI = F(125506, 100000)


def sieve(limit):
    bs = bytearray(b"\x01") * (limit + 1)
    bs[0] = 0
    bs[1] = 0
    i = 2
    while i * i <= limit:
        if bs[i]:
            bs[i * i::i] = b"\x00" * (((limit - i * i) // i) + 1)
        i += 1
    return [i for i in range(2, limit + 1) if bs[i]]


def primes_from(start, n):
    lim = max(int(n * 24) + 1000, 2 * start + 1000)
    while True:
        ps = [p for p in sieve(lim) if p >= start][:n]
        if len(ps) == n:
            return ps
        lim = int(lim * 1.3) + 1000


def k_of_q(q, H):
    m = (q * H.denominator) // H.numerator       # floor(q/H)
    if m < 1:
        return 0
    k = m.bit_length() - 1                     # floor log2 of floor(q/H)
    return k


def schedule(ps, r, H):
    rows = []
    for p in ps:
        q = p - r
        k = k_of_q(q, H)
        den = q - r * ((1 << k) - 1)
        rows.append((q, k, den))
    return rows


def dp_integer(rows, r, Kmax=100, sbits=256):
    """Fresh integer upward-rounded DP (re-typed from scratch here)."""
    S = 1 << sbits
    h = [0] * (Kmax + 1)
    h[0] = S
    UH = 0
    for (q, k, den) in rows:
        s = 0
        for K in range(k + 1, Kmax + 1):
            s += h[K] * r * ((1 << K) - (1 << k))
        UH += (s + den - 1) // den
        nh = [0] * (Kmax + 1)
        nh[0] = (h[0] * (den - 1) + den - 1) // den
        for K in range(1, Kmax + 1):
            nh[K] = (h[K] * (den - 1) + h[K - 1] + den - 1) // den
        h = nh
    return UH, S


def brute_fraction(rows, r, n):
    """Exact U_n via Fraction Poisson-binomial, and (lo,hi) interval DP."""
    # exact distribution
    h = [F(1)]
    U = F(0)
    for j, (q, k, den) in enumerate(rows[:n]):
        # stage
        for K in range(k + 1, len(h)):
            U += h[K] * F(r * ((1 << K) - (1 << k)), den)
        p = F(1, den)
        nh = [h[0] * (1 - p)] + [h[K] * (1 - p) + h[K - 1] * p
                                 for K in range(1, j + 1)] + [h[j] * p]
        h = nh
    UH, S = dp_integer(rows[:n], r, Kmax=max(100, n), sbits=256)
    return U, F(UH, S), UH, S


def tail_float_old(r, H, P0, PN):
    import math
    theta = 1.5
    C = float(H) / (float(H) - r)
    qN = P0 - r
    u0 = math.log(qN)
    logP0 = math.log(P0)
    delta0 = r / (2 * float(H)) - r / qN
    gamma = delta0 / r
    alpha = C * (4 * math.sqrt(2) - 1)
    C0 = C * r * 2 ** theta * gamma ** (-theta)
    B0 = 1 / logP0 ** 2 + r / qN + r / (qN * u0)
    expAB = math.exp(alpha * B0)
    am1 = alpha - 1
    J1 = math.exp(-theta * u0) / (theta * (1 - am1 / (theta * u0)))
    J2 = math.exp(-(theta + 1) * u0) / ((theta + 1) * (1 - am1 / ((theta + 1) * u0)))
    return C0 * PN * expAB * 1.25506 * (1 + theta) * (J1 + r * J2) / logP0


def tail2_float(r, H, P0, PN):
    import math
    theta = 1.5
    C = float(H) / (float(H) - r)
    qN = P0 - r
    u0 = math.log(P0)
    delta0 = r / (2 * float(H)) - r / qN
    gamma = delta0 / r
    alpha = C * (4 * math.sqrt(2) - 1)
    C0 = C * r * 2 ** theta * gamma ** (-theta)
    B0 = 1 / u0 ** 2 + r / qN
    beta = alpha / u0
    x0 = P0 / qN
    rho = x0 ** (1 + theta)
    rhop = x0 ** (2 + theta)
    return (C0 * PN * math.exp(alpha * B0) * 1.25506 * math.exp(-theta * u0)
            * ((1 + theta) * rhop - beta * rho) / (u0 * (theta - beta)))


def main():
    d = json.load(open(BASE + "certificates.json"))
    recs = d["records"]
    print("records:", len(recs), " N=", d["N"], " Kmax=", d["Kmax"])

    # 1. exact sum identity + total < 1 for all
    for rec in recs:
        u = F(rec["U_N_upper"]); t = F(rec["truncation_upper"])
        a = F(rec["tail_upper"]); tot = F(rec["total_upper"])
        assert u + t + a == tot and tot < 1, rec["r"]
        assert rec["claimed_bound"] == rec["r"] + 1
    print("[ok] all exact sums U_N^+ + trunc^+ + tail^+ = TOTAL^+ < 1")

    # 2. independent DP + schedule invariants on two rows
    for rec in (recs[0], recs[-1]):
        r = rec["r"]; start = rec["start"]; H = F(rec["H"])
        ps = primes_from(start, rec["N"])
        rows = schedule(ps, r, H)
        C = H / (H - r)
        for (q, k, den) in rows:
            assert 1 <= F(q, den) <= C <= q
            if k >= 1:
                assert F(1 << k) <= F(q, 1) / H < F(1 << (k + 1))
            assert k == 0 or F(1 << (k + 1)) > F(q, 1) / H
            # delta identity
            assert 1 - F(den, q) == F(r * ((1 << k) - 1), q)
        UH, S = dp_integer(rows, r, rec["Kmax"], rec["sbits"])
        got = F(UH, S)
        assert got == F(rec["U_N_upper"]), (r, start, got, rec["U_N_upper"])
        print("[ok] independent DP reproduces U_N^+ for r=%d start=%d :"
              " %.12f" % (r, start, float(got)))

        # truncation exact identity
        sumq = sum((F(1, q) for q, _, _ in rows), F(0))
        tr = F(rec["P_N_upper"]) * F(1, 2 ** ((3 * rec["Kmax"]) // 2)) * r * C * sumq
        assert tr == F(rec["truncation_upper"])
        print("     [ok] trunc^+ = P_N^+ 2^{-theta Kmax} r C sum 1/q exactly")

        # P_N rational upper bound from rational sqrt2
        sc = 10 ** 110
        m = isqrt(2 * sc * sc)
        kappa_hi = 4 * F(m + 1, sc) - 1
        import math
        logpn = 0.0
        for (q, k, den) in rows:
            logpn += math.log1p(float(kappa_hi) / den)
        pnf = math.exp(logpn)
        assert float(F(rec["P_N_upper"])) >= pnf * (1 - 1e-12)
        print("     [ok] P_N^+ %.6g >= float product with rational sqrt2_hi %.6g"
              % (float(F(rec["P_N_upper"])), pnf))

        # tail formula inside recorded interval (float check)
        P0 = rec["P0"]; PN = float(F(rec["P_N_upper"]))
        tf = tail_float_old(r, H, P0, PN)
        tu = float(F(rec["tail_upper"]))
        assert tf <= tu and (tu - tf) <= 1e-9 * max(1.0, tu), (tf, tu)
        print("     [ok] float tail %.12f <= recorded tail^+ %.12f"
              " (width %.2e)" % (tf, tu, tu - tf))

    # 3. exact brute force small prefix
    rec = recs[0]
    ps = primes_from(rec["start"], 100)
    rows = schedule(ps, rec["r"], F(rec["H"]))[:40]
    for n in (1, 2, 5, 10, 20, 40):
        U, UB, UH, S = brute_fraction(rows, rec["r"], n)
        assert U <= UB
        print("[ok] n=%2d exact U_n=%.9f <= DP interval upper=%.9f"
              " (width %.2e)" % (n, float(U), float(UB), float(UB - U)))

    # 4. float continuation check: tail increments at larger N < tail bound
    import numsearch as NS
    for rec in (recs[0], recs[12]):
        r = rec["r"]; start = rec["start"]; H = F(rec["H"])
        vals = []
        for N in (50000, 100000, 200000, 400000):
            ps = NS.primes_from(start, N)
            rows = NS.rows_for(ps, r, H)
            vals.append(NS.u_float(rows, r, 100))
        print("[num] r=%d start=%d U_N float at N=50k,100k,200k,400k:\n      %s"
              % (r, start, ["%.6f" % v for v in vals]))
        print("      increments %.6e %.6e %.6e ; old tail^+ = %.6f"
              % (vals[1] - vals[0], vals[2] - vals[1], vals[3] - vals[2],
                 float(F(rec["tail_upper"]))))
        assert vals[-1] - vals[0] < float(F(rec["tail_upper"]))
    print("[ok] independent audit checks finished")


if __name__ == "__main__":
    main()
