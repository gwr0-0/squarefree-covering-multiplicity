import itertools,json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
q=5;k=5;N=q**k
pts=list(itertools.product(range(q),repeat=k)); idx={z:i for i,z in enumerate(pts)}
Araw=json.load(open(sys.argv[1] if len(sys.argv)>1 else HERE/'fullR6A_q5_c2.json'))
A={tuple(int(z) for z in T.split(',')):[tuple(m) for m in ms] for T,ms in Araw['A'].items()}
roof=json.load(open(HERE/'toy_roof_final_c2.json')); x=tuple(roof['x']);y=tuple(roof['y'])
def boxmask(T,m):
    T=tuple(T);mask=0
    for i,z in enumerate(pts):
        if all(z[j]==m[a] for a,j in enumerate(T)): mask|=1<<i
    return mask
# coverage by A for E masks
cov=[0]*N
for T,ms in A.items():
    for m in ms:
        bm=boxmask(T,m)
        for i in range(N):
            if (bm>>i)&1: cov[i]+=1
EB={}
for T,ms in A.items():
    for m in ms:
        bm=boxmask(T,m); em=0
        for i in range(N):
            if (bm>>i)&1 and cov[i]==1: em|=1<<i
        EB[(T,m)]=em
# distinct G modes
G={}
for lab,R,m in roof['top']:
    R=tuple(R);m=tuple(m)
    if len(R)>=2: G.setdefault(R,set()).add(m)
G={T:sorted(ms) for T,ms in G.items()}
assert all(len(v)==1 for v in G.values()), 'multi-mode G needs box-subset enumeration'
dirs=sorted(G); n=len(dirs); gm={T:boxmask(T,G[T][0]) for T in dirs}
print('G dirs',n,'A boxes',sum(len(v) for v in A.values()),'E empty',sum(1 for v in EB.values() if v==0))
# enumerate all subsets via DP union
sz=1<<n; U=[0]*sz; hx=idx[x];hy=idx[y]
hcount=0; fail=None
for s in range(1,sz):
    lsb=s&-s; j=lsb.bit_length()-1
    U[s]=U[s^lsb]|gm[dirs[j]]
for s in range(1,sz):
    u=U[s]
    if not ((u>>hx)&1 and (u>>hy)&1): continue
    hcount+=1
    ok=True
    for j,T in enumerate(dirs):
        if (s>>j)&1:
            if not any((EB[T,m] & ~u)==0 for m in A[T]): ok=False; break
    if ok:
        fail=s; break
print('H-covering subsets',hcount,'PG failure mask',fail)
if fail is not None:
    print('S',[dirs[j] for j in range(n) if (fail>>j)&1])
else:
    print('PG HOLDS for all H-covering S')
    print('PASS full-R6 toy PG0 certificate: no H-covering S is patchable')
# Also print subset containment sizes maybe max margin
