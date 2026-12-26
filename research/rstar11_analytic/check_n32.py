#!/usr/bin/env python3
"""Exact uniform-weight weighted-prefix obstruction at p=11, r=5, n=32.

Only the finite arithmetic is checked here.  The derivation is in PROOF.md.
"""
from fractions import Fraction
from itertools import product
from math import prod

r = 5
# free prefix coordinates x,y,z: q = p-r for p=11,13,17
QP = (6, 8, 12)
# primes p_4..p_32 starting at 19; q_j = p_j - 5
Q = (14, 18, 24, 26, 32, 36, 38, 42, 48, 54, 56, 62, 66, 68, 74, 78, 84,
     92, 96, 98, 102, 104, 108, 122, 126, 132, 134, 144, 146)
# t_j = 2**k_j schedule for the 29 tail coordinates
K = (0, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3,
     4, 4, 4, 4, 4, 4, 4)
assert len(Q) == len(K) == 29
D0 = [q - r * ((1 << k) - 1) for q, k in zip(Q, K)]
assert all(x > 0 for x in D0)
D = prod(D0)

def distribution(ps):
    dist = [Fraction(1)]
    for p in ps:
        new = [Fraction(0)] * (len(dist) + 1)
        for s, v in enumerate(dist):
            new[s] += v * (1 - p)
            new[s + 1] += v * p
        dist = new
    return dist

def coefficients():
    H = A = B = C = Fraction(0)
    ps = []
    for j, (q, k, d) in enumerate(zip(Q, K, D0)):
        t = 1 << k
        dist = distribution(ps)
        for s, pr in enumerate(dist):
            m = 1 << s
            # scaled by D: factor = r * D * pr / d
            factor = Fraction(r * D, d) * pr
            if m > t:
                H += factor * (m - t)
            if m >= t:
                A += factor * m
            if 2 * m == t:
                B += factor * m
            if 4 * m == t:
                C += factor * m
            # 8m=t: charge is r*m*(F-7)_+, zero because F<=7
        ps.append(Fraction(1, d))
    return H, A, B, C

H, A, B, C = coefficients()
assert H.denominator == A.denominator == B.denominator == C.denominator == 1
print("D =", D)
print("H,A,B,C =", H, A, B, C)
assert D > H and H > 0

# combinations (r_x,r_y,r_z), sum r; r_i = # xy-boxes fixing x=i
comps = [u for u in product(range(r + 1), repeat=3) if sum(u) == r]
assert len(comps) == 21
q1, q2, q3 = QP
G = q1 * q2 * q3
pairvol = r * (q1 + q2 + q3)
Lmax = q1 + q2 + q3
Emax = sum(QP) - 1            # max_v sum_u (s_v(u)-1)_+ for w<=1
assert (G, pairvol, Lmax, Emax) == (576, 130, 26, 25)

worst = None
neg = 0
for rr in comps:
    for ss in comps:
        e0 = sum(a * b for a, b in zip(rr, ss))
        t = min(q3 * a + q2 * b - a * b for a, b in zip(rr, ss))
        for e in range(e0, pairvol + 1):
            W = G - pairvol + e - r                 # remove r xyz points
            Px = q2 * q3 - r - max(0, t - e)
            P = Px + (q1 * q3 - r) + (q1 * q2 - r)
            gap = ((D - H) * W - A * P - (A + B) * (Lmax + 1)
                   - B * Emax - 4 * C)
            if gap <= 0:
                neg += 1
                print("NEGATIVE", rr, ss, e, gap)
            if worst is None or gap < worst[0]:
                worst = (gap, rr, ss, e, e0, t)
print("degree pairs =", len(comps) ** 2, " e values per pair up to", pairvol + 1)
print("negative gaps =", neg)
print("minimum gap =", worst[0])
print("minimum gap / D =", worst[0] / D)
print("minimizer (rr,ss,e,e0,t) =", worst[1:])
assert neg == 0 and worst[0] > 0
print("PASS r=5 p=11 n=32 uniform weighted prefix")
