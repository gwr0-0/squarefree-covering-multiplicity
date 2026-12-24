#!/usr/bin/env python3
"""Extract an explicit feasible point of the reduced base LP at n=13, root 7 (rank 0).
Uses the audited compact_fixed.build via the n13 local base_lp wrapper.
"""
import sys, time, json
import numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent
D = HERE.parent
sys.path.insert(0, str(D/'n15_forgoing_milp'))
sys.path.insert(0, str(D/'n13_forgoing_milp'))
import highspy
from base_lp import base
from compact_fixed import PRIMES

def solve(d, lo, hi, keep, cost, tl=240.0):
    A = d['A'].tocsc()[keep, :]
    lb = d['lb'][keep].copy(); ub = d['ub'][keep].copy()
    lb = np.where(np.isinf(lb), -highspy.kHighsInf, lb)
    ub = np.where(np.isinf(ub),  highspy.kHighsInf, ub)
    h = highspy.Highs(); h.setOptionValue('output_flag', False)
    h.setOptionValue('time_limit', tl); h.setOptionValue('threads', 1)
    h.setOptionValue('presolve', 'on')
    lp = highspy.HighsLp(); lp.num_col_ = int(d['nv']); lp.num_row_ = int(A.shape[0])
    lp.col_cost_ = cost.astype(float); lp.col_lower_ = lo.astype(float); lp.col_upper_ = hi.astype(float)
    lp.row_lower_ = lb.astype(float); lp.row_upper_ = ub.astype(float)
    lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
    lp.a_matrix_.start_ = A.indptr.astype(np.int32)
    lp.a_matrix_.index_ = A.indices.astype(np.int32)
    lp.a_matrix_.value_ = A.data.astype(float)
    h.passModel(lp); t=time.time(); h.run()
    return h, time.time()-t

def main():
    n=13; rootp=0
    d,lo,hi,keep = base(n=n, rootp=rootp, drop={'strengthened','dir','card'})
    print('model rows', keep.sum(), 'cols', d['nv'], 'nx', d['nx'], 'n', n, flush=True)
    nx=d['nx']; nv=d['nv']
    print('feasibility solve (zero cost)', flush=True)
    h,tm = solve(d,lo,hi,keep,np.zeros(nv))
    print('status', h.getModelStatus().name, 'time', round(tm,2), flush=True)
    sol0=np.array(h.getSolution().col_value)
    print('nz x', int(np.sum(sol0[:nx]>1e-9)), 'nz f', int(np.sum(sol0[nx:2*nx]>1e-9)),
          'max x', float(sol0[:nx].max()), 'max f', float(sol0[nx:2*nx].max()), flush=True)
    # minimize sum x
    cost=np.zeros(nv); cost[:nx]=1.0
    print('min sum_x solve', flush=True)
    h2,tm2 = solve(d,lo,hi,keep,cost)
    print('status', h2.getModelStatus().name, 'time', round(tm2,2), flush=True)
    info=h2.getInfo()
    print('objective', info.objective_function_value, 'iters', info.simplex_iteration_count, flush=True)
    sol=np.array(h2.getSolution().col_value)
    x=sol[:nx].copy(); f=sol[nx:2*nx].copy()
    xs=d['xs']; xp=d['xp']; P=d['P']
    nz=np.where(x>1e-8)[0]
    print('nonzero x types:', len(nz), 'sumx', x.sum(), 'sumf', f.sum())
    order=np.argsort(-x[nz])
    for j in order[:60]:
        i=int(nz[j]); S=int(xs[i]); p=int(xp[i])
        print('S', [P[k] for k in range(n) if (S>>k)&1], 'p', P[p], 'x', round(float(x[i]),6),
              'f', round(float(f[i]),6), 't', round(float(P[p]*x[i]-f[i]),6))
    print('nonzero x by split prime:', {int(P[p]): int(np.sum(x[(xp==p)]>1e-8)) for p in range(n)})
    print('sum x by |S|:', {k: round(float(x[[int(bin(int(s)).count('1'))==k for s in xs]].sum()),4) for k in range(n)})
    # write json of the solution
    np.savez(HERE/'lp_n13_root0_solution.npz', x=x, f=f, w=sol[d['w0']:d['w0']+d['nw']])
    print('saved')

if __name__=='__main__':
    main()
