import itertools, json
from collections import defaultdict
cs=[u for u in itertools.product(range(6),repeat=6) if sum(u)==5]
print(len(cs))
# canonical under S6: sorted multiset of pairs (r_i,s_i)
def canon(r,s):
    return tuple(sorted(zip(r,s)))
orb=defaultdict(list)
for r in cs:
    for s in cs:
        orb[canon(r,s)].append((r,s))
print('orbits',len(orb),'sizes', sorted(set(len(v) for v in orb.values())))
# check orbit sizes sum
print(sum(len(v) for v in orb.values()))
# negative uniform pairs distribution
import sys
from pathlib import Path as _P
sys.path.insert(0, str(_P(__file__).resolve().parents[2] / 'research' / 'rstar11_analytic'))
from coefficients_gen import coeffs_from_tail
Q=[14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152]
K=[0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4]
D,H,A,B,C=coeffs_from_tail(5,Q,K); HS=D*H;AS=D*A;BS=D*B;CS=D*C
def g(r,s):
    e0=sum(a*b for a,b in zip(r,s)); t=min(12*a+8*b-a*b for a,b in zip(r,s))
    e=max(e0,t); P=201-max(0,t-e); W=441+e
    return (D-HS)*W-AS*P-(AS+BS)*27-BS*25-4*CS
neg=[k for k,v in orb.items() if g(*v[0])<0]
print('negative orbits',len(neg),'sum sizes',sum(len(orb[k]) for k in neg))
from collections import Counter
print('orbit size distribution neg',Counter(len(orb[k]) for k in neg))
print('support sizes',Counter(sum(1 for a,b in k if a+b>0) for k in neg))
# top worst orbits
for k in sorted(neg,key=lambda k:g(*orb[k][0]))[:20]:
    print(orb[k][0][0],orb[k][0][1],'size',len(orb[k]),'gap/D',float(g(*orb[k][0])/D))
# save
json.dump({'num_orbits':len(orb),'neg_orbits':[list(map(list,k)) for k in neg]},open('research/rstar11_n33_joint/orbits_summary.json','w'))
