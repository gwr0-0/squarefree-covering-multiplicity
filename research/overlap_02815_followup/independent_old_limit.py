#!/usr/bin/env python3
"""Independent, redundant two-dimensional check for the OLD_LIMIT gaps.

The author's old_limit.py subdivides the interval of t=Bc in [.275,1];
its one-dimensional bounds there are valid.  This script makes no claim of
repair: it independently subdivides c in [i/1000,(i+1)/1000] and
t in [j/1000,(j+1)/1000], using conservative box bounds and Fraction.
It is a comparison of the limiting symmetric construction only; it does
not create an actual graph/system.
"""
from fractions import Fraction as F

CL0 = F(11, 40)  # .275
STEP = F(1, 1000)
minE = (F(10), None)
minD = (F(10), None)
boxes = skipped = 0
for i in range(275, 1000):
    cl, cu = i * STEP, (i + 1) * STEP
    for j in range(0, 1000):
        tl, tu = j * STEP, (j + 1) * STEP
        if tu <= cl:
            skipped += 1
            continue
        boxes += 1
        # s=t(1-t)/c.  Concavity in t gives a lower bound at endpoints;
        # the simple monotone product bound gives a valid upper bound.
        s_ub = tu * (1 - tl) / cl
        s_lb = min(tl * (1 - tl), tu * (1 - tu)) / cu
        h_lb = 1 - s_ub
        assert h_lb > 0
        eta_lb = cl * h_lb / tu
        d0_ub = max(F(0), tu / 2 - eta_lb)
        E_lb = eta_lb - (1 - tl) * d0_ub * d0_ub
        # D=h+A r^2-L r, r in [0,1].
        A_lb = 1 - tu + tl * s_lb / 2
        L_ub = tu * (1 + 3 * s_ub) / 4
        if A_lb > 0:
            if L_ub <= 2 * A_lb:
                loss = L_ub * L_ub / (4 * A_lb)
            else:
                loss = L_ub - A_lb
        else:
            # A r^2 >= 0 and L r <= L on [0,1].
            loss = L_ub
        D_lb = h_lb - loss
        if E_lb < minE[0]:
            minE = (E_lb, (i, j, cl, cu, tl, tu))
        if D_lb < minD[0]:
            minD = (D_lb, (i, j, cl, cu, tl, tu))

print('boxes checked', boxes, 'skipped below diagonal', skipped)
print('min E lower bound', minE[0], float(minE[0]), minE[1])
print('min D lower bound', minD[0], float(minD[0]), minD[1])
assert minE[0] > F(1, 50)
assert minD[0] > F(1, 250)
print('INDEPENDENT 2D OLD-LIMIT REDUNDANT CHECK PASS')
