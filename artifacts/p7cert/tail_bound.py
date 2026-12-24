"""Rigorous analytic tail bound for the capped p1=7,r=3 schedule.

Everything in this file is rational except that u0 = log(P0) and two
exponentials are obtained from Decimal at 250 digits and then artificially
widened by an explicit guard (10^-150).  Python's Decimal ln/exp are
correctly rounded to the working precision (but ignore the context rounding
mode), so those guarded intervals are valid enclosures.  All other
arithmetic is exact rational arithmetic.

Notation (p_i primes starting 7, q_i=p_i-3, theta=3/2,
alpha=(17/10)(2^{1+theta}-1)):

  tail_N := sum_{j>N} c'_j E[(3(2^{K_{j-1}}-1)/q_j - delta'_j)_+]

Bound:
  tail_N <= C0 * P_N * (1.25506/theta) * Phi * exp(alpha/u0^2
                          + 6 alpha/P0 - theta u0) / u0

  C0  = 3*(17/10)*2^theta * gamma^{-theta},  gamma=(1/4-3/q_N)/3
  P_N = prod_{i<=N} (1+alpha/q_i)
  rho  = (1-3/P0)^{-1-theta}, rho'=(1-3/P0)^{-2-theta}
  Phi  = (1+theta)rho' - theta rho
         + ((1+theta)rho'(alpha-1)/theta - alpha rho)/u0
  u0=log P0, P0=p_N.

Proof is written out in FINDINGS.md.
"""
from fractions import Fraction as F
from math import isqrt
from decimal import Decimal, Context, ROUND_CEILING, ROUND_FLOOR, localcontext

THETA = F(3, 2)
C_PI = F(125506, 100000)          # pi(x) <= 1.25506 x/log x  (Rosser-Schoenfeld)
SIX_TENTHS = None
SQRT2_SCALE_DIGITS = 110


# --------------------------------------------------------------------------
# rational interval helpers
# --------------------------------------------------------------------------
def iadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def isub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def imul(a, b):
    p = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return (min(p), max(p))


def idiv(a, b):
    assert b[0] > 0
    p = [a[0] / b[1], a[0] / b[0], a[1] / b[1], a[1] / b[0]]
    return (min(p), max(p))


def sqrt_interval(x, digits=110):
    """Rational [lo,hi] enclosing sqrt(x) for a positive rational x."""
    scale = 10 ** digits
    a, b = x.numerator, x.denominator
    m = isqrt((a * scale * scale) // b)
    return (F(m, scale), F(m + 1, scale))


# --------------------------------------------------------------------------
# alpha = (17/10)(2^{1+theta}-1) = (68 sqrt(2)-17)/10
# --------------------------------------------------------------------------
def alpha_bounds(digits=SQRT2_SCALE_DIGITS):
    scale = 10 ** digits
    m = isqrt(2 * scale * scale)              # m <= sqrt(2)*scale < m+1
    s_lo = F(m, scale)
    s_hi = F(m + 1, scale)
    return (F(68) * s_lo - 17) / 10, (F(68) * s_hi - 17) / 10


# --------------------------------------------------------------------------
# u0 = log P0, enclosed by Decimal ln with a generous explicit guard
# --------------------------------------------------------------------------
def u0_bounds(P0, prec=260, guard_digits=150):
    with localcontext() as ctx:
        ctx.prec = prec
        u = Decimal(P0).ln()
        eps = Decimal(10) ** (-guard_digits)
        lo = u * (1 - eps) - eps
        hi = u * (1 + eps) + eps
    return F(lo), F(hi)


def exp_upper(x_hi, prec=260, guard_digits=150):
    """Upper rational bound for exp(x_hi), x_hi rational."""
    CU = Context(prec=prec, rounding=ROUND_CEILING)
    xd = CU.divide(Decimal(x_hi.numerator), Decimal(x_hi.denominator))
    with localcontext() as ctx:
        ctx.prec = prec
        e = xd.exp()
        eps = Decimal(10) ** (-guard_digits)
        hi = e * (1 + eps) + eps
    return F(hi)


# --------------------------------------------------------------------------
# P_N = prod_{i<=N} (1 + alpha/q_i), upper bound by directed Decimal product
# --------------------------------------------------------------------------
def PN_upper(ps, alpha_hi, prec=130):
    CU = Context(prec=prec, rounding=ROUND_CEILING)
    a = CU.divide(Decimal(alpha_hi.numerator), Decimal(alpha_hi.denominator))
    P = Decimal(1)
    one = Decimal(1)
    for p in ps:
        q = Decimal(p - 3)
        P = CU.multiply(P, CU.add(one, CU.divide(a, q)))
    return F(P)


# --------------------------------------------------------------------------
# the full tail upper bound
# --------------------------------------------------------------------------
def tail_upper(ps, N):
    """Return a Fraction upper bound for sum_{j>N} of the U-terms."""
    P0 = ps[N - 1]
    qN = P0 - 3
    a_lo, a_hi = alpha_bounds()
    u_lo, u_hi = u0_bounds(P0)

    # gamma = delta0/3, delta0 = 1/4 - 3/q_N  <= delta'_j for all j>N
    delta0 = F(1, 4) - F(3, qN)
    assert delta0 > 0
    gamma = delta0 / 3

    # 2^theta = 2^{3/2} = 2 sqrt2
    scale = 10 ** SQRT2_SCALE_DIGITS
    m2 = isqrt(2 * scale * scale)
    sqrt2_hi = F(m2 + 1, scale)

    sq_gamma = sqrt_interval(gamma)
    C0_hi = 3 * F(17, 10) * (2 * sqrt2_hi) / (gamma * sq_gamma[0])

    # rho = (1-3/P0)^{-1-theta} = x^{5/2},  rho' = x^{7/2}, x=P0/(P0-3)
    x = F(P0, P0 - 3)
    sx = sqrt_interval(x)
    rho_lo = x * x * sx[0]
    rho_hi = x * x * sx[1]
    rhop_lo = x * x * x * sx[0]
    rhop_hi = x * x * x * sx[1]

    alpha = (a_lo, a_hi)
    uu = (u_lo, u_hi)
    rho = (rho_lo, rho_hi)
    rhop = (rhop_lo, rhop_hi)

    # Phi = (1+theta) rho' - theta rho
    #       + ((1+theta) rho' (alpha-1)/theta - alpha rho) / u
    one_plus_theta = 1 + THETA
    T1 = (one_plus_theta, one_plus_theta)
    T2 = (THETA, THETA)
    part1 = isub(imul(T1, rhop), imul(T2, rho))
    am1 = (a_lo - 1, a_hi - 1)
    prod = imul(imul(T1, rhop), am1)
    ninv = 1 / THETA
    prod = (prod[0] * ninv, prod[1] * ninv)   # positive
    num = isub(prod, imul(alpha, rho))
    part2 = idiv(num, uu)
    Phi = iadd(part1, part2)
    Phi_hi = Phi[1]
    assert Phi_hi > 0

    PN_hi = PN_upper(ps[:N], a_hi)

    # exponent: alpha/u0^2 + 6 alpha/P0 - theta u0 ; increasing in alpha,
    # decreasing in u0.  Use alpha_hi and u0_lo.
    E_hi = a_hi / (u_lo * u_lo) + 6 * a_hi / P0 - THETA * u_lo
    exp_hi = exp_upper(E_hi)

    T = C0_hi * PN_hi * (C_PI / THETA) * Phi_hi * exp_hi / u_lo
    return T


if __name__ == "__main__":
    import sys, time
    from certify import primes_from_7
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    t0 = time.time()
    ps = primes_from_7(N)
    T = tail_upper(ps, N)
    print("N", N, "tail_upper", T)
    print("float tail_upper", float(T))
    print("time", time.time() - t0)
