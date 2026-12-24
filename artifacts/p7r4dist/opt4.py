"""L-BFGS-B multistart optimization of U_n^{(4)} for p1=7."""
import sys, time, json
import numpy as np
from scipy.optimize import minimize
from distort4 import qseq, evaluate, value_and_grad

def optimize(n, starts=20, seed=0, extra=None, verbose=False):
    q = qseq(n)
    rng = np.random.default_rng(seed)
    best = (np.inf, None)
    inits = []
    # deterministic inits
    inits.append(np.ones(n))
    for scale in [1.1, 1.2, 1.3, 1.4, 1.5, 1.7]:
        inits.append(np.minimum(q, scale * np.ones(n)))
    # structured kink inits: c_i = q_i/(q_i - 4(2^k - 1)) for q_i >= 4(2^k-1)+1
    for C in [8.0, 9.0, 10.0, 12.0, 14.0, 16.0, 20.0, 24.0]:
        k = np.maximum(0, np.floor(np.log2(q / C))).astype(int)
        den = q - 4.0 * (2.0 ** k - 1.0)
        c = np.where(den >= 1.0, q / np.maximum(den, 1.0), 1.0)
        c = np.clip(c, 1.0, q)
        inits.append(c)
    while len(inits) < starts:
        inits.append(1.0 + rng.random(n) * np.minimum(q - 1, rng.uniform(0.1, 1.2)))
    if extra is not None:
        inits = list(extra) + inits
    for s, c0 in enumerate(inits):
        c0 = np.clip(np.asarray(c0, float), 1.0, q)
        res = minimize(lambda c: value_and_grad(c, q), c0, jac=True,
                       method='L-BFGS-B', bounds=[(1.0, qi) for qi in q],
                       options=dict(maxiter=2000, ftol=1e-15, gtol=1e-12, maxls=50))
        if verbose:
            print(f"  start {s}: U={res.fun:.12f} nit={res.nit} ok={res.success}", flush=True)
        if res.fun < best[0]:
            best = (float(res.fun), res.x.copy())
    return best, q

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    starts = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    t = time.time()
    (U, c), q = optimize(n, starts=starts, seed=12345, verbose=True)
    print("n", n, "best U", repr(U), "time", time.time() - t)
    np.save(f"c_best_n{n}.npy", c)
    # list coordinates near kink
    print("c:", np.array2string(c, precision=6, max_line_width=200))
