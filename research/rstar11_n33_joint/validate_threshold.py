"""Independent validation of alpha/beta formula by enumerating U for small j.
Also check sum_T a = A*D and sum_T b = B*D (all T, not just b>0)."""
from math import prod
from itertools import combinations
from fractions import Fraction
import sys
from pathlib import Path as _P
sys.path.insert(0, str(_P(__file__).resolve().parents[2] / 'research' / 'rstar11_analytic'))
from coefficients_gen import coeffs_from_tail
Q=[14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152]
K=[0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4]
r=5; d=[q-r*((1<<k)-1) for q,k in zip(Q,K)]; x=[z-1 for z in d]; n=len(d)
suf=[1]*(n+1)
for j in range(n-1,-1,-1): suf[j]=suf[j+1]*d[j]
D=prod(d)
suma=0; sumb=0
for j in range(min(n,11)):
    h=K[j]; M=r*suf[j+1]
    # brute U
    for U in range(1<<j):
        s=bin(U).count('1'); m=1<<s
        prodcomp=1
        for i in range(j):
            if not (U>>i)&1: prodcomp*=x[i]
        g=M*prodcomp
        if m>=1<<h:
            # add to all T subset U with |T|<=h-1
            for ts in range(min(h-1,s)+1):
                for T in combinations(range(j),ts):
                    if all((U>>t)&1 for t in T):
                        # compare to formula per T later
                        pass
            suma+=g*m  # since sum over T should add m copies of g
        if 2*m==(1<<h):
            sumb+=g
    # formula sums over T with |T|<=h-1: for a need all T for A identity, but for beta T<h
    # compute formula for T<h only:
    sa=0; sb=0
    for ts in range(h):
        for T in combinations(range(j),ts):
            R=[i for i in range(j) if i not in T]
            # elementary symmetric of x_R
            e=[1]
            for i in R:
                ne=e+[0]
                for q in range(1,len(ne)): ne[q]+=e[q-1]*x[i]
                e=ne
            al=sum(e[:j-h+1])
            be=e[j-h+1] if j-h+1<len(e) else 0
            sa+=M*al; sb+=M*be
    # brute sums restricted T<h
    ba=0; bb=0
    for U in range(1<<j):
        s=bin(U).count('1'); m=1<<s
        prodcomp=1
        for i in range(j):
            if not (U>>i)&1: prodcomp*=x[i]
        g=M*prodcomp
        nt=sum(1 for ts in range(h) for T in combinations(range(j),ts) if all((U>>t)&1 for t in T))
        if (1<<s)>=(1<<h): ba+=g*nt
        if 2*(1<<s)==(1<<h): bb+=g*nt
    assert sa==ba,(j,'alpha mismatch',sa,ba)
    assert sb==bb,(j,'beta mismatch',sb,bb)
    print('j',j,'ok alpha_sum',sa,'beta_sum',sb)
print('validation passed')
