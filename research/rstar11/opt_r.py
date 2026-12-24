import sys, time, json
import numpy as np
from scipy.optimize import minimize
from distort_r import qseq, evaluate_r, value_and_grad_r

def check_grad(r=5,start=11,n=12):
    q=qseq(n,start,r); rng=np.random.default_rng(3)
    c=1+rng.random(n)*np.minimum(q-1,2)
    U,g=value_and_grad_r(c,q,r,kmax=n)
    eps=1e-6
    for i in range(n):
        cp=c.copy();cp[i]+=eps
        cm=c.copy();cm[i]-=eps
        fd=(evaluate_r(cp,q,r,kmax=n)-evaluate_r(cm,q,r,kmax=n))/(2*eps)
        assert abs(g[i]-fd)<1e-5,(i,g[i],fd)

def kink_candidates(q,r):
    out=[]
    for qi in q:
        cand={1.0,float(qi)}
        for k in range(0,30):
            den=qi-r*((1<<k)-1)
            if den>=1: cand.add(float(qi/den))
            if (1<<k)>qi: break
        out.append(sorted(cand))
    return out

def snap_descent(c,q,r,kmax=None,tol=1e-12):
    c=np.clip(np.asarray(c,float),1,q)
    cands=kink_candidates(q,r)
    if kmax is None: kmax=min(len(q),max(100,len(q)))
    def val(cc): return evaluate_r(cc,q,r,kmax=kmax)
    best=val(c)
    for sweep in range(100):
        changed=False
        for i,ci in enumerate(c):
            # candidates plus current (to allow moving off kink? start snapped)
            opts=[(val(np.r_[c[:i],v,c[i+1:]]),v) for v in cands[i]]
            vbest,vi=min(opts)
            if vbest < best - tol:
                best=vbest;c[i]=vi;changed=True
        if not changed: break
    return best,c

def optimize(n,r=5,start=11,starts=40,seed=0,kmax=None,verbose=False):
    q=qseq(n,start,r)
    if kmax is None: kmax=n
    rng=np.random.default_rng(seed)
    inits=[]
    inits.append(np.ones(n))
    for scale in [0.1,0.3,0.5,0.8,1.0,1.2,1.5,2.0,3.0]:
        inits.append(np.minimum(q,1+scale*rng.random(n)*np.minimum(q-1,3)))
    for C in [6,7,8,9,10,11,12,14,16,20]:
        k=np.maximum(0,np.floor(np.log2(q/C))).astype(int)
        den=q-r*(2.0**k-1)
        c=np.where(den>=1,q/np.maximum(den,1),1.0)
        inits.append(np.clip(c,1,q))
    while len(inits)<starts:
        # random kink schedule or random c
        if rng.random()<0.5:
            c=np.empty(n)
            for i,qi in enumerate(q):
                cs=kink_candidates(q[i:i+1],r)[0]
                c[i]=cs[rng.integers(len(cs))]
            inits.append(c)
        else:
            inits.append(1+rng.random(n)*np.minimum(q-1,rng.uniform(.2,2.5)))
    best=(np.inf,None)
    for s,c0 in enumerate(inits):
        c0=np.clip(np.asarray(c0,float),1,q)
        res=minimize(lambda cc: value_and_grad_r(cc,q,r,kmax=kmax),c0,jac=True,method='L-BFGS-B',bounds=[(1.0,float(qi)) for qi in q],options=dict(maxiter=1000,ftol=1e-15,gtol=1e-10,maxls=50))
        if res.fun < best[0]:
            best=(float(res.fun),res.x.copy()); best_raw=(float(res.fun),res.x.copy())
        if verbose: print(' start',s,'cont',res.fun,'best',best[0],flush=True)
    raw=best
    snapped=snap_descent(best[1],q,r,kmax=kmax)
    return raw,snapped,q

if __name__=='__main__':
    check_grad(); print('grad ok')
    for n in [9,10,12,15,20,25,30]:
        t=time.time(); raw,snapped,q=optimize(n,starts=25,seed=n,verbose=False)
        print('n',n,'raw',raw[0],'snap',snapped[0],'time',round(time.time()-t,1))
        print(' c_snap',np.round(snapped[1],6).tolist())
