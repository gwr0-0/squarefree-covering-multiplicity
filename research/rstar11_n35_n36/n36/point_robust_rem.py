#!/usr/bin/env python3
"""Point-deletion-robust G3-type certificate for a FIXED set of five yz lines.
Optimizes a mask-symmetry-invariant weight over weights on the residual mask.
HiGHS only proposes; exact checks are separate."""
import sys,time,json,hashlib,argparse
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,vstack
from scipy.optimize import linprog
HERE=Path(__file__).resolve().parent
sys.path.insert(0,HERE); sys.path.insert(0,str(HERE.parent/'n36_g3lp')); sys.path.insert(0,str(HERE.parent/'p11_row3152'))
import core,trisym,gclib as G,lp_g3
from lp_kappa_del import threshold_num
NX,NY,NZ,N=6,8,12,576
XP,YP,ZP=G.COORD[:,0].copy(),G.COORD[:,1].copy(),G.COORD[:,2].copy()

def top5_from_orbits(vals,mults):
    order=np.argsort(-vals); rem=5; tot=0.0; picks=[]
    for idx in order:
        if rem<=0: break
        take=int(min(int(mults[idx]),rem))
        if take<=0: continue
        tot+=float(vals[idx])*take; picks.append((int(idx),take)); rem-=take
    return tot,picks

class PointSym:
    def __init__(self,S,p=5,q=2,sched=None,Lam=None):
        self.S=S; self.p=p; self.q=q; self.sched=G.get_sched('4') if sched is None else sched
        if Lam is None: Lam=threshold_num(p,q)
        self.Lam=int(Lam)
        A,B,C,F,H,Lam=G.coeffs(p,q,self.sched,self.Lam)
        self.Ai,self.Bi,self.Ci,self.Fi,self.Hi=A,B,C,F,H
        self.Af,self.Bf,self.Cf,self.Ff,self.Hf=map(float,(A,B,C,F,H)); self.Lamf=float(Lam)
        self.CV=G.cv_matrix(p,q); self.CVf=self.CV.astype(float)
        self.co=S['cell_orbit']; self.O=S['NO']; self.osz=S['orbit_size'].astype(float)
        self.mask=S['mask'].reshape(N); self.triples=S['triples']; self.NT=len(self.triples)
        self.tv=np.array([t['v'] for t in self.triples],dtype=np.int64)
        self.ti=np.array([t['i'] for t in self.triples],dtype=np.int64)
        self.tj=np.array([t['j'] for t in self.triples],dtype=np.int64)
        self.tk=np.array([t['k'] for t in self.triples],dtype=np.int64)
        self.t_point_reps=[np.array([r for r,m,e in t['points']],dtype=np.int64) for t in self.triples]
        self.t_point_mult=[np.array([m for r,m,e in t['points']],dtype=np.float64) for t in self.triples]
    def expand(self,alpha): return np.asarray(alpha,dtype=float)[self.co]
    def orbit_average(self,w):
        w=np.asarray(w,dtype=float).reshape(N); s=np.bincount(self.co,weights=w,minlength=self.O); return s/self.osz
    def precompute(self,alpha):
        w=self.expand(alpha); w3=w.reshape(NX,NY,NZ); W=float(w.sum())
        px=w3.sum(axis=(1,2)); py=w3.sum(axis=(0,2)); pz=w3.sum(axis=(0,1))
        lxy=w3.sum(axis=2); lxz=w3.sum(axis=1); lyz=w3.sum(axis=0)
        E=lxy[:,:,None]+lxz[:,None,:]+lyz[None,:,:]-w3
        Lx=float(lyz.max()); Ly=float(lxz.max()); Lz=float(lxy.max()); M=float(w.max()); Ev=float(E.max())
        C0=self.Af*W-self.Cf*Ev-self.Ff*(Lx+Ly+Lz+M)-self.Hf*M
        baseP=(self.Af-self.Lamf*self.CVf)*w[None,:]
        Jv=self.CVf@w
        return dict(w=w,w3=w3,W=W,px=px,py=py,pz=pz,C0=float(C0),Lx=Lx,Ly=Ly,Lz=Lz,M=M,Ev=Ev,baseP=baseP,Jv=Jv)
    def eval_float(self,alpha,P=None,want_pieces=False):
        P=self.precompute(alpha) if P is None else P
        baseP,w,Jv=P['baseP'],P['w'],P['Jv']; sx,sy,sz=P['px'],P['py'],P['pz']
        vals=np.empty(self.NT); gsel=[None]*self.NT if want_pieces else None
        Bf,Lamf=self.Bf,self.Lamf
        for t in range(self.NT):
            v=int(self.tv[t]); i=int(self.ti[t]); j=int(self.tj[t]); k=int(self.tk[t])
            pr=self.t_point_reps[t]
            pen=(XP[pr]==i).astype(float)+(YP[pr]==j)+(ZP[pr]==k)
            hp=baseP[v,pr]-Bf*pen*w[pr]
            t5p,pp=top5_from_orbits(hp,self.t_point_mult[t])
            vals[t]=Lamf*Jv[v]+Bf*(sx[i]+sy[j]+sz[k])+t5p
            if want_pieces:
                Psel=[]
                for oi,cnt in pp: Psel.extend(self.triples[t]['points'][oi][2][:cnt])
                gsel[t]=(Psel,)
        Gv=P['C0']-float(vals.maxage if False else vals.max()); arg=int(vals.argmax())
        return Gv,arg,vals,gsel,P
    def piece_coefs(self,t,Psel):
        tr=self.triples[int(t)]; v=tr['v']; i=tr['i']; j=tr['j']; k=tr['k']
        cv=self.CVf[v]
        coef=self.Lamf*cv+self.Bf*((XP==i).astype(float)+(YP==j)+(ZP==k))
        pts=np.asarray(Psel,dtype=np.int64)
        if len(pts):
            coef[pts]+=self.Af-self.Lamf*cv[pts]-self.Bf*((XP[pts]==i).astype(float)+(YP[pts]==j)+(ZP[pts]==k))
        return np.bincount(self.co,weights=coef,minlength=self.O)

class PointLP:
    def __init__(self,GS):
        self.GS=GS; self.O=GS.O; self.NV=GS.O+6
        self.E,self.LX,self.LY,self.LZ,self.M,self.HC=range(GS.O,GS.O+6)
        self.scale=float(GS.p*GS.q*GS.sched['D'])
        self.base=lp_g3.base_constraints(GS)
        self.pieces={}
        self.Aeq=csr_matrix((GS.osz.astype(float),(np.zeros(GS.O,dtype=int),np.arange(GS.O))),shape=(1,self.NV))
        self.beq=np.array([1.0])
        c=np.zeros(self.NV); c[:GS.O]=-GS.Af/self.scale*GS.osz
        c[self.E]=GS.Cf/self.scale; c[self.LX]=GS.Ff/self.scale; c[self.LY]=GS.Ff/self.scale; c[self.LZ]=GS.Ff/self.scale
        c[self.M]=(GS.Ff+GS.Hf)/self.scale; c[self.HC]=1.0; self.c=c
        self.lb=np.zeros(self.NV); self.ub=np.full(self.NV,np.inf); self.ub[:GS.O]=1.0
        orb_ok=np.array([bool(GS.mask[GS.S['orbit_cells'][o][0]]) for o in range(GS.O)])
        self.ub[:GS.O]=orb_ok.astype(float); self.lb[self.HC]=-np.inf
    def add_piece(self,key,coef):
        if key not in self.pieces: self.pieces[key]=np.asarray(coef,dtype=float); return True
        return False
    def add_pieces_from(self,alpha,topk=60):
        Gf,arg,vals,gsel,P=self.GS.eval_float(alpha,want_pieces=True)
        order=np.argsort(-vals)[:topk]; added=0
        for t in order:
            Psel=gsel[t][0]; key=(int(t),tuple(sorted(Psel)))
            coef=self.GS.piece_coefs(int(t),Psel)/self.scale
            if self.add_piece(key,coef): added+=1
        return Gf,int(arg),vals,P,added
    def add_pieces_from_vals(self,vals,gsel,topk=60):
        order=np.argsort(-vals)[:topk]; added=0
        for t in order:
            Psel=gsel[t][0]; key=(int(t),tuple(sorted(Psel)))
            coef=self.GS.piece_coefs(int(t),Psel)/self.scale
            if self.add_piece(key,coef): added+=1
        return added
    def solve(self):
        rows=[self.base]
        if self.pieces:
            P=np.vstack([np.concatenate([v,[0.0,0.0,0.0,0.0,0.0,-1.0]]) for v in self.pieces.values()])
            rows.append(csr_matrix(P))
        A_ub=vstack(rows,format='csr'); b_ub=np.zeros(A_ub.shape[0])
        return linprog(self.c,A_ub=A_ub,b_ub=b_ub,A_eq=self.Aeq,b_eq=self.beq,bounds=list(zip(self.lb,self.ub)),method='highs')

def mask_after_lines(row,Lsel):
    allow=np.load(HERE.parent/'n36_g3lp'/'allow36.npz')['allow'][row].reshape(NX,NY,NZ)
    m=allow.copy()
    for l in Lsel: m[:,l//12,l%12]=False
    return m

def solve_line_set(row,Lsel,p=5,q=2,Lam=None,maxit=100,init_w=None,verbose=True):
    m=mask_after_lines(row,Lsel); S=trisym.build(m.reshape(N)); GS=PointSym(S,p,q,Lam=Lam); lp=PointLP(GS)
    O=GS.O; t0=time.time()
    if init_w is None:
        allow=np.load(HERE.parent/'n36_g3lp'/'allow36.npz')['allow'][row]
        z=np.load(HERE/f'w_generalalloc_row{row}.npz'); w0=z['w'].astype(np.float64)*allow.astype(np.float64)
        w0.reshape(NX,NY,NZ)[:,np.array([l//12 for l in Lsel]),np.array([l%12 for l in Lsel])]=0.0
        init=GS.orbit_average(w0)
    else: init=np.asarray(init_w,dtype=float)
    # normalize sum osz alpha =1
    init=init/np.dot(GS.osz,init)
    Gf,arg,vals,P,added=lp.add_pieces_from(init,topk=80)
    hist=[]; best=None; last=None
    for it in range(maxit):
        res=lp.solve()
        if not res.success: return dict(row=row,Lsel=Lsel,ok=False,msg=str(res.message),iters=it)
        alpha=np.asarray(res.x[:O],dtype=float); lpval=float(-res.fun); last=lpval
        Gtrue,arg,vals,gsel,P=GS.eval_float(alpha,want_pieces=True)
        if verbose: print(f' row {row} L {Lsel} it {it} lp={lpval:.9g} true={Gtrue/lp.scale:.9g} O={O} NT={GS.NT} pieces={len(lp.pieces)} t={time.time()-t0:.1f}',flush=True)
        hist.append(dict(it=it,lpval=lpval,true=float(Gtrue/lp.scale),npieces=len(lp.pieces),arg=int(arg)))
        # rounding candidates
        for sc in (10**7,10**9):
            ai=np.round(alpha*sc).astype(np.int64)
            if ai.sum()==0: continue
            ar=ai.astype(float)
            Gf2,arg2,vals2,gsel2,P2=GS.eval_float(ar)
            norm=float(Gf2)/(sc*lp.scale)
            if best is None or norm>best[0]: best=(norm,int(sc),ai.copy(),arg2)
            if norm>0:
                return dict(row=row,Lsel=Lsel,ok=True,iters=it+1,O=O,NT=GS.NT,npieces=len(lp.pieces),
                            lpval=lpval,lastlp=last,scale=int(sc),alpha_int=best[2].tolist(),norm=best[0],
                            hist=hist,mask_size=int(m.sum()),time=time.time()-t0)
        added=lp.add_pieces_from_vals(vals,gsel,topk=80)
        if added==0:
            break
    return dict(row=row,Lsel=Lsel,ok=False,iters=len(hist),O=O,NT=GS.NT,npieces=len(lp.pieces),
                lpval=last,best=best[:3] if best else None,hist=hist,mask_size=int(m.sum()),time=time.time()-t0)

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--row',type=int,default=3152); ap.add_argument('--lines',type=str,required=True)
    ap.add_argument('--maxit',type=int,default=100); ap.add_argument('--p',type=int,default=5); ap.add_argument('--q',type=int,default=2)
    a=ap.parse_args(); L=[int(x) for x in a.lines.split(',')]
    r=solve_line_set(a.row,L,p=a.p,q=a.q,maxit=a.maxit)
    print({k:v for k,v in r.items() if k not in ('hist','alpha_int')})
