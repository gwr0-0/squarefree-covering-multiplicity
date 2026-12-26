#!/usr/bin/env python3
"""Exact verifier for the n=33, r=5, kappa=2 six-tuple certificates.
Pure standard library + numpy int64 for sums (all sums are small ints);
all coefficient arithmetic uses Python big integers.
Run from repository root:  python3 research/rstar11_n33_joint/verify_certificates.py
"""
import json, sys, numpy as np
from common import (D,HS,AS,BS,CS,gen_side,allowed_from_shape,G)
from itertools import product

NEG_THRESHOLD = 30750
def get_shapes():
    orb=json.load(open(str(__import__('pathlib').Path(__file__).with_name('orbits_summary.json'))))
    neg=[(tuple(p[0] for p in k),tuple(p[1] for p in k)) for k in orb['neg_orbits']]
    shapes=[]
    for oi,(r,s) in enumerate(neg):
        for Ys in gen_side(r):
            for Zs in gen_side(s):
                shapes.append((oi,r,s,Ys,Zs))
    return neg,shapes

def gap_stats(w, den):
    """w: 6x8x12 int array; returns (G, normalized gap G/(D*den), stats)."""
    W=int(w.sum()); M=int(w.max())
    px=w.sum(axis=(1,2)); py=w.sum(axis=(0,2)); pz=w.sum(axis=(0,1))
    Px=int(px.max()); Py=int(py.max()); Pz=int(pz.max())
    Lx=int(w.sum(axis=0).max()); Ly=int(w.sum(axis=1).max()); Lz=int(w.sum(axis=2).max())
    A_xy=w.sum(axis=2); A_xz=w.sum(axis=1); A_yz=w.sum(axis=0)
    Ev=A_xy[:,:,None]+A_xz[:,None,:]+A_yz[None,:,:]-w
    Pv=px[:,None,None]+py[None,:,None]+pz[None,None,:]
    E=int(Ev.max()); J=int((Pv+2*Ev).max())
    Gval=(2*(D-HS)*(W-5*Lx-5*M)-(2*AS-D)*(Px+Py+Pz)-2*(BS-D)*E-D*J
          -2*(AS+BS)*(Lx+Ly+Lz+M)-8*CS*M)
    return Gval, (Gval/(D*den) if den else None), dict(W=W,M=M,Px=Px,Py=Py,Pz=Pz,Lx=Lx,Ly=Ly,Lz=Lz,E=E,J=J)

def main():
    neg,shapes=get_shapes()
    data=np.load(str(__import__('pathlib').Path(__file__).with_name('certificates.npz')),allow_pickle=False)
    cert=data['weights']; allow=data['allowed']; den=int(data['den'])
    assert cert.shape==(len(shapes),576), (cert.shape,len(shapes))
    assert allow.shape==cert.shape
    bad=0; mini=None; mininfo=None
    for i,(oi,r,s,Ys,Zs) in enumerate(shapes):
        w=cert[i].reshape(6,8,12).astype(np.int64)
        a=allow[i].reshape(6,8,12).astype(bool)
        # shape mask matches the regenerated shape
        allow2=np.array(allowed_from_shape(Ys,Zs),dtype=bool)
        assert np.array_equal(a,allow2), i
        assert np.all(w[~a]==0), i
        Gv,ng,st=gap_stats(w,den)
        if Gv<=0:
            bad+=1; print('FAIL shape',i,oi,r,s,float(ng))
        if mini is None or ng<mini:
            mini=ng; mininfo=(i,oi,r,s,st,Gv)
    print('verified',len(shapes),'shape classes; failures',bad)
    print('min robust gap/D =',mini,'at',mininfo[1:4])
    print('min robust gap =',mininfo[5],'STATS',mininfo[4])
    assert bad==0
    print('PASS exact kappa=2 joint certificates for all',len(shapes),'shape classes')
    return 0

if __name__=='__main__':
    sys.exit(main())
