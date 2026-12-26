#!/usr/bin/env python3
"""Shared exact data and shape enumeration for the n=34 kappa=2 joint run."""
import sys, itertools, json
from pathlib import Path
from functools import lru_cache
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'research'/'rstar11_analytic'))
from coefficients_gen import coeffs_from_tail
Q=_Q=[14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152,158]
K=_K=[0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4]
D,H,A,B,C=coeffs_from_tail(5,Q,K)
HS=int(H*D); AS=int(A*D); BS=int(B*D); CS=int(C*D)
assert H*D==HS and A*D==AS and B*D==BS and C*D==CS
G=6*8*12
MASKS=list(range(1,64))
BITS=[tuple(i for i in range(6) if (m>>i)&1) for m in MASKS]
NX,NY,NZ=6,8,12

@lru_cache(None)
def gen_shapes(r):
    """All multisets of nonzero {0..5}-masks with column sums r.
    Return tuple of tuples (sorted masks); independent of n33 code."""
    r=tuple(r)
    if sum(r)==0: return ((),)
    out=[]; used=[]
    def rec(idx, rem):
        if idx==63:
            if sum(rem)==0: out.append(tuple(sorted(used)))
            return
        b=BITS[idx]
        mx=min(rem[i] for i in b)
        for c in range(mx+1):
            if c: used.extend([MASKS[idx]]*c)
            if c:
                nr=list(rem)
                for i in b: nr[i]-=c
            else:
                nr=list(rem)
            rec(idx+1, nr)
            if c: del used[-c:]
    rec(0,r)
    return tuple(out)

def allowed_array(Ys,Zs):
    """Ys,Zs: tuples of masks over the 6 x-values. Returns bool (6,8,12)."""
    allow=np.ones((6,8,12),dtype=bool)
    for j,m in enumerate(Ys):
        for i in BITS[m-1]:
            allow[i,j,:]=False
    for k,m in enumerate(Zs):
        for i in BITS[m-1]:
            allow[i,:,k]=False
    return allow

def stats(w):
    """Exact max statistics for a nonnegative integer 6x8x12 table."""
    w=np.asarray(w,dtype=np.int64)
    W=int(w.sum()); mx=int(w.max())
    px=w.sum(axis=(1,2)); py=w.sum(axis=(0,2)); pz=w.sum(axis=(0,1))
    Px=int(px.max()); Py=int(py.max()); Pz=int(pz.max())
    Lx=int(w.sum(axis=0).max()); Ly=int(w.sum(axis=1).max()); Lz=int(w.sum(axis=2).max())
    Axy=w.sum(axis=2); Axz=w.sum(axis=1); Ayz=w.sum(axis=0)
    Ev=Axy[:,:,None]+Axz[:,None,:]+Ayz[None,:,:]-w
    Pv=px[:,None,None]+py[None,:,None]+pz[None,None,:]
    E=int(Ev.max()); J=int((Pv+2*Ev).max())
    return dict(W=W,M=mx,Px=Px,Py=Py,Pz=Pz,Lx=Lx,Ly=Ly,Lz=Lz,E=E,J=J)

def robust_gap(st):
    """G for weight w, using its exact M (no denominator)."""
    W=st['W']; M=st['M']
    return (2*(D-HS)*(W-5*st['Lx']-5*M)
            -(2*AS-D)*(st['Px']+st['Py']+st['Pz'])
            -2*(BS-D)*st['E']-D*st['J']
            -2*(AS+BS)*(st['Lx']+st['Ly']+st['Lz']+M)-8*CS*M)
