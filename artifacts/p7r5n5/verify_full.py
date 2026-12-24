#!/usr/bin/env python3
"""Independent full-box verifier for the n=5 r=5 p1=7 family: B_5 size 323323.
Maps free residue t to true residue t+5 and adds the five singleton boxes per coordinate."""
import sys,math
import numpy as np
P=[7,11,13,17,19]; NN=5; N=math.prod(P); st=[math.prod(P[:i]) for i in range(NN)]
x=np.arange(N,dtype=np.int64); digs=[(x//st[i])%P[i] for i in range(NN)]
cov=np.zeros(N,dtype=np.uint8); boxes=0
for i in range(NN):
    for r in range(5): cov+=(digs[i]==r).astype(np.uint8); boxes+=1
for line in open(sys.argv[1]):
    a=list(map(int,line.split())); mask=a[0]; bs=[b for b in a[1:] if b>=0]
    ids=np.zeros(N,dtype=np.int64); mult=1
    for i in range(NN):
        if mask>>i&1: ids+=digs[i]*mult; mult*=P[i]
    # decode free residues from q, convert to true residue +5, then form true mixed radix id
    q=[p-5 for p in P]; tid=np.zeros(N,dtype=np.int64); mult=1; ok=np.ones(N,dtype=bool)
    for n in range(NN):
        col=(ids//math.prod(q[:n]))%q[n] if mask>>n&1 else None
        if col is not None: ok &= col>=0
        # easier build true id below
    # build true id by decoding each box label
    for b in bs:
        ids2=np.zeros(N,dtype=np.int64); mult=1; t=b
        for i in range(NN):
            if mask>>i&1:
                d=t%q[i]; t//=q[i]
                ids2+=(d+5)*mult; mult*=P[i]
            else:
                ids2+=digs[i]*mult; mult*=P[i]
        h=np.zeros(N,dtype=np.int64)
        for i in range(NN):
            pass
        cov+=(ids2==x).astype(np.uint8); boxes+=1
holes=int(np.count_nonzero(cov==0))
print(f"FULL VERIFY {sys.argv[1]}: B={N} holes={holes} boxes={boxes} max={int(cov.max())} min={int(cov.min())}")
