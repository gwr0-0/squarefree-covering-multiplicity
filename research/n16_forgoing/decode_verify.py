#!/usr/bin/env python3
"""Decode an integer compact-model solution into (x,f,y) leaf counts and verify it.

Usage: python3 decode_verify.py --n 15 --rootp R --sol sol.npy [--out decoded.npz]

The base compact model has variables (x,f,w,g).  Whenever x,f are integral and
satisfy the model, the (w,g) polytope is integral (bipartite transportation
projection), so we can (if needed) recompute an integral (w,g) with x,f fixed.
The flow g is then decomposed into unit lattice paths, yielding leaf counts
y[S,p,U] (type (S,p), forgoing to direction U u {p}).
"""
import argparse, os, sys, time
import numpy as np
from scipy.sparse import coo_matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import highspy
from compact_fixed import build, PRIMES

def g_meta(n):
    N = 1 << n
    ng = n * (n - 1) * (1 << (n - 2)) if n >= 2 else 0
    gp = np.empty(ng, dtype=np.int32)
    gS = np.empty(ng, dtype=np.int32)
    gj = np.empty(ng, dtype=np.int32)
    k = 0
    for p in range(n):
        for S in range(N):
            if (S >> p) & 1:
                continue
            for j in range(n):
                if (S >> j) & 1:
                    gp[k] = p; gS[k] = S; gj[k] = j; k += 1
    assert k == ng
    return gp, gS, gj

def repair_wg(d, x, f, rootp):
    """Solve LP for integral (w,g) with x,f fixed at the given integers."""
    nx = d['nx']; nv = d['nv']; P = d['P']; rootp = rootp
    A = d['A'].tocsc()
    lo = d['lo'].copy(); hi = d['hi'].copy()
    lo[:nx] = x; hi[:nx] = x
    lo[nx:2*nx] = f; hi[nx:2*nx] = f
    # root fixing is already implied by fixed x, but zero other x[empty,p] for safety
    for p in range(d['n']):
        if p != rootp:
            hi[int(d['x_idx'][0, p])] = 0.0
    lb = np.where(np.isinf(d['lb']), -highspy.kHighsInf, d['lb']).astype(float)
    ub = np.where(np.isinf(d['ub']), highspy.kHighsInf, d['ub']).astype(float)
    h = highspy.Highs()
    h.setOptionValue('output_flag', False)
    h.setOptionValue('time_limit', 300.0)
    h.setOptionValue('threads', 1)
    lp = highspy.HighsLp()
    lp.num_col_ = int(nv); lp.num_row_ = int(A.shape[0])
    lp.col_cost_ = np.zeros(nv)
    lp.col_lower_ = lo.astype(float); lp.col_upper_ = hi.astype(float)
    lp.row_lower_ = lb; lp.row_upper_ = ub
    lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
    lp.a_matrix_.start_ = A.indptr.astype(np.int32)
    lp.a_matrix_.index_ = A.indices.astype(np.int32)
    lp.a_matrix_.value_ = A.data.astype(float)
    # A generic objective pushes to a vertex (integral in exact arithmetic).
    rng = np.random.default_rng(0)
    cost = np.zeros(nv)
    cost[2 * nx:] = rng.integers(0, 1000, nv - 2 * nx).astype(float)
    lp.col_cost_ = cost
    h.passModel(lp)
    h.run()
    st = highspy.HighsModelStatus(h.getModelStatus()).name
    if st != 'kOptimal':
        raise RuntimeError('repair_wg status ' + st)
    return np.array(h.getSolution().col_value)

def decompose(d, x, f, w, g, rootp):
    n = d['n']; N = 1 << n; nx = d['nx']; P = np.array(d['P'], dtype=np.int64)
    gp, gS, gj = g_meta(n)
    g0 = d['g0']
    w_idx = d['w_idx']; xs = d['xs']; xp = d['xp']; x_idx = d['x_idx']
    pop = np.array([bin(s).count('1') for s in range(N)], dtype=np.int32)
    y = {}
    for p in range(n):
        # adjacency of positive g edges for this p
        sel = np.where(gp == p)[0]
        out = {}
        for k in sel:
            val = int(round(g[k]))
            if val > 0:
                S = int(gS[k]); j = int(gj[k])
                out.setdefault(S, []).append((S & ~(1 << j), j, val))
        incoming = {}
        order = np.where(((np.arange(N) >> p) & 1) == 0)[0]
        order = order[np.argsort(-pop[order], kind='stable')]
        for S in order:
            S = int(S)
            avail = {}
            # local supply f[S,p]
            fv = int(f[x_idx[S, p]])
            if fv:
                avail[S] = avail.get(S, 0) + fv
            for src, c in incoming.pop(S, {}).items():
                avail[src] = avail.get(src, 0) + c
            # sink at w[p,S]
            sink = int(w[w_idx[S, p]])
            for src in sorted(avail):
                if sink == 0:
                    break
                take = min(sink, avail[src])
                if take:
                    key = (src, p, S)
                    y[key] = y.get(key, 0) + take
                    avail[src] -= take
                    sink -= take
            if sink != 0:
                raise RuntimeError(f'sink not filled p={p} S={S} remaining={sink}')
            # route remaining supply along g edges
            need = sum(v for _, _, v in out.get(S, []))
            have = sum(avail.values())
            if need != have:
                raise RuntimeError(f'flow balance p={p} S={S} have={have} need={need}')
            for dest, j, val in sorted(out.get(S, []), key=lambda z: z[1]):
                rem = val
                for src in sorted(avail):
                    if rem == 0:
                        break
                    if avail[src] == 0:
                        continue
                    take = min(rem, avail[src])
                    if take:
                        inc = incoming.setdefault(dest, {})
                        inc[src] = inc.get(src, 0) + take
                        avail[src] -= take
                        rem -= take
                if rem != 0:
                    raise RuntimeError(f'edge not filled p={p} S={S} j={j}')
        if incoming:
            raise RuntimeError(f'unused incoming flow for p={p}')
    return y

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=16)
    ap.add_argument('--rootp', type=int, required=True)
    ap.add_argument('--sol', required=True)
    ap.add_argument('--out', default='decoded.npz')
    ap.add_argument('--pool', default=None)
    a = ap.parse_args()
    n = a.n; rootp = a.rootp
    P = [int(x) for x in a.pool.split(',')] if a.pool else list(PRIMES[:n])
    d = build(P)
    N = 1 << n; nx = d['nx']; nw = d['nw']; ng = d['ng']; nv = d['nv']
    v = np.load(a.sol)
    if v.ndim != 1 or len(v) != nv:
        raise SystemExit(f'solution length {v.shape} != nv {nv}')
    x = v[:nx]; f = v[d['f0']:d['f0'] + nx]
    w = v[d['w0']:d['w0'] + nw]; g = v[d['g0']:d['g0'] + ng]
    print('maxfrac x,f,w,g:',
          np.max(np.abs(x - np.round(x))), np.max(np.abs(f - np.round(f))),
          np.max(np.abs(w - np.round(w))), np.max(np.abs(g - np.round(g))), flush=True)
    if np.max(np.abs(x - np.round(x))) > 1e-6 or np.max(np.abs(f - np.round(f))) > 1e-6:
        raise SystemExit('x,f not integral')
    x = np.round(x).astype(np.int64); f = np.round(f).astype(np.int64)
    # integer feasibility checks on x,f
    assert int(np.sum(x[d['x_idx'][0, :]])) == 1
    for p in range(n):
        if p != rootp:
            assert int(x[d['x_idx'][0, p]]) == 0
    assert int(f[d['x_idx'][0, rootp]]) == 4, 'rootf4 not met'
    # type rows
    Pn = np.array(P, dtype=np.int64)[d['xp']]
    assert np.all(f <= Pn * x), 'type row violated'
    # strengthened type rows: f - (p-1)x <= q
    popS = np.array([bin(int(s)).count('1') for s in d['xs']], dtype=np.int64)
    qvec = (4 * (1 << popS)) // Pn
    assert np.all(f - (Pn - 1) * x <= qvec), 'strengthened type row violated'
    # flow rows
    lhs = np.zeros(N, dtype=np.int64); rhs = np.zeros(N, dtype=np.int64)
    T = d['xs'] | (1 << d['xp'])
    np.add.at(lhs, d['xs'], x)
    np.add.at(rhs, T, Pn * x - f)
    lhs[0] = 0
    if not np.array_equal(lhs[1:], rhs[1:]):
        bad = np.where(lhs[1:] != rhs[1:])[0] + 1
        raise SystemExit(f'flow rows violated at {bad[:10]}')
    # strengthen type/root cuts are extra; check second equality
    sel = np.where(d['xs'] == (1 << rootp))[0]
    assert int(np.sum(x[sel])) == P[rootp] - 4, 'second cut not met'
    # If w,g are not integral, recompute an integral (w,g) with x,f fixed.
    if (np.max(np.abs(w - np.round(w))) > 1e-6 or
            np.max(np.abs(g - np.round(g))) > 1e-6):
        print('w,g fractional; solving fixed-(x,f) auxiliary LP for integral flow', flush=True)
        v2 = repair_wg(d, x, f, rootp)
        w = v2[d['w0']:d['w0'] + nw]; g = v2[d['g0']:d['g0'] + ng]
        print('repaired maxfrac w,g:',
              np.max(np.abs(w - np.round(w))), np.max(np.abs(g - np.round(g))), flush=True)
        if (np.max(np.abs(w - np.round(w))) > 1e-6 or
                np.max(np.abs(g - np.round(g))) > 1e-6):
            raise SystemExit('no integral (w,g) found at LP vertex')
    w = np.round(w).astype(np.int64); g = np.round(g).astype(np.int64)
    g0 = d['g0']
    # direction rows
    usage = np.zeros(N, dtype=np.int64)
    Pn_w = np.arange(n, dtype=np.int64)
    # w_idx[S,p] valid for S without p
    for p in range(n):
        Ss = np.where(((np.arange(N) >> p) & 1) == 0)[0]
        Ds = Ss | (1 << p)
        usage[Ds] += w[d['w_idx'][Ss, p]]
    assert np.all(usage <= 4), f'direction row violated max={usage.max()}'
    # conservation rows
    gp, gS, gj = g_meta(n)
    res = np.zeros((n, N), dtype=np.int64)
    for p in range(n):
        mask = ((np.arange(N) >> p) & 1) == 0
        res[p, mask] = f[d['x_idx'][mask, p]] - w[d['w_idx'][mask, p]]
    res[gp, gS] -= g
    destS = gS & ~(1 << gj)
    np.add.at(res, (gp, destS), g)
    assert np.all(res == 0), 'conservation row violated'
    print('structural integer checks: root/type/flow/direction/conservation PASS', flush=True)
    y = decompose(d, x, f, w, g, rootp)
    # verify y
    ysum = {}
    ydir = np.zeros(N, dtype=np.int64)
    for (S, p, U), c in y.items():
        assert (U & ~S) == 0 and not ((S >> p) & 1)
        ysum[(S, p)] = ysum.get((S, p), 0) + c
        ydir[U | (1 << p)] += c
    for p in range(n):
        for S in range(N):
            if (S >> p) & 1:
                continue
            i = d['x_idx'][S, p]
            assert ysum.get((S, p), 0) == int(f[i]), (S, p)
    assert np.all(ydir <= 4)
    print('decoded y: types=%d leaf_units=%d directions=%d max_dir_usage=%d' %
          (len(ysum), sum(y.values()), int((ydir > 0).sum()), int(ydir.max())), flush=True)
    print('sum_x=%d sum_f=%d total_leaves=%d' % (int(x.sum()), int(f.sum()), int(sum(y.values()))), flush=True)
    # save x,f,w,g,y
    keys = np.array([(S, p, U) for (S, p, U) in y.keys()], dtype=np.int64)
    vals = np.array([y[k] for k in y.keys()], dtype=np.int64)
    np.savez(a.out, x=x, f=f, w=w, g=g, y_keys=keys, y_vals=vals, rootp=rootp)
    print('saved', a.out, flush=True)
    print('tree decode: internal nodes of type (S,p) = x[S,p]; leaves of type (S,p) to direction U u {p} = y[S,p,U].', flush=True)
    print('coverage: by the forgoing-tree Lemma 1 (induction on the tree), any concrete residue assignment of these counts covers the full product cube; it is not feasible to enumerate the ~1e19 tuples.', flush=True)

if __name__ == '__main__':
    main()
