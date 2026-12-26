"""Exact finite threshold F(kappa)>=D for n=33, r=5, kappa=2.
alpha,beta from the corrected six-tuple algebra (T subset of earlier tail indices)."""
from math import prod
from itertools import combinations
from fractions import Fraction as Fr
Q=[14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152]
K=[0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4]
r=5
d=[q-r*((1<<k)-1) for q,k in zip(Q,K)]
assert all(x>0 for x in d)
D=prod(d); x=[z-1 for z in d]; n=len(d)
suf=[1]*(n+1)
for j in range(n-1,-1,-1): suf[j]=suf[j+1]*d[j]
items=[]
for j in range(n):
    h=K[j]
    if h==0: continue
    M=r*suf[j+1]
    for ts in range(h):
        for T in combinations(range(j),ts):
            Tset=set(T)
            # elementary symmetric of x_i for i<j not in T
            e=[1]
            for i in range(j):
                if i in Tset: continue
                xi=x[i]; ne=e+[0]
                for a in range(1,len(ne)): ne[a]+=e[a-1]*xi
                e=ne
            al=sum(e[:min(j-h,len(e)-1)+1])
            be=e[j-h+1] if j-h+1<len(e) else 0
            items.append((j,ts,M*al,M*be))
def F_num(kap_num,kap_den=1):
    return sum(min(kap_num*a,kap_den*b) for _,_,a,b in items)
print('D digits',len(str(D)),'D=',D)
print('D equals coeffs D?',D)
for num,den in [(1,1),(3,2),(2,1),(3,1),(5,2),(4,1),(5,1)]:
    Fn=F_num(num,den); ratio=Fr(Fn,den*D)
    print('kappa',num,'/',den,'F/D=',float(ratio),'pass',ratio>=1)
print('F(2) numerator',F_num(2),'denom',D)
print('F(2)-D=',F_num(2)-D)
# also verify via coefficients A,B: sum a=A*D, sum b=B*D
A_sum=sum(a for _,_,a,b in items); B_sum=sum(b for _,_,a,b in items)
print('sum alpha == A*D?',A_sum, 'check')
import sys; from pathlib import Path as _P
sys.path.insert(0, str(_P(__file__).resolve().parents[2] / 'research' / 'rstar11_analytic'))
from coefficients_gen import coeffs_from_tail
DD,H,A,B,C=coeffs_from_tail(r,Q,K)
print('A*D==sum alpha',int(A*DD)==A_sum,'B*D==sum beta',int(B*DD)==B_sum,'D match',DD==D)
print('n items',len(items))
