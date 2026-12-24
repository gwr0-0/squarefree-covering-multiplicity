#!/usr/bin/env python3
"""Greedy add boxes of direction size d on residual after a fixed family."""
import sys,json,time,heapq
import numpy as np

def main(base_path,M,seed,dirsize,out):
    d=json.load(open(base_path));P=d['P'];r=d['r'];q=d['q'];n=len(P)
    fam={int(k):v for k,v in d['family'].items()}
    rng=np.random.default_rng(seed)
    X=np.column_stack([rng.integers(0,q[i],size=M,dtype=np.int64) for i in range(n)])
    unc=np.ones(M,dtype=bool);t0=time.time()
    # apply base
    for mask,arr in fam.items():
        T=[i for i in range(n) if mask>>i&1]
        key=np.zeros(M,dtype=np.int64);st=1
        for i in T: key+=X[:,i]*st;st*=q[i]
        for digs in arr:
            b=0;ss=1
            for idx,i in enumerate(T): b+=digs[idx]*ss;ss*=q[i]
            unc[key==b]=False
    print('after base uncovered',int(unc.sum()),'rate',unc.mean(),'t',round(time.time()-t0,1),flush=True)
    # directions of requested size, skip those already at capacity (base has none at this size)
    idxs=np.nonzero(unc)[0]; R=len(idxs); XR=X[idxs]
    masks=[m for m in range(1,1<<n) if m.bit_count()==dirsize]
    keys=[]; info=[]
    for mask in masks:
        T=[i for i in range(n) if mask>>i&1]
        key=np.zeros(R,dtype=np.int32);st=1
        for i in T: key+=(XR[:,i]*st).astype(np.int32);st*=q[i]
        keys.append(key);info.append((mask,T))
    print('built',len(masks),'dirs on residual R',R,'t',round(time.time()-t0,1),flush=True)
    # uncR tracks residual uncovered
    un=np.ones(R,dtype=bool)
    sel=[[] for _ in masks];ver=[0]*len(masks)
    def recompute(di):
        if len(sel[di])>=r:return(-1,-1)
        vals=keys[di][un]
        if len(vals)==0:return(0,-1)
        uq,cnt=np.unique(vals,return_counts=True);j=int(np.argmax(cnt));return(int(cnt[j]),int(uq[j]))
    heap=[]
    for di in range(len(masks)):
        bc,bk=recompute(di)
        if bc>0:heapq.heappush(heap,(-bc,di,0,bk))
    steps=0
    while heap:
        negbc,di,v,bk=heapq.heappop(heap)
        if v!=ver[di]:continue
        bc,bnew=recompute(di)
        if bc<=0:continue
        if heap and bc < -heap[0][0]:
            ver[di]+=1;heapq.heappush(heap,(-bc,di,ver[di],bnew));continue
        sel[di].append(bnew);mask,T=info[di]
        newly=un&(keys[di]==bnew);un[newly]=False;ver[di]+=1;steps+=1
        if steps%100==0 or not un.any():print(' step',steps,'covR',int(newly.sum()),'unR',int(un.sum()),'t',round(time.time()-t0,1),flush=True)
        if not un.any():break
        if len(sel[di])<r:
            bc2,bk2=recompute(di)
            if bc2>0:
                ver[di]+=1;heapq.heappush(heap,(-bc2,di,ver[di],bk2))
    for di,(mask,T) in enumerate(info):
        if sel[di]:
            arr=[]
            for b in sel[di]:
                t=int(b);digs=[]
                for i in T:digs.append(t%q[i]);t//=q[i]
                arr.append(digs)
            fam[int(mask)]=arr
    json.dump({'P':P,'r':r,'q':q,'family':fam,'seed':seed,'M':M},open(out,'w'))
    print('DONE added boxes',sum(map(len,sel)),'resid sample uncovered',int(un.sum()),'t',round(time.time()-t0,1),flush=True)

if __name__=='__main__':
    main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
