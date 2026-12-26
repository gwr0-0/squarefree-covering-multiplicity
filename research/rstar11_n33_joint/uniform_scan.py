import sys, itertools
from pathlib import Path as _P
sys.path.insert(0, str(_P(__file__).resolve().parents[2] / 'research' / 'rstar11_analytic'))
from coefficients_gen import coeffs_from_tail
Q34=[14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152,158]
KSTAR=[0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4]
Q=Q34[:30]; K=KSTAR[:30]
D,H,A,B,C=coeffs_from_tail(5,Q,K)
cs=[u for u in itertools.product(range(6),repeat=6) if sum(u)==5]
HS=D*H; AS=D*A; BS=D*B; CS=D*C
def g_old(r,s,e):
    t=min(12*a+8*b-a*b for a,b in zip(r,s))
    W=441+e; P=201-max(0,t-e)
    return (D-HS)*W-AS*P-(AS+BS)*27-BS*25-4*CS
def g_ref(r,s,e):
    e0=sum(a*b for a,b in zip(r,s)); t=min(12*a+8*b-a*b for a,b in zip(r,s))
    W=441+e; P=201-max(0,t-e+e0)
    return (D-HS)*W-AS*P-(AS+BS)*27-BS*25-4*CS
neg_old=0; neg_ref=0; wo=None; wr=None
for r in cs:
  for s in cs:
    e0=sum(a*b for a,b in zip(r,s)); t=min(12*a+8*b-a*b for a,b in zip(r,s))
    wold=g_old(r,s,max(t,e0)); wref=g_ref(r,s,t+e0)
    # verify min via a few boundary points (convex piecewise linear)
    assert wold==min(g_old(r,s,e) for e in {e0, max(e0,t), 130})
    assert wref==min(g_ref(r,s,e) for e in {e0,t+e0,130})
    if wold<0: neg_old+=1
    if wref<0: neg_ref+=1
    if wo is None or wold<wo[0]: wo=(wold,r,s,e0,t)
    if wr is None or wref<wr[0]: wr=(wref,r,s,e0,t)
print('neg old',neg_old,'neg refined',neg_ref)
print('worst old gap/D',float(wo[0]/D),'tuple',wo[1:])
print('worst ref gap/D',float(wr[0]/D),'tuple',wr[1:])
