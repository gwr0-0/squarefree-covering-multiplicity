"""Lightweight kink snapping / coordinate descent (no scipy import)."""
import numpy as np
from distort4 import evaluate

def kink_options(q):
    opts = []
    for qi in q:
        o = [1.0]
        k = 1
        while True:
            den = qi - 4.0 * (2.0 ** k - 1.0)
            if den >= 1.0:
                o.append(qi / den)
            else:
                break
            k += 1
        o.append(qi)
        opts.append(np.array(sorted(set(o))))
    return opts

def snap(c, q, opts=None, kmax=None):
    n = len(q)
    if opts is None:
        opts = kink_options(q)
    c = np.array(c, float)
    for j in range(n):
        i = np.argmin(np.abs(np.log(c[j] / opts[j])))
        c[j] = opts[j][i]
    U = evaluate(c, q, kmax=kmax)
    improved = True
    while improved:
        improved = False
        for j in range(n):
            vals = []
            for o in opts[j]:
                cc = c.copy(); cc[j] = o
                vals.append(evaluate(cc, q, kmax=kmax))
            vals = np.array(vals)
            i = int(np.argmin(vals))
            if vals[i] < U - 1e-13:
                U = float(vals[i]); c[j] = opts[j][i]; improved = True
    return U, c
