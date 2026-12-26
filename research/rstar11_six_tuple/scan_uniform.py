#!/usr/bin/env python3
"""Correct x-degree (length 6 for r=5; length 5 for r=6) uniform weighted-prefix scan.
Minimum over integer e is attained at an endpoint of the piecewise-linear gap."""
import itertools, json, sys
from fractions import Fraction
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'research'/'rstar11_analytic'))
from coefficients_gen import coeffs_from_tail

Q34=[14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152,158]
KSTAR=[0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4]
Q32=Q34[:29]; K32=[0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4]
Q33=Q34[:30]; K33=[0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4]
assert len(Q34)==len(KSTAR)==31 and len(K32)==len(Q32)==29 and len(Q33)==len(K33)==30

def comps(r,qx):
    return [u for u in itertools.product(range(r+1), repeat=qx) if sum(u)==r]

def scan_r5(Q,K, track_orbits=False):
    D,H,A,B,C=coeffs_from_tail(5,Q,K)
    Hs,As,Bs,Cs=map(int,(H*D,A*D,B*D,C*D)); D=int(D)
    q1,q2,q3=6,8,12; G=q1*q2*q3; pairvol=5*(q1+q2+q3); Lmax=q1+q2+q3; Emax=sum((q1,q2,q3))-1
    cs=comps(5,6)
    neg=0; neg_orbits=set(); worst=None; minnum=[]
    for rr in cs:
      for ss in cs:
        e0=sum(a*b for a,b in zip(rr,ss))
        t=min(q3*a+q2*b-a*b for a,b in zip(rr,ss))
        c0=(D-Hs)*(G-pairvol-5)-As*(q1*q2+q1*q3-10)- (As+Bs)*Lmax - Bs*Emax -4*Cs  # wait recompute below clean
        # gap(e) = (D-Hs)(441+e) - As*(201 - max(0,t-e)) -(As+Bs)*27 - Bs*25 -4Cs
        base=(D-Hs)*441-(As+Bs)*27-Bs*25-4*Cs
        def gap(e): return base+(D-Hs)*e-As*(201-max(0,t-e))
        cand={e0}
        if e0<=min(130,t-1): cand.add(min(130,t-1))
        if max(e0,t)<=130: cand.add(max(e0,t))
        # include all endpoints; min
        g,rg=min((gap(e),e) for e in cand)
        if g<worst[0] if worst else True: worst=(g,rr,ss,rg,e0,t)
        if g<0:
            neg+=1
            if track_orbits:
                # canonical under simultaneous coordinate permutation (S_6 on x-values)
                # avoid computing heavy permutations here; use histogram multiset of pairs (r_i,s_i)
                sig=tuple(sorted(zip(rr,ss)))
                neg_orbits.add(sig)
    return dict(D=D,Hs=Hs,As=As,Bs=Bs,Cs=Cs,neg=neg,neg_sigs=len(neg_orbits),worst_gap=worst[0],worst_gapD=Fraction(worst[0],D),worst=worst)

def scan_r6_n5():
    Q=[13,17]; K=[1,1]; r=6; qx=5
    D,H,A,B,C=coeffs_from_tail(6,Q,K); Hs,As,Bs,Cs=map(int,(H*D,A*D,B*D,C*D)); D=int(D)
    q1,q2,q3=5,7,11; G=q1*q2*q3; pairvol=r*(q1+q2+q3); L=q1+q2+q3; Emax=L-1
    cs=comps(6,qx); neg=0; worst=None
    # gap(e)=(D-Hs)(241+e)-As*(149 - max(0,t-e))-(As+Bs)*24-Bs*22-4Cs
    # Px=71-max, Py=49,Pz=29 => P=149-max
    base=(D-Hs)*241-As*149-(As+Bs)*24-Bs*22-4*Cs
    for rr in cs:
      for ss in cs:
        e0=sum(a*b for a,b in zip(rr,ss))
        t=min(q3*a+q2*b-a*b for a,b in zip(rr,ss))
        def gap(e): return base+(D-Hs)*e+As*max(0,t-e)
        cand={min(138,e0)}
        if e0<=min(138,t-1): cand.add(min(138,t-1))
        if max(e0,t)<=138: cand.add(max(e0,t))
        g,rg=min((gap(e),e) for e in cand)
        if worst is None or g<worst[0]: worst=(g,rr,ss,rg,e0,t)
        if g<0: neg+=1
    return dict(D=D,neg=neg,worst_gapD=Fraction(worst[0],D),worst=worst,comps=len(cs))

if __name__=='__main__':
  results={}
  # all n=4..34 with KSTAR-truncated rule
  print('n  |D| digits  neg_pairs  neg_sigs  worst_gap/D')
  rows=[]
  for n in range(4,35):
    L=n-3; Q=Q34[:L]; K=KSTAR[:L]
    res=scan_r5(Q,K,track_orbits=True)
    row={'n':n,'neg':res['neg'],'neg_sigs':res['neg_sigs'],'worst_gapD':str(res['worst_gapD']),'worst_float':float(res['worst_gapD']),'worst_r':res['worst'][1],'worst_s':res['worst'][2]}
    rows.append(row)
    print(n,len(str(res['D'])),res['neg'],res['neg_sigs'],row['worst_float'])
  results['KSTAR_truncated_all_n']=rows
  # specific published schedules
  for name,Q,K in [('n32_published',Q32,K32),('n33_published',Q33,K33),('n34_KSTAR',Q34,KSTAR)]:
    res=scan_r5(Q,K,track_orbits=True)
    results[name]={k:(str(v) if isinstance(v,Fraction) else v) for k,v in res.items() if k not in ('worst',)}
    results[name]['worst_tuple_sizes']=[str(x) if isinstance(x,Fraction) else (list(x) if isinstance(x,tuple) else x) for x in (res['worst'][0],res['worst'][1],res['worst'][2],res['worst'][3],res['worst'][4],res['worst'][5])]
    print(name,'neg',res['neg'],'sigs',res['neg_sigs'],'worst/D',res['worst_gapD'],float(res['worst_gapD']))
  r6=scan_r6_n5()
  results['r6_n5']={k:(str(v) if isinstance(v,Fraction) else v) for k,v in r6.items() if k!='worst'}
  results['r6_n5']['worst']=[str(x) for x in r6['worst']]
  print('r6 n5',r6)
  Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=1))
