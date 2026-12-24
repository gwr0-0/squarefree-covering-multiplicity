"""Rigorous analytic tail bound for the shifted r=4 schedule.

Primes p_i >= 11, q_i = p_i - 4, cap = 7/3, theta = 3/2,
alpha = cap*(2^{1+theta}-1) = (14 sqrt(2)-7)/3.

Only log(P0) and one exp are evaluated by high-precision Decimal and then
explicitly widened by 10^-150.  Everything else is exact rational arithmetic.
"""
from fractions import Fraction as F
from math import isqrt
from decimal import Decimal, Context, ROUND_CEILING, localcontext

THETA = F(3, 2)
CAP = F(7, 3)
C_PI = F(125506, 100000)
SQRT2_SCALE_DIGITS = 110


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
    scale = 10 ** digits
    a, b = x.numerator, x.denominator
    m = isqrt((a * scale * scale) // b)
    return (F(m, scale), F(m + 1, scale))


def alpha_bounds(digits=SQRT2_SCALE_DIGITS):
    """Rational interval enclosing alpha=(7/3)(2 sqrt2-1)."""
    scale = 10 ** digits
    m = isqrt(2 * scale * scale)
    s_lo = F(m, scale)
    s_hi = F(m + 1, scale)
    return (F(14) * s_lo - 7) / 3, (F(14) * s_hi - 7) / 3


def u0_bounds(P0, prec=260, guard_digits=150):
    with localcontext() as ctx:
        ctx.prec = prec
        u = Decimal(P0).ln()
        eps = Decimal(10) ** (-guard_digits)
        lo = u * (1 - eps) - eps
        hi = u * (1 + eps) + eps
    return F(lo), F(hi)


def exp_upper(x_hi, prec=260, guard_digits=150):
    CU = Context(prec=prec, rounding=ROUND_CEILING)
    xd = CU.divide(Decimal(x_hi.numerator), Decimal(x_hi.denominator))
    with localcontext() as ctx:
        ctx.prec = prec
        e = xd.exp()
        eps = Decimal(10) ** (-guard_digits)
        hi = e * (1 + eps) + eps
    return F(hi)


def PN_upper(ps, alpha_hi, prec=130):
    CU = Context(prec=prec, rounding=ROUND_CEILING)
    a = CU.divide(Decimal(alpha_hi.numerator), Decimal(alpha_hi.denominator))
    P = Decimal(1)
    one = Decimal(1)
    for p in ps:
        q = Decimal(p - 4)
        P = CU.multiply(P, CU.add(one, CU.divide(a, q)))
    return F(P)


def tail_upper(ps, N):
    """Upper bound for sum_{j>N} of the stage terms of the schedule."""
    P0 = ps[N - 1]
    qN = P0 - 4
    a_lo, a_hi = alpha_bounds()
    u_lo, u_hi = u0_bounds(P0)

    # delta_j >= delta0=4/15 - 4/qN; gamma=delta0/4.
    delta0 = F(4, 15) - F(4, qN)
    assert delta0 > 0
    gamma = delta0 / 4

    scale = 10 ** SQRT2_SCALE_DIGITS
    m2 = isqrt(2 * scale * scale)
    sqrt2_hi = F(m2 + 1, scale)

    # C0 = 4*cap*2^theta*gamma^{-theta}
    sq_gamma = sqrt_interval(gamma)
    C0_hi = 4 * CAP * (2 * sqrt2_hi) / (gamma * sq_gamma[0])

    # rho=(1-4/P0)^{-5/2}, rho'=(1-4/P0)^{-7/2}; x=P0/(P0-4).
    x = F(P0, P0 - 4)
    sx = sqrt_interval(x)
    rho_lo = x * x * sx[0]
    rho_hi = x * x * sx[1]
    rhop_lo = x * x * x * sx[0]
    rhop_hi = x * x * x * sx[1]

    alpha = (a_lo, a_hi)
    uu = (u_lo, u_hi)
    rho = (rho_lo, rho_hi)
    rhop = (rhop_lo, rhop_hi)

    one_plus_theta = 1 + THETA
    T1 = (one_plus_theta, one_plus_theta)
    T2 = (THETA, THETA)
    part1 = isub(imul(T1, rhop), imul(T2, rho))
    am1 = (a_lo - 1, a_hi - 1)
    prod = imul(imul(T1, rhop), am1)
    ninv = 1 / THETA
    prod = (prod[0] * ninv, prod[1] * ninv)
    num = isub(prod, imul(alpha, rho))
    part2 = idiv(num, uu)
    Phi = iadd(part1, part2)
    Phi_hi = Phi[1]
    assert Phi_hi > 0

    PN_hi = PN_upper(ps[:N], a_hi)

    # exponent = alpha/u0^2 + 7 alpha/P0 - theta u0.
    E_hi = a_hi / (u_lo * u_lo) + 7 * a_hi / P0 - THETA * u_lo
    exp_hi = exp_upper(E_hi)

    T = C0_hi * PN_hi * (C_PI / THETA) * Phi_hi * exp_hi / u_lo
    return T


if __name__ == "__main__":
    import sys, time
    from spcert import primes_from_11
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
    t0 = time.time()
    ps = primes_from_11(N)
    T = tail_upper(ps, N)
    print("N", N, "tail_upper", T)
    print("float tail_upper", float(T))
    print("time", time.time() - t0)
