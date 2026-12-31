"""Python 3.11+ and NumPy >=2.0. Exact integer check of the fixed-prefix obstruction."""
from pathlib import Path
from fractions import Fraction
from itertools import product
from math import prod
from collections import Counter
import hashlib
import json
import numpy as np

if not __debug__:
    raise SystemExit('Run without -O to enable the certificate checks.')

Q=(5,7,11,13,17,23,25)
TAIL=(31,35,37,41,47,53,55)
path=Path(__file__).resolve().parents[2]/'research/rstar11_r6_base/best_base.json'
raw=path.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='2c46f65044a9f99d4567715dc9274e2b31e488a8c7c6fb7f11ec109dc3c82582'
base=json.loads(raw)
assert tuple(base['q'])==Q and base['r']==6
rows=base['boxes']
assert len(set(map(tuple,rows)))==len(rows)==720
assert Counter(m for m,_ in rows)=={m:6 for m in range(128) if m.bit_count()>=2}
w=np.full(Q,240,dtype=np.uint8)
for mask,code in rows:
    key=[]
    for i,a in enumerate(Q):
        if mask>>i&1:
            key.append(code%a)
            code//=a
        else:
            key.append(slice(None))
    assert code==0
    w[tuple(key)]=0
assert np.count_nonzero(w)==6481571
# All sums in the weight generator are at most 240*6481571 < 2**31.
# There are 7 + 3*(21+35+35) = 280 possible penalty units.
def add_penalties(arr,axes,k,penalty):
    if 1<=arr.ndim<=4:
        ids=np.unravel_index(arr.argmax(),arr.shape)
        idx=[slice(None)]*7
        for a,i in zip(axes,ids,strict=True):
            idx[a]=i
        penalty[tuple(idx)]+=1 if arr.ndim==1 else 3
    if arr.ndim>1:
        for axis in range(k):
            add_penalties(arr.sum(axis=axis,dtype=np.int32),axes[:axis]+axes[axis+1:],axis,penalty)

for step in range(36):
    penalty=np.zeros(Q,dtype=np.uint16)
    add_penalties(w,list(range(7)),7,penalty)
    w=(w.astype(np.uint16)*32//(32+penalty)).astype(np.uint8)
W=int(w.sum())
assert W==145293508
print('weight',W,'positive entries',np.count_nonzero(w),flush=True)
# Recompute all projection maxima directly, independently of the generator.
S=[0]*8
for mask in range(1,128):
    axes=tuple(i for i in range(7) if not (mask>>i&1))
    S[mask.bit_count()]+=int(w.sum(axis=axes,dtype=np.int32).max())
assert S[1:]==[108098544,45255924,14300891,2776060,299521,10462,131]
# No-match transform. Every partial sum counts a subset, and finally 7W<2**31.
a=w.astype(np.int32)
for i in range(7):
    a=a.sum(axis=i,keepdims=True,dtype=np.int32)-a
a-=W
for i in range(7):
    a+=w.sum(axis=tuple(j for j in range(7) if j!=i),keepdims=True,dtype=np.int32)
E=int(a.max())
assert E==31268548
print('S[1..7]',S[1:],'E',E)
# At t=2 all stages have coefficient d_j = q_j-6.
d=[q-6 for q in TAIL]
D=prod(d)
cost=0
for j,dj in enumerate(d):
    # Enumerate all earlier bit histories, completing denominators with the suffix.
    for bits in product((0,1),repeat=j):
        m=1<<sum(bits)
        mass=prod(1 if b else d[i]-1 for i,b in enumerate(bits))
        charge=(m-2)*W+m*sum(S) if m>=2 else E+sum(S[2:])
        cost+=6*mass*charge*prod(d[j+1:])
ratio=Fraction(cost,D*W)
print('required',D*W,'upper',cost,'ratio',ratio,float(ratio))
assert ratio == Fraction(4824994825202439, 4973155228382950) < 1
assert D*W - cost == 321508074901708870
assert (D*W - cost + S[7]-1)//S[7] == 2454260113753503
print('PASS no completion through n=14 for the specified 720 boxes')
