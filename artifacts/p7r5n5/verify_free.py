#!/usr/bin/env python3
"""Independent exact free-box verifier: n=5, r=5, p=(7,11,13,17,19), q=p-5."""
import sys,math
import numpy as np
P=[7,11,13,17,19]; q=[x-5 for x in P]; NN=5; KK=5; N=math.prod(q)
st=[math.prod(q[:i]) for i in range(NN)]
x=np.arange(N,dtype=np.int64); digs=[(x//st[i])%q[i] for i in range(NN)]
assert np.all(digs[3]*q[3]+digs[4]<q[3]*q[4]) # dummy
sel={}
for line in open(sys.argv[1]):
    a=list(map(int,line.split()));
    if not a: continue
    mask=a[0]; assert len(a)==KK+1,(line,len(a)); assert 1<=mask<(1<<NN) and mask.bit_count()>=2
    assert mask not in sel; sel[mask]=a[1:]
assert len(sel)==(1<<NN)-1-NN==26, len(sel)
cov=np.zeros(N,dtype=np.uint8); boxes=0; maxper=0; dup=False
for mask,bs in sel.items():
    good=[b for b in bs if b>=0]; boxes+=len(good); maxper=max(maxper,len(good)); dup |= len(set(good))!=len(good)
    qp=1
    for i in range(NN):
        if mask>>i&1: qp*=q[i]
    assert all(0<=b<qp for b in good),(mask,bs,qp)
    ids=np.zeros(N,dtype=np.int64); mult=1
    for i in range(NN):
        if mask>>i&1: ids+=digs[i]*mult; mult*=q[i]
    for b in good: cov+=(ids==b).astype(np.uint8)
holes=int(np.count_nonzero(cov==0)); hist=np.bincount(cov,minlength=1)
print(f"FREE VERIFY {sys.argv[1]}: N={N} holes={holes} boxes={boxes} dirs={len(sel)} maxper={maxper} dup={dup}")
print('hist',' '.join(f'{k}:{v}' for k,v in enumerate(hist) if v))
