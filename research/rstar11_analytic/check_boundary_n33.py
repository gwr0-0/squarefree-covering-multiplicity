#!/usr/bin/env python3
"""Exact boundary check: the uniform weighted-prefix test at n=33.

At n=33 with the listed schedule, exactly six degree pairs have a negative
worst-case gap; they are all common coordinate permutations of one type
(all xy boxes on one x-value, all xz boxes on another).  This documents that
the uniform-weight test stops at n=32.
"""
from fractions import Fraction
from itertools import product
from coefficients_gen import coeffs_from_tail

r = 5
QP = (6, 8, 12)
Q = (14, 18, 24, 26, 32, 36, 38, 42, 48, 54, 56, 62, 66, 68, 74, 78, 84, 92,
     96, 98, 102, 104, 108, 122, 126, 132, 134, 144, 146, 152)
K = (0, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3,
     4, 4, 4, 4, 4, 4, 4, 4)
assert len(Q) == len(K) == 30
D, H, A, B, C = coeffs_from_tail(r, Q, K)
Hs, As, Bs, Cs = H * D, A * D, B * D, C * D
q1, q2, q3 = QP
G = q1 * q2 * q3
pairvol = r * (q1 + q2 + q3)
Lmax = q1 + q2 + q3
Emax = sum(QP) - 1
comps = [u for u in product(range(r + 1), repeat=3) if sum(u) == r]

def gap(rr, ss, e):
    e0 = sum(a * b for a, b in zip(rr, ss))
    assert e >= e0
    t = min(q3 * a + q2 * b - a * b for a, b in zip(rr, ss))
    W = G - pairvol + e - r
    P = q2 * q3 - r - max(0, t - e) + (q1 * q3 - r) + (q1 * q2 - r)
    return ((D - Hs) * W - As * P - (As + Bs) * (Lmax + 1) - Bs * Emax - 4 * Cs)

neg = []
worst = None
for rr in comps:
    for ss in comps:
        e0 = sum(a * b for a, b in zip(rr, ss))
        t = min(q3 * a + q2 * b - a * b for a, b in zip(rr, ss))
        w = gap(rr, ss, e0)
        for e in range(e0 + 1, pairvol + 1):
            w = min(w, gap(rr, ss, e))
        if worst is None or w < worst[0]:
            worst = (w, rr, ss, e0, t)
        if w < 0:
            neg.append((rr, ss, e0, t, w))
print('number of negative degree pairs:', len(neg))
for x in neg:
    print(x[0], x[1], 'e0=', x[2], 't=', x[3], 'gap/D=', float(x[4] / D))
print('minimum gap =', worst[0], 'gap/D =', float(worst[0] / D))
print('minimiser:', worst[1:])
assert len(neg) == 6
assert len({(x[0], x[1]) for x in neg}) == 6
for x in neg:
    assert float(x[4] / D) < 0
print('PASS boundary: uniform weighted-prefix test fails at n=33 on 6 degree pairs')
