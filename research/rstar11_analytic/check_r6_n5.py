#!/usr/bin/env python3
"""Exact weighted-prefix obstruction: no 6-admissible cover at p=11, n=5."""
from fractions import Fraction
from itertools import product
from coefficients_gen import coeffs_from_tail

r = 6
QP = (5, 7, 11)          # p-r for p=11,13,17
QT = (13, 17)            # p-r for p=19,23
KT = (1, 1)
D, H, A, B, C = coeffs_from_tail(r, QT, KT)
Hs, As, Bs, Cs = H * D, A * D, B * D, C * D
q1, q2, q3 = QP
G = q1 * q2 * q3
pairvol = r * (q1 + q2 + q3)
L = q1 + q2 + q3
Emax = L - 1
comps = [u for u in product(range(r + 1), repeat=3) if sum(u) == r]
mn = None; neg = 0
for rr in comps:
    for ss in comps:
        e0 = sum(a * b for a, b in zip(rr, ss))
        t = min(q3 * a + q2 * b - a * b for a, b in zip(rr, ss))
        for e in range(e0, pairvol + 1):
            W = G - pairvol + e - r
            P = q2 * q3 - r - max(0, t - e) + q1 * q3 - r + q1 * q2 - r
            gap = ((D - Hs) * W - As * P - (As + Bs) * (L + 1)
                   - Bs * Emax - 4 * Cs)
            neg += gap <= 0
            if mn is None or gap < mn[0]:
                mn = (gap, rr, ss, e, e0, t)
print('D =', D)
print('H,A,B,C =', H, A, B, C)
print('degree pairs =', len(comps) ** 2)
print('negative gaps =', neg)
print('min gap =', mn[0], ' min gap/D =', float(mn[0] / D))
print('argmin (rr,ss,e,e0,t) =', mn[1:])
assert neg == 0 and mn[0] > 0
print('PASS r=6 p=11 n=5')
