#!/usr/bin/env python3
"""Scan base compact reduced LP (drop strengthened,dir,card) for one or more roots."""
import sys, time, argparse, resource, numpy as np
sys.path.insert(0, '.')
from base_lp import base, solve
ap = argparse.ArgumentParser()
ap.add_argument('--roots', default='0,1,2,3,4,5,6,7,8,9,10,11,12,13,14')
ap.add_argument('--tl', type=float, default=180.0)
ap.add_argument('--n', type=int, default=15)
ap.add_argument('--out', default='log_scan_roots_lp.log')
ap.add_argument('--drop', default='strengthened,dir,card')
a = ap.parse_args()
drop = set(s for s in a.drop.split(',') if s)
roots = [int(x) for x in a.roots.split(',') if x != '']
out = open(a.out, 'a')
for r in roots:
    t0 = time.time()
    d, lo, hi, keep = base(n=a.n, rootp=r, drop=drop)
    tbuild = time.time() - t0
    h, tm = solve(d, lo, hi, keep if drop else None, tl=a.tl, presolve='on')
    st = h.getModelStatus().name
    info = h.getInfo()
    rss_gb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024**3)
    print(f'n {a.n} rootp {r} drop {sorted(drop)} status {st} time {tm:.2f} wall {time.time()-t0:.2f} build {tbuild:.2f} rows {int(keep.sum()) if drop else d["nr"]} iters {info.simplex_iteration_count} maxrss_gb {rss_gb:.2f}', file=out, flush=True)
out.close()
