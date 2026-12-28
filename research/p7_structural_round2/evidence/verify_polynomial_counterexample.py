#!/usr/bin/env python3
"""Exact checks for the r=4 local-projection counterexample Q=(3,3,5)."""
import json, itertools
from fractions import Fraction
from pathlib import Path

d=json.loads(Path(__file__).with_name('local_proj_counterexample.json').read_text())
q=tuple(d['q']); r=d['r']; boxes=d['boxes']
assert q==(3,3,5) and r==4
by={}
for B in boxes:
    T=tuple(B['dir']); a=tuple(B['pattern'])
    assert len(T)>=2 and all(1<=i<=3 for i in T)
    assert a==tuple(a)
    # patterns may be stored 0-based; box direction/pattern product check
    assert len(a)==len(T)
    by.setdefault(T,[]).append(a)
# unique boxes and direction cap
assert all(len(v)==len(set(v)) for v in by.values())
assert max(map(len,by.values()))<=r
# cover all 45 points
for x in itertools.product(*[range(v) for v in q]):
    hit=False
    for T,pat in by.items():
        for a in pat:
            if tuple(x[i-1] for i in T)==a:
                hit=True; break
        if hit: break
    assert hit, x
# pair-only capacity is < 1
Spair=sum(Fraction(1,q[i]*q[j]) for i in range(3) for j in range(i+1,3))
assert 4*Spair==Fraction(44,45)<1
print('general 4-admissible cover: %d boxes, directions %s'%(len(boxes),{k:len(v) for k,v in by.items()}))
print('pair-only capacity bound 4*sum=44/45<1, so no pair-only 4-cover')
print('COUNTEREXAMPLE CHECKS PASS')
