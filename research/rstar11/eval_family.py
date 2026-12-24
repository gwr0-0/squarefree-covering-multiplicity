#!/usr/bin/env python3
import sys,json,time
import numpy as np

def load_family(path):
    d=json.load(open(path)); P=d['P']; r=d.get('r',5); q=[p-r for p in P]; fam={int(k):v for k,v in d['family'].items()}; return d,P,q,fam

def eval_fresh(P,q,fam,M=200000,seed=123,verbose=True):
    n=len(P);rng=np.random.default_rng(seed)
    X=np.column_stack([rng.integers(0,q[i],size=M,dtype=np.int64) for i in range(n)])
    holes=np.ones(M,dtype=bool)
    # count how many covered maybe
    cov=np.zeros(M,dtype=np.int16)
    t0=time.time()
    for mask,arr in fam.items():
        T=[i for i in range(n) if mask>>i&1]
        if not arr: continue
        key=np.zeros(M,dtype=np.int64); st=1
        for i in T:
            key+=X[:,i]*st; st*=q[i]
        # recompute b properly
        for digs in arr:
            b=0;ss=1
            for idx,i in enumerate(T):
                b+=digs[idx]*ss; ss*=q[i]
            cov+=(key==b)
    holes=(cov==0)
    if verbose: print(f'M={M} holes={int(holes.sum())} rate={holes.mean():.8%} maxcov={cov.max()} meancov={cov.mean():.4f} time={time.time()-t0:.1f}')
    return holes,X,cov

if __name__=='__main__':
    path=sys.argv[1]; M=int(sys.argv[2]) if len(sys.argv)>2 else 200000; seed=int(sys.argv[3]) if len(sys.argv)>3 else 123
    d,P,q,fam=load_family(path)
    eval_fresh(P,q,fam,M,seed)
