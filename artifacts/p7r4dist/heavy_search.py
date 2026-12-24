"""Heavy multistart L-BFGS-B + kink snapping for U_n^{(4)}."""
import sys, time, json
import numpy as np
from scipy.optimize import minimize
from distort4 import qseq, evaluate, value_and_grad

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
    """Coordinate-wise snap to nearest kink option, then coordinate descent over options."""
    n = len(q)
    if opts is None:
        opts = kink_options(q)
    c = np.array(c, float)
    # snap each coordinate to option minimizing |log(c/o)|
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

def worker(args):
    n, c0 = args
    q = qseq(n)
    kmax = n if n <= 300 else None
    try:
        res = minimize(lambda c: value_and_grad(c, q, kmax=kmax), c0, jac=True,
                       method='L-BFGS-B', bounds=[(1.0, qi) for qi in q],
                       options=dict(maxiter=3000, ftol=1e-15, gtol=1e-12, maxls=80))
        return float(res.fun), res.x
    except Exception as e:
        return float('inf'), None

if __name__ == "__main__":
    from multiprocessing import Pool
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    nstarts = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    q = qseq(n)
    rng = np.random.default_rng(seed)
    starts = []
    # random starts: log-uniform between 1 and min(q, 10), plus near kink schedules
    for _ in range(nstarts):
        hi = np.minimum(q, rng.choice([2.0, 3.0, 5.0, 10.0]))
        c0 = np.exp(rng.random(n) * np.log(hi))
        starts.append((n, c0))
    t = time.time()
    with Pool(8) as pool:
        results = pool.map(worker, starts)
    results = [r for r in results if r[1] is not None]
    results.sort(key=lambda x: x[0])
    bestU, bestc = results[0]
    opts = kink_options(q)
    snapped = []
    for U, c in results[:20]:
        Us, cs = snap(c, q, opts, kmax=n if n <= 300 else None)
        snapped.append((Us, cs))
    snapped.sort(key=lambda x: x[0])
    print("n", n, "nstarts", nstarts, "time", time.time() - t)
    print("best continuous", repr(bestU))
    print("best snapped", repr(snapped[0][0]), "c", snapped[0][1])
    print("top continuous:", [round(r[0], 8) for r in results[:20]])
    print("top snapped:", [round(r[0], 8) for r in snapped[:10]])
    np.save(f"c_heavy_n{n}.npy", snapped[0][1])
