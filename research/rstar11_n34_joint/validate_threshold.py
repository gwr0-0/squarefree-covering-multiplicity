#!/usr/bin/env python3
"""Fast exact validation of the n=34 alpha/beta threshold formulas.
For j=0..10 enumerate every U subset directly; for all j verify the global
A,B,C identities using the elementary-symmetric-polynomial coefficient form."""
import json, sys
from itertools import combinations
from math import prod
from common import Q,K,D,H,A,B,C
r=5
d=[q-r*((1<<k)-1) for q,k in zip(Q,K)]
x=[z-1 for z in d]; n=len(d)

def esym_coeffs(arr):
    """coeffs of prod_i ((arr_i) + z) in z; returns list c[s]=sum_{|U|=s}prod_{i notin U} arr_i"""
    c=[1]
    for a in arr:
        nc=[0]*(len(c)+1)
        for s,v in enumerate(c):
            nc[s]+=v*a; nc[s+1]+=v
        c=nc
    return c

# global A,B,C identities
sumA=sumB=sumC=0
for j in range(n):
    h=K[j]
    M=5*prod(d[j+1:])
    c=esym_coeffs(x[:j])
    sumA+=M*sum(c[s]*(1<<s) for s in range(h,len(c)))
    if h>=1:
        sumB+=M*c[h-1]*(1<<(h-1)) if h-1<len(c) else 0
        sumC+=M*c[h-2]*(1<<(h-2)) if h>=2 and h-2<len(c) else 0
print('global A,B,C identities (incl. h=0 A term):',sumA==int(A*D),sumB==int(B*D),sumC==int(C*D))
assert sumA==int(A*D) and sumB==int(B*D) and sumC==int(C*D)

errs=0; checked=0
for j in range(0,11):
    h=K[j]
    if h==0: continue
    M=5*prod(d[j+1:])
    # enumerate all U subsets of 0..j-1 as bitmasks; g_U = M*prod_{i notin U} x_i
    gall=[]
    for U in range(1<<j):
        p=M
        for i in range(j):
            if not (U>>i)&1: p*=x[i]
        gall.append(p)
    # alpha formula via elementary symmetric of full x[:j]
    e=[1]
    for xi in x[:j]:
        ne=e+[0]
        for a in range(1,len(ne)): ne[a]+=e[a-1]*xi
        e=ne
    for ts in range(h):
        for T in combinations(range(j),ts):
            Tm=sum(1<<i for i in T)
            Tset=set(T); et=[1]
            for i in range(j):
                if i in Tset: continue
                ne=et+[0]
                for a in range(1,len(ne)): ne[a]+=et[a-1]*x[i]
                et=ne
            al=M*sum(et[:j-h+1])
            be=M*(et[j-h+1] if j-h+1<len(et) else 0)
            al2=sum(gall[U] for U in range(1<<j) if (U&Tm)==Tm and bin(U).count('1')>=h)
            be2=sum(gall[U] for U in range(1<<j) if (U&Tm)==Tm and bin(U).count('1')==h-1)
            # for a_{j,T}, U includes U=T allowed (size ts<h): condition |U|>=h only
            if al!=al2 or be!=be2:
                errs+=1
                if errs<5: print('MISMATCH',j,T,al,al2,be,be2)
            checked+=1
print('local j<=10 checks',checked,'errors',errs)
assert errs==0
json.dump({'local_checks_j_le_10':checked,'errors':0,'global_A':True,'global_B':True,'global_C':True},open(str(__import__('pathlib').Path(__file__).with_name('threshold_validation.json')),'w'),indent=1)
print('PASS n34 alpha/beta validation')
