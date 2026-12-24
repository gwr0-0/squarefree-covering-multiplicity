#!/usr/bin/env python3
"""LP relaxations of the base compact (x,f,w,g) model, no saturation variables."""
import sys, time
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import highspy
from compact_fixed import build, PRIMES

def base(n=12, rootp=1, drop=()):
    P=list(PRIMES[:n]); d=build(P)
    lo=d['lo'].copy(); hi=d['hi'].copy()
    nx=d['nx']; N=1<<n; nw=d['nw']; f0=d['f0']; w0=d['w0']; g0=d['g0']
    # root prime restriction
    if rootp>=0:
        for p in range(n):
            if p!=rootp: hi[int(d['x_idx'][0,p])]=0.0
    keep=np.ones(d['nr'],bool)
    for s in drop:
        if s=='strengthened': keep[d['type0']:d['type0']+nx]=False
        elif s=='wcap': hi[w0:w0+nw]=np.inf
        elif s=='dir': keep[d['dir0']:d['dir0']+(N-1)]=False
        elif s=='flow': keep[d['flow0']:d['flow0']+(N-1)]=False
        elif s=='cons': keep[d['cons0']:d['cons0']+n*(1<<(n-1))]=False
        elif s=='card': keep[d['cardrow']]=False
    if drop:
        lo=lo; hi=hi
    return d,lo,hi,keep

def solve(d,lo,hi,keep=None,tl=120,presolve='on',simplex='choose'):
    A=d['A'].tocsc() if keep is None else d['A'].tocsc()[keep,:]
    lb=d['lb'].copy(); ub=d['ub'].copy()
    if keep is not None: lb=lb[keep]; ub=ub[keep]
    lb=np.where(np.isinf(lb),-highspy.kHighsInf,lb); ub=np.where(np.isinf(ub),highspy.kHighsInf,ub)
    h=highspy.Highs(); h.setOptionValue('output_flag',False); h.setOptionValue('time_limit',tl); h.setOptionValue('threads',1)
    h.setOptionValue('presolve',presolve)
    if simplex!='choose': h.setOptionValue('simplex_strategy',simplex)
    lp=highspy.HighsLp(); lp.num_col_=int(d['nv']); lp.num_row_=int(A.shape[0])
    lp.col_cost_=np.zeros(d['nv']); lp.col_lower_=lo.astype(float); lp.col_upper_=hi.astype(float)
    lp.row_lower_=lb.astype(float); lp.row_upper_=ub.astype(float)
    lp.a_matrix_.format_=highspy.MatrixFormat.kColwise
    lp.a_matrix_.start_=A.indptr.astype(np.int32); lp.a_matrix_.index_=A.indices.astype(np.int32); lp.a_matrix_.value_=A.data.astype(float)
    h.passModel(lp); t=time.time(); h.run()
    return h,time.time()-t

if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 12
    rootp=int(sys.argv[2]) if len(sys.argv)>2 else 1
    drop=set(sys.argv[3].split(',')) if len(sys.argv)>3 and sys.argv[3] else set()
    pres=sys.argv[4] if len(sys.argv)>4 else 'on'
    d,lo,hi,keep=base(n=n,rootp=rootp,drop=drop)
    h,tm=solve(d,lo,hi,keep if drop else None,presolve=pres)
    info=h.getInfo()
    print('n',n,'rootp',rootp,'drop',sorted(drop),'presolve',pres,'status',h.getModelStatus().name,'time',round(tm,2),'rows',(keep.sum() if drop else d['nr']),'iters',info.simplex_iteration_count)
    try:
        print('DualRayExist',h.getDualRayExist())
        st2,has,ray=h.getDualRay()
        if has: print('ray len',len(ray),'nnz',int(np.sum(np.abs(np.asarray(ray))>1e-12)))
    except Exception as e: print('dualray err',repr(e))
