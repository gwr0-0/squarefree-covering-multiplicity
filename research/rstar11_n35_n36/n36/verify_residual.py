#!/usr/bin/env python3
"""Exact verifier for fixed-5-line residual point-deletion certificates.

Checks, with Python big integers, that for the integer orbit weight alpha on
the residual mask R0\\S (S the fixed five yz-lines) the bracket
  C0(w) - max_{v,i,j,k} [Lambda J_v + B(sx_i+sy_j+sz_k)
                          + sum_{l in S} gl_l(v,i,j,k) + Top5_p hp_p]
is strictly positive.  Since w is supported on R0\\S, every gl_l with l in S
is zero, so the coded PointSym evaluator (which omits the S terms) is exactly
this bracket.  Float brackets are only used for pruning with a conservative
margin; the maximum is recomputed in big integers.
"""
import sys, json, math, hashlib, argparse
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common
from common import core, trisym, G


def top5sum(vals):
    return sum(sorted(vals)[-5:])


def verify_one(row, Lsel, alpha, p=5, q=2):
    import point_robust_rem as PR
    Lsel = [int(x) for x in Lsel]
    alpha = np.asarray(alpha, dtype=np.int64)
    mask = PR.mask_after_lines(row, Lsel)
    Sres = trisym.build(mask.reshape(common.N))
    GS = PR.PointSym(Sres, p, q)
    if len(alpha) != GS.O:
        return dict(ok=False, error=f'alpha len {len(alpha)} != O {GS.O}')
    co = GS.co
    w = alpha[co]
    supp = bool(np.all(w >= 0) and np.any(w > 0) and np.all(w[~mask.reshape(common.N)] == 0)
                and np.all(w[np.isin(np.arange(common.N) % 96, np.array(Lsel, dtype=np.int64))] == 0))
    if not supp:
        return dict(ok=False, error='support failure')
    st = core.get_stats(w, True)
    C0 = core.c0_from_stats(st, p, q, GS.Lam)
    W = int(st['W'])
    schedule = G.get_sched('4')
    A, B, C, F, H, Lam = G.coeffs(p, q, schedule, GS.Lam)
    LIMIT = (Lam * 16 + 3 * B + 10 * (A + Lam * 16 + 3 * B)) * W + 1
    margin = math.ldexp(float(LIMIT), -30)
    Gf, arg, vals, gsel, P = GS.eval_float(alpha.astype(float), want_pieces=False)
    cand = set(int(x) for x in np.flatnonzero(vals >= float(C0) - 3.0 * margin))
    cand.add(int(np.argmax(vals)))
    cand = sorted(cand)
    best = None
    best_arg = None
    for ti in cand:
        tr = Sres['triples'][int(ti)]
        v, i, j, k = tr['v'], tr['i'], tr['j'], tr['k']
        const, gl, hp, aux = core.triple_gains(w, v, i, j, k, exact=True, p=p, q=q, Lam=GS.Lam)
        br = int(const) + top5sum([int(x) for x in hp])
        # line sum for S is identically zero because w vanishes on S
        if best is None or br > best:
            best = br
            best_arg = [int(v), int(i), int(j), int(k)]
    if best is None:
        return dict(ok=False, error='no exact candidate')
    gap = int(C0) - int(best)
    pruned_ok = bool(gap > 4.0 * margin)
    rec = dict(row=int(row), p=int(p), q=int(q), Lsel=Lsel, ok=bool(gap > 0 and pruned_ok), W=W, O=GS.O,
               NT=GS.NT, mask_size=int(mask.sum()), n_candidates=int(len(cand)),
               n_triples_pruned=int(GS.NT - len(cand)), C0=str(int(C0)),
               max_bracket_exact=str(best), exact_gap=str(gap), max_arg=best_arg,
               margin=repr(margin), margin_ratio=float(gap / margin),
               norm=float(gap / (p * q * float(schedule['D']) * W)),
               support_ok=supp, pruned_ok=pruned_ok, max_float=str(float(vals.max())),
               weight_sha256=hashlib.sha256(w.astype(np.int64).tobytes()).hexdigest())
    if not pruned_ok:
        rec['error'] = 'exact gap not safely above float error margin'
    return rec


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--row', type=int, required=True)
    ap.add_argument('--results', type=str, required=True)
    ap.add_argument('--out', type=str, required=True)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--p', type=int, default=5)
    ap.add_argument('--q', type=int, default=2)
    ap.add_argument('--kappa-overrides', type=str, default='',
                    help='comma list idx:p/q verified at a different kappa')
    a = ap.parse_args()
    from multiprocessing import Pool
    recs = json.load(open(HERE / a.results))
    tasks = [r for r in recs if r.get('ok')]
    override = {}
    if a.kappa_overrides:
        for item in a.kappa_overrides.split(','):
            idx, kk = item.split(':')
            pp, qq = kk.split('/')
            override[int(idx)] = (int(pp), int(qq))
    out = []
    if a.workers <= 1:
        for r in tasks:
            pp, qq = override.get(r.get('rep_idx'), (a.p, a.q))
            rr = verify_one(a.row, r['Lsel'], r['alpha_int'], p=pp, q=qq)
            rr['idx'] = r.get('rep_idx')
            out.append(rr)
    else:
        with Pool(a.workers) as pool:
            args = []
            for r in tasks:
                pp, qq = override.get(r.get('rep_idx'), (a.p, a.q))
                args.append((a.row, r['Lsel'], r['alpha_int'], pp, qq))
            for r, rr in zip(tasks, pool.starmap(verify_one, args)):
                rr['idx'] = r.get('rep_idx')
                out.append(rr)
    out.sort(key=lambda x: x.get('idx', -1))
    json.dump(out, open(HERE / a.out, 'w'), indent=1)
    pos = sum(1 for x in out if x.get('ok'))
    print('verified', pos, 'of', len(out), 'positive proposals', len(tasks), 'total records', len(recs))
    if out:
        print('min norm', min(x.get('norm', -1e300) for x in out),
              'min margin ratio', min(x.get('margin_ratio', -1) for x in out))
    print('ALL PASS' if pos == len(tasks) == len(recs) else 'INCOMPLETE')
