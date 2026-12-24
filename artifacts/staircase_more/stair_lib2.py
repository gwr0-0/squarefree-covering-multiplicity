"""Rigorous all-n scalar-distortion certificate library (general r, start prime).

All arithmetic leading to the final comparison is directed:
  * finite DP: exact integer (upward rounded) arithmetic;
  * P_N and the truncation term: Decimal ROUND_CEILING / exact Fraction;
  * analytic tail: rational interval arithmetic, logs/exps evaluated by
    high-precision Decimal and then explicitly widened (guard 10^-180).

No floating point is used in the certificate.

Conditional object: the accepted scalar comparison lemma
  cover  =>  U_n^{(r)}(c) >= 1 for every admissible c,              (SCAL)
with U_n^{(r)}(c)=sum_{j<=n} c_j E[(r(2^{K_{j-1}}-1)/q_j - delta_j)_+],
q_j=p_j-r, delta_j=1-1/c_j, B_i~Bern(c_i/q_i), K_{j-1}=B_1+...+B_{j-1}.
"""
from fractions import Fraction as F
from decimal import Decimal, localcontext
from math import isqrt, log

THETA = F(3, 2)                 # theta = 3/2
C_PI = F(125506, 100000)        # pi(x) <= C_PI x/log x  (x>=17, Rosser-Schoenfeld)
DIG = 130                       # Decimal precision for P_N
LOG_PREC = 240
GUARD = Decimal(10) ** (-180)


# ---------------------------------------------------------------- integers ---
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


def primes_from(start, n):
    """First n primes >= start (start prime)."""
    if start < 2:
        start = 2
    if n < 50:
        lim = 200
    else:
        lim = int(n * (log(n) + log(log(n)) + 3.0)) + 1000
    lim = max(lim, 2 * start + 1000)
    while True:
        ps = [p for p in sieve(lim) if p >= start][:n]
        if len(ps) == n:
            return ps
        lim = int(lim * 1.25) + 1000


# --------------------------------------------------------------- schedules ---
def k_of_q(q, H):
    """k = max(0, floor(log2(q/H))) for rational H (exact)."""
    m = (q * H.denominator) // H.numerator if H.numerator > 0 else 0
    if m < 1:
        return 0
    return m.bit_length() - 1


def schedule_rows(ps, r, H):
    """Rows (q,k,den) with c=q/den, p_i=1/den, delta=r(2^k-1)/q."""
    rows = []
    for p in ps:
        q = p - r
        assert q >= 1, (p, r)
        k = k_of_q(q, H)
        den = q - r * ((1 << k) - 1)
        assert den >= 1, (p, r, H, k, den)
        assert 1 <= q / den  # c_i >= 1
        rows.append((q, k, den))
    return rows


def cap_for(r, H):
    """C = upper bound for c_j over the whole H-schedule (H>r)."""
    assert H > r
    return H / (H - r)


# ------------------------------------------------------------- finite DP -----
def interval_U_upper(rows, r, Kmax, sbits=256):
    """Exact upward-directed integer DP.  Returns (UH,S), U_N <= UH/S.

    H[K] >= S * P(K_{j-1}=K) for K<=Kmax; p_j=1/den_j exactly.
    stage term for row j: r(2^K - 2^k)/den_j * 1_{K>k}.
    """
    S = 1 << sbits
    H = [0] * (Kmax + 1)
    H[0] = S
    UH = 0
    for (q, k, den) in rows:
        ssum = 0
        for K in range(k + 1, Kmax + 1):
            ssum += H[K] * r * ((1 << K) - (1 << k))
        UH += (ssum + den - 1) // den
        om = den - 1
        HH = [0] * (Kmax + 1)
        HH[0] = (H[0] * om + den - 1) // den
        for K in range(1, Kmax + 1):
            HH[K] = (H[K] * om + H[K - 1] + den - 1) // den
        H = HH
    return UH, S


# ---------------------------------------------------------------- P_N ---------
def sqrt2_interval(digits=110):
    s = 10 ** digits
    m = isqrt(2 * s * s)
    return F(m, s), F(m + 1, s)


def pN_upper(dens, theta=THETA, digits=DIG):
    """Directed upper bound on prod_i (1 + kappa/den_i), kappa=2^{1+theta}-1.

    For theta=3/2, kappa = 4 sqrt(2) - 1.  Decimal ROUND_CEILING throughout.
    """
    assert theta == F(3, 2)
    from decimal import Context, ROUND_CEILING
    s2lo, s2hi = sqrt2_interval(110)
    kappa_hi = 4 * s2hi - 1
    CU = Context(prec=digits, rounding=ROUND_CEILING)
    a = CU.divide(Decimal(kappa_hi.numerator), Decimal(kappa_hi.denominator))
    P = Decimal(1)
    one = Decimal(1)
    for den in dens:
        P = CU.multiply(P, CU.add(one, CU.divide(a, Decimal(den))))
    return F(P)


def truncation_upper(PN, qs, r, C, Kmax, theta=THETA):
    """Upper bound for the dropped K>Kmax stage terms of the finite prefix.

    <= P_N * 2^{-theta Kmax} * (r C) * sum_{i<=N} 1/q_i  (to Kmax).
    """
    assert (3 * Kmax) % 2 == 0
    two = F(1, 2 ** ((3 * Kmax) // 2))
    Sq = sum((F(1, q) for q in qs), F(0))
    return PN * two * r * C * Sq


# ------------------------------------------------------- rational intervals ---
class IV:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        if hi is None:
            hi = lo
        lo = F(lo)
        hi = F(hi)
        assert lo <= hi, (lo, hi)
        self.lo = lo
        self.hi = hi

    def __add__(self, o):
        o = as_iv(o)
        return IV(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __neg__(self):
        return IV(-self.hi, -self.lo)

    def __sub__(self, o):
        return self + (-as_iv(o))

    def __rsub__(self, o):
        return as_iv(o) - self

    def __mul__(self, o):
        o = as_iv(o)
        p = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return IV(min(p), max(p))

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = as_iv(o)
        assert o.lo > 0, (o.lo, o.hi)
        return self * IV(1 / o.hi, 1 / o.lo)

    def __rtruediv__(self, o):
        return as_iv(o) / self

    def __repr__(self):
        return "IV(%s,%s)" % (self.lo, self.hi)


def as_iv(x):
    return x if isinstance(x, IV) else IV(x)


def log_scalar(x):
    """Interval enclosure of ln(x) for a positive Fraction."""
    x = F(x)
    assert x > 0
    with localcontext() as ctx:
        ctx.prec = LOG_PREC
        d = Decimal(x.numerator) / Decimal(x.denominator)
        v = d.ln()
    lo = v * (Decimal(1) - GUARD) - GUARD
    hi = v * (Decimal(1) + GUARD) + GUARD
    return F(lo), F(hi)


def exp_scalar(x):
    """Interval enclosure of exp(x) for a Fraction x."""
    x = F(x)
    with localcontext() as ctx:
        ctx.prec = LOG_PREC
        d = Decimal(x.numerator) / Decimal(x.denominator)
        v = d.exp()
    lo = v * (Decimal(1) - GUARD) - GUARD
    hi = v * (Decimal(1) + GUARD) + GUARD
    return F(lo), F(hi)


def log_iv(x):
    x = as_iv(x)
    lo, _ = log_scalar(x.lo)
    _, hi = log_scalar(x.hi)
    return IV(lo, hi)


def exp_iv(x):
    x = as_iv(x)
    lo, _ = exp_scalar(x.lo)
    _, hi = exp_scalar(x.hi)
    return IV(lo, hi)


def analytic_tail_upper(r, H, P0, PN, theta=THETA):
    """Directed upper bound for sum_{j>N} stage terms.

    Schedule: c_j=q_j/(q_j-r(2^{k_j}-1)), k_j=floor log2(q_j/H);
    requires only q_j>P0-r for j>N and H>r.
    Returns (IV upper endpoint is .hi, plus component IVs in a dict).
    """
    C = cap_for(r, H)                       # c_j <= C
    assert P0 >= 286                       # Rosser-Schoenfeld range
    qN = P0 - r
    assert qN > 200                        # g decreasing on [P0,infty)
    u0 = log_iv(F(qN))
    logP0 = log_iv(F(P0))

    # delta_j = r(2^k-1)/q_j >= delta0 = r/(2H) - r/q_j  (j>N: q_j>qN)
    delta0 = r / (2 * H) - F(r, qN)
    assert delta0 > 0
    gamma = delta0 / r                       # delta_j >= r gamma

    s2lo, s2hi = sqrt2_interval(110)
    # alpha = C (2^{1+theta}-1) = C (4 sqrt2 - 1)
    alpha = IV(C * (4 * s2lo - 1), C * (4 * s2hi - 1))
    am1 = alpha - 1
    two_theta = IV(2 * s2lo, 2 * s2hi)       # 2^{theta}=2^{3/2}=2 sqrt2

    # C0 = C r 2^theta gamma^{-theta}
    lgamma = log_iv(gamma)
    C0 = IV(C * r) * two_theta * exp_iv(-theta * lgamma)

    # B0 = 1/(log P0)^2 + r/(P0-r) + r/((P0-r)*log(P0-r))
    B0 = IV(1) / logP0 / logP0 + IV(F(r, qN)) + IV(F(r, qN)) / u0
    expAB = exp_iv(alpha * B0)

    # J(k,theta) <= e^{-theta u0} u0^k / (theta (1 - k/(theta u0))), k=alpha-1
    J1 = exp_iv(-theta * u0) / (theta * (IV(1) - am1 / (theta * u0)))
    J2 = exp_iv(-(theta + 1) * u0) / ((theta + 1) * (IV(1) - am1 / ((theta + 1) * u0)))
    assert am1.lo > 0
    assert J1.lo > 0 and J2.lo > 0
    # u0^{alpha-1}/(log P0)^alpha <= 1/log P0  (0<u0<log P0)
    assert u0.hi < logP0.lo
    core = (J1 + IV(r) * J2)

    tail = C0 * IV(PN) * expAB * IV(C_PI) * (1 + theta) * core / logP0
    return tail, dict(C=C, gamma=gamma, alpha=alpha, C0=C0, B0=B0,
                      expAB=expAB, J1=J1, J2=J2, u0=u0, logP0=logP0)


# ------------------------------------------------------- complete budget -----
def certify(r, start, H, N, Kmax, sbits=256, theta=THETA, verbose=False):
    """Full directed certificate for one (r,start,H).

    Returns dict with exact Fraction upper bound components.
    """
    ps = primes_from(start, N)
    rows = schedule_rows(ps, r, H)
    qs = [row[0] for row in rows]
    dens = [row[2] for row in rows]
    C = cap_for(r, H)
    # schedule admissibility + cap
    for (q, k, den) in rows:
        assert 1 <= F(q, den) <= C
        assert C <= q

    UH, S = interval_U_upper(rows, r, Kmax, sbits)
    Uupper = F(UH, S)
    PN = pN_upper(dens, theta)
    trunc = truncation_upper(PN, qs, r, C, Kmax, theta)
    tail_iv, comp = analytic_tail_upper(r, H, ps[-1], PN, theta)
    tail_upper = tail_iv.hi
    total = Uupper + trunc + tail_upper
    out = dict(r=r, start=start, N=N, Kmax=Kmax, H=H,
               P0=ps[-1], Uupper=Uupper, PN=PN, trunc=trunc,
               tail_upper=tail_upper, total=total, tail_iv=tail_iv,
               C=C, S=S, UH=UH)
    return out


# ======================= sharper tail (this audit/extension) ===============
# See REPORT.md §2:  using log t <= log P0 (t/P0)^{1/log P0},  partial
# summation in t directly, and dropping the negative Abel boundary term:
#
#   Tail <= C0 P_N exp(alpha B0') C_PI e^{-theta u0}
#             * [ (1+theta) x0^{2+theta} - (alpha/u0) x0^{1+theta} ] / (u0 (theta-beta)),
#   B0'=1/u0^2 + r/(P0-r),  x0=P0/(P0-r),  u0=log P0,  beta=alpha/u0<theta.
#
# Valid because f(t)=(t-r)^{-1-theta} t^{beta} is decreasing and the boundary
# term -pi(P0) f(P0) <= 0.  No other change to the tail derivation.

def sqrt_interval(x, digits=110):
    """Rational interval enclosing sqrt(x) for a positive Fraction x."""
    s = 10 ** digits
    m = isqrt((x.numerator * s * s) // x.denominator)
    return F(m, s), F(m + 1, s)


def analytic_tail2_upper(r, H, P0, PN, theta=THETA):
    """Sharper directed upper bound for sum_{j>N} stage terms."""
    C = cap_for(r, H)
    assert P0 >= 286
    qN = P0 - r
    u0 = log_iv(F(P0))                      # u0 = log P0
    delta0 = r / (2 * H) - F(r, qN)
    assert delta0 > 0
    gamma = delta0 / r
    assert H <= qN                          # k_j >= 1 for all j > N

    s2lo, s2hi = sqrt2_interval(110)
    alpha = IV(C * (4 * s2lo - 1), C * (4 * s2hi - 1))
    two_theta = IV(2 * s2lo, 2 * s2hi)      # 2^{theta}=2 sqrt 2
    C0 = IV(C * r) * two_theta * exp_iv(-theta * log_iv(gamma))

    # B0' = 1/(log P0)^2 + r/(P0-r)
    B0 = IV(1) / u0 / u0 + IV(F(r, qN))
    expAB = exp_iv(alpha * B0)

    x0 = F(P0, qN)
    sx = sqrt_interval(x0)
    sq = IV(sx[0], sx[1])
    rho = IV(x0) * sq                       # x0^{1+theta}
    rhop = IV(x0 * x0) * sq                 # x0^{2+theta}
    beta = alpha / u0
    assert beta.hi < theta                  # needed for the integral's convergence
    bracket = (1 + theta) * rhop - beta * rho
    assert bracket.lo > 0

    tail_iv = (C0 * IV(PN) * expAB * IV(C_PI) * exp_iv(-theta * u0)
               * bracket / u0 / (theta - beta))
    return tail_iv, dict(C=C, gamma=gamma, alpha=alpha, C0=C0, B0=B0,
                         expAB=expAB, rho=rho, rhop=rhop, beta=beta,
                         bracket=bracket, u0=u0)


def certify2(r, start, H, N, Kmax, sbits=256, theta=THETA):
    """As certify(), but with the sharper directed tail analytic_tail2_upper."""
    ps = primes_from(start, N)
    rows = schedule_rows(ps, r, H)
    qs = [row[0] for row in rows]
    dens = [row[2] for row in rows]
    C = cap_for(r, H)
    for (q, k, den) in rows:
        assert 1 <= F(q, den) <= C
        assert C <= q
    UH, S = interval_U_upper(rows, r, Kmax, sbits)
    Uupper = F(UH, S)
    PN = pN_upper(dens, theta)
    trunc = truncation_upper(PN, qs, r, C, Kmax, theta)
    tail_iv, comp = analytic_tail2_upper(r, H, ps[-1], PN, theta)
    tail_upper = tail_iv.hi
    total = Uupper + trunc + tail_upper
    out = dict(r=r, start=start, N=N, Kmax=Kmax, H=H,
               P0=ps[-1], Uupper=Uupper, PN=PN, trunc=trunc,
               tail_upper=tail_upper, total=total, tail_iv=tail_iv,
               C=C, S=S, UH=UH)
    return out
