import itertools, json
from functools import lru_cache
cs=[u for u in itertools.product(range(6),repeat=6) if sum(u)==5]
# all nonempty masks over 6 bits
masks=[m for m in range(1,64)]
# count multisets of masks with column sums r (y-side shape classes ignoring S6? just count)
@lru_cache(None)
def nshapes(r):
    # recursion over masks: choose count 0..max
    from functools import lru_cache
    r=tuple(r)
    if not any(r): return 1
    # lowest-index nonzero column, choose a mask containing it to avoid ordering overcount? standard multiset enumeration:
    rec=[]
    def go(idx, rem, acc):
        if idx==len(masks):
            rec.append(acc) if not any(rem) else None
            return
        m=masks[idx]
        # max copies
        maxc=min(rem[i] for i in range(6) if (m>>i)&1) if all((m>>i)&1 or True for i in range(6)) else 0
        # actually max by bits in m
        mx=min([rem[i] for i in range(6) if (m>>i)&1])
        for c in range(mx+1):
            nr=list(rem)
            for i in range(6):
                if (m>>i)&1: nr[i]-=c
            go(idx+1,tuple(nr),acc+((m,c),) if c else acc)
    go(0,tuple(r),())
    return len(rec)
# too slow? evaluate for representative negative orbits only
orb=json.load(open('research/rstar11_n33_joint/orbits_summary.json'))
neg=[(tuple(p[0] for p in k),tuple(p[1] for p in k)) for k in orb['neg_orbits']]
seen={}
tot=0
for r,s in neg:
    nr=nshapes(r); ns=nshapes(s)
    tot+=nr*ns
    seen.setdefault((nr,ns),0); seen[(nr,ns)]+=1
print('total shape classes over neg orbits',tot)
print('pairs of shape-counts dist',sorted(seen.items(), key=lambda kv:-kv[0][0]*kv[0][1])[:20])
