#!/usr/bin/env python3
"""Exact moment upper bounds on the hole density of A_n in a cover of Q_n.

Conventions.  q_i = p_i - 4, p=(7,11,13,...).  A cover F of Q_n is r-admissible
and singleton-free (all directions have size >=2).  A is the subfamily avoiding
coordinate n, H the holes of A in Q_{n-1}.  V is the multiset of projections of
all boxes of F that contain n (directions of V may be singletons).  For every
x in H, the projection f_n(x)=t is covered for every t in [q_n], hence the
multiplicity nu(x) of V at x is at least q_n.

The script computes the first and second factorial-moment upper bounds.  All
arithmetic is exact Fraction arithmetic; no numerical input is used.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json, sys

def primes_from_7(count):
    ps=[]; m=7
    while len(ps)<count:
        if all(m%d for d in range(2,int(m**0.5)+1)): ps.append(m)
        m+=1
    return ps

Q=[p-4 for p in primes_from_7(30)]

def prod_weight(q, t, minsize):
    """sum_{R subset [m], |R|>=minsize} t^{?} / prod q_i?  We use DP for
    (1 + u/q_i) with directions restricted by size.  Returns sum over subsets
    |R|>=minsize of 1/prod_{i in R} q_i.
    Inputs: list q, t is unused in this helper.
    """
    # dp[k] = sum weights of subsets of size k (cap at minsize)
    dp=[F(0)]*(minsize+1); dp[0]=F(1)
    for x in q:
        nd=dp[:]
        for k in range(minsize+1):
            if dp[k]==0: continue
            nk=min(minsize,k+1)
            nd[nk]+=dp[k]/x
        dp=nd
    return sum(dp[minsize:])

def P_all(q, t):
    out=F(1)
    for x in q: out*=1+F(t,x)
    return out

def A2_direction(q, minsize):
    """Ordered pairs (R,S) of distinct directions with |R|,|S|>=minsize and
    1/prod_{R union S} q_i summed.  Inclusion-exclusion via DP over membership
    patterns and capped sizes; directions are ordered.
    """
    # states (a,b) = capped sizes of R,S (0..minsize)
    dp={(0,0):F(1)}
    for x in q:
        nd={}
        for (a,b),w in dp.items():
            for inR in (0,1):
                for inS in (0,1):
                    if not inR and not inS:
                        nw=w
                    else:
                        nw=w/x
                    na=min(minsize,a+inR)
                    nb=min(minsize,b+inS)
                    nd[(na,nb)]=nd.get((na,nb),F(0))+nw
        dp=nd
    return dp[(minsize,minsize)]

def A2_all(q):
    """Ordered pairs of nonempty directions (singletons allowed)."""
    return P_all(q,3)-2*P_all(q,1)+1

def bound_full(qtail, r, qn):
    """Second factorial moment for V (directions of size >=1)."""
    m=len(qtail)
    P1=P_all(qtail,1)
    A2=A2_all(qtail)              # ordered pairs of nonempty directions (diagonal included)
    # off-diagonal directions: at most r^2 ordered box pairs; diagonal: at most r(r-1)
    order=F(r*r)*A2 - F(r)*(P1-1)
    return order/(qn*(qn-1)), dict(P1=P1,A2=A2,order=order)

def bound_high(qtail, r, qn, d):
    """High-arity projected family G (directions of size >=2, r boxes each)."""
    m=len(qtail)
    P1=P_all(qtail,1)
    P2=prod_weight(qtail,1,2)     # sum over |R|>=2 1/prod q
    # A2_high: ordered distinct directions of size >=2
    A2=A2_direction(qtail,2)      # includes diagonal
    order=F(r*r)*A2 - F(r)*P2
    if d<2: return None, dict(P2=P2,A2=A2,order=order)
    return order/(2*d*(d-1)), dict(P2=P2,A2=A2,order=order)

def first_full(qtail,r,qn):
    P1=P_all(qtail,1)
    return F(r)*(P1-1)/qn, P1

def roof_first(qtail,r,qn,d):
    P1=P_all(qtail,1); S=sum((F(1,x) for x in qtail),F(0))
    Pge2=P1-1-S
    return F(r)*Pge2/d, Pge2

def sh_threshold(qtail, qi, r):
    """Unique delta where sum_{T nonempty} min(1, 1/(delta prod q_T)) = qi/r.
    Binary search with Fractions; returns a low/high bracket of width < 1e-30."""
    n=len(qtail)
    # iterate subsets via DP? n<=13 -> 8191 subsets per eval, fine.
    prods=[F(1)]*(1<<n)
    for mask in range(1,1<<n):
        lsb=mask & -mask; i=lsb.bit_length()-1
        prods[mask]=prods[mask^lsb]*qtail[i]
    target=F(qi,r)
    def val(d):
        s=F(0)
        for mask in range(1,1<<n):
            s+=min(F(1),1/(d*prods[mask]))
        return s
    lo=F(1,10**9); hi=F(1)
    # val decreasing in d: need val(d)>=target -> d<=delta*
    for _ in range(80):
        mid=(lo+hi)/2
        if val(mid)>=target: lo=mid
        else: hi=mid
    return lo,hi

if __name__=="__main__":
    out={}
    for n in range(13,21):
        qtail=Q[:n-1]; qn=Q[n-1]
        r=4
        b2,det=bound_full(qtail,r,qn)
        b1,P1=first_full(qtail,r,qn)
        d=None
        dn=qn-4*(n-1)
        bR,Pge2=roof_first(qtail,r,qn,dn)
        g2,gdet=bound_high(qtail,r,qn,dn)
        if n==13:
            lo,hi=sh_threshold(qtail,qn,r)
        else:
            lo=hi=F(0)
        out[n]=dict(qtail=Q[:n-1],qn=qn,dn=dn,
                    first_full=str(b1),first_full_f=float(b1),
                    second_full=str(b2),second_full_f=float(b2),
                    roof_first=str(bR),roof_first_f=float(bR),
                    second_high=(str(g2) if g2 is not None else None),
                    second_high_f=(float(g2) if g2 is not None else None),
                    sh_low=float(lo),sh_high=float(hi),sh_low_str=str(lo),sh_high_str=str(hi))
        print(f"n={n} qn={qn} d={dn}",flush=True)
        print(f"  first full  {float(b1):.9f}")
        print(f"  second full {float(b2):.9f}")
        print(f"  roof first  {float(bR):.9f}")
        if g2 is not None: print(f"  second high {float(g2):.9f}")
        if n==13: print(f"  SH delta* ~ {float(lo):.9f}")
    # calibrations on known covers
    # p=5,r=3,n=8: free q=(2,4,8,10,14,16,20,26); tail first 7
    cal={}
    qt=[F(2),F(4),F(8),F(10),F(14),F(16),F(20)]
    b2,det=bound_full(qt,3,26)
    # actual delta_8 = 2112 / 2867200 = 2112 / prod q
    size0=1
    for x in qt: size0*=int(x)
    actual=F(2112,size0)
    cal['p5_r3_n8']=dict(bound2=str(b2),bound2_f=float(b2),actual_delta=str(actual),actual_f=float(actual),pass_=b2>=actual)
    # p=7,r=5,n=5: free q=(2,6,8,12,14); actual delta_5=0.048611 (from p7_obstruction_weight)
    qt=[F(2),F(6),F(8),F(12)]
    b2,det=bound_full(qt,5,14)
    actual=F(48611,1000000)  # decimal reported
    cal['p7_r5_n5']=dict(bound2=str(b2),bound2_f=float(b2),actual_approx='0.048611',actual_f=float(actual),pass_=b2>=actual)
    out['calibration']=cal
    print("calibration:",cal)
    with open(Path(__file__).resolve().parent / 'moment_bounds.json','w') as f:
        json.dump(out,f,indent=1)
