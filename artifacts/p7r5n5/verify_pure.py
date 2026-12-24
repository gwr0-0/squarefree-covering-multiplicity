#!/usr/bin/env python3
"""Pure-Python exact verifier for n=5 r=5 family. Modes: free | full."""
import sys,math,itertools
mode=sys.argv[1]; path=sys.argv[2]
P=[7,11,13,17,19]; q=[x-5 for x in P]; NN=5
rows={}
for line in open(path):
    a=list(map(int,line.split()));
    if not a: continue
    mask=a[0]; bs=a[1:]
    assert len(bs)==5 and mask.bit_count()>=2 and mask not in rows
    rows[mask]=bs
assert len(rows)==26
if mode=='free':
    R=q; shift=0
    strides=[math.prod(R[:i]) for i in range(NN)]; N=math.prod(R)
else:
    R=P; shift=5
    strides=[math.prod(R[:i]) for i in range(NN)]; N=math.prod(R)
cov=bytearray(N); nb=0
if mode=='full':
    for i in range(NN):
        for r in range(5):
            nb+=1
            for x in range(N):
                if (x//strides[i])%P[i]==r: cov[x]+=1
for mask,bs in rows.items():
    for b in bs:
        if b<0: continue
        nb+=1; t=b; digs=[None]*NN
        for i in range(NN):
            if mask>>i&1:
                digs[i]=t%q[i]+shift; t//=q[i]
        assert t==0
        for rest in itertools.product(*[range(R[i]) for i in range(NN) if not (mask>>i&1)]):
            j=0; x=0
            for i in range(NN):
                if mask>>i&1: d=digs[i]
                else: d=rest[j]; j+=1
                x+=d*strides[i]
            cov[x]+=1
holes=sum(1 for x in cov if x==0)
print(f'{mode.upper()} VERIFY {path}: N={N} holes={holes} boxes={nb} max={max(cov)} min={min(cov)}')
print('hist', ' '.join(f'{i}:{c}' for i,c in enumerate(__import__('collections').Counter(cov).items()) if False))
from collections import Counter
print('hist', sorted(Counter(cov).items()))
