#!/usr/bin/env python3
"""Exact finite threshold F(kappa)>=D for n=34, r=5, kappa=2 (KSTAR).
Pure integer; items (alpha,beta) from the corrected six-entry algebra."""
from math import prod
from itertools import combinations
from fractions import Fraction as Fr
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'research'/'rstar11_analytic'))
from coefficients_gen import coeffs_from_tail
Q=[14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152,158]
K=[0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4]
R=5
d=[q-R*((1<<k)-1) for q,k in zip(Q,K)]
assert all(x>0 for x in d)
D=prod(d); x=[z-1 for z in d]; n=len(d)
suf=[1]*(n+1)
for j in range(n-1,-1,-1): suf[j]=suf[j+1]*d[j]
D_THRESH=D

def compute_items():
    items=[]
    for j in range(n):
        h=K[j]
        if h==0: continue
        M=R*suf[j+1]
        for ts in range(h):
            for T in combinations(range(j),ts):
                Tset=set(T)
                e=[1]
                for i in range(j):
                    if i in Tset: continue
                    xi=x[i]; ne=e+[0]
                    for a in range(1,len(ne)): ne[a]+=e[a-1]*xi
                    e=ne
                al=sum(e[:min(j-h,len(e)-1)+1])
                be=e[j-h+1] if j-h+1<len(e) else 0
                items.append((j,ts,M*al,M*be))
    return items

def F_from_items(items,kappa):
    return sum(min(kappa*a,b) for _,_,a,b in items)

if __name__=='__main__':
    D2,H,A,B,C=coeffs_from_tail(R,Q,K); assert D2==D
    items=compute_items()
    A_sum=sum(a for _,_,a,b in items); B_sum=sum(b for _,_,a,b in items)
    print('D',D); print('HD',int(H*D)); print('AD',int(A*D)); print('BD',int(B*D)); print('CD',int(C*D))
    print('items',len(items),'sum alpha (|T|<h only)',A_sum,'sum beta',B_sum,'sum beta==B*D',B_sum==int(B*D))
    print('D match',D2==D)
    for k in (1,2,3):
        Fn=F_from_items(items,k); print('kappa',k,'F/D',float(Fr(Fn,D)),'F>=D',Fn>=D,'F',Fn)
    F2=F_from_items(items,2)
    print('F2-D',F2-D)
    print('F2/D',Fr(F2,D)); print('float',float(Fr(F2,D)))
    print('F1/D',float(Fr(F_from_items(items,1),D)))
