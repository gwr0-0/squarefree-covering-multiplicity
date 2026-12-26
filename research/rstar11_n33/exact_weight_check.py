#!/usr/bin/env python3
"""Exact integer verification of the nonuniform n=33 exception weight.

Weight entries in n33_exception_weight.json are integers standing for the
rational weight wi/8.  The robust gap uses only the fact that five yz boxes
remove at most five x-lines and five xyz boxes remove at most five points.
"""
from itertools import product
from fractions import Fraction
import json, os
from coefficients_gen import coeffs_from_tail

r=5; QP=(6,8,12); q1,q2,q3=QP
Q=(14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152)
K=(0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4)
D,H,A,B,C=coeffs_from_tail(r,Q,K)
# exact integer coefficients scaled by D (coeffs_from_tail returns H/D etc)
Hs,As,Bs,Cs=H*D,A*D,B*D,C*D
assert all(x.denominator==1 for x in (Hs,As,Bs,Cs))
Hs,As,Bs,Cs=map(int,(Hs,As,Bs,Cs))
D=int(D)

pts=list(product(range(q1),range(q2),range(q3)))
here=os.path.dirname(os.path.abspath(__file__))
data=json.load(open(os.path.join(here,'n33_exception_weight.json')))
assert data['weights'].__len__()==len(pts)==576
wi=data['weights']
assert len(set(wi))<=9 and min(wi)>=0 and max(wi)<=8
# canonical xy, xz support check
for i,(x,y,z) in enumerate(pts):
    if (x==2 and y<5) or (x==1 and z<5):
        assert wi[i]==0, ('positive weight on known covered prefix',x,y,z,wi[i])

W0=sum(wi); M=max(wi)
Px=max(sum(wi[i] for i,(x,y,z) in enumerate(pts) if x==a) for a in range(q1))
Py=max(sum(wi[i] for i,(x,y,z) in enumerate(pts) if y==a) for a in range(q2))
Pz=max(sum(wi[i] for i,(x,y,z) in enumerate(pts) if z==a) for a in range(q3))
Lx=max(sum(wi[i] for i,(x,y,z) in enumerate(pts) if y==a and z==b)
       for a in range(q2) for b in range(q3))
Ly=max(sum(wi[i] for i,(x,y,z) in enumerate(pts) if x==a and z==b)
       for a in range(q1) for b in range(q3))
Lz=max(sum(wi[i] for i,(x,y,z) in enumerate(pts) if x==a and y==b)
       for a in range(q1) for b in range(q2))
E=0
for v in pts:
    ev=sum(wi[i]*(( (u[0]==v[0])+(u[1]==v[1])+(u[2]==v[2]) )-1)
           for i,u in enumerate(pts)
           if (u[0]==v[0])+(u[1]==v[1])+(u[2]==v[2])>1)
    E=max(E,ev)
P=Px+Py+Pz; L=Lx+Ly+Lz
W_robust=W0-5*Lx-5*M
robust_gap=(D-Hs)*W_robust - As*P - (As+Bs)*(L+M) - Bs*E - 4*Cs*M
print('D =',D)
print('H,A,B,C (scaled by D) =',Hs,As,Bs,Cs)
print('weight units = 1/8; integer statistics:')
print(' W0 =',W0,' M =',M)
print(' Px,Py,Pz =',Px,Py,Pz,' P =',P)
print(' Lx,Ly,Lz =',Lx,Ly,Lz,' L =',L)
print(' E =',E)
print(' robust W lower bound (after 5 x-lines + 5 points) =',W_robust)
print(' robust gap numerator (units 1/8) =',robust_gap)
print(' robust gap / D =',Fraction(robust_gap,8*D),'=',float(Fraction(robust_gap,8*D)))
assert robust_gap>0
print('PASS exact nonuniform weight: robust gap > 0 for canonical exceptional shape')
