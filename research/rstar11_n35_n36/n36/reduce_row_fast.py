#!/usr/bin/env python3
"""Exact line-disjunction reduction for one p=11,n=36 row and one weight.

For a G-invariant integer weight w0 compute, with Python big integers, for
every triple orbit t the threshold T_t and bad-line superset Z_t.  Every
5-line set not contained in any G-image of a Z_t has G_S(w0)>0.  Enumerate
the full-G orbits of the 5-subsets of the Z_t (representatives and no
images are needed because the key is G-canonical).
"""
import sys, json, time, argparse, hashlib
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fast_builder  # lightweight equivalent triple structure
import common
from common import core, G, trisym


def top5(vals):
    return sorted((int(x) for x in vals), reverse=True)[:5]


def reduce_row(row, w, p=5, q=2, verbose=True):
    t0 = time.time()
    w = np.asarray(w, dtype=np.int64).reshape(common.N)
    mask = common.mask_of(row)
    assert np.all(w[~mask] == 0), 'weight outside mask'
    S = trisym.build(mask)
    # exact stabiliser check: w constant on every cell orbit
    inv = True
    for o in range(S['NO']):
        vals = w[np.asarray(S['orbit_cells'][o], dtype=np.int64)]
        if len(set(int(x) for x in vals)) != 1:
            inv = False
            break
    assert inv, 'weight is not G-invariant'
    from lp_kappa_del import threshold_num
    Lam = int(threshold_num(p, q))
    st = core.get_stats(w, True)
    C0 = core.c0_from_stats(st, p, q, Lam)
    if verbose:
        print('row', row, 'p,q', p, q, 'mask', int(mask.sum()), 'orbit-reps', S['NO'],
              'triples', len(S['triples']), 'W', int(st['W']), 'invariant', inv, flush=True)
    badZ = {}
    ndpos = 0
    negD = 0
    for ti, tr in enumerate(S['triples']):
        v, i, j, k = tr['v'], tr['i'], tr['j'], tr['k']
        const, gl, hp, aux = core.triple_gains(w, v, i, j, k, exact=True, p=p, q=q, Lam=Lam)
        gls = [int(x) for x in gl]
        topp = sum(top5(hp))
        top5l = sum(sorted(gls, reverse=True)[:5])
        T = int(C0) - int(const) - topp
        D = top5l - T
        if D <= 0:
            negD += 1
            continue
        ndpos += 1
        srt = sorted(gls, reverse=True)
        Z = []
        for l in range(96):
            others = sorted((gls[x] for x in range(96) if x != l), reverse=True)[:4]
            if gls[l] + sum(others) >= T:
                Z.append(l)
        badZ.setdefault(tuple(Z), []).append(ti)
        if verbose and ndpos % 20 == 0:
            print('  row', row, 'triples processed', ti + 1, 'D>0', ndpos, flush=True)
    if verbose:
        print('row', row, 'D>0', ndpos, 'D<=0', negD, 'distinct Z', len(badZ),
              'time', round(time.time() - t0, 1), flush=True)
    ycol, zcol, ys, zs = common.line_colors(row)
    allkeys = {}
    for Z in badZ:
        reps, keys = common.enumerate_line_orbits([common.edge_of(l) for l in Z], 5, ycol, zcol)
        for es in reps:
            key = common.canonical_line_key(es, ycol, zcol)
            allkeys.setdefault(key, tuple(sorted(common.line_of(y, z) for y, z in es)))
    reps = sorted([list(v) for v in allkeys.values()])
    meta = dict(row=row, p=p, q=q, Lam=str(Lam), mask_size=int(mask.sum()), weight_sum=int(st['W']),
                C0=str(int(C0)), triple_orbits=len(S['triples']),
                triples_D_positive=ndpos, triples_D_nonpositive=negD,
                distinct_Z=[dict(size=len(Z), count=len(tis)) for Z, tis in badZ.items()],
                Z_sizes_and_counts=sorted([(len(Z), len(tis)) for Z, tis in badZ.items()]),
                bad_line_orbits=len(reps), yclasses=ys, zclasses=zs,
                ycol=ycol, zcol=zcol,
                weight_sha256=hashlib.sha256(w.tobytes()).hexdigest(),
                seconds=time.time() - t0)
    return reps, meta


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--row', type=int, required=True)
    ap.add_argument('--weights', type=str, required=True)
    ap.add_argument('--tag', type=str, default='')
    ap.add_argument('--p', type=int, default=5)
    ap.add_argument('--q', type=int, default=2)
    a = ap.parse_args()
    z = np.load(a.weights)
    w = z['w']
    reps, meta = reduce_row(a.row, w, p=a.p, q=a.q)
    tag = a.tag or f'row{a.row}'
    json.dump(reps, open(HERE / f'bad_line_orbits_{tag}.json', 'w'))
    json.dump(meta, open(HERE / f'reduce_{tag}.json', 'w'), indent=1)
    print(json.dumps(meta, indent=1))
