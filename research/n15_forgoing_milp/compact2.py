#!/usr/bin/env python3
# Compact saturation encoding using explicit direction-usage variables u[D].
# Base compact lattice-flow model copied from ../forgoing_n12_fixed/compact_fixed.py
# (x,f,w,g; exact, 81920 rows / 208896 cols / 540672 nnz at n=12).
#
# Additions (all integer-valid for a minimal finite tree):
#   u[D] = sum_{p in D} w[p, D\p]       (direction usage, 0..4)
#   z[S,p] in {0,1}  big-M: p x[S,p]-f[S,p] <= M z[S,p]
#   agg saturation: sum_{D in B(S,p)} u[D] >= 4*2^|S| * z[S,p]
# where B(S,p)={U union {p}:U subseteq S}.  For binary z and u<=4 this forces
# u[D]=4 on all of B(S,p) whenever z[S,p]=1 (in a minimal tree z=1 iff the type
# has at least one internal child).
#
# Optional valid extras E1..E4, and valid deep cut sum_{|S|>=k} z[S,p]>=1
# (k=5 is valid at n=12 by the depth<=5 infeasibility).
import numpy as np
from scipy.sparse import coo_matrix, vstack, hstack, csc_matrix
from compact_fixed import build, PRIMES


def build2(P, extra=True, depthcut=0, rootp=-1, M=None):
    d = build(P)
    n = d['n']; N = 1 << n; nx = d['nx']; nv0 = d['nv']; nr0 = d['nr']
    xs = d['xs']; xp = d['xp']; w_idx = d['w_idx']; Pnp = np.array(P, int)
    popx = np.array([bin(int(s)).count('1') for s in range(N)], dtype=np.int64)
    pops = popx[xs]
    nmax = int(d['nmax'])
    if M is None: M = nmax
    u0 = nv0; z0 = u0 + (N - 1); nv = z0 + nx
    A_add = []; lb = []; ub = []
    # ---- usage definition rows: u[D] - sum_{p in D} w[p,D\p] = 0
    RR = [np.arange(N - 1, dtype=np.int64)]
    CC = [u0 + np.arange(N - 1, dtype=np.int64)]
    VV = [np.ones(N - 1)]
    for p in range(n):
        Ds = np.arange(N); Ds = Ds[((Ds >> p) & 1).astype(bool)]
        U = Ds & ~(1 << p)
        RR.append(Ds - 1); CC.append(d['w0'] + w_idx[U, p]); VV.append(-np.ones(len(Ds)))
    A_add.append(coo_matrix((np.concatenate(VV), (np.concatenate(RR), np.concatenate(CC))),
                            shape=(N - 1, nv)).tocsc())
    lb.append(np.zeros(N - 1)); ub.append(np.zeros(N - 1))
    # ---- big-M rows: p x - f - M z <= 0
    rr = np.repeat(np.arange(nx), 3)
    cc = np.column_stack([np.arange(nx), nx + np.arange(nx), z0 + np.arange(nx)]).ravel()
    vv = np.column_stack([Pnp[xp].astype(float), -np.ones(nx), np.full(nx, -float(M))]).ravel()
    A_add.append(coo_matrix((vv, (rr, cc)), shape=(nx, nv)).tocsc())
    lb.append(np.full(nx, -np.inf)); ub.append(np.zeros(nx))
    # ---- enumerate B(S,p) directions for every type
    RRb = []; CCb = []; VVb = []
    for i in range(nx):
        S = int(xs[i]); p = int(xp[i]); bitp = 1 << p
        u = S; arr = []
        while True:
            arr.append(u | bitp)
            if u == 0: break
            u = (u - 1) & S
        k = len(arr)
        RRb.append(np.full(k, i, dtype=np.int64)); CCb.append(u0 + np.array(arr, dtype=np.int64) - 1); VVb.append(np.ones(k))
    RB = np.concatenate(RRb); CB = np.concatenate(CCb); VB = np.concatenate(VVb)
    # ---- agg saturation rows: sum_{D in B(S,p)} u[D] - 4*2^|S| z_i >= 0
    rr = np.concatenate([RB, np.arange(nx)])
    cc = np.concatenate([CB, z0 + np.arange(nx)])
    vv = np.concatenate([VB, -(4 * (1 << pops)).astype(float)])
    A_add.append(coo_matrix((vv, (rr, cc)), shape=(nx, nv)).tocsc())
    lb.append(np.zeros(nx)); ub.append(np.full(nx, np.inf))
    on = set(extra) if not isinstance(extra, bool) else ({'E1', 'E2', 'E3', 'E4'} if extra else set())
    fhi = d['hi'][nx:2 * nx].astype(float)
    qv = (4 * (1 << pops)) // Pnp[xp]
    if 'E1' in on:
        rr = np.repeat(np.arange(nx), 3)
        cc = np.column_stack([np.arange(nx), nx + np.arange(nx), z0 + np.arange(nx)]).ravel()
        vv = np.column_stack([Pnp[xp].astype(float), -np.ones(nx), -np.ones(nx)]).ravel()
        A_add.append(coo_matrix((vv, (rr, cc)), shape=(nx, nv)).tocsc())
        lb.append(np.zeros(nx)); ub.append(np.full(nx, np.inf))
    if 'E2' in on:
        rr = np.repeat(np.arange(nx), 2)
        cc = np.column_stack([np.arange(nx), z0 + np.arange(nx)]).ravel()
        vv = np.column_stack([np.ones(nx), -(float(nmax) - qv.astype(float))]).ravel()
        A_add.append(coo_matrix((vv, (rr, cc)), shape=(nx, nv)).tocsc())
        lb.append(np.full(nx, -np.inf)); ub.append(qv.astype(float))
    if 'E3' in on:
        pq = (Pnp[xp].astype(float) * qv.astype(float))
        rr = np.repeat(np.arange(nx), 2)
        cc = np.column_stack([nx + np.arange(nx), z0 + np.arange(nx)]).ravel()
        vv = np.column_stack([np.ones(nx), -(fhi - pq)]).ravel()
        A_add.append(coo_matrix((vv, (rr, cc)), shape=(nx, nv)).tocsc())
        lb.append(np.full(nx, -np.inf)); ub.append(pq)
    if 'E4' in on:
        rr = np.concatenate([RB, np.arange(nx)])
        cc = np.concatenate([CB, nx + np.arange(nx)])
        vv = np.concatenate([VB, -np.ones(nx)])
        A_add.append(coo_matrix((vv, (rr, cc)), shape=(nx, nv)).tocsc())
        lb.append(np.zeros(nx)); ub.append(np.full(nx, np.inf))
    if depthcut:
        sel = np.where(pops >= depthcut)[0]
        rr = np.zeros(len(sel), dtype=np.int64); cc = z0 + sel; vv = np.ones(len(sel))
        A_add.append(coo_matrix((vv, (rr, cc)), shape=(1, nv)).tocsc())
        lb.append(np.array([1.0])); ub.append(np.array([np.inf]))
    A0 = hstack([d['A'].tocsc(), csc_matrix((nr0, nv - nv0))]).tocsc()
    A = vstack([A0] + A_add).tocsc()
    lb_all = np.concatenate([d['lb']] + lb)
    ub_all = np.concatenate([d['ub']] + ub)
    lo = np.concatenate([d['lo'], np.zeros((N - 1) + nx)])
    hi = np.concatenate([d['hi'], np.full(N - 1, 4.0), np.ones(nx)])
    if rootp >= 0:
        for p in range(n):
            if p != rootp:
                hi[int(d['x_idx'][0, p])] = 0.0
    out = dict(d); out.update(A=A, lb=lb_all, ub=ub_all, lo=lo, hi=hi, nv=nv, nr=A.shape[0],
                          u0=u0, z0=z0, nx=nx, nmax=nmax)
    return out


if __name__ == '__main__':
    import sys, time
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    t = time.time()
    D = build2(PRIMES[:n], extra=True, depthcut=int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    print('n', n, 'rows', D['nr'], 'cols', D['nv'], 'nnz', D['A'].nnz, 'build', round(time.time() - t, 1))
