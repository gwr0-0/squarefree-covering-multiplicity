#!/usr/bin/env python3
"""Proposals for the deletion-aware shared-centre bound at n=36, p=11,r=5,
general kappa=p/q with sharp allocation Lambda=F(kappa).
Numerical LP output only; certificates are exact integer evaluations."""
import sys, json, itertools, time, argparse
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.sparse import coo_matrix, csr_matrix
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common36 as M

# n=36 K=4 constants
SETUP = json.load(open(HERE / 'n36_setup.json'))['4']
D=int(SETUP['D']); HS=int(SETUP['HS']); AS=int(SETUP['AS']); BS=int(SETUP['BS']); CS=int(SETUP['CS'])
QV=SETUP['Q']; KV=SETUP['K']
NX,NY,NZ,N = 6,8,12,576
V_PX,V_PY,V_PZ,V_LX,V_LY,V_LZ,V_E,V_J = 576,577,578,579,580,581,582,583
BASE=584
MV=BASE; QQ=BASE+1; TH=BASE+2; UU=TH+NX; NV=UU+NX*NY*NZ

THRESH_CACHE={(2,1):935078792725695408151845120892018815807661264731001350,(5,2):2207709591505048934858355570939506863299910767126748350}

def threshold_num(p,q):
    if (p,q) in THRESH_CACHE: return THRESH_CACHE[(p,q)]
    d=[qq-5*((1<<kk)-1) for qq,kk in zip(QV,KV)]
    x=[z-1 for z in d]; n=len(d)
    suf=[1]*(n+1)
    for j in range(n-1,-1,-1): suf[j]=suf[j+1]*d[j]
    F=0
    for j in range(n):
        h=KV[j]
        if h==0: continue
        Mv=5*suf[j+1]
        for ts in range(h):
            for T in itertools.combinations(range(j),ts):
                Ts=set(T); e=[1]
                for i in range(j):
                    if i in Ts: continue
                    xi=x[i]; ne=e+[0]
                    for a in range(1,len(ne)): ne[a]+=e[a-1]*xi
                    e=ne
                al=sum(e[:min(j-h,len(e)-1)+1])
                be=e[j-h+1] if (j-h+1)<len(e) else 0
                F+=min(p*Mv*al,q*Mv*be)
    return F

I,J,K = M.I,M.J,M.K

def build_base_AUB(p,q):
    rows=[]; cols=[]; vals=[]
    def add(r,c,v):
        r=np.atleast_1d(np.asarray(r,dtype=np.int64)); c=np.atleast_1d(np.asarray(c,dtype=np.int64)); v=np.atleast_1d(np.asarray(v,dtype=np.int64))
        n=max(r.size,c.size,v.size)
        rows.append(np.broadcast_to(r,(n,)).copy()); cols.append(np.broadcast_to(c,(n,)).copy()); vals.append(np.broadcast_to(v,(n,)).copy())
    for i in range(NX):
        cc=np.nonzero(I==i)[0]; add(i,cc,1); add(i,V_PX,-1)
    for j in range(NY):
        cc=np.nonzero(J==j)[0]; add(6+j,cc,1); add(6+j,V_PY,-1)
    for k in range(NZ):
        cc=np.nonzero(K==k)[0]; add(14+k,cc,1); add(14+k,V_PZ,-1)
    for j in range(NY):
        for k in range(NZ):
            cc=np.nonzero((J==j)&(K==k))[0]; r=26+j*NZ+k; add(r,cc,1); add(r,V_LX,-1)
    for i in range(NX):
        for k in range(NZ):
            cc=np.nonzero((I==i)&(K==k))[0]; r=122+i*NZ+k; add(r,cc,1); add(r,V_LY,-1)
    for i in range(NX):
        for j in range(NY):
            cc=np.nonzero((I==i)&(J==j))[0]; r=194+i*NY+j; add(r,cc,1); add(r,V_LZ,-1)
    for v in range(N):
        i,j,k=I[v],J[v],K[v]
        ev=((I==i)&(J==j)).astype(np.int64)+((I==i)&(K==k))+((J==j)&(K==k)); ev[v]-=1
        cc=np.nonzero(ev)[0]; add(242+v,cc,ev[cc]); add(242+v,V_E,-1)
        base=((I==i).astype(np.int64)+(J==j)+(K==k)); jm=q*base+p*ev
        cc=np.nonzero(jm)[0]; add(818+v,cc,jm[cc]); add(818+v,V_J,-1)
    return coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(1394,584)).tocsr()

def build_A(p,q):
    A0=build_base_AUB(p,q)
    rows=[A0.tocoo().row]; cols=[A0.tocoo().col]; vals=[A0.tocoo().data]
    def add(r,c,v):
        r=np.atleast_1d(np.asarray(r)); c=np.atleast_1d(np.asarray(c)); v=np.atleast_1d(np.asarray(v))
        n=max(r.size,c.size,v.size)
        rows.append(np.broadcast_to(r,(n,)).copy()); cols.append(np.broadcast_to(c,(n,)).copy()); vals.append(np.broadcast_to(v,(n,)).copy())
    rr=1394
    # M >= w_p
    for pcell in range(N):
        add(rr,pcell,1.0); add(rr,MV,-1.0); rr+=1
    cells=np.arange(N).reshape(NX,NY,NZ)
    for i in range(NX):
        # Q >= s_i - 5 theta_i + sum u
        for t in range(NX*NY*NZ):
            pass
        add(rr,cells[i].ravel(),1.0); add(rr,TH+i,-5.0)
        add(rr,UU+np.arange(N),1.0); add(rr,QQ,-1.0); rr+=1
        # u_{i,t} >= theta_i - w
        for t in range(96):
            add(rr,TH+i,1.0); add(rr,int(cells[i].ravel()[t]),-1.0)
            add(rr,UU+t,-1.0); rr+=1
    return coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(rr,NV)).tocsr()

def objective(p,q,Lam):
    A=p*q*(D-HS); B=q*(p*AS-Lam); C=p*(q*BS-Lam); F=p*q*(AS+BS); H=4*p*q*CS
    c=np.zeros(NV)
    c[:N]=-A
    c[V_LX]=5*A+F; c[V_LY]=F; c[V_LZ]=F
    c[V_PY]=B; c[V_PZ]=B; c[QQ]=B
    c[V_E]=C; c[V_J]=Lam; c[MV]=5*A+F+H
    # c[V_PX]=0, others 0
    # scale down for HiGHS numerical stability (proposal only)
    return c / float(p*q*D)

def exact_gaps(w,p,q,Lam):
    w=np.asarray(w,dtype=np.int64).reshape(NX,NY,NZ)
    Wv=int(w.sum()); Mx=int(w.max())
    px=w.sum(axis=(1,2)); py=w.sum(axis=(0,2)); pz=w.sum(axis=(0,1))
    Px=int(px.max()); Py=int(py.max()); Pz=int(pz.max())
    lxy=w.sum(axis=2); lxz=w.sum(axis=1); lyz=w.sum(axis=0)
    Lx=int(lyz.max()); Ly=int(lxz.max()); Lz=int(lxy.max())
    Ev=lxy[:,:,None]+lxz[:,None,:]+lyz[None,:,:]-w
    E=int(Ev.max()); Pv=px[:,None,None]+py[None,:,None]+pz[None,None,:]
    Jnum=int((q*Pv+p*Ev).max())
    sig5=np.sort(w.reshape(6,96),axis=1)[:,:5].sum(axis=1)
    Qx=int((px-sig5).max())
    A=p*q*(D-HS); B=q*(p*AS-Lam); C=p*(q*BS-Lam); F=p*q*(AS+BS); H=4*p*q*CS
    def g(P):
        return int(A*(Wv-5*Lx-5*Mx)-B*(P+Py+Pz)-C*E-Lam*Jnum-F*(Lx+Ly+Lz+Mx)-H*Mx)
    return g(Px), g(Qx)

def solve_row(row, allow_row, p, q, Lam, scales=(10**6,10**7,10**8,10**9,10**10)):
    A=build_A(p,q); c=objective(p,q,Lam)
    lb=np.zeros(NV); ub=np.full(NV,np.inf)
    ub[:N]=allow_row.astype(float)
    lb[TH:TH+NX]=-np.inf
    res=linprog(c,A_ub=A,b_ub=np.zeros(A.shape[0]),bounds=list(zip(lb,ub)),method='highs',
                options={'presolve':True})
    if not res.success:
        return dict(row=int(row),ok=False,msg=str(res.message))
    x=res.x
    lpval=float(-(c@x))
    best=None; bestw=None; bs=None; bg=None; bgd=None
    for scale in scales:
        w=np.clip(np.round(x[:N]*scale),0,scale).astype(np.int64)
        w[~allow_row.reshape(N)]=0
        g,gd=exact_gaps(w,p,q,Lam)
        if best is None or gd>best:
            best=gd; bestw=w; bs=scale; bg=g; bgd=gd
    return dict(row=int(row),ok=True,lp_g=lpval,bestG=int(best),bestG_del=int(bgd),
                bestG_plain=int(bg),scale=int(bs),w=bestw.tolist(),
                norm_del=float(best/(q*p*D*bs)))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--p',type=int,default=5); ap.add_argument('--q',type=int,default=2)
    ap.add_argument('--rows',default='todo90.json')
    ap.add_argument('--limit',type=int,default=0)
    ap.add_argument('--tag',default='k52')
    args=ap.parse_args()
    allow=np.load(N36/'allow36.npz')['allow']
    if args.rows.endswith('.json'):
        todo=json.load(open(N36/args.rows))['rows']
    else:
        todo=[int(v) for v in args.rows.split(',')]
    if args.limit: todo=todo[:args.limit]
    t=time.time(); Lam=threshold_num(args.p,args.q)
    F=Fraction(Lam,args.q)
    ok=(F>=D and args.p*AS>Lam and args.q*BS>Lam)
    print(f'kappa {args.p}/{args.q} Lam={Lam} F/D={float(F/D):.12f} signs={ok} time={time.time()-t:.1f}',flush=True)
    assert ok
    out=[]
    for i,row in enumerate(todo):
        t1=time.time()
        d=solve_row(row,allow[row],args.p,args.q,Lam)
        out.append(d)
        print(f"[{i+1}/{len(todo)}] row {row} ok={d['ok']} lpG={d.get('lp_g',float('nan')):.6g} "
              f"bestGdel={d.get('bestG_del','-')} norm={d.get('norm_del',float('nan')):.6g} "
              f"t={time.time()-t1:.1f}",flush=True)
        json.dump([{k:v for k,v in dd.items() if k!='w'} for dd in out],
                  open(HERE/f'{args.tag}_progress.json','w'),indent=1)
    json.dump([{k:v for k,v in dd.items() if k!='w'} for dd in out],
              open(HERE/f'{args.tag}_summary.json','w'),indent=1)
    np.savez(HERE/f'{args.tag}_weights.npz',
             rows=np.array([dd['row'] for dd in out if dd['ok']],dtype=np.int64),
             weights=np.array([dd['w'] for dd in out if dd['ok']],dtype=np.int64),
             scales=np.array([dd['scale'] for dd in out if dd['ok']],dtype=np.int64))
    pos=[dd['row'] for dd in out if dd['ok'] and dd['bestG_del']>0]
    print('positive exact deletion-aware', len(pos), 'rows', pos, flush=True)
    print('total time', round(time.time()-t,1), flush=True)

if __name__=='__main__':
    main()
