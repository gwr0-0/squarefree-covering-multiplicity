import json, sys, time
from functools import lru_cache
from collections import Counter
orb=json.load(open('orbits.json'))['neg_orbits']
masks=[m for m in range(1,64)]
bits=[tuple(i for i in range(6) if (m>>i)&1) for m in masks]
@lru_cache(None)
def nshapes(r):
    # number of multisets of nonzero masks with column sums r
    r=tuple(r)
    if sum(r)==0: return 1
    if r[0]==0:
        # masks cannot contain col0; reduce dimension
        # shift columns down to 5? use same template over remaining cols
        pass
    # recursion: take lowest column with nonzero; every mask covering it can occur 0..r[col] times
    c=next(i for i,x in enumerate(r) if x)
    total=0
    # select multiset of masks containing column c: enumerate all subsets of masks with c bit, but avoid overcount:
    # use recursion over masks with index >= start, and require all remaining masks do not...
    # Simpler: full recursion over mask indices with memo
    return None

# DP recursion over mask index
from functools import lru_cache
def count_shapes(r):
    r=tuple(r)
    @lru_cache(None)
    def rec(idx, rem):
        if idx==len(masks): return 1 if sum(rem)==0 else 0
        b=bits[idx]
        if not b: return 0
        mx=min(rem[i] for i in b)
        tot=0
        for c in range(mx+1):
            if c==0:
                tot+=rec(idx+1,rem)
            else:
                nr=list(rem)
                for i in b: nr[i]-=c
                tot+=rec(idx+1,tuple(nr))
        return tot
    return rec(0,r)

t0=time.time()
cnt={}
tot=0; di={}
for o in orb:
    r=tuple(o['r']); s=tuple(o['s'])
    key=(r,s)
    if key not in cnt:
        cnt[key]=count_shapes(r)*count_shapes(s)
    tot+=cnt[key]
print('total shapes',tot,'distinct pairs',len(cnt),'time',time.time()-t0)
vals=sorted(cnt.values())
print('largest orbit shape counts',vals[-10:])
print('sum max?')
# distribution
print(Counter(vals).most_common(10))
# worst per orbit
worst=sorted(((v,k) for k,v in cnt.items()),reverse=True)[:10]
for v,k in worst:
    print(v,'nsh',count_shapes(k[0]),count_shapes(k[1]),k)
json.dump({'total_shapes':tot,'per_orbit':[{'r':list(k[0]),'s':list(k[1]),'shapes':v} for k,v in cnt.items()]},open('shape_counts.json','w'))
