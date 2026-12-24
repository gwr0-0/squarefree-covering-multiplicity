#!/usr/bin/env python3
import sys,time,json,heapq,itertools
import numpy as np

def run(P,r,M,seed,maxsz=3,out=None,verbose=True):
    n=len(P);q=[p-r for p in P];rng=np.random.default_rng(seed)
    X=np.column_stack([rng.integers(0,q[i],size=M,dtype=np.int64) for i in range(n)])
    masks=[m for m in range(1,1<<n) if 2<=m.bit_count()<=maxsz]
    info=[]; keys=[]
    t0=time.time()
    for mask in masks:
        T=[i for i in range(n) if mask>>i&1]
        st=1;strd=[]
        for i in T: strd.append(st);st*=q[i]
        key=np.zeros(M,dtype=np.int32)
        for i,s in zip(T,strd): key += (X[:,i]*s).astype(np.int32)
        info.append((mask,T,np.array(strd),st));keys.append(key)
    unc=np.ones(M,dtype=bool)
    sel=[[] for _ in masks]; ver=[0]*len(masks)
    def recompute(di):
        # returns (bestcnt,bestkey)
        if len(sel[di])>=r: return (-1,-1)
        key=keys[di];u=unc
        if not u.any(): return (0,-1)
        vals=key[u]
        # use bincount on compressed? key range st possibly large; np.unique
        uq,cnt=np.unique(vals,return_counts=True)
        j=int(np.argmax(cnt))
        return (int(cnt[j]),int(uq[j]))
    heap=[]
    for di in range(len(masks)):
        bc,bk=recompute(di)
        if bc>0: heapq.heappush(heap,(-bc,di,0,bk))
    if verbose: print('initialized',len(masks),'dirs M',M,'t',round(time.time()-t0,1),flush=True)
    steps=0
    while heap:
        negbc,di,v,bk=heapq.heappop(heap)
        if v!=ver[di]: continue
        bc,bnew=recompute(di)
        if bc<=0: continue
        if heap and bc < -heap[0][0]:
            # stale overestimated; reinsert updated with new version
            ver[di]+=1
            heapq.heappush(heap,(-bc,di,ver[di],bnew))
            continue
        # choose recomputed best (bc >= all other cached upper bounds)
        sel[di].append(bnew)
        mask,T,strd,st=info[di]
        key=keys[di]
        newly=unc & (key==bnew)
        unc[newly]=False
        ver[di]+=1
        steps+=1
        if verbose and (steps%100==0 or not unc.any()): print('step',steps,'dir',di,'cov',int(newly.sum()),'uncovered',int(unc.sum()),'boxes',sum(map(len,sel)),'t',round(time.time()-t0,1),flush=True)
        if not unc.any(): break
        # push same dir if slots remain
        if len(sel[di])<r:
            bc2,bk2=recompute(di)
            if bc2>0:
                ver[di]+=1
                heapq.heappush(heap,(-bc2,di,ver[di],bk2))
    fam={}
    for di,(mask,T,strd,st) in enumerate(info):
        arr=[]
        for b in sel[di]:
            t=int(b); digs=[]
            for i in T:
                digs.append(t%q[i]);t//=q[i]
            arr.append(digs)
        if arr: fam[int(mask)]=arr
    holes=int(unc.sum())
    print('DONE steps',steps,'uncovered',holes,'/',M,'boxes',sum(map(len,sel)),'dirs',len(fam),'t',round(time.time()-t0,1),flush=True)
    if out: json.dump({'P':P,'r':r,'q':q,'seed':seed,'M':M,'holes':holes,'family':fam},open(out,'w'))
    return holes,fam,unc,X

if __name__=='__main__':
    P=[int(x) for x in sys.argv[1].split(',')];r=int(sys.argv[2]);M=int(sys.argv[3]);seed=int(sys.argv[4]);maxsz=int(sys.argv[5]);out=sys.argv[6] if len(sys.argv)>6 else None
    print('P',P,'q',[p-r for p in P],'r',r,'M',M,'maxsz',maxsz)
    run(P,r,M,seed,maxsz,out)
