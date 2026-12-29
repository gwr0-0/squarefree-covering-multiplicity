import itertools,json,sys,hashlib
from collections import Counter,defaultdict
from pathlib import Path
HERE=Path(__file__).resolve().parent
q=5;k=5;N=q**k
pts=list(itertools.product(range(q),repeat=k)); idx={z:i for i,z in enumerate(pts)}
Araw=json.load(open(HERE/'fullR6A_q5_c2.json'))
A={tuple(int(z) for z in T.split(',')):[tuple(m) for m in ms] for T,ms in Araw['A'].items()}
roof=json.load(open(HERE/'toy_roof_final_c2.json'))
x=tuple(roof['x']);y=tuple(roof['y']);H=[x,y];C={i for i in range(k) if x[i]==y[i]}
top=[(t,tuple(R),tuple(m)) for t,R,m in roof['top']]
def amask(T,m):
    T=tuple(T);mask=0
    for i,z in enumerate(pts):
        if all(z[j]==m[a] for a,j in enumerate(T)): mask|=1<<i
    return mask
# A structure, holes, A-private
assert set(A)=={T for r in range(2,k+1) for T in itertools.combinations(range(k),r)}
assert all(len(A[T])==4 for T in A) and len(A)==26
cov=[0]*N; am={}
for T in A:
    for m in A[T]:
        bm=amask(T,m); am[T,m]=bm
        for i in range(N):
            if (bm>>i)&1: cov[i]+=1
holes=[pts[i] for i in range(N) if cov[i]==0]
assert set(holes)=={x,y}
EB={}
for T in A:
    for m in A[T]:
        bm=am[T,m]; em=0
        for i in range(N):
            if (bm>>i)&1 and cov[i]==1: em|=1<<i
        EB[T,m]=em
apriv=[(T,m) for (T,m),em in EB.items() if em]
assert len(apriv)==104
# top structure
assert len(top)==86
lab=defaultdict(list)
for t,R,m in top: lab[t].append((R,m))
assert len(lab)==49
assert Counter(len(v) for v in lab.values())=={1:12,2:37}
for t,bs in lab.items():
    for h in H: assert any(tuple(h[i] for i in R)==m for R,m in bs) # TLD
    c=len(bs)
    if c==1:
        R,m=bs[0]; assert set(R)<=C and all(tuple(h[i] for i in R)==m for h in H)
    else:
        cx=[tuple(x[i] for i in R)==m for R,m in bs]; cy=[tuple(y[i] for i in R)==m for R,m in bs]
        assert sum(cx)==1 and sum(cy)==1 and all(not set(R)<=C for R,m in bs)
dc=Counter(R for t,R,m in top)
assert max(dc.values())<=4
for R in dc:
    for r in range(1,len(R)):
        for U in itertools.combinations(R,r): assert dc.get(U,0)==4
# F-private for top boxes
top_priv=[]
for t,R,m in top:
    w=None
    for h in H:
        if tuple(h[i] for i in R)==m:
            cnt=sum(1 for R2,m2 in lab[t] if tuple(h[i] for i in R2)==m2)
            if cnt==1: w=(h,t)
    assert w is not None
    top_priv.append(w)
# F-private for A boxes: A-private z and a free label
top_covers=defaultdict(set)
for t,R,m in top:
    for zi,z in enumerate(pts):
        if all(z[i]==m[a] for a,i in enumerate(R)): top_covers[zi].add(t)
aF=[]
for T in A:
    for m in A[T]:
        em=EB[T,m]; found=None
        mm=em
        while mm:
            lsb=mm&-mm; zi=lsb.bit_length()-1; mm-=lsb
            if len(top_covers[zi])<49:
                free=next(iter(set(range(49))-top_covers[zi])); found=(pts[zi],free); break
        assert found is not None, (T,m,em.bit_count())
        aF.append(found)
# TI
freq=sum(max(sum(1 for h in H if h[j]==a) for a in range(q)) for j in range(k))
Ginc=sum(sum(1 for h in H if tuple(h[i] for i in R)==m) for t,R,m in top if len(R)>=2)
assert len(H)*49 <= 4*freq+Ginc
print('q,k,N',q,k,N)
print('A dirs 26 boxes 104; holes',holes,'A-private boxes',len(apriv),'E sizes',Counter(e.bit_count() for e in EB.values()))
print('top boxes 86 labels 49 m_t',Counter(len(v) for v in lab.values()))
print('top per-direction max',max(dc.values()),'support closure OK; TLD OK')
print('F-private: top boxes',len(top_priv),'/86; A boxes',len(aF),'/104  => R6 OK')
print('TI: LHS',len(H)*49,'RHS',4*freq+Ginc,'(4*freq',4*freq,'Ginc',Ginc,')')
print('A sha256',hashlib.sha256((HERE/'fullR6A_q5_c2.json').read_bytes()).hexdigest())
print('roof sha256',hashlib.sha256((HERE/'toy_roof_final_c2.json').read_bytes()).hexdigest())
print('PASS full-R6 toy structure, TLD, F-private and TI checks')
