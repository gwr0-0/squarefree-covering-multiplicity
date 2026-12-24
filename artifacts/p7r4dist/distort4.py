"""Adaptive distortion functional for p1=7, r=4.

q_i = p_i - 4, p_i = i-th prime starting at 7  (q = 3,7,9,13,15,19,...).
At most 4 boxes per direction, no singleton directions:

  U_n^{(4)}(c) = sum_{j=1}^n c_j E[ (4(2^{K_{j-1}}-1)/q_j - delta_j)_+ ],
  delta_j = 1 - 1/c_j,  B_i ~ Bern(c_i/q_i) independent,
  1 <= c_i <= q_i.

If U_n(c) < 1 for some c, no 4-admissible cover exists (scalar comparison).
"""
import numpy as np

def sieve(limit):
    bs = np.ones(limit + 1, bool)
    bs[:2] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = False
    return np.nonzero(bs)[0]

_qcache = {}
def qseq(n, start=7):
    if n in _qcache:
        return _qcache[n]
    limit = max(100, int(n * (np.log(n + 100) + np.log(np.log(n + 100)) + 3)) + 1000)
    while True:
        ps = sieve(limit)
        idx = np.searchsorted(ps, start)
        qq = ps[idx:idx + n]
        if len(qq) == n:
            break
        limit *= 2
    q = qq.astype(float) - 4.0
    _qcache[n] = q
    return q

def _kmax(c, q, n):
    p = c / q
    mu = np.sum(p)
    var = np.sum(p * (1 - p))
    if n <= 300:
        return n
    return int(min(n, np.ceil(mu + 12 * np.sqrt(var) + 60)))

def evaluate(c, q, kmax=None, return_terms=False):
    c = np.asarray(c, float)
    q = np.asarray(q, float)
    n = len(q)
    if kmax is None:
        kmax = _kmax(c, q, n)
    K = kmax + 2
    P = np.zeros(K)
    P[0] = 1.0
    k = np.arange(K, dtype=float)
    terms = np.empty(n)
    U = 0.0
    for j in range(n):
        p = c[j] / q[j]
        a = 4.0 / q[j]
        d = 1.0 - 1.0 / c[j]
        val = a * (2.0 ** k - 1.0) - d
        pos = np.maximum(val, 0.0)
        terms[j] = c[j] * float(P @ pos)
        U += terms[j]
        if j < n - 1:
            newP = np.zeros(K)
            newP += P * (1 - p)
            newP[1:] += P[:-1] * p
            P = newP
    if return_terms:
        return U, terms, P
    return U

def value_and_grad(c, q, kmax=None, return_terms=False):
    c = np.asarray(c, float)
    q = np.asarray(q, float)
    n = len(q)
    if kmax is None:
        kmax = _kmax(c, q, n)
    K = kmax + 2
    k = np.arange(K, dtype=float)
    Ps = np.zeros((n + 1, K))
    Ps[0, 0] = 1.0
    terms = np.empty(n)
    tails = np.empty(n)
    for j in range(n):
        P = Ps[j]
        p = c[j] / q[j]
        a = 4.0 / q[j]
        d = 1.0 - 1.0 / c[j]
        val = a * (2.0 ** k - 1.0) - d
        pos = np.maximum(val, 0.0)
        terms[j] = c[j] * float(P @ pos)
        tails[j] = float(P @ (val > 0.0))
        if j < n - 1:
            newP = P * (1 - p)
            newP[1:] += P[:-1] * p
            Ps[j + 1] = newP
    G = np.zeros(K)
    g = np.empty(n)
    for j in range(n - 1, -1, -1):
        P = Ps[j]
        p = c[j] / q[j]
        a = 4.0 / q[j]
        d = 1.0 - 1.0 / c[j]
        val = a * (2.0 ** k - 1.0) - d
        pos = np.maximum(val, 0.0)
        # direct derivative wrt c_j (P_j held fixed)
        direct = terms[j] / c[j] - tails[j] / c[j]
        # G is dU/dPs[j+1] (future stages only); Jacobian of Ps[j+1] wrt p_j
        diff = np.empty(K)
        diff[0] = -P[0]
        diff[1:] = P[:-1] - P[1:]
        jac = float(G @ diff) / q[j]
        g[j] = direct + jac
        # backprop future gradient through step j, then add term j's
        # dependence on Ps[j]:  dU_j/dPs[j] = c_j * pos
        Gnew = G * (1 - p)
        Gnew[:-1] += G[1:] * p
        G = Gnew + c[j] * pos
    U = float(np.sum(terms))
    if return_terms:
        return U, g, terms
    return U, g

if __name__ == "__main__":
    import sys
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    q = qseq(n)
    print("q", q)
    # brute-force exact check for small n
    if n <= 16:
        rng = np.random.default_rng(1)
        c = 1 + 0.5 * rng.random(n) * np.minimum(q - 1, 2)
        U, g = value_and_grad(c, q, kmax=n)
        # exact enumeration
        Uex = 0.0
        for mask in range(1 << n):
            prob = 1.0
            seq = []
            for i in range(n):
                b = (mask >> i) & 1
                p = c[i] / q[i]
                prob *= p if b else (1 - p)
                seq.append(b)
            K = 0
            for j in range(n):
                d = 1 - 1 / c[j]
                val = 4 * (2 ** K - 1) / q[j] - d
                if val > 0:
                    Uex += prob * c[j] * val
                K += seq[j]
        print("U DP", U, "exact", Uex, "diff", U - Uex)
        # finite difference gradient
        eps = 1e-6
        for i in [0, 1, 2, n // 2, n - 1]:
            cp = c.copy(); cp[i] += eps
            cm = c.copy(); cm[i] -= eps
            fd = (evaluate(cp, q, kmax=n) - evaluate(cm, q, kmax=n)) / (2 * eps)
            print("grad", i, g[i], fd, abs(g[i] - fd))
    else:
        c = np.ones(n)
        print("U(c=1)", evaluate(c, q))
