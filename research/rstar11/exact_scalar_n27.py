#!/usr/bin/env python3
from fractions import Fraction as F
from math import prod
import sys,json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from distort_r import qseq

r=5;n=27
q=[int(x) for x in qseq(n,11,r)]
# snapped schedule found by opt_r at n=27
cvals=[1.0, 1.0, 1.0, 1.555556, 1.384615, 1.263158, 1.238095, 1.185185, 1.714286, 1.652174, 1.555556, 1.454545, 1.384615, 1.365854, 2.296296, 2.129032, 2.060606, 1.897436, 1.813953, 1.714286, 1.614035, 1.57377, 1.555556, 1.522388, 3.586207, 3.272727, 2.595745]
cs=[];ks=[]
for qi,cv in zip(q,cvals):
 best=None
 for k in range(0,12):
  den=qi-r*((1<<k)-1)
  if den>=1:
   cf=F(qi,den)
   if abs(float(cf)-cv)<1e-5 or (k==0 and abs(cv-1)<1e-5):
    best=(k,cf)
 if best is None: raise RuntimeError((qi,cv))
 ks.append(best[0]);cs.append(best[1])
assert all(F(1)<=c<=q[i] for i,(c,qi) in enumerate(zip(cs,q)))
# exact Poisson-binomial P(K=k), k=0..n
P=[F(0)]*(n+1);P[0]=F(1)
U=F(0);terms=[]
for j in range(n):
 p=cs[j]/q[j];a=F(r,q[j]);d=1-1/cs[j]
 term=F(0)
 for k,prob in enumerate(P):
  val=a*((1<<k)-1)-d
  if val>0: term+=cs[j]*prob*val
 terms.append(term);U+=term
 if j<n-1:
  new=[F(0)]*(n+1)
  for k,prob in enumerate(P):
   if prob:
    new[k]+=prob*(1-p);new[k+1]+=prob*p
  P=new
print('q',q)
print('k',ks)
print('c',[str(c) for c in cs])
print('U_27 exact =',U)
print('U_27 float =',float(U))
print('1-U_27 =',float(1-U), 'sign', 'LESS' if U<1 else 'NOT LESS')
print('terms float',[round(float(t),9) for t in terms])
json.dump({'r':r,'P0':11,'n':n,'q':q,'k':ks,'c':[str(c) for c in cs],'U':str(U),'U_float':float(U)},open(HERE/'scalar_n27_exact.json','w'))
