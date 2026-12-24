"""Audit repair, NOT a modification of the submitted scripts.

Two corrections are made:
 (i) alpha = cap*(2^{1+theta}-1) = (7/3)(4*sqrt(2)-1) = (28*sqrt(2)-7)/3,
     not cap*(2^{theta}-1).
 (ii) P_N is evaluated with the actual schedule probabilities p_i = 1/den_i
      for i<=N, not the majorant cap/q_i.  This is valid because
      P_N = prod_{i<=N}(1+p_i*kappa) appears as a separate prefactor in both
      the truncation and analytic-tail derivations, while the p_i<=cap/q_i
      majorant is only needed for i>N in the Q_j/integral bounds.
 (iii) The Abel boundary term -pi(P0) f(P0) is dropped (it is negative), which
      is a valid upper bound; the shipped -theta*rho term came from applying an
      upper bound on pi(P0) in the wrong direction.

All arithmetic below is directed upward (Decimal ROUND_CEILING or exact
ceilings of rationals) except the exact rational final sums.
"""
from fractions import Fraction as F
from decimal import Decimal, Context, ROUND_CEILING, localcontext
from math import isqrt
import time
import spcert

N = 100000
Kmax = 80
CAP = F(7, 3)
THETA = F(3, 2)
C_PI = F(125506, 100000)
DIG = 130

def alpha_bounds():
    scale = 10 ** 110
    m = isqrt(2 * scale * scale)
    s_lo, s_hi = F(m, scale), F(m + 1, scale)
    return (F(28) * s_lo - 7) / 3, (F(28) * s_hi - 7) / 3

def pn_exact_upper(rows):
    """Directed upper bound on prod_{i<=N}(1+kappa/den_i), kappa=4sqrt2-1."""
    scale = 10 ** 110
    m = isqrt(2 * scale * scale)
    sqrt2_hi = F(m + 1, scale)
    kappa_hi = 4 * sqrt2_hi - 1
    CU = Context(prec=DIG, rounding=ROUND_CEILING)
    a = CU.divide(Decimal(kappa_hi.numerator), Decimal(kappa_hi.denominator))
    P = Decimal(1); one = Decimal(1)
    for row in rows:
        q, k, capped, den, pn, pd, dn, dd, _ = row
        assert not capped
        assert pn == 1 and pd == den          # p_i = 1/den_i
        P = CU.multiply(P, CU.add(one, CU.divide(a, Decimal(den))))
    return F(P)

def truncation_exact(rows, PN):
    CU = Context(prec=DIG, rounding=ROUND_CEILING)
    Sq = Decimal(0); one = Decimal(1)
    for row in rows:
        Sq = CU.add(Sq, CU.divide(one, Decimal(row[0])))
    # 2^{-theta*Kmax}, theta*Kmax=120
    assert (3 * Kmax) % 2 == 0
    two = Decimal(1) / (Decimal(2) ** ((3 * Kmax) // 2))
    Pd = Decimal(PN.numerator) / Decimal(PN.denominator)
    # multiply with directed context; PN->Decimal may round down, so take a
    # ceiling representation explicitly
    Pd = CU.divide(Decimal(PN.numerator), Decimal(PN.denominator))
    O = CU.multiply(CU.multiply(CU.multiply(Pd, two), Decimal(28)), Sq)
    O = CU.divide(O, Decimal(3))
    return F(O)

# --- analytic tail (same algebra as sptail.py with corrected alpha and P_N) ---
def tail_corrected(rows, PN, N=100000):
    from sptail import (F as FF, isub, imul, idiv, iadd, sqrt_interval,
                        u0_bounds, exp_upper, SQRT2_SCALE_DIGITS)
    ps = [row[0] + 4 for row in rows]
    P0 = ps[N - 1]
    qN = P0 - 4
    a_lo, a_hi = alpha_bounds()
    u_lo, u_hi = u0_bounds(P0)
    delta0 = F(4, 15) - F(4, qN)
    gamma = delta0 / 4
    scale = 10 ** 110
    m2 = isqrt(2 * scale * scale)
    sqrt2_hi = F(m2 + 1, scale)
    sq_gamma = sqrt_interval(gamma)
    C0_hi = 4 * CAP * (2 * sqrt2_hi) / (gamma * sq_gamma[0])
    x = F(P0, P0 - 4)
    sx = sqrt_interval(x)
    rho = (x * x * sx[0], x * x * sx[1])
    rhop = (x * x * x * sx[0], x * x * x * sx[1])
    alpha = (a_lo, a_hi); uu = (u_lo, u_hi)
    # The Abel-summation boundary term -pi(P0) f(P0) is negative; dropping it
    # is a valid upper bound and avoids using an upper bound on pi(P0) in a
    # negative term.  Thus Phi = (1+theta) rho' + ((1+theta) rho'(alpha-1)/theta
    # - alpha rho)/u0 (no -theta*rho term).
    T1 = (1 + THETA, 1 + THETA); T2 = (THETA, THETA)
    part1 = imul(T1, rhop)
    am1 = (a_lo - 1, a_hi - 1)
    prod = imul(imul(T1, rhop), am1)
    ninv = 1 / THETA
    prod = (prod[0] * ninv, prod[1] * ninv)
    num = isub(prod, imul(alpha, rho))
    Phi = iadd(part1, idiv(num, uu))
    assert Phi[1] > 0
    E_hi = a_hi / (u_lo * u_lo) + 7 * a_hi / P0 - THETA * u_lo
    exp_hi = exp_upper(E_hi)
    return C0_hi * PN * (C_PI / THETA) * Phi[1] * exp_hi / u_lo

if __name__ == '__main__':
    t0 = time.time()
    ps = spcert.primes_from_11(N)
    rows = spcert.schedule_rows(ps)
    # schedule sanity: no capped rows, 1<=c<=15/7<cap
    assert all(not row[2] for row in rows)
    assert all(F(row[0], row[3]) < F(15, 7) for row in rows)
    UH, S = spcert.interval_U_upper(ps, Kmax=Kmax)
    UL, S2 = spcert.interval_U_lower(ps, Kmax=Kmax)
    assert S == S2
    U = F(UH, S)
    PN = pn_exact_upper(rows)
    O = truncation_exact(rows, PN)
    T = tail_corrected(rows, PN, N)
    total = U + O + T
    with localcontext() as ctx:
        ctx.prec = 60
        print("N", N, "last_prime", ps[-1], "Kmax", Kmax)
        print("U_N_upper  =", Decimal(U.numerator) / Decimal(U.denominator))
        print("interval_width =", Decimal(UH - UL) / Decimal(S))
        print("P_N_exact_upper =", Decimal(PN.numerator) / Decimal(PN.denominator))
        print("truncation_exact_upper =", Decimal(O.numerator) / Decimal(O.denominator))
        print("tail_corrected_upper   =", Decimal(T.numerator) / Decimal(T.denominator))
        print("TOTAL_UPPER =", Decimal(total.numerator) / Decimal(total.denominator))
    print("TOTAL_UPPER < 1:", total < 1)
    print("exact total Fraction =", total)
    print("seconds", time.time() - t0)
