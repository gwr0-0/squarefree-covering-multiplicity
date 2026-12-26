#!/usr/bin/env python3
"""Independent exact verifier for the n=34, p1=11, r=5, kappa=2 certificates.
Checks: exact coefficients/threshold, uniform negative-orbit set, shape-count
completeness, and every integer weight table with Python-big-integer arithmetic.
No solver output is trusted.  Usage: python3 verify_certificates.py"""
import sys, json, itertools
from collections import defaultdict
from functools import lru_cache
from math import prod
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'research'/'rstar11_analytic'))
from coefficients_gen import coeffs_from_tail

Q=[14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152,158]
K=[0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4]
R=5
D,H,A,B,C=coeffs_from_tail(R,Q,K)
HS,AS,BS,CS=int(H*D),int(A*D),int(B*D),int(C*D)
assert H*D==HS and A*D==AS and B*D==BS and C*D==CS
d=[q-R*((1<<k)-1) for q,k in zip(Q,K)]
assert prod(d)==D

# ---- exact finite threshold F(2) from the item definition -----------------
from threshold_n34 import compute_items, F_from_items, D_THRESH
items=compute_items()
F2=F_from_items(items,2)
F1=F_from_items(items,1)
assert D_THRESH==D
assert F2>=D and F1<D
# cross-check the recorded alpha sums against A*D,B*D (all-T convention)
assert sum(b for _,_,a,b in items)==BS

# ---- uniform separate scan and its 255 negative S6-orbits -----------------
comps=[u for u in itertools.product(range(6),repeat=6) if sum(u)==R]
assert len(comps)==252
def sep_gap(rr,ss):
    e0=sum(a*b for a,b in zip(rr,ss))
    t=min(12*a+8*b-a*b for a,b in zip(rr,ss))
    es={e0,130}
    if e0<=t<=130: es.add(t)
    out=[]
    for e in es:
        g=(D-HS)*(441+e)-AS*(201-max(0,t-e))-(AS+BS)*27-BS*25-4*CS
        out.append((g,e))
    return min(out)
def canon(rr,ss): return tuple(sorted(zip(rr,ss)))
orb=defaultdict(list)
for rr in comps:
    for ss in comps: orb[canon(rr,ss)].append((rr,ss))
assert len(orb)==300 and sum(len(v) for v in orb.values())==63504
negk=[k for k,v in orb.items() if sep_gap(*v[0])[0]<0]
assert len(negk)==255
assert sum(len(orb[k]) for k in negk)==59832
assert 63504-59832==3672
stored=json.load(open(HERE/'orbits.json'))['neg_orbits']
reps=[(tuple(o['r']),tuple(o['s'])) for o in stored]
assert {canon(*p) for p in reps}=={canon(*orb[k][0]) for k in negk}
assert all(len(orb[canon(*p)])==o['size'] for p,o in zip(reps,stored))
assert sum(o['size'] for o in stored)==59832
meta=np.load(HERE/'shape_meta.npz')
# shape count per negative degree-pair orbit via independent DP
MASKS=list(range(1,64)); BITS=[tuple(i for i in range(6) if (m>>i)&1) for m in MASKS]
def count_shapes(rr):
    rr=tuple(rr)
    @lru_cache(None)
    def rec(idx,rem):
        if idx==63: return int(sum(rem)==0)
        b=BITS[idx]; mx=min(rem[i] for i in b); tot=0
        for c in range(mx+1):
            if c==0: tot+=rec(idx+1,rem)
            else:
                nr=list(rem)
                for i in b: nr[i]-=c
                tot+=rec(idx+1,tuple(nr))
        return tot
    return rec(0,rr)
counts=[count_shapes(reps[i][0])*count_shapes(reps[i][1]) for i in range(255)]
assert sum(counts)==34085
# metadata: orbit labels and column sums
orbmeta=meta['orb'].astype(int); ymask=meta['ymask']; zmask=meta['zmask']
ylen=meta['ylen'].astype(int); zlen=meta['zlen'].astype(int)
assert len(ymask)==34085
ptr=0
for oi in range(255):
    r,s=reps[oi]; n=counts[oi]
    assert np.all(orbmeta[ptr:ptr+n]==oi)
    ptr+=n
assert ptr==34085
for i in range(34085):
    r,s=reps[orbmeta[i]]
    cc=[0]*6
    for j in range(ylen[i]):
        for b in BITS[ymask[i,j]-1]: cc[b]+=1
    assert tuple(cc)==tuple(r), (i,'y')
    cc=[0]*6
    for j in range(zlen[i]):
        for b in BITS[zmask[i,j]-1]: cc[b]+=1
    assert tuple(cc)==tuple(s), (i,'z')

# ---- exact integer check of all weight tables -----------------------------
data=np.load(HERE/'weights.npz')
weights=data['weights']; den=int(data['den'])
assert weights.shape==(34085,576) and weights.dtype.itemsize<=4
assert int(weights.min())>=0
# map each shape to allow mask and check
def allow_from_meta(i):
    allow=np.ones((6,8,12),dtype=bool)
    for j in range(ylen[i]):
        for b in BITS[ymask[i,j]-1]: allow[b,j,:]=False
    for k in range(zlen[i]):
        for b in BITS[zmask[i,k]-1]: allow[b,:,k]=False
    return allow
bad=0; mini=None; minrow=None; ng=0
for i in range(34085):
    allow=allow_from_meta(i)
    w=weights[i].reshape(6,8,12).astype(np.int64)
    if np.any(w[~allow]!=0): bad+=1; print('support fail',i); continue
    Wv=int(w.sum()); Mv=int(w.max())
    px=w.sum(axis=(1,2)); py=w.sum(axis=(0,2)); pz=w.sum(axis=(0,1))
    Px=int(px.max()); Py=int(py.max()); Pz=int(pz.max())
    Lx=int(w.sum(axis=0).max()); Ly=int(w.sum(axis=1).max()); Lz=int(w.sum(axis=2).max())
    Axy=w.sum(axis=2); Axz=w.sum(axis=1); Ayz=w.sum(axis=0)
    Ev=Axy[:,:,None]+Axz[:,None,:]+Ayz[None,:,:]-w
    Pv=px[:,None,None]+py[None,:,None]+pz[None,None,:]
    Ev_max=int(Ev.max()); J=int((Pv+2*Ev).max())
    G=2*(D-HS)*(Wv-5*Lx-5*Mv)-(2*AS-D)*(Px+Py+Pz)-2*(BS-D)*Ev_max-D*J \
      -2*(AS+BS)*(Lx+Ly+Lz+Mv)-8*CS*Mv
    if G<=0: bad+=1; print('GAP FAIL',i,G)
    if mini is None or G<mini:
        mini=G; minrow=(i,orbmeta[i],Wv,Mv,Px+Py+Pz,Ev_max,J,Lx,Ly,Lz,den)
from fractions import Fraction
print('checked shape classes:',34085,'failures:',bad)
assert bad==0
print('min raw robust gap =',mini)
print('min robust gap / (D*den) =',float(Fraction(mini,D*den)))
print('min robust gap / D (den included in numerator) =',float(Fraction(mini,D)))
print('at shape row',minrow[0],'orbit',minrow[1],'stats W,M,P,E,J,Lx,Ly,Lz,den =',minrow[2:])
print('PASS: exact kappa=2 joint certificates for all 34085 shape classes (n=34)')
json.dump({'shape_classes':34085,'failures':bad,'min_raw_gap':str(mini),
           'min_robust_gap_over_D':float(Fraction(mini,D*den)),
           'min_robust_gap_over_D_exact':[int(Fraction(mini,D*den).numerator),int(Fraction(mini,D*den).denominator)],
           'min_at_row':int(minrow[0]),'min_at_orbit':int(minrow[1]),
           'threshold_F2_over_D':float(Fraction(F2,D)),'threshold_F2_ge_D':True,
           'negative_pairs':59832,'positive_pairs':3672,'negative_orbits':255,
           'total_shapes':34085,'den':den},open(HERE/'verify_summary.json','w'),indent=1)
(HERE/'verify_summary.json').open('a').write('\n')
