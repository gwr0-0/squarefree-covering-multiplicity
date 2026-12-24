"""Scalar distortion U_n^{(r)} for consecutive primes starting at P0, q=p-r.

U_n(c)=sum_{j=1}^n c_j E[(r(2^{K_{j-1}}-1)/q_j - (1-1/c_j))_+],
1<=c_j<=q_j, B_i~Bern(c_i/q_i), K_{j-1}=sum_{i<j} B_i.
"""
import numpy as np

def sieve(limit):
    bs = np.ones(limit + 1, bool); bs[:2] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if bs[i]: bs[i*i::i] = False
    return np.nonzero(bs)[0]

_cache={}
def qseq(n, start=11, r=5):
    key=(n,start,r)
    if key in _cache: return _cache[key]
    limit=max(100,int(n*(np.log(n+100)+np.log(np.log(n+100))+3))+1000)
    while True:
        ps=sieve(limit); idx=np.searchsorted(ps,start); qq=ps[idx:idx+n]
        if len(qq)==n: break
        limit*=2
    q=qq.astype(float)-r
    _cache[key]=q
    return q

def kmax_for(c,q,n):
    p=c/q; mu=float(np.sum(p)); var=float(np.sum(p*(1-p)))
    if n<=250: return n
    return int(min(n,np.ceil(mu+12*np.sqrt(var)+80)))

def evaluate(c,q,kmax=None,return_terms=False,nmax=None):
    c=np.asarray(c,float); q=np.asarray(q,float); n=len(q)
    if nmax is None: nmax=n
    if kmax is None: kmax=kmax_for(c,q,n)
    K=kmax+2; k=np.arange(K,dtype=float)
    P=np.zeros(K); P[0]=1.0
    terms=np.empty(nmax); U=0.0
    for j in range(nmax):
        p=c[j]/q[j]; a=5.0/q[j] if False else None
        # r passed from q? caller use evaluate_r
        raise RuntimeError
    return U

def evaluate_r(c,q,r=5,kmax=None,return_terms=False,nmax=None):
    c=np.asarray(c,float); q=np.asarray(q,float); n=len(q)
    if nmax is None: nmax=n
    if kmax is None: kmax=kmax_for(c,q,n)
    K=kmax+2; k=np.arange(K,dtype=float)
    P=np.zeros(K); P[0]=1.0
    terms=np.empty(nmax); U=0.0
    for j in range(nmax):
        p=c[j]/q[j]; a=r/q[j]; d=1.0-1.0/c[j]
        val=a*(2.0**k-1.0)-d
        pos=np.maximum(val,0.0)
        terms[j]=c[j]*float(P@pos)
        U+=terms[j]
        if j<n-1:
            newP=np.zeros(K)
            newP+=P*(1-p)
            newP[1:]+=P[:-1]*p
            P=newP
    if return_terms: return U,terms,P
    return U

def value_and_grad_r(c,q,r=5,kmax=None,return_terms=False):
    c=np.asarray(c,float); q=np.asarray(q,float); n=len(q)
    if kmax is None: kmax=kmax_for(c,q,n)
    K=kmax+2; k=np.arange(K,dtype=float)
    Ps=np.zeros((n+1,K)); Ps[0,0]=1.0
    terms=np.empty(n); tails=np.empty(n)
    vals=np.empty((n,K))
    for j in range(n):
        P=Ps[j]; p=c[j]/q[j]; a=r/q[j]; d=1.0-1.0/c[j]
        val=a*(2.0**k-1.0)-d
        vals[j]=val
        pos=np.maximum(val,0.0)
        terms[j]=c[j]*float(P@pos)
        tails[j]=float(P@(val>0.0))
        if j<n-1:
            newP=P*(1-p)
            newP[1:]+=P[:-1]*p
            Ps[j+1]=newP
    G=np.zeros(K); g=np.empty(n)
    for j in range(n-1,-1,-1):
        P=Ps[j]; p=c[j]/q[j]; val=vals[j]
        pos=np.maximum(val,0.0)
        direct=terms[j]/c[j]-tails[j]/c[j]
        diff=np.empty(K)
        diff[0]=-P[0]
        diff[1:]=P[:-1]-P[1:]
        jac=float(G@diff)/q[j]
        g[j]=direct+jac
        Gnew=G*(1-p)
        Gnew[:-1]+=G[1:]*p
        G=Gnew+c[j]*pos
    U=float(np.sum(terms))
    if return_terms: return U,g,terms
    return U,g
