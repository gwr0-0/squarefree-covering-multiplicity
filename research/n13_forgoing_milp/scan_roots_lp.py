#!/usr/bin/env python3
"""n=13 base compact LP (reduced: drop strengthened,dir,card) for every fixed root."""
import sys, time, numpy as np
sys.path.insert(0, '.')
from base_lp import base, solve
out = open('log_scan_roots_lp.log','a')
for r in range(13):
    t=time.time()
    d,lo,hi,keep = base(n=13, rootp=r, drop={'strengthened','dir','card'})
    h,tm = solve(d,lo,hi,keep,tl=120,presolve='on')
    st=h.getModelStatus().name
    print(f'n 13 rootp {r} drop [card,dir,strengthened] status {st} time {tm:.2f} rows {int(keep.sum())} iters {h.getInfo().simplex_iteration_count}', file=out, flush=True)
out.close()
