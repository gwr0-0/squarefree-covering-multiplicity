#!/usr/bin/env python3
"""n=16 exact compact forgoing-tree MILP runner (HiGHS via highspy).

model=base      : audited compact (x,f,w,g); x,f integer, w,g continuous.
model=compact2  : compact2 saturation encoding with z,u binaries (x,f,z integer).
Valid minimal-tree cuts on by default: reach, boundary(saturated), rootf4,
second, allused (only n=13), ubound, globals.
"""
import argparse, time, math, sys
import numpy as np
sys.path.insert(0, '.')
import highspy
from compact_fixed import build, PRIMES
from compact2 import build2

ap = argparse.ArgumentParser()
ap.add_argument('--n', type=int, default=16)
ap.add_argument('--model', default='base')
ap.add_argument('--rootp', type=int, default=0)
ap.add_argument('--tl', type=float, default=300.0)
ap.add_argument('--threads', type=int, default=2)
ap.add_argument('--extra', default='E1,E2,E3')
ap.add_argument('--depthcut', type=int, default=0)
ap.add_argument('--obj', default='sumx')
ap.add_argument('--seed', type=int, default=0)
ap.add_argument('--cuts', default='reach,boundary,rootf4,second,allused,ubound,globals')
ap.add_argument('--lp', action='store_true', help='ignore integrality (LP relaxation)')
ap.add_argument('--out', default='run')
ap.add_argument('--save', default=None)
ap.add_argument('--pool', default=None)
ap.add_argument('--presolve', default='on')
a = ap.parse_args()

P = [int(x) for x in a.pool.split(',')] if a.pool else list(PRIMES[:a.n])
n = len(P); Pnp = np.array(P, dtype=np.int64); rootp = a.rootp
if rootp is None: rootp = -1
t0 = time.time()
if a.model == 'base':
    d = build(P)
    z0 = None
else:
    extra = set(a.extra.split(',')) if a.extra not in ('', 'none') else set()
    d = build2(P, extra=extra, depthcut=a.depthcut, rootp=rootp if rootp >= 0 else -1)
    z0 = d['z0']
nx = d['nx']; nv = d['nv']; nr = d['nr']; xs = d['xs']; xp = d['xp']
lo = d['lo'].copy(); hi = d['hi'].copy(); lb = d['lb'].copy(); ub = d['ub'].copy()
cuts = set(a.cuts.split(',')) if a.cuts else set()
Pnp_xp = Pnp[xp].astype(float)
pval = int(P[rootp]) if rootp >= 0 else None
pops = np.array([bin(int(s)).count('1') for s in xs], dtype=np.int64)
N = 1 << n

# ---- root fixing (valid: every tree has a unique root with path set empty)
if rootp >= 0:
    for p in range(n):
        if p != rootp:
            hi[int(d['x_idx'][0, p])] = 0.0

# ---- reach: only root (empty,rootp) and S containing rootp are reachable
reach = np.zeros(nx, dtype=bool); unreach = np.ones(nx, dtype=bool)
if rootp >= 0:
    reach = ((xs == 0) & (xp == rootp)) | ((xs != 0) & ((xs & (1 << rootp)) != 0))
    unreach = ~reach
    if 'reach' in cuts:
        hi[:nx][unreach] = 0.0
        hi[nx:2*nx][unreach] = 0.0
        if z0 is not None: hi[z0:z0+nx][unreach] = 0.0
# ---- boundary: |S| = n-1 reachable types cannot have internal children
if rootp >= 0 and 'boundary' in cuts:
    bnd = reach & (pops == n - 1)
    hi[:nx][bnd] = np.minimum(hi[:nx][bnd], (4 * (1 << pops[bnd]) // Pnp[xp[bnd]]).astype(float))
    if z0 is not None: hi[z0:z0+nx][bnd] = 0.0

rows = []  # (rr, cc, vv, rowlb, rowub)

def addrow(cols, vals, rl, ru, rep=None):
    cols = np.asarray(cols, dtype=np.int64); vals = np.asarray(vals, dtype=float)
    k = len(cols); rows.append((np.zeros(k, dtype=np.int64), cols, vals,
                                np.array([rl], dtype=float), np.array([ru], dtype=float)))

if rootp >= 0 and 'rootf4' in cuts:
    ri = int(d['x_idx'][0, rootp])
    addrow([nx + ri], [1.0], 4.0, 4.0)
if rootp >= 0 and 'second' in cuts:
    sel = np.where(xs == (1 << rootp))[0]
    addrow(sel, np.ones(len(sel)), float(pval - 4), float(pval - 4))
if rootp >= 0 and 'allused' in cuts:
    for q in range(n):
        if q == rootp: continue
        sel = np.where(xp == q)[0]
        addrow(sel, np.ones(len(sel)), 1.0, np.inf)
if rootp >= 0 and ('ubound' in cuts or 'globals' in cuts):
    Lmax = 4.0 * (N - 1); Imax = (Lmax - 1.0) // (P[0] - 1)
    U = np.zeros(N, dtype=np.int64)
    U[0] = 1
    U[1 << rootp] = min(Imax, pval - 4) if 'rootf4' in cuts else min(Imax, pval)
    pcN = np.array([bin(int(s)).count('1') for s in range(N)], dtype=np.int64)
    hasr = (np.arange(N) & (1 << rootp)) != 0
    if 'ubound' in cuts:
        for k in range(2, n):
            for S in np.where(hasr & (pcN == k))[0]:
                tot = 0
                for q in range(n):
                    if q != rootp and ((int(S) >> q) & 1):
                        tot += int(P[q]) * int(U[int(S) ^ (1 << q)])
                U[int(S)] = min(int(Imax), tot)
        sel = np.where(reach)[0]
        hi[:nx][sel] = np.minimum(hi[:nx][sel], U[xs[sel]].astype(float))
    if 'globals' in cuts:
        rows.append((np.zeros(nx, dtype=np.int64), nx + np.arange(nx), np.ones(nx),
                     np.array([-np.inf]), np.array([Lmax])))
        rows.append((np.zeros(nx, dtype=np.int64), np.arange(nx), np.ones(nx),
                     np.array([-np.inf]), np.array([float(Imax)])))

from scipy.sparse import coo_matrix, vstack
A = d['A'].tocsc()
lb_all = lb.astype(float); ub_all = ub.astype(float)
if rows:
    Ra=[];Ca=[];Va=[];LB=[];UB=[]; off=0
    for rr,cc,vv,rl,ru in rows:
        Ra.append(off+rr); Ca.append(cc); Va.append(vv); LB.append(rl); UB.append(ru)
        off += len(rl)
    Aadd = coo_matrix((np.concatenate(Va), (np.concatenate(Ra), np.concatenate(Ca))),
                      shape=(off, nv)).tocsc()
    A = vstack([A, Aadd]).tocsc()
    lb_all = np.concatenate([lb_all, np.concatenate(LB)])
    ub_all = np.concatenate([ub_all, np.concatenate(UB)])
nr2 = A.shape[0]
cost = np.zeros(nv)
if a.obj == 'sumx':
    cost[:nx] = 1.0
elif a.obj == 'sumf':
    cost[nx:2*nx] = 1.0
elif a.obj == 'sumxf':
    cost[:2*nx] = 1.0
elif a.obj == 'rand':
    rng = np.random.default_rng(a.seed)
    cost[:nx] = rng.integers(0, 100, nx).astype(float)
elif a.obj == 'randf':
    rng = np.random.default_rng(a.seed)
    cost[nx:2*nx] = rng.integers(0, 100, nx).astype(float)
elif a.obj == 'randxf':
    rng = np.random.default_rng(a.seed)
    cost[:2*nx] = rng.integers(0, 100, 2*nx).astype(float)
elif a.obj != '0':
    raise SystemExit('bad obj')

h = highspy.Highs()
h.setOptionValue('output_flag', True)
h.setOptionValue('time_limit', a.tl)
h.setOptionValue('threads', a.threads)
h.setOptionValue('random_seed', a.seed)
h.setOptionValue('mip_heuristic_effort', 0.15)
h.setOptionValue('mip_detect_symmetry', True)
h.setOptionValue('log_to_console', True)
h.setOptionValue('presolve', a.presolve)
lp = highspy.HighsLp()
lp.num_col_ = int(nv); lp.num_row_ = int(nr2)
lp.col_cost_ = cost
lp.col_lower_ = lo.astype(float); lp.col_upper_ = hi.astype(float)
lp.row_lower_ = np.where(np.isinf(lb_all), -highspy.kHighsInf, lb_all).astype(float)
lp.row_upper_ = np.where(np.isinf(ub_all), highspy.kHighsInf, ub_all).astype(float)
lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
lp.a_matrix_.start_ = A.indptr.astype(np.int32)
lp.a_matrix_.index_ = A.indices.astype(np.int32)
lp.a_matrix_.value_ = A.data.astype(float)
typ = [highspy.HighsVarType.kContinuous] * int(nv)
if not a.lp:
    for i in range(nx):
        typ[i] = highspy.HighsVarType.kInteger
        typ[nx + i] = highspy.HighsVarType.kInteger
    if z0 is not None:
        for i in range(nx):
            typ[z0 + i] = highspy.HighsVarType.kInteger
lp.integrality_ = typ
h.passModel(lp)
print(f'BUILD model={a.model} n={n} rootp={rootp} rows={nr2} cols={nv} nnz={A.nnz} cuts={sorted(cuts)} ncols_int={sum(1 for t in typ if t==highspy.HighsVarType.kInteger)} t={time.time()-t0:.1f}s', flush=True)
t = time.time(); h.run(); st = h.getModelStatus()
print(f'RESULT model={a.model} n={n} rootp={rootp} obj={a.obj} seed={a.seed} lp={a.lp} status={st} name={highspy.HighsModelStatus(st).name} time={time.time()-t:.1f}s total={time.time()-t0:.1f}s', flush=True)
info = h.getInfo()
print('info: obj=', info.objective_function_value, 'nodes=', info.mip_node_count, 'lp_iters=', info.simplex_iteration_count, flush=True)
sol = h.getSolution()
if sol.value_valid and len(sol.col_value) == nv:
    v = np.array(sol.col_value)
    if a.save: np.save(a.save, v)
    x = v[:nx]; f = v[nx:2*nx]
    print('sum_x=', x.sum(), 'sum_f=', f.sum(), 'nz_x=', int((x > 1e-6).sum()),
          'maxfrac_x=', np.max(np.abs(x - np.round(x))), 'maxfrac_f=', np.max(np.abs(f - np.round(f))), flush=True)
    if z0 is not None:
        z = v[z0:z0+nx]; print('sum_z=', z.sum(), 'maxfrac_z=', np.max(np.abs(z - np.round(z))), flush=True)
