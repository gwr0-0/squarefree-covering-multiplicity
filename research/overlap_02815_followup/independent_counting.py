#!/usr/bin/env python3
"""Independent exact verifier/certificate for the theorem-2 interval bound.

Only the choice of rational candidates (B,M) uses binary floating point.
Every inequality deciding acceptance, every parameter reconstruction, every
polynomial sign test, every ceiling and every sum is done with Fraction.
No module from the author package is imported.

Usage:
  python3 -B independent_counting.py --generate
  python3 -B independent_counting.py --verify independent_certificate.json
"""
import argparse
import json
import math
from fractions import Fraction as Q

C_ROWS = [
    (Q(272, 1000), Q(827, 1000), "272"),
    (Q(280, 1000), Q(818, 1000), "280"),
    (Q(563, 2000), Q(816, 1000), "563_2000"),
]
N = 4096
SCALE_INT = 10**14
SCALE_D = 10**16


def ceil_units(q, scale):
    return -((-q.numerator * scale) // q.denominator)


def floor_units(q, scale):
    return (q.numerator * scale) // q.denominator


def float_params(w, t, B, factor=1.0):
    """Propose M from the scalar equalities; floating point only."""
    a = 1.0 - B * w
    y = B * B * w / 2.0
    h = (1.0 - B * (1.0 - t)) / y + 1.0 + a / 2.0
    z = math.sqrt(max(0.0, h * h - 2.0 * a))
    if z <= 0.0:
        return None
    M = factor * 3.0 * a / (z * (h + z))
    D = math.sqrt(max(0.0, 2.0 * a * M * (3.0 + M)))
    k = D - M * (1.0 + a / 2.0)
    s = (D - M * a) * B * w / a
    d = D * (B * w / a) ** 2 / 2.0
    return M, k, s, d


def float_gate(w, t, B, factor=1.0):
    p = float_params(w, t, B, factor)
    if p is None:
        return False
    M, k, s, d = p
    y = B * B * w / 2.0
    h = (B - 1.0) - ((1.0 - B) + B * t) * M
    q0 = (2.0 - k) * k
    q1 = 2.0 * (1.0 - k) * s + 3.0 * w
    q2 = -2.0 * (1.0 - k) * d - s * s
    q3 = 2.0 * s * d
    q4 = -d * d
    p0 = h * k - y * q0
    p1 = h * s - y * (q1 - q0)
    p2 = -h * d - y * (q2 - q1)
    p3 = y * (q2 - q3)
    p4 = y * (q3 - q4)
    p5 = y * q4
    V = p2 + min(0.0, p3) / 2.0 + min(0.0, p4) / 4.0 + min(0.0, p5) / 8.0
    return p0 >= 0.0 and V >= 0.0 and (p1 >= 0.0 or 4.0 * p0 * V >= p1 * p1)


def propose(c, t, previous_best=2.0):
    """Find a rational candidate by floating search; acceptance is separate."""
    w = float(c) * t * t
    best = previous_best
    # A few fixed multiplicative shifts avoid relying on one branch of the
    # algebraic description of M.  They only propose points.
    factors = ([1.0, 1.04, 1.08, 1.12, 1.16, 1.20, 1.25, 1.30, 1.40]
               if t >= 0.80 else [1.0])
    selected_factor = None
    for fac in factors:
        lo, hi = 1.0, min(best, 1.0 + t)
        if not (lo < hi):
            continue
        for _ in range(45):
            mid = (lo + hi) / 2.0
            if float_gate(w, t, mid, fac):
                hi = mid
            else:
                lo = mid
        if hi < best and float_gate(w, t, hi, fac):
            best = hi
            selected_factor = fac
    if best + 1e-8 >= 2.0 or selected_factor is None:
        return Q(2), Q(0)
    # Round B slightly upward in the float proposal, then decide exactly.
    B = Q(math.floor((best + 1e-10) * 10**12), 10**12)
    p = float_params(w, t, float(B), selected_factor)
    if p is None:
        return B, Q(0)
    M = Q(round(p[0] * SCALE_D), SCALE_D)
    return B, M


def exact_coefficients(w, t, B, M):
    a0 = 1 - B * w
    assert 1 < B < 2 and M > 0 and 0 < a0 < 1 and 0 < t <= 1
    rad = 2 * a0 * M * (3 + M)
    D = Q(math.isqrt(int(rad * 10**32)), 10**16)
    assert D * D <= rad
    k0 = D - M * (1 + a0 / 2)
    s = (D - M * a0) * B * w / a0
    d = D * (B * w / a0) ** 2 / 2
    assert 0 < k0 < 1
    assert 0 < d < 2 * s
    assert k0 + s / 2 < 1
    assert B * w / a0 < 2
    # The exact positivity of k and 1-k on [0,1/2] follows from the three
    # checks above and concavity/convexity; nevertheless check both endpoints.
    def K(x):
        return k0 + s * x - d * x * x
    assert K(Q(0)) > 0 and K(Q(1, 2)) > 0
    assert 1 - K(Q(0)) > 0 and 1 - K(Q(1, 2)) > 0
    # A degree-two polynomial identity; checking three points certifies it.
    for x in (Q(0), Q(1, 2), Q(1)):
        v_now = 2 * B * w * x / a0
        a_now = a0 + 2 * B * w * x
        lhs_now = K(x) + M * (1 + a_now / 2)
        rhs_now = D * (1 + v_now / 2 - v_now * v_now / 8)
        assert lhs_now == rhs_now

    # Exact polynomial P(X)=h K - y(1-X)[(2-K)K+3 w X].
    y = B * B * w / 2
    h = (B - 1) - ((1 - B) + B * t) * M
    q = []  # coefficients are rebuilt below by polynomial multiplication
    kp = [k0, s, -d]
    # Construct P coefficients by explicit polynomial multiplication, rather
    # than reusing the coefficient formulas, as a second algebraic path.
    def pmul(p, q):
        out = [Q(0)] * (len(p) + len(q) - 1)
        for i, u in enumerate(p):
            for j, v in enumerate(q):
                out[i + j] += u * v
        return out
    def padd(p, q):
        n = max(len(p), len(q))
        return [(p[i] if i < len(p) else Q(0)) + (q[i] if i < len(q) else Q(0)) for i in range(n)]
    cur = padd([2 * x for x in kp], [-x for x in pmul(kp, kp)])
    cur = padd(cur, [Q(0), 3 * w])  # (2-K)K + 3wX
    Pcoef = padd([h * x for x in kp], [-y * x for x in pmul([1, -1], cur)])
    Pcoef += [Q(0)] * (6 - len(Pcoef))
    assert Pcoef[3] < 0 and Pcoef[4] > 0 and Pcoef[5] < 0
    V = Pcoef[2] + Pcoef[3] / 2 + Pcoef[4] * 0 / 4 + Pcoef[5] / 8
    # p4 is positive so min(0,p4)=0; keep the formula explicit.
    assert V == Pcoef[2] + min(Q(0), Pcoef[3]) / 2 + min(Q(0), Pcoef[4]) / 4 + min(Q(0), Pcoef[5]) / 8
    assert Pcoef[0] >= 0 and V >= 0 and (Pcoef[1] >= 0 or 4 * Pcoef[0] * V >= Pcoef[1] ** 2)
    return B, M, k0, s, d, Pcoef, V


def verify_row(c, base, records, expected_len):
    assert len(records) == expected_len
    total_units = 0
    seen = set()
    for rec in records:
        j, bn, bd, mn, md = rec
        assert isinstance(j, int) and 2 <= j <= N
        assert j not in seen
        seen.add(j)
        B = Q(bn, bd)
        M = Q(mn, md)
        t = Q(j, N)
        left = Q(j - 1, N)
        w = c * t * t
        exact_coefficients(w, t, B, M)
        inc = (B - 1) * (t - left) * (1 / left + 1 / t) / 2
        total_units += ceil_units(inc, SCALE_INT)
    assert len(seen) == expected_len and min(seen) == 2 and max(seen) == N
    first = c / (N * N - 2 * c)
    loss = first + Q(total_units, SCALE_INT)
    ylog = (1 - base) / (1 + base)
    log_lower = 2 * sum(ylog ** (2 * k + 1) / (2 * k + 1) for k in range(5))
    assert loss < log_lower, (loss, log_lower, float(loss), float(log_lower), total_units)
    return loss, log_lower, total_units


def generate(path):
    cert = {"N": N, "scale_integral": SCALE_INT, "rows": {}}
    for c, base, key in C_ROWS:
        records = []
        # Descending order is irrelevant mathematically; it also lets a
        # segment reuse a nearby B only as a numerical upper bracket.
        for j in range(N, 1, -1):
            t = j / N
            B, M = propose(c, t)
            records.append([j, B.numerator, B.denominator, M.numerator, M.denominator])
        # Verify in increasing j order.
        records.sort()
        loss, lower, units = verify_row(c, base, records, N - 1)
        cert["rows"][key] = {"c": [c.numerator, c.denominator],
                             "base": [base.numerator, base.denominator],
                             "records": records,
                             "total_units": units}
        print(key, 'loss=', loss, float(loss), 'lower=', float(lower), 'units=', units)
    with open(path, 'w') as f:
        json.dump(cert, f, separators=(',', ':'))
    print('wrote', path)


def verify(path):
    with open(path) as f:
        cert = json.load(f)
    assert cert["N"] == N and cert["scale_integral"] == SCALE_INT
    for c, base, key in C_ROWS:
        row = cert["rows"][key]
        assert row["c"] == [c.numerator, c.denominator]
        assert row["base"] == [base.numerator, base.denominator]
        loss, lower, units = verify_row(c, base, row["records"], N - 1)
        assert units == row["total_units"]
        print(key, 'loss=', float(loss), 'lower=', float(lower), 'PASS')
    print('INDEPENDENT COUNTING CERTIFICATE PASS')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--generate', action='store_true')
    ap.add_argument('--verify', metavar='PATH')
    args = ap.parse_args()
    if args.verify:
        verify(args.verify)
    else:
        generate('.work/overlap_02815_referee/independent_certificate.json')
