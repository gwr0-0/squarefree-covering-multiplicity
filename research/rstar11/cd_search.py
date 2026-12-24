#!/usr/bin/env python3
"""Fresh-sample coordinate descent for r-admissible free-box covers.

P = prime support, q_i=p_i-r, boxes directions |S|>=2, at most r boxes/dir.
For each direction replaced by top r patterns among currently uncovered sample.
"""
import sys, json, time
import numpy as np

def run(P, r, M, seed, sweeps, out=None, initsel=None, verbose=True):
    P=list(P); n=len(P); q=[p-r for p in P]
    rng=np.random.default_rng(seed)
    X=np.empty((M,n),dtype=np.int64)
    for i in range(n): X[:,i]=rng.integers(0,q[i],size=M,dtype=np.int64)
    dirs=[m for m in range(1,1<<n) if m.bit_count()>=2]
    info=[]
    for mask in dirs:
        T=[i for i in range(n) if (mask>>i)&1]
        st=1; strides=[]
        for i in T:
            strides.append(st); st*=q[i]
        info.append((np.array(T,dtype=np.int64),np.array(strides,dtype=np.int64),int(st)))
    sel=[set() for _ in dirs]
    if initsel is not None:
        for di,mask in enumerate(dirs):
            for digs in initsel.get(mask,[]):
                T,strides,pr=info[di]
                b=0
                for i,st in zip(T,strides): b+=int(digs[int(i)])*int(st)
                sel[di].add(int(b))
    cov=np.zeros(M,dtype=np.int16)
    t0=time.time()
    for sw in range(sweeps):
        nch=0
        order=list(range(len(dirs)))
        rng.shuffle(order)
        for di in order:
            T,strides,pr=info[di]
            # key = sum X[:,Ti]*strides_i
            key=np.zeros(M,dtype=np.int64)
            for ti in range(len(T)):
                i=int(T[ti]); key += X[:,i]*int(strides[ti])
            for bk in sel[di]: cov-=(key==bk)
            unc=(cov==0)
            if unc.any():
                if pr<=2000000:
                    cnt=np.bincount(key[unc],minlength=pr)
                    k=min(r,len(cnt))
                    if k==len(cnt): top=np.nonzero(cnt)[0]
                    else:
                        idx=np.argpartition(-cnt,k-1)[:k]
                        top=idx[cnt[idx]>0]
                else:
                    vals,counts=np.unique(key[unc],return_counts=True)
                    if len(vals)<=r: top=vals
                    else:
                        k=min(r,len(vals)); idx=np.argpartition(-counts,k-1)[:k]
                        top=vals[idx]
            else: top=np.array([],dtype=np.int64)
            new=set(int(x) for x in top)
            if new!=sel[di]: nch+=1
            sel[di]=new
            for bk in new: cov+=(key==bk)
        holes=int((cov==0).sum())
        if verbose: print(f'  sweep {sw} holes {holes}/{M} ({holes/M:.6%}) boxes {sum(map(len,sel))} changed {nch} t {time.time()-t0:.1f}',flush=True)
        if holes==0: break
    fam={}
    for di,mask in enumerate(dirs):
        T,strides,pr=info[di]
        arr=[]
        for bk in sorted(sel[di]):
            t=int(bk); digs=[]
            for i in T:
                digs.append(t%q[int(i)]); t//=q[int(i)]
            arr.append(digs)
        if arr: fam[int(mask)]=arr
    if out:
        json.dump({'P':P,'r':r,'q':q,'seed':seed,'M':M,'sweeps':sw+1,'holes':holes,'family':fam},open(out,'w'))
    return holes,fam

if __name__=='__main__':
    P=[int(x) for x in sys.argv[1].split(',')]
    r=int(sys.argv[2]); M=int(sys.argv[3]); seed=int(sys.argv[4]); sweeps=int(sys.argv[5]); out=sys.argv[6] if len(sys.argv)>6 else None
    print('P',P,'q',[p-r for p in P],'M',M,'seed',seed,flush=True)
    h,f=run(P,r,M,seed,sweeps,out)
    print('FINAL holes',h,'boxes',sum(map(len,f.values())),'dirs',len(f))
