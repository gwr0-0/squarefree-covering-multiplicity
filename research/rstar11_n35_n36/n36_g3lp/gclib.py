#!/usr/bin/env python3
"""Generalized exact/float kernels for the n=36 p=11,r=5 weighted-prefix
inequalities at arbitrary KSTAR schedule (Q,K) and rational kappa=p/q.

All certificate decisions use Python big integers. NumPy int64 is only used
for statistics that stay far below 2^63 for the weights in this work.

Notation follows .work/p11_obstruct7/REPORT.md and .work/p11_obstruct4:
  d_j = Q_j - 5(2^{K_j}-1), D=prod d_j, x_j=d_j-1
  A = pq(D-HS), B = q(p AS - Lam), C = p(q BS - Lam)
  F = pq(AS+BS), H = 4pq CS, Lam = threshold_num(p,q) = q F(kappa)
  Jnum = max_v (q P_v + p E_v)
"""
import json, itertools
from math import prod
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SETUP = json.load(open(HERE / 'n36_setup.json'))
NX, NY, NZ, N = 6, 8, 12, 576
I = np.repeat(np.arange(NX), NY * NZ)
J = np.tile(np.repeat(np.arange(NY), NZ), NX)
KZ = np.tile(np.arange(NZ), NX * NY)
XP, YP, ZP = I, J, KZ
COORD = np.array([(x, y, z) for x in range(NX) for y in range(NY) for z in range(NZ)])
L_Y = np.arange(96) // NZ
L_Z = np.arange(96) % NZ


def elem(vals):
    e = [1] + [0] * len(vals)
    m = 0
    for v in vals:
        m += 1
        for k in range(m, 0, -1):
            e[k] += e[k - 1] * v
    return e


def compute_constants(Q, Kvec):
    d = [q - 5 * ((1 << k) - 1) for q, k in zip(Q, Kvec)]
    D = prod(d)
    n = len(d)
    x = [z - 1 for z in d]
    suf = [1] * (n + 1)
    for j in range(n - 1, -1, -1):
        suf[j] = suf[j + 1] * d[j]
    HS = AS = BS = CS = 0
    for j in range(n):
        h = Kvec[j]
        e = elem(x[:j])
        P2 = prod(v + 2 for v in x[:j])
        loe = sum(e[j - s] for s in range(0, min(h, j + 1)))
        lo = sum(e[j - s] * (1 << s) for s in range(0, min(h, j + 1)))
        HS += 5 * suf[j + 1] * ((P2 - lo) - (1 << h) * (sum(e) - loe))
        AS += 5 * suf[j + 1] * (P2 - lo)
        if h >= 1 and 0 <= j - h + 1 <= j:
            BS += 5 * suf[j + 1] * (1 << (h - 1)) * e[j - h + 1]
        if h >= 2 and 0 <= j - h + 2 <= j:
            CS += 5 * suf[j + 1] * (1 << (h - 2)) * e[j - h + 2]
    return dict(d=d, D=D, HS=HS, AS=AS, BS=BS, CS=CS, suf=suf, x=x)


def threshold_num(p, q, Q, Kvec):
    """q*F(p/q) = sum_{j,T} min(p a_T, q b_T)."""
    d = [qq - 5 * ((1 << kk) - 1) for qq, kk in zip(Q, Kvec)]
    x = [z - 1 for z in d]
    n = len(d)
    suf = [1] * (n + 1)
    for j in range(n - 1, -1, -1):
        suf[j] = suf[j + 1] * d[j]
    F = 0
    for j in range(n):
        h = Kvec[j]
        if h == 0:
            continue
        Mj = 5 * suf[j + 1]
        for ts in range(h):
            for T in itertools.combinations(range(j), ts):
                Ts = set(T)
                e = [1]
                for i in range(j):
                    if i in Ts:
                        continue
                    xi = x[i]
                    ne = e + [0]
                    for a in range(1, len(ne)):
                        ne[a] += e[a - 1] * xi
                    e = ne
                al = sum(e[:min(j - h, len(e) - 1) + 1])
                be = e[j - h + 1] if (j - h + 1) < len(e) else 0
                F += min(p * Mj * al, q * Mj * be)
    return F


_THRESH_PAIRS = {}


def threshold_pairs(sched_or_key):
    """List of (a_T,b_T) integer-scaled coefficients for F(kappa)=sum min(kappa a,b)."""
    key = sched_or_key if isinstance(sched_or_key, str) else None
    if key is not None and key in _THRESH_PAIRS:
        return _THRESH_PAIRS[key]
    if key is None:
        s = sched_or_key
        Q, Kvec = s['Q'], s['K']
    else:
        s = get_sched(key)
        Q, Kvec = s['Q'], s['K']
    d = [qq - 5 * ((1 << kk) - 1) for qq, kk in zip(Q, Kvec)]
    x = [z - 1 for z in d]
    n = len(d)
    suf = [1] * (n + 1)
    for j in range(n - 1, -1, -1):
        suf[j] = suf[j + 1] * d[j]
    pairs = []
    for j in range(n):
        h = Kvec[j]
        if h == 0:
            continue
        Mj = 5 * suf[j + 1]
        for ts in range(h):
            for T in itertools.combinations(range(j), ts):
                Ts = set(T)
                e = [1]
                for i in range(j):
                    if i in Ts:
                        continue
                    xi = x[i]
                    ne = e + [0]
                    for a in range(1, len(ne)):
                        ne[a] += e[a - 1] * xi
                    e = ne
                al = sum(e[:min(j - h, len(e) - 1) + 1])
                be = e[j - h + 1] if (j - h + 1) < len(e) else 0
                pairs.append((Mj * al, Mj * be))
    if key is not None:
        _THRESH_PAIRS[key] = pairs
    return pairs


def threshold_fast(p, q, sched_or_key):
    pairs = threshold_pairs(sched_or_key)
    return sum(min(p * a, q * b) for a, b in pairs)


def schedule(key):
    """Build a schedule record from n36_setup.json key ('3','4','5') or (Q,K)."""
    if isinstance(key, str):
        z = SETUP[key]
        Q, Kv = z['Q'], z['K']
    else:
        Q, Kv = key
    c = compute_constants(Q, Kv)
    return dict(Q=list(Q), K=list(Kv), **c)


_SCHED_CACHE = {}


def get_sched(key='4'):
    kk = key if isinstance(key, str) else (tuple(key[0]), tuple(key[1]))
    if kk not in _SCHED_CACHE:
        _SCHED_CACHE[kk] = schedule(key)
    return _SCHED_CACHE[kk]


_CV = {}


def cv_matrix(p, q):
    key = (p, q)
    if key not in _CV:
        C = np.empty((N, N), dtype=np.int64)
        for v in range(N):
            s = ((COORD[:, 0] == COORD[v, 0]).astype(np.int64)
                 + (COORD[:, 1] == COORD[v, 1])
                 + (COORD[:, 2] == COORD[v, 2]))
            C[v] = q * s + p * np.maximum(s - 1, 0)
        _CV[key] = C
    return _CV[key]


def coeffs(p, q, sched, Lam):
    D, HS, AS, BS, CS = sched['D'], sched['HS'], sched['AS'], sched['BS'], sched['CS']
    A = p * q * (D - HS)
    B = q * (p * AS - Lam)
    C = p * (q * BS - Lam)
    F = p * q * (AS + BS)
    H = 4 * p * q * CS
    assert A > 0 and B >= 0 and C >= 0 and F > 0 and H > 0
    return A, B, C, F, H, Lam


def exact_stats(w):
    w = np.asarray(w, dtype=np.int64).reshape(NX, NY, NZ)
    W = int(w.sum())
    M = int(w.max())
    px = w.sum(axis=(1, 2))
    py = w.sum(axis=(0, 2))
    pz = w.sum(axis=(0, 1))
    lxy = w.sum(axis=2)
    lxz = w.sum(axis=1)
    lyz = w.sum(axis=0)
    Ev = lxy[:, :, None] + lxz[:, None, :] + lyz[None, :, :] - w
    Pv = px[:, None, None] + py[None, :, None] + pz[None, None, :]
    return dict(w=w, W=W, M=M, px=px, py=py, pz=pz,
                Px=int(px.max()), Py=int(py.max()), Pz=int(pz.max()),
                lxy=lxy, lxz=lxz, lyz=lyz,
                Lx=int(lyz.max()), Ly=int(lxz.max()), Lz=int(lxy.max()),
                Ev=Ev, Pv=Pv, E=int(Ev.max()),
                cl=w.sum(axis=0).reshape(96),
                flat=w.reshape(N))


def top5(vals):
    return sum(sorted(map(int, vals))[-5:])


def jnum_of(st, p, q):
    return int((q * st['Pv'] + p * st['Ev']).max())


def G_del_exact(w, p, q, Lam, sched):
    A, B, C, F, H, Lam = coeffs(p, q, sched, Lam)
    st = exact_stats(w)
    W, M = st['W'], st['M']
    Px, Py, Pz = st['Px'], st['Py'], st['Pz']
    Lx, Ly, Lz, E = st['Lx'], st['Ly'], st['Lz'], st['E']
    J = jnum_of(st, p, q)
    Qx = int((st['px'] - np.sort(st['w'].reshape(6, 96), axis=1)[:, :5].sum(axis=1)).max())
    return int(A * (W - 5 * Lx - 5 * M) - B * (Qx + Py + Pz) - C * E
               - Lam * J - F * (Lx + Ly + Lz + M) - H * M)


def G_plain_exact(w, p, q, Lam, sched):
    A, B, C, F, H, Lam = coeffs(p, q, sched, Lam)
    st = exact_stats(w)
    W, M = st['W'], st['M']
    Px, Py, Pz = st['Px'], st['Py'], st['Pz']
    Lx, Ly, Lz, E = st['Lx'], st['Ly'], st['Lz'], st['E']
    J = jnum_of(st, p, q)
    return int(A * (W - 5 * Lx - 5 * M) - B * (Px + Py + Pz) - C * E
               - Lam * J - F * (Lx + Ly + Lz + M) - H * M)


def G_joint2_exact(w, p, q, Lam, sched):
    """x-axis joint line/point deletion bound (G_joint2)."""
    A, B, C, F, H, Lam = coeffs(p, q, sched, Lam)
    st = exact_stats(w)
    W, M = st['W'], st['M']
    Py, Pz = st['Py'], st['Pz']
    Lx, Ly, Lz, E = st['Lx'], st['Ly'], st['Lz'], st['E']
    J = jnum_of(st, p, q)
    cl = [int(v) for v in st['cl']]
    flat = [int(v) for v in st['flat']]
    px = [int(v) for v in st['px']]
    C0 = A * W - B * (Py + Pz) - C * E - F * (Lx + Ly + Lz + M) - H * M
    best = None
    for i in range(NX):
        wi = [int(v) for v in st['w'][i].reshape(96)]
        lc = [A * cl[l] - B * wi[l] for l in range(96)]
        pc = [(A - (B if (p0 // 96 == i) else 0)) * flat[p0] for p0 in range(N)]
        val = B * px[i] + top5(lc) + top5(pc)
        if best is None or val > best:
            best = val
    return int(C0 - Lam * J - best)


def G_joint3_exact(w, p, q, Lam, sched):
    """three-axis joint line/point deletion bound."""
    A, B, C, F, H, Lam = coeffs(p, q, sched, Lam)
    st = exact_stats(w)
    W, M = st['W'], st['M']
    Lx, Ly, Lz, E = st['Lx'], st['Ly'], st['Lz'], st['E']
    J = jnum_of(st, p, q)
    cl = [int(v) for v in st['cl']]
    flat = [int(v) for v in st['flat']]
    px = [int(v) for v in st['px']]
    py = [int(v) for v in st['py']]
    pz = [int(v) for v in st['pz']]
    C0 = A * W - C * E - F * (Lx + Ly + Lz + M) - H * M
    best = None
    for i in range(NX):
        wi = [int(v) for v in st['w'][i].reshape(96)]
        lc0 = [A * cl[l] - B * wi[l] for l in range(96)]
        for j in range(NY):
            for k in range(NZ):
                lc = list(lc0)
                for l in range(96):
                    m = (1 if L_Y[l] == j else 0) + (1 if L_Z[l] == k else 0)
                    if m:
                        lc[l] -= B * m * cl[l]
                pc = [(A - B * ((1 if XP[p0] == i else 0) + (1 if YP[p0] == j else 0)
                                + (1 if ZP[p0] == k else 0))) * flat[p0] for p0 in range(N)]
                val = B * (px[i] + py[j] + pz[k]) + top5(lc) + top5(pc)
                if best is None or val > best:
                    best = val
    return int(C0 - Lam * J - best)


def _gains_O(st, p, q, Lam, sched, v, i):
    A, B, C, F, H, Lam = coeffs(p, q, sched, Lam)
    CV = cv_matrix(p, q)
    cl = st['cl'].astype(object)
    wflat = st['flat'].astype(object)
    cv = CV[v].astype(object)
    line_cv = (CV[v].reshape(6, 96) * st['w'].reshape(6, 96)).sum(axis=0).astype(object)
    gl = A * cl - Lam * line_cv - B * st['w'][i].reshape(96).astype(object)
    hp = (A - Lam * cv) * wflat
    mask = (XP == i)
    hp = hp - B * np.where(mask, wflat, 0).astype(object)
    return [int(z) for z in gl], [int(z) for z in hp]


def G_O_coupled_exact(w, p, q, Lam, sched, slow=True):
    A, B, C, F, H, Lam = coeffs(p, q, sched, Lam)
    st = exact_stats(w)
    W, M = st['W'], st['M']
    Py, Pz = st['Py'], st['Pz']
    Lx, Ly, Lz, E = st['Lx'], st['Ly'], st['Lz'], st['E']
    C0 = A * W - B * (Py + Pz) - C * E - F * (Lx + Ly + Lz + M) - H * M
    CV = cv_matrix(p, q)
    cw = st['flat']
    J2v = CV @ cw
    cl = [int(v) for v in st['cl']]
    px = [int(v) for v in st['px']]
    best = None
    argv = None
    for v in range(N):
        cvint = CV[v]
        # line_cv: sum over x of CV[v(x,y,z)] * w(x,y,z) per column
        line_cv = (cvint.reshape(6, 96) * st['w'].reshape(6, 96)).sum(axis=0).astype(np.int64)
        base_l = [A * cl[l] - Lam * int(line_cv[l]) for l in range(96)]
        base_p = [A - Lam * int(cvint[u]) for u in range(N)]
        Jv = int(J2v[v])
        for i in range(NX):
            wi = st['w'][i].reshape(96)
            gl = [base_l[l] - B * int(wi[l]) for l in range(96)]
            hp = [base_p[u] * int(cw[u]) for u in range(N)]
            for u in range(i * 96, (i + 1) * 96):
                hp[u] -= B * int(cw[u])
            val = Lam * Jv + B * px[i] + top5(gl) + top5(hp)
            if best is None or val > best:
                best = val
                argv = (v, i)
    return int(C0 - best), argv


def G_N_coupled_exact(w, p, q, Lam, sched):
    A, B, C, F, H, Lam = coeffs(p, q, sched, Lam)
    st = exact_stats(w)
    W, M = st['W'], st['M']
    Lx, Ly, Lz, E = st['Lx'], st['Ly'], st['Lz'], st['E']
    C0 = A * W - C * E - F * (Lx + Ly + Lz + M) - H * M
    CV = cv_matrix(p, q)
    cw = st['flat']
    J2v = CV @ cw
    cl = [int(v) for v in st['cl']]
    pAS = p * sched['AS']
    best = None
    argv = None
    for v in range(N):
        cvint = CV[v]
        line_cv = (cvint.reshape(6, 96) * st['w'].reshape(6, 96)).sum(axis=0).astype(np.int64)
        gl = [A * cl[l] - pAS * int(line_cv[l]) for l in range(96)]
        hp = [(A - pAS * int(cvint[u])) * int(cw[u]) for u in range(N)]
        val = pAS * int(J2v[v]) + top5(gl) + top5(hp)
        if best is None or val > best:
            best = val
            argv = v
    return int(C0 - best), argv


def G_O_coupled_joint3_exact(w, p, q, Lam, sched):
    """Three-axis coupled O bound: y/z plane deletions kept with the centre v."""
    A, B, C, F, H, Lam = coeffs(p, q, sched, Lam)
    st = exact_stats(w)
    W, M = st['W'], st['M']
    Lx, Ly, Lz, E = st['Lx'], st['Ly'], st['Lz'], st['E']
    C0 = A * W - C * E - F * (Lx + Ly + Lz + M) - H * M
    CV = cv_matrix(p, q)
    cw = st['flat']
    J2v = CV @ cw
    cl = [int(v) for v in st['cl']]
    flat = [int(v) for v in st['flat']]
    px = [int(v) for v in st['px']]
    py = [int(v) for v in st['py']]
    pz = [int(v) for v in st['pz']]
    best = None
    argv = None
    for v in range(N):
        cvint = CV[v]
        line_cv = (cvint.reshape(6, 96) * st['w'].reshape(6, 96)).sum(axis=0).astype(np.int64)
        base_l = [A * cl[l] - Lam * int(line_cv[l]) for l in range(96)]
        base_p = [(A - Lam * int(cvint[u])) * flat[u] for u in range(N)]
        Jv = int(J2v[v])
        for i in range(NX):
            wi = st['w'][i].reshape(96)
            lc_i = [base_l[l] - B * int(wi[l]) for l in range(96)]
            hp0 = list(base_p)
            for u in range(i * 96, (i + 1) * 96):
                hp0[u] -= B * flat[u]
            for j in range(NY):
                for k in range(NZ):
                    lc = list(lc_i)
                    for l in range(96):
                        m = (1 if L_Y[l] == j else 0) + (1 if L_Z[l] == k else 0)
                        if m:
                            lc[l] -= B * m * cl[l]
                    hp = list(hp0)
                    for u in range(N):
                        m = (1 if YP[u] == j else 0) + (1 if ZP[u] == k else 0)
                        if m:
                            hp[u] -= B * m * flat[u]
                    val = Lam * Jv + B * (px[i] + py[j] + pz[k]) + top5(lc) + top5(hp)
                    if best is None or val > best:
                        best = val
                        argv = (v, i, j, k)
    return int(C0 - best), argv


def G_O_coupled_dp_exact(w, p, q, Lam, sched):
    """Exact nonincident maximum version of G_O_coupled (top5 as upper-bounding filter)."""
    from noninc_dp import dp_conflict
    A, B, C, F, H, Lam = coeffs(p, q, sched, Lam)
    st = exact_stats(w)
    W, M = st['W'], st['M']
    Py, Pz = st['Py'], st['Pz']
    Lx, Ly, Lz, E = st['Lx'], st['Ly'], st['Lz'], st['E']
    C0 = A * W - B * (Py + Pz) - C * E - F * (Lx + Ly + Lz + M) - H * M
    CV = cv_matrix(p, q)
    cw = st['flat']
    J2v = CV @ cw
    cl = [int(v) for v in st['cl']]
    px = [int(v) for v in st['px']]
    best = None
    argv = None
    indep_best = None
    for v in range(N):
        cvint = CV[v]
        line_cv = (cvint.reshape(6, 96) * st['w'].reshape(6, 96)).sum(axis=0).astype(np.int64)
        base_l = [A * cl[l] - Lam * int(line_cv[l]) for l in range(96)]
        base_p = [(A - Lam * int(cvint[u])) * st['flat'][u] for u in range(N)]
        Jv = int(J2v[v])
        for i in range(NX):
            wi = st['w'][i].reshape(96)
            gl = [base_l[l] - B * int(wi[l]) for l in range(96)]
            hp = list(base_p)
            for u in range(i * 96, (i + 1) * 96):
                hp[u] -= B * int(st['flat'][u])
            indep = Lam * Jv + B * px[i] + top5(gl) + top5(hp)
            if indep_best is None or indep > indep_best:
                indep_best = indep
            if indep < C0:
                continue
            dpm = dp_conflict(gl, hp)
            val = Lam * Jv + B * px[i] + dpm
            if best is None or val > best:
                best = val
                argv = (v, i)
    if best is None:
        return int(C0 - indep_best), None
    return int(C0 - best), argv


# ---------------- float helpers (proposal/screening only) ----------------

def _float_const(p, q, sched, Lam):
    D, HS, AS, BS, CS = sched['D'], sched['HS'], sched['AS'], sched['BS'], sched['CS']
    A = float(p * q * (D - HS))
    B = float(q * (p * AS - Lam))
    C = float(p * (q * BS - Lam))
    F = float(p * q * (AS + BS))
    H = float(4 * p * q * CS)
    return A, B, C, F, H


def fstats(w):
    w = np.asarray(w, dtype=float).reshape(NX, NY, NZ)
    px = w.sum(axis=(1, 2)); py = w.sum(axis=(0, 2)); pz = w.sum(axis=(0, 1))
    lxy = w.sum(axis=2); lxz = w.sum(axis=1); lyz = w.sum(axis=0)
    Ev = lxy[:, :, None] + lxz[:, None, :] + lyz[None, :, :] - w
    Pv = px[:, None, None] + py[None, :, None] + pz[None, None, :]
    return dict(w=w, W=float(w.sum()), M=float(w.max()), px=px, py=py, pz=pz,
                Py=float(py.max()), Pz=float(pz.max()), Px=float(px.max()),
                Lx=float(lyz.max()), Ly=float(lxz.max()), Lz=float(lxy.max()),
                Ev=Ev, Pv=Pv, E=float(Ev.max()), cl=w.sum(axis=0).reshape(96),
                flat=w.reshape(N))


def float_joint2(w, p, q, Lam, sched):
    A, B, C, F, H = _float_const(p, q, sched, Lam)
    st = fstats(w)
    J = float((q * st['Pv'] + p * st['Ev']).max())
    C0 = A * st['W'] - B * (st['Py'] + st['Pz']) - C * st['E'] - F * (st['Lx'] + st['Ly'] + st['Lz'] + st['M']) - H * st['M']
    best = -1e300
    for i in range(NX):
        wi = st['w'][i].reshape(96)
        lc = A * st['cl'] - B * wi
        pc = (A - B * (XP == i)) * st['flat']
        val = B * st['px'][i] + float(np.partition(lc, -5)[-5:].sum()) + float(np.partition(pc, -5)[-5:].sum())
        if val > best:
            best = val
    return C0 - Lam * J - best


def float_joint3(w, p, q, Lam, sched):
    A, B, C, F, H = _float_const(p, q, sched, Lam)
    st = fstats(w)
    J = float((q * st['Pv'] + p * st['Ev']).max())
    C0 = A * st['W'] - C * st['E'] - F * (st['Lx'] + st['Ly'] + st['Lz'] + st['M']) - H * st['M']
    best = -1e300
    for i in range(NX):
        wi = st['w'][i].reshape(96)
        lc0 = A * st['cl'] - B * wi
        pc0 = (A - B * (XP == i)) * st['flat']
        for j in range(NY):
            for k in range(NZ):
                lc = lc0 - B * st['cl'] * ((L_Y == j).astype(float) + (L_Z == k).astype(float))
                pc = pc0 - B * st['flat'] * ((YP == j).astype(float) + (ZP == k).astype(float))
                val = B * (st['px'][i] + st['py'][j] + st['pz'][k]) + float(np.partition(lc, -5)[-5:].sum()) + float(np.partition(pc, -5)[-5:].sum())
                if val > best:
                    best = val
    return C0 - Lam * J - best


def float_O_coupled(w, p, q, Lam, sched, return_pairs=False):
    A, B, C, F, H = _float_const(p, q, sched, Lam)
    st = fstats(w)
    CV = cv_matrix(p, q).astype(float)
    cw = st['flat']
    J2v = CV @ cw
    cl = st['cl']
    w6 = st['w'].reshape(6, 96)
    flat6 = cw.reshape(6, 96)
    line_cv = (CV.reshape(N, 6, 96) * cw.reshape(1, 6, 96)).sum(axis=1)
    point_base = (A - Lam * CV) * cw[None, :]
    C0 = A * st['W'] - B * (st['Py'] + st['Pz']) - C * st['E'] - F * (st['Lx'] + st['Ly'] + st['Lz'] + st['M']) - H * st['M']
    best = -1e300
    arg = None
    pairs = []
    for i in range(NX):
        gl = A * cl[None, :] - Lam * line_cv - B * flat6[i][None, :]
        hp = point_base.copy()
        hp[:, i * 96:(i + 1) * 96] -= B * flat6[i][None, :]
        t5l = np.partition(gl, -5, axis=1)[:, -5:].sum(axis=1)
        t5p = np.partition(hp, -5, axis=1)[:, -5:].sum(axis=1)
        val = Lam * J2v + B * st['px'][i] + t5l + t5p
        if return_pairs:
            for v in range(N):
                pairs.append((float(val[v]), v, i))
        else:
            v = int(np.argmax(val))
            if val[v] > best:
                best = float(val[v])
                arg = (v, i)
    if return_pairs:
        pairs.sort(reverse=True)
        best = pairs[0][0]
        arg = (pairs[0][1], pairs[0][2])
    return float(C0 - best), arg, (pairs if return_pairs else None)


def float_N_coupled(w, p, q, Lam, sched):
    A, B, C, F, H = _float_const(p, q, sched, Lam)
    st = fstats(w)
    CV = cv_matrix(p, q).astype(float)
    cw = st['flat']
    J2v = CV @ cw
    cl = st['cl']
    line_cv = (CV.reshape(N, 6, 96) * cw.reshape(1, 6, 96)).sum(axis=1)
    pAS = float(p * sched['AS'])
    gl = A * cl[None, :] - pAS * line_cv
    hp = (A - pAS * CV) * cw[None, :]
    t5l = np.partition(gl, -5, axis=1)[:, -5:].sum(axis=1)
    t5p = np.partition(hp, -5, axis=1)[:, -5:].sum(axis=1)
    val = pAS * J2v + t5l + t5p
    v = int(np.argmax(val))
    C0 = A * st['W'] - C * st['E'] - F * (st['Lx'] + st['Ly'] + st['Lz'] + st['M']) - H * st['M']
    return float(C0 - val[v]), v


def float_del(w, p, q, Lam, sched):
    A, B, C, F, H = _float_const(p, q, sched, Lam)
    st = fstats(w)
    J = float((q * st['Pv'] + p * st['Ev']).max())
    sig5 = np.sort(st['w'].reshape(6, 96), axis=1)[:, :5].sum(axis=1)
    Qx = float((st['px'] - sig5).max())
    return float(A * (st['W'] - 5 * st['Lx'] - 5 * st['M']) - B * (Qx + st['Py'] + st['Pz']) - C * st['E'] - Lam * J - F * (st['Lx'] + st['Ly'] + st['Lz'] + st['M']) - H * st['M'])


if __name__ == '__main__':
    # consistency checks against the audited K=4, kappa=2 kernels
    import sys
    sys.path.insert(0, str(HERE))
    import common36 as M
    allow = np.load(HERE / 'allow36.npz')['allow']
    z = np.load(HERE / 'j2k52_all_weights.npz')
    mp = {int(r): w for r, w in zip(z['rows'], z['weights'])}
    s4 = get_sched('4')
    for row in [183, 189, 192, 193, 237, 238, 239, 245, 249, 253, 258, 259]:
        w = mp[row].astype(np.int64)
        assert allow[row].shape == (N,) and np.all(w[~allow[row]] == 0) and w.sum() > 0
        gf = M.gaps_full(w, want_coupled=True)
        Lam2 = threshold_num(2, 1, s4['Q'], s4['K'])
        assert Lam2 == s4['F2'] if 'F2' in s4 else True
        assert Lam2 == int(SETUP['4']['F2'])
        gd = G_del_exact(w, 2, 1, Lam2, s4)
        gj2 = G_joint2_exact(w, 2, 1, Lam2, s4)
        gc, arg = G_O_coupled_exact(w, 2, 1, Lam2, s4)
        print(row, 'del', gd == gf['G_del'], 'j2', gj2 == gf['G_joint2'],
              'coupled', gc == gf['G_coupled'], gc, arg, gf['argc'])
        assert gd == gf['G_del'] and gj2 == gf['G_joint2'] and gc == gf['G_coupled']
        fgc = float_O_coupled(w, 2, 1, Lam2, s4)[0]
        print('   float coupled relerr', abs(fgc - gc) / max(1.0, abs(gc)))
    print('PASS gclib cross-check vs common36 at K=4,kappa=2')
