#!/usr/bin/env python3
"""Complete exact n=33 check (standard library only).

1. Exact integer scan of the uniform weighted-prefix test over all 441
   degree pairs finds exactly six negative pairs.
2. Those six are the ordered distinct-support pairs for
   (xy all on one x value, xz all on a different x value).
3. The exact rational weight in n33_exception_weight.json (entries / 8)
   gives a positive *robust* gap for all six simultaneously (after relabeling).
   Positivity is proved for every choice of the remaining five yz and five
   xyz boxes because deleting them lowers W by at most 5*L_x+5*M.
"""
import os, sys, json
from itertools import product
from fractions import Fraction

here=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,here)
from coefficients_gen import coeffs_from_tail

r=5; QP=(6,8,12); q1,q2,q3=QP
Q=(14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152)
K=(0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4)
D,H,A,B,C=coeffs_from_tail(r,Q,K)
Hs,As,Bs,Cs=H*D,A*D,B*D,C*D
assert all(x.denominator==1 for x in (Hs,As,Bs,Cs))
Hs,As,Bs,Cs=map(int,(Hs,As,Bs,Cs)); D=int(D)

comps=[u for u in product(range(r+1),repeat=3) if sum(u)==r]
assert len(comps)==21
G=q1*q2*q3; pairvol=r*(q1+q2+q3); Lmax=sum(QP); Emax=Lmax-1
def gap(rr,ss,e):
    e0=sum(a*b for a,b in zip(rr,ss))
    t=min(q3*a+q2*b-a*b for a,b in zip(rr,ss))
    W=G-pairvol+e-r
    P=(q2*q3-r-max(0,t-e))+(q1*q3-r)+(q1*q2-r)
    return (D-Hs)*W-As*P-(As+Bs)*(Lmax+1)-Bs*Emax-4*Cs

neg=[]; worst=None
for rr in comps:
    for ss in comps:
        e0=sum(a*b for a,b in zip(rr,ss))
        w=min(gap(rr,ss,e) for e in range(e0,pairvol+1))
        if w<0: neg.append((rr,ss,w))
        if worst is None or w<worst[0]: worst=(w,rr,ss)
print('uniform test: 441 degree pairs; negative pairs =',len(neg))
for rr,ss,w in neg:
    print('  neg',rr,ss,'gap/D =',float(Fraction(w,D)))
    # degree pair must have 5 at one x value and 0 elsewhere, with distinct support
    assert sorted(rr)==[0,0,5] and sorted(ss)==[0,0,5]
    assert rr.index(5)!=ss.index(5)
    assert sum(rr)==sum(ss)==5
print('uniform minimum gap/D =',float(Fraction(worst[0],D)),'at',worst[1:])
assert len(neg)==6
# all non-exceptional pairs have a strictly positive worst-case uniform gap
negset={(rr,ss) for rr,ss,w in neg}
npos=0
for rr in comps:
    for ss in comps:
        if (rr,ss) in negset: continue
        e0=sum(a*b for a,b in zip(rr,ss))
        assert all(gap(rr,ss,e)>0 for e in range(e0,pairvol+1))
        npos+=1
assert npos==435
print('uniform test: 435 remaining degree pairs all have strictly positive gap')

# Load canonical weight table and verify it.
pts=list(product(range(q1),range(q2),range(q3)))
wi=json.load(open(os.path.join(here,'n33_exception_weight.json')))['weights']
assert len(wi)==G==576 and all(isinstance(v,int) and 0<=v<=8 for v in wi)
for i,(x,y,z) in enumerate(pts):
    if (x==2 and y<5) or (x==1 and z<5): assert wi[i]==0
W0=sum(wi); M=max(wi)
Px=max(sum(wi[i] for i,(x,y,z) in enumerate(pts) if x==a) for a in range(q1))
Py=max(sum(wi[i] for i,(x,y,z) in enumerate(pts) if y==a) for a in range(q2))
Pz=max(sum(wi[i] for i,(x,y,z) in enumerate(pts) if z==a) for a in range(q3))
Lx=max(sum(wi[i] for i,(x,y,z) in enumerate(pts) if y==a and z==b) for a in range(q2) for b in range(q3))
Ly=max(sum(wi[i] for i,(x,y,z) in enumerate(pts) if x==a and z==b) for a in range(q1) for b in range(q3))
Lz=max(sum(wi[i] for i,(x,y,z) in enumerate(pts) if x==a and y==b) for a in range(q1) for b in range(q2))
E=max(sum(wi[i]*((u[0]==v[0])+(u[1]==v[1])+(u[2]==v[2])-1)
          for i,u in enumerate(pts)
          if (u[0]==v[0])+(u[1]==v[1])+(u[2]==v[2])>1)
      for v in pts)
P=Px+Py+Pz; L=Lx+Ly+Lz
Wrob=W0-5*Lx-5*M
rob=(D-Hs)*Wrob-As*P-(As+Bs)*(L+M)-Bs*E-4*Cs*M
print('weight units = 1/8:')
print(' W0,M =',W0,M,' P =',P,'(Px,Py,Pz)=',(Px,Py,Pz))
print(' L =',L,'(Lx,Ly,Lz)=',(Lx,Ly,Lz),' E =',E)
print(' robust W numerator =',Wrob)
print(' robust gap numerator =',rob)
print(' robust gap / D =',Fraction(rob,8*D),'=',float(Fraction(rob,8*D)))
assert Wrob>0 and rob>0
# The six negative pairs are all obtained by relabeling x-values from (rr,ss)=((0,0,5),(0,5,0)).
canon=((0,0,5),(0,5,0))
assert canon in [(rr,ss) for rr,ss,w in neg]
print('PASS N=33: uniform gap > 0 on 435 pairs; exact nonuniform robust gap > 0 on all 6 exceptions')
print('Therefore no 5-admissible cover exists at p1=11 for n=33 (and by lifting for all n<=33).')
