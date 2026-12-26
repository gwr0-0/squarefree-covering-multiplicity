#!/usr/bin/env python3
"""Exact LIMIT-style barrier at p=11, r=5, n=90.

Verifies the rational backward-induction value V_4(0) > 1 using only
Fraction arithmetic on the explicitly listed tail alphabets.
"""
from fractions import Fraction
import sys

r = 5
QP = (6, 8, 12)
NCOEF = (385, 167, 23, 1)      # coefficients of (5+s)(7+s)(11+s); sum 576
G = 576

Q90 = (14, 18, 24, 26, 32, 36, 38, 42, 48, 54, 56, 62, 66, 68, 74, 78, 84,
       92, 96, 98, 102, 104, 108, 122, 126, 132, 134, 144, 146, 152, 158, 162,
       168, 174, 176, 186, 188, 192, 194, 206, 218, 222, 224, 228, 234, 236,
       246, 252, 258, 264, 266, 272, 276, 278, 288, 302, 306, 308, 312, 326,
       332, 342, 344, 348, 354, 362, 368, 374, 378, 384, 392, 396, 404, 414,
       416, 426, 428, 434, 438, 444, 452, 456, 458, 462, 474, 482, 486)
Q89 = Q90[:-1]

def barrier_value(qtail):
    T = len(qtail)
    V = [Fraction(0)] * (T + 1)
    for idx in range(T - 1, -1, -1):
        q = qtail[idx]
        new = [Fraction(0)] * (idx + 1)
        for s in range(idx + 1):
            z = [r * ((1 << (s + i)) - 1) for i in range(4)]
            cand = {0, q - 1}
            for zz in z:
                if 0 <= zz <= q - 1:
                    cand.add(zz)
            best = None
            for t in cand:
                num = sum(NCOEF[i] * max(0, z[i] - t) for i in range(4))
                v = V[s] + (V[s + 1] - V[s] + Fraction(num, G)) / (q - t)
                if best is None or v < best:
                    best = v
            new[s] = best
        V = new
    return V[0]

if __name__ == '__main__':
    v90 = barrier_value(Q90)
    v89 = barrier_value(Q89)
    print('V_89 =', float(v89), '<1:', v89 < 1)
    print('V_90 =', float(v90), '>1:', v90 > 1)
    print('V_90 numerator digits:', len(str(v90.numerator)))
    print('V_90 =', v90)
    assert v90 > 1 and v89 < 1
    print('PASS LIMIT barrier p=11 r=5: threshold N=90')
