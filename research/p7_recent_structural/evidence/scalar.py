#!/usr/bin/env python3
"""Cap-3 singleton-free scalar comparison test for Q_n (q_i=p_i-4).

If Q_n = prod [q_i] has a singleton-free family with at most 3 boxes per
direction, then for every 1 <= c_i <= q_i,
  1 <= U_n(c) = sum_j c_j E[(3(2^{K_{j-1}}-1)/q_j - (1-1/c_j))_+].
This script evaluates U (float + reasonable precision) and its gradient for
optimization, and can print exact rational values for a rational c vector.
"""
import math, json
import numpy as np
from fractions import Fraction
from scipy.optimize import minimize

def primes_from(start, n):
    ps=[]; x=start
    while len(ps)<n:
        ok=True
        for d in range(2,int(x**0.5)+1):
            if x%d==0: ok=False; break
        if ok: ps.append(x)
        x+=1
    return ps

def qseq(n):
    return np.array([p-4 for p in primes_from(7,n)], dtype=np.int64)

def sched(q):
    out=[]
    for x in q:
        x=float(x)
        k=max(0,int(math.floor(math.log2(x/6)))) if x>=6 else 0
        t=3*(2**k-1); raw=x/(x-t)
        out.append(min(1.7,raw))
    return np.array(out)

def U_float(q,c):
    n=len(q); q=np.asarray(q,float); c=np.asarray(c,float)
    P=np.zeros(n+1); P[0]=1.0; U=0.0
    for j in range(n):
        a=3*(2.0**np.arange(j+1)-1)/q[j]-1.0
        g=np.maximum(c[j]*a+1.0,0.0)
        U+=float(P[:j+1]@g)
        p=c[j]/q[j]
        Q=np.zeros(j+2)
        Q[:j+1]=P[:j+1]*(1-p); Q[1:j+2]+=P[:j+1]*p
        P=Q
    return U

def U_grad(q,c):
    n=len(q); q=np.asarray(q,float); c=np.asarray(c,float)
    Ps=[None]*(n+1)
    P=np.zeros(1); P[0]=1.0; Ps[0]=P.copy()
    G=np.zeros(n); gs=[None]*n; as_=[None]*n; Gdirect=np.zeros(n)
    for j in range(n):
        a=3*(2.0**np.arange(j+1)-1)/q[j]-1.0
        g=np.maximum(c[j]*a+1.0,0.0)
        G[j]=float(P@a) # not used
        gs[j]=g; as_[j]=a
        Gdirect[j]=float(P@(a*(c[j]*a+1.0>0)))
        p=c[j]/q[j]
        Q=np.zeros(j+2); Q[:j+1]=P*(1-p); Q[1:j+2]+=P*p
        P=Q; Ps[j+1]=P.copy()
    U=sum(float(Ps[j] @ gs[j]) for j in range(n))
    # adjoint mu[j]=dU/dP_j, j=0..n-1
    mu=[None]*(n+1)
    # mu[m] = dU/dP_m, where P_m is the distribution after m coordinates
    mu[n]=np.zeros(n+1)
    mu[n-1]=gs[n-1].copy()
    for m in range(n-2,-1,-1):
        # P_{m+1}(k)=P_m(k)(1-p)+P_m(k-1)p, p=c_m/q_m
        p=c[m]/q[m]
        nxt=mu[m+1]; cur=gs[m].copy()
        cur += (1-p)*nxt[:len(cur)] + p*nxt[1:len(cur)+1]
        mu[m]=cur
    grad=np.zeros(n)
    for l in range(n):
        # dU/dp_l = E_{P_{l-1}}[mu_l(k+1)-mu_l(k)]
        prev=Ps[l]
        vals=mu[l+1]
        dp=float(prev @ (vals[1:]-vals[:-1]))
        grad[l]=Gdirect[l]+dp/q[l]
    return U,grad

def exact_U(qs,cs):
    """Exact Fraction U for rational/integer q,c."""
    n=len(qs); P=[Fraction(1)]; U=Fraction(0)
    for j in range(n):
        # Convert q through Python int; preserve an incoming Fraction c.
        q=Fraction(int(qs[j]))
        c=cs[j] if isinstance(cs[j], Fraction) else Fraction(int(cs[j]))
        d=1-1/c
        for K,pk in enumerate(P):
            val=3*((1<<K)-1)/q-d
            if val>0: U+=c*val*pk
        pr=c/q
        Q=[Fraction(0)]*(len(P)+1)
        for K,pk in enumerate(P):
            Q[K]+=pk*(1-pr); Q[K+1]+=pk*pr
        P=Q
    return U

def opt(n, starts=8, seed=0, verbose=False):
    q=qseq(n); rng=np.random.default_rng(seed)
    base=sched(q)
    candidates=[base]
    # perturb around base and random uniform
    for s in range(starts-1):
        if s < starts//2:
            x=base*np.exp(rng.normal(0,0.15,n))
        else:
            x=q**(rng.uniform(0.2,0.9,n))
        x=np.clip(x,1.0000001,q-1e-8)
        candidates.append(x)
    bounds=[(1.0,float(qi)-1e-9) for qi in q]
    best=None
    for x0 in candidates:
        res=minimize(lambda x: U_grad(q,x), x0, jac=True, method='L-BFGS-B',
                     bounds=bounds, options={'maxiter':2000,'ftol':1e-14,'gtol':1e-9,'maxls':50})
        if best is None or res.fun<best.fun: best=res
        if verbose: print(n, res.success, res.fun, res.nit, res.message)
    return q,best

if __name__=='__main__':
    import sys
    n=int(sys.argv[1]) if len(sys.argv)>1 else 13
    q=sched(qseq(n))
    print('n',n,'schedule U',U_float(qseq(n),q))
    q,best=opt(n,starts=int(sys.argv[2]) if len(sys.argv)>2 else 8)
    print('opt U',best.fun,'success',best.success,'nit',best.nit)
    print('c',list(best.x))
    print('q',q.tolist())
