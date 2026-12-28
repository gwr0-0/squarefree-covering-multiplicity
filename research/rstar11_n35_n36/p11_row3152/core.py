#!/usr/bin/env python3
"""Exact completion DP and weighted-prefix gap tools for row 3152, p=11,n=36,K=4.
All final certificate decisions use Python big integers; float paths are
proposal/diagnostic only."""
import sys, math, time
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'n36_g3lp'))
import gclib as G, trisym, g3sym, lp_g3
from lp_kappa_del import threshold_num
NX,NY,NZ,N=6,8,12,576
XP,YP,ZP=G.COORD[:,0].copy(),G.COORD[:,1].copy(),G.COORD[:,2].copy()
L_Y=np.arange(96)//NZ; L_Z=np.arange(96)%NZ
P,Q=5,2
SCHED=G.get_sched('4')
LAM=threshold_num(P,Q)
A,B,C,F,H,LAM=G.coeffs(P,Q,SCHED,LAM)

def cv_matrix(p=P,q=Q):
    return G.cv_matrix(p,q)

def get_stats(w, exact=True):
    if exact:
        return G.exact_stats(np.asarray(w,dtype=np.int64))
    w=np.asarray(w,dtype=float).reshape(NX,NY,NZ)
    W=float(w.sum()); M=float(w.max())
    px=w.sum(axis=(1,2)); py=w.sum(axis=(0,2)); pz=w.sum(axis=(0,1))
    lxy=w.sum(axis=2); lxz=w.sum(axis=1); lyz=w.sum(axis=0)
    Ev=(lxy[:,:,None]+lxz[:,None,:]+lyz[None,:,:]-w).max()
    return dict(w=w,W=W,M=M,px=px,py=py,pz=pz,Lx=lyz.max(),Ly=lxz.max(),Lz=lxy.max(),E=Ev,
                lxy=lxy,lxz=lxz,lyz=lyz)

def c0_from_stats(st,p=P,q=Q,Lam=LAM):
    A=p*q*(G.get_sched('4')['D']-G.get_sched('4')['HS'])
    C=p*(q*G.get_sched('4')['BS']-Lam)
    F=p*q*(G.get_sched('4')['AS']+G.get_sched('4')['BS'])
    H=4*p*q*G.get_sched('4')['CS']
    if isinstance(st['W'], (float, np.floating)):
        return (float(A)*st['W']-float(C)*st['E']
                -float(F)*(st['Lx']+st['Ly']+st['Lz']+st['M'])-float(H)*st['M'])
    return A*st['W']-C*st['E']-F*(st['Lx']+st['Ly']+st['Lz']+st['M'])-H*st['M']

def triple_gains(w,v,i,j,k,cv=None, exact=False,p=P,q=Q,Lam=LAM):
    """Return (constant, line gains length96, point gains length576, aux dict)."""
    if cv is None: cv=cv_matrix(p,q)
    A=p*q*(G.get_sched('4')['D']-G.get_sched('4')['HS'])
    B=q*(p*G.get_sched('4')['AS']-Lam)
    LAM=Lam
    w3=np.asarray(w).reshape(NX,NY,NZ)
    cw=w3.reshape(N)
    cl=w3.sum(axis=0).reshape(96)
    px=w3.sum(axis=(1,2)); py=w3.sum(axis=(0,2)); pz=w3.sum(axis=(0,1))
    # c_v over all cells
    cvv=cv[v]
    if not exact:
        Af,Bf,Lf=float(A),float(B),float(LAM)
        cw=cw.astype(float); cl=np.asarray(cl,dtype=float); cvv=np.asarray(cvv,dtype=float)
        Jv=float(cvv@cw)
        lcv=(cvv.reshape(NX,96)*cw.reshape(NX,96)).sum(axis=0)
        Ly=L_Y; Lz=L_Z
        line_pen=(Ly==j).astype(float)+(Lz==k).astype(float)
        gl=Af*cl-Lf*lcv-Bf*(w3[i].reshape(96)+line_pen*cl)
        pen=((XP==i).astype(float)+(YP==j).astype(float)+(ZP==k).astype(float))
        hp=(Af-Lf*cvv-Bf*pen)*cw
        const=float(Lf*Jv+Bf*(px[i]+py[j]+pz[k]))
        return const,gl,hp,dict(Jv=Jv,cl=cl,cv=cvv,lcv=lcv,sx_i=px[i],sy_j=py[j],sz_k=pz[k],w=w3,cw=cw)
    Jv=(cvv*cw).sum() if not exact else sum(int(cvv[u])*int(cw[u]) for u in range(N))
    lcv=(cvv.reshape(NX,96)*cw.reshape(NX,96)).sum(axis=0) if not exact else np.array([sum(int(cvv[x*96+l])*int(cw[x*96+l]) for x in range(NX)) for l in range(96)],dtype=object)
    Ly=L_Y; Lz=L_Z
    line_pen=(Ly==j).astype(np.int64)+(Lz==k).astype(np.int64)
    gl=(A*cl-LAM*lcv-B*(w3[i].reshape(96)+line_pen*cl)) if not exact else np.array([A*int(cl[l])-LAM*int(lcv[l])-B*(int(w3[i].reshape(96)[l])+int(line_pen[l])*int(cl[l])) for l in range(96)],dtype=object)
    pen=((XP==i).astype(np.int64)+(YP==j).astype(np.int64)+(ZP==k).astype(np.int64))
    hp=((A-LAM*cvv-B*pen)*cw) if not exact else np.array([(A-LAM*int(cvv[u])-B*int(pen[u]))*int(cw[u]) for u in range(N)],dtype=object)
    const=LAM*int(Jv)+B*(int(px[i])+int(py[j])+int(pz[k]))
    if exact:
        const=int(const); Jv=int(Jv); px_i=int(px[i]); py_j=int(py[j]); pz_k=int(pz[k])
    else:
        const=float(const)
    return const,gl,hp,dict(Jv=Jv,cl=cl,cv=cvv,lcv=lcv,sx_i=px[i],sy_j=py[j],sz_k=pz[k],w=w3,cw=cw)

def dp_max(gl,hp,return_choice=False):
    """Max exactly 5 lines and 5 nonincident points. Columns=yz lines."""
    NEG=None
    # point gains per column sorted desc with indices
    pref=[]; pord=[]
    for l in range(96):
        vals=sorted(((hp[l+x*96],l+x*96) for x in range(NX)), reverse=True)
        pord.append(vals)
        ps=[0]
        for val,u in vals: ps.append(ps[-1]+val)
        pref.append(ps)
    dp=[[NEG]*6 for _ in range(6)]; dp[0][0]=0
    backs=[] if return_choice else None
    for l in range(96):
        new=[[NEG]*6 for _ in range(6)]
        back=[[None]*6 for _ in range(6)] if return_choice else None
        for k in range(6):
            for m in range(6):
                cur=dp[k][m]
                if cur is None: continue
                # choose line
                if k<5:
                    val=cur+gl[l]
                    if new[k+1][m] is None or val>new[k+1][m]:
                        new[k+1][m]=val
                        if return_choice: back[k+1][m]=(k,m,('L',l))
                # choose j points from column
                for j in range(0,6-m):
                    val=cur+pref[l][j]
                    if new[k][m+j] is None or val>new[k][m+j]:
                        new[k][m+j]=val
                        if return_choice: back[k][m+j]=(k,m,('P',j,l))
        dp=new
        if return_choice: backs.append(back)
    best=dp[5][5]
    if not return_choice:
        return best
    # reconstruct
    k=m=5; Lsel=[]; Psel=[]
    for l in range(95,-1,-1):
        pk,pm,choice=backs[l][k][m]
        typ=choice[0]
        if typ=='L': Lsel.append(choice[1])
        else:
            j=choice[1]; col=choice[2]
            for _,u in pord[col][:j]: Psel.append(int(u))
        k,m=pk,pm
    Lsel=sorted(Lsel); Psel=sorted(Psel)
    return best,Lsel,Psel

def dp_max_only(gl,hp):
    return dp_max(gl,hp,False)

def worst_U_given(w,v,i,j,k,calready=None, exact=False):
    st=calready or get_stats(w,exact=False)
    const,gl,hp,aux=triple_gains(w,v,i,j,k,exact=exact)
    # dp returns full bracket including constant
    val,Lsel,Psel=dp_max(gl,hp,return_choice=True)
    return const+val, Lsel, Psel, const, gl, hp, aux

def piece_coef_o(S, v,i,j,k,Lsel,Psel, p=P,q=Q,Lam=LAM):
    """Per-cell-orbit coefficient vector beta such that beta.alpha is the
    bracket piece for (v,i,j,k,Lsel,Psel) where alpha are per-cell weights."""
    # base for every cell
    cv=cv_matrix(p,q); cvv=np.asarray(cv[v],dtype=object)
    A=p*q*(G.get_sched('4')['D']-G.get_sched('4')['HS'])
    B=q*(p*G.get_sched('4')['AS']-Lam)
    coef=np.empty(N,dtype=object)
    pen=((XP==i).astype(int)+(YP==j).astype(int)+(ZP==k).astype(int)).astype(object)
    for u in range(N): coef[u]=Lam*cvv[u]+B*pen[u]
    # lines
    for l in Lsel:
        y=l//NZ; z=l%NZ
        for x in range(NX):
            u=x*96+l
            coef[u]+=A-Lam*cvv[u]-B*((1 if y==j else 0)+(1 if z==k else 0)+(1 if x==i else 0))
    # points
    for u in Psel:
        coef[u]+=A-Lam*cvv[u]-B*((1 if XP[u]==i else 0)+(1 if YP[u]==j else 0)+(1 if ZP[u]==k else 0))
    return np.bincount(S['cell_orbit'],weights=np.array([float(z) for z in coef]),minlength=S['NO'])

def global_sep(alpha, GS=None, S=None, verbose=False, exact=False):
    """Exact (for integer alpha when exact=True) max bracket over all triples
    and all nonincident completions, using G3 independent-top5 values as
    upper bounds. Returns dict with max bracket, triple, Lsel, Psel, C0, gap."""
    if GS is None:
        GS=g3sym.G3Sym(S,P,Q,sched=SCHED,Lam=LAM)
    w=GS.expand(alpha).reshape(N)
    if exact:
        # alpha expected integer per-cell weights
        w=w.astype(np.int64)
        st=get_stats(w,True); C0v=c0_from_stats(st,GS.p,GS.q,GS.Lam)
    else:
        w=w.astype(float); st=get_stats(w,False); C0v=float(c0_from_stats(st,GS.p,GS.q,GS.Lam))
    G3fl,arg,vals,gsel,P=GS.eval_float(np.asarray(alpha,dtype=float) if not exact else np.asarray(alpha,dtype=float))
    # vals are G3 upper bounds (float). When exact, use separate exact UB computations only if needed.
    order=np.argsort(-vals)
    best=None; bestt=None; bestU=None; checked=0
    for t in order:
        ub=float(vals[t])
        if best is not None and ub<=best:
            break
        tr=GS.triples[int(t)]; v=tr['v']; i=tr['i']; j=tr['j']; k=tr['k']
        const,gl,hp,aux=triple_gains(w,v,i,j,k,exact=exact,p=GS.p,q=GS.q,Lam=GS.Lam)
        val,Lsel,Psel=dp_max(gl,hp,return_choice=True)
        val=val+const
        if best is None or val>best:
            best=val; bestt=int(t); bestU=(Lsel,Psel);
            if verbose: print('  sep new best',float(best),'t',bestt,'vijk',(v,i,j,k),'U',(Lsel,Psel),'checked',checked,flush=True)
        checked+=1
    return dict(gap=(C0v-best),C0=C0v,best=best,t=bestt,U=bestU,checked=checked,
                alpha=np.asarray(alpha,dtype=float),vals=vals,order=order)
