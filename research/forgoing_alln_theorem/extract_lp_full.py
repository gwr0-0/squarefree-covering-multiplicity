#!/usr/bin/env python3
"""Extract a feasible point of the FULL base LP (all build() rows) at n=13 root 7,
and test the four unconditionally valid cuts on it."""
import sys, time
import numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent
D = HERE.parent
sys.path.insert(0, str(D/'n15_forgoing_milp'))
sys.path.insert(0, str(D/'n13_forgoing_milp'))
import highspy
from base_lp import base
from compact_fixed import PRIMES

def solve(d, lo, hi, keep, cost, tl):
    A = d['A'].tocsc() if keep is None else d['A'].tocsc()[keep, :]
    lb = d['lb'].copy() if keep is None else d['lb'][keep].copy()
    ub = d['ub'].copy() if keep is None else d['ub'][keep].copy()
    lb=np.where(np.isinf(lb),-highspy.kHighsInf,lb); ub=np.where(np.isinf(ub),highspy.kHighsInf,ub)
    h=highspy.Highs(); h.setOptionValue('output_flag',False); h.setOptionValue('time_limit',tl)
    h.setOptionValue('threads',1); h.setOptionValue('presolve','on')
    lp=highspy.HighsLp(); lp.num_col_=int(d['nv']); lp.num_row_=int(A.shape[0])
    lp.col_cost_=cost.astype(float); lp.col_lower_=lo.astype(float); lp.col_upper_=hi.astype(float)
    lp.row_lower_=lb.astype(float); lp.row_upper_=ub.astype(float)
    lp.a_matrix_.format_=highspy.MatrixFormat.kColwise
    lp.a_matrix_.start_=A.indptr.astype(np.int32); lp.a_matrix_.index_=A.indices.astype(np.int32); lp.a_matrix_.value_=A.data.astype(float)
    h.passModel(lp); t=time.time(); h.run(); return h,time.time()-t

def main():
    n=13; rootp=0
    d,lo,hi,keep = base(n=n,rootp=rootp,drop=())
    print('full build rows',d['nr'],'cols',d['nv'],'nx',d['nx'],flush=True)
    cost=np.zeros(d['nv']); cost[:d['nx']]=1.0
    h,tm=solve(d,lo,hi,None,cost,300)
    print('min sumx full STATUS',h.getModelStatus().name,'time',round(tm,2),'obj',h.getInfo().objective_function_value,flush=True)
    if h.getModelStatus().name!='kOptimal': return
    sol=np.array(h.getSolution().col_value); x=sol[:d['nx']]; f=sol[d['nx']:2*d['nx']]
    P=d['P']; xs=d['xs']; xp=d['xp']; nx=d['nx']
    print('sumx',x.sum(),'sumf',f.sum(),'nz x',int(np.sum(x>1e-8)),'nz f',int(np.sum(f>1e-8)))
    print('max x',x.max(),'max f',f.max(),'max var',sol.max())
    nz=np.where(x>1e-8)[0]; order=np.argsort(-x[nz])
    for j in order[:40]:
        i=int(nz[j]); S=int(xs[i]); p=int(xp[i])
        print('S',[P[k] for k in range(n) if (S>>k)&1],'p',P[p],'x',round(float(x[i]),6),'f',round(float(f[i]),6),'t',round(float(P[p]*x[i]-f[i]),6))
    print('sumx by |S|',{k:round(float(x[[int(bin(int(s)).count('1'))==k for s in xs]].sum()),4) for k in range(n)})
    # test cuts: rootf4, second, reach, boundary, ubound, globals
    ri=int(d['x_idx'][0,rootp]); print('rootf4 f[root]',f[ri])
    sel=np.where(xs==(1<<rootp))[0]; print('second sum x[{root},*]',x[sel].sum(),'target',P[rootp]-4)
    reach=((xs==0)&(xp==rootp))|((xs!=0)&((xs&(1<<rootp))!=0)); print('reach max abs x unreachable',np.abs(x[~reach]).max() if (~reach).any() else 0,'f',np.abs(f[~reach]).max())
    pop=np.array([bin(int(s)).count('1') for s in xs]); bnd=reach&(pop==n-1)
    if bnd.any():
        bvec=(4*(1<<pop[bnd])//np.array([P[int(t)] for t in xp[bnd]])).astype(float)
        print('boundary bound min slack', float(np.min(bvec-x[bnd])), 'max violation', float(np.max(x[bnd]-bvec)))
    else: print('boundary none')
    # ubound from n13 runner
    Lmax=4.0*(2**n-1); Imax=(Lmax-1)//(P[0]-1)
    U=np.zeros(1<<n,dtype=np.int64); U[0]=1; U[1<<rootp]=min(int(Imax),P[rootp]-4)
    pcN=np.array([bin(int(s)).count('1') for s in range(1<<n)])
    for k in range(2,n):
        for S in np.where((((np.arange(1<<n)) & (1<<rootp)) != 0) & (pcN == k))[0]:
            tot=0
            for q in range(n):
                if q!=rootp and ((int(S)>>q)&1): tot+=int(P[q])*int(U[int(S)^(1<<q)])
            U[int(S)]=min(int(Imax),tot)
    sel=np.where(reach)[0]; viol=float(np.max(x[sel]-U[xs[sel]].astype(float)))
    print('ubound max violation x<=U[S]:',viol,'U[{root}]',U[1<<rootp])
    Lmax=4.0*(2**n-1); Imax=(Lmax-1)//(P[0]-1); print('globals sumx',x.sum(),'<=',Imax,' sumf',f.sum(),'<=',Lmax)
    print('saved full point')
    np.savez(HERE/'lp_n13_root0_full_solution.npz',x=x,f=f,w=sol[d['w0']:d['w0']+d['nw']])
if __name__=='__main__': main()
