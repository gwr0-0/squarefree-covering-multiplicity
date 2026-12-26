import itertools, json, sys
from functools import lru_cache
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'research' / 'rstar11_analytic'))
from coefficients_gen import coeffs_from_tail
Q=[14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152]
K=[0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4]
D,H,A,B,C=coeffs_from_tail(5,Q,K)
HS=int(H*D); AS=int(A*D); BS=int(B*D); CS=int(C*D)
assert H*D==HS and A*D==AS and B*D==BS and C*D==CS
Q6,Q8,Q12=6,8,12
G=Q6*Q8*Q12
MASKS=list(range(1,64))

@lru_cache(None)
def gen_side(r):
    """return list of shapes; shape = tuple of frozensets (one per x-label) for y or z values"""
    r=tuple(r)
    # enumerate count vectors over masks by DFS; return sets list
    out=[]
    counts=[0]*63
    def rec(idx, rem):
        if idx==63:
            if not any(rem):
                # build sets
                sets=[set() for _ in range(6)]
                lab=0
                for mi in range(63):
                    c=counts[mi]
                    for _ in range(c):
                        for i in range(6):
                            if (MASKS[mi]>>i)&1: sets[i].add(lab)
                        lab+=1
                out.append(tuple(frozenset(s) for s in sets))
            return
        m=MASKS[idx]
        bits=[i for i in range(6) if (m>>i)&1]
        mx=min(rem[i] for i in bits)
        for c in range(mx+1):
            if c:
                for i in bits: rem[i]-=c
                counts[idx]=c
            rec(idx+1,rem)
            if c:
                for i in bits: rem[i]+=c
                counts[idx]=0
    rec(0,list(r))
    return out

def allowed_from_shape(Ys,Zs):
    # Ys[i] set of y labels for xy boxes at x=i; Zs[i] set for xz
    allow=[[[True]*12 for _ in range(8)] for _ in range(6)]
    for i in range(6):
        for y in Ys[i]:
            for z in range(12): allow[i][y][z]=False
        for z in Zs[i]:
            for y in range(8): allow[i][y][z]=False
    return allow

def stats_w0(allow):
    W0=sum(1 for i in range(6) for j in range(8) for k in range(12) if allow[i][j][k])
    xs=[sum(1 for j in range(8) for k in range(12) if allow[i][j][k]) for i in range(6)]
    ys=[sum(1 for i in range(6) for k in range(12) if allow[i][j][k]) for j in range(8)]
    zs=[sum(1 for i in range(6) for j in range(8) if allow[i][j][k]) for k in range(12)]
    Px=max(xs); Py=max(ys); Pz=max(zs)
    Lx=max(sum(1 for i in range(6) if allow[i][j][k]) for j in range(8) for k in range(12))
    Ly=max(sum(1 for j in range(8) if allow[i][j][k]) for i in range(6) for k in range(12))
    Lz=max(sum(1 for k in range(12) if allow[i][j][k]) for i in range(6) for j in range(8))
    # E_v and J
    J=0; E=0
    for i in range(6):
        for j in range(8):
            for k in range(12):
                ev=sum(1 for z2 in range(12) if allow[i][j][z2]) + sum(1 for y2 in range(8) if allow[i][y2][k]) + sum(1 for x2 in range(6) if allow[x2][j][k]) - (1 if allow[i][j][k] else 0)
                pv=xs[i]+ys[j]+zs[k]
                E=max(E,ev); J=max(J,pv+2*ev)
    return dict(W0=W0,Px=Px,Py=Py,Pz=Pz,P=Px+Py+Pz,Lx=Lx,Ly=Ly,Lz=Lz,L=Lx+Ly+Lz,E=E,J=J)

def gap_uniform(p):
    # p: stats dict. robust w0=1_R0; M=1
    W=p['W0']-5*p['Lx']-5
    L=p['L']
    return 2*(D-HS)*W - (2*AS-D)*p['P'] - 2*(BS-D)*p['E'] - D*p['J'] - 2*(AS+BS)*(L+1) - 8*CS
