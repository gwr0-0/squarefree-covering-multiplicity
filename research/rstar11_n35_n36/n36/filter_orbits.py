#!/usr/bin/env python3
"""Filter an over-cover list of bad 5-line orbits by exact G_S evaluation.

Given masters (weight,p,q), an orbit S is a TRUE bad orbit for the union iff
G_S(w_i) <= 0 for every master i.  Exact Python big integers are used; the
formula is  G_S = C0 - max_t [ const_t + sum_{l in S} gl_t[l] + top5(hp_t) ],
with const/gl/hp from core.triple_gains at (w_i,p_i,q_i).  The input orbit
list must be the orbit-level intersection of the masters' Z_t over-covers.
"""
import sys, json, argparse, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common
from common import core
from lp_kappa_del import threshold_num


def master_arrays(row, wfile, p, q):
    w = np.load(HERE / wfile)['w'].astype(np.int64)
    mask = common.mask_of(row)
    assert np.all(w[~mask] == 0)
    S = common.trisym.build(mask)
    Lam = int(threshold_num(p, q))
    st = core.get_stats(w, True)
    C0 = int(core.c0_from_stats(st, p, q, Lam))
    b = []; gl = []
    for tr in S['triples']:
        const, g, hp, aux = core.triple_gains(w, tr['v'], tr['i'], tr['j'], tr['k'],
                                              exact=True, p=p, q=q, Lam=Lam)
        g = [int(x) for x in g]
        top5 = sum(sorted((int(x) for x in hp), reverse=True)[:5])
        b.append(int(const) + top5)
        gl.append(g)
    return C0, np.array(gl, dtype=object), np.array(b, dtype=object)


def filter_list(row, masters, orbit_file, out_file, verbose=True):
    t0 = time.time()
    lists = json.load(open(HERE / orbit_file))
    M = []
    for (wf, p, q) in masters:
        C0, gls, b = master_arrays(row, wf, p, q)
        M.append((C0, gls, b))
        if verbose:
            print('master', wf, p, q, 'C0 digits', len(str(C0)), 'triples', len(b),
                  'time', round(time.time() - t0, 1), flush=True)
    keep = []; drop = []
    full_bad = [0] * len(masters)
    for i, S in enumerate(lists):
        L = [int(x) for x in S]
        isbad = True
        per = []
        for mi, (C0, gls, b) in enumerate(M):
            vals = b + gls[:, L[0]] + gls[:, L[1]] + gls[:, L[2]] + gls[:, L[3]] + gls[:, L[4]]
            mx = max(vals.tolist())
            bad = (mx >= C0)
            per.append(bool(bad))
            if bad:
                full_bad[mi] += 1
            else:
                isbad = False
        if isbad:
            keep.append(L)
        else:
            drop.append(dict(L=L, per_master_bad=per))
        if verbose and (i + 1) % 100 == 0:
            print('processed', i + 1, '/', len(lists), 'keep', len(keep), 'drop', len(drop),
                  'time', round(time.time() - t0, 1), flush=True)
    json.dump(keep, open(HERE / out_file, 'w'))
    summary = dict(row=row, orbit_file=orbit_file, out_file=out_file,
                   n_input=len(lists), n_keep=len(keep), n_drop=len(drop),
                   master_true_bad=full_bad, masters=[list(m) for m in masters],
                   seconds=time.time() - t0)
    json.dump(summary, open(HERE / (Path(out_file).stem + '_summary.json'), 'w'), indent=1)
    json.dump(drop, open(HERE / (Path(out_file).stem + '_dropped.json'), 'w'))
    print(json.dumps(summary, indent=1))
    return summary


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--row', type=int, required=True)
    ap.add_argument('--masters', nargs='+', required=True,
                    help='entries wfile,p,q')
    ap.add_argument('--orbits', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    masters = []
    for s in a.masters:
        wf, p, q = s.split(',')
        masters.append((wf, int(p), int(q)))
    filter_list(a.row, masters, a.orbits, a.out)
