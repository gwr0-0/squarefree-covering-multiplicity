#!/usr/bin/env python3
import sys, itertools, json, time
from pathlib import Path
from collections import defaultdict, Counter
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'research'/'rstar11_analytic'))
from coefficients_gen import coeffs_from_tail
Q=[14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152,158]
K=[0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4]
D,H,A,B,C=coeffs_from_tail(5,Q,K)
HS=int(H*D); AS=int(A*D); BS=int(B*D); CS=int(C*D)
cs=[u for u in itertools.product(range(6),repeat=6) if sum(u)==5]
def gap(r,s):
    e0=sum(a*b for a,b in zip(r,s)); t=min(12*a+8*b-a*b for a,b in zip(r,s))
    # piecewise linear; worst over e in [e0,130] at endpoints e=max(e0,t), 130
    es={e0,130}
    if e0<=t<=130: es.add(t)
    best=None
    for e in es:
        g=(D-HS)*(441+e)-AS*(201-max(0,t-e))-(AS+BS)*27-BS*25-4*CS
        if best is None or g<best[0]: best=(g,e)
    return best
def canon(r,s): return tuple(sorted(zip(r,s)))
orb=defaultdict(list)
for r in cs:
    for s in cs: orb[canon(r,s)].append((r,s))
assert sum(len(v) for v in orb.values())==63504
negorb={}; pos=0; neg=0
for k,v in orb.items():
    assert all(gap(r,s)[0]==gap(*v[0])[0] for r,s in v)  # invariance check
    g,e=gap(*v[0])
    if g<0: negorb[k]=g; neg+=len(v)
    else: pos+=len(v)
print('orbits total',len(orb),'neg orbits',len(negorb),'neg pairs',neg,'pos',pos)
print('orbit size dist neg',Counter(len(orb[k]) for k in negorb))
print('support dist neg',Counter(sum(1 for a,b in k if a+b>0) for k in negorb))
worst=min(negorb,key=lambda k:negorb[k]); bestpos=min((k for k in orb if k not in negorb),key=lambda k:gap(*orb[k][0])[0])
print('worst',orb[worst][0],float(negorb[worst]/D),worst)
print('best positive',orb[bestpos][0],float(gap(*orb[bestpos][0])[0]/D))
# save reps in canonical order sorted by worst gap ascending
rep=[]
for k in sorted(negorb,key=lambda k:negorb[k]):
    r,s=orb[k][0]
    rep.append({'r':list(r),'s':list(s),'size':len(orb[k]),'gap':str(negorb[k]),'gap_float':float(negorb[k]/D)})
json.dump({'Q':Q,'K':K,'neg_orbits':rep,'neg_pairs':neg,'positive_pairs':pos,'orbits_total':len(orb),'orbits_negative':len(negorb)},open(str(__import__('pathlib').Path(__file__).with_name('orbits.json')),'w'),indent=1)
print('saved orbits.json')
