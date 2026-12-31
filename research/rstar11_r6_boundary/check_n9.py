"""p=11, r=6, n=9. Python 3.11+, standard library, no external input files.
Evaluate by direct enumeration of all six tail bits and by a separate
integer recurrence on the number of successes. See PROOF.md.
"""
from itertools import product
from math import prod
from fractions import Fraction

if not __debug__:
    raise SystemExit('Run without -O to enable the certificate checks.')

pref = (5,7,11)
r = 6
tail = (13,17,23,25,31,35)
t = (2,2,2,2,4,4)
d = tuple(q-r*(u-1) for q,u in zip(tail,t,strict=True))
D = prod(d)
assert all(v>0 for v in d)
W = prod(pref)-r*(sum(pref)+1)
plane = sum(prod(pref)//a-r for a in pref)
line_point = sum(pref)+1
# All centres on the complete grid are equivalent by relabelling.
matches = [u.count(0) for u in product(*(range(q) for q in pref))]
e = sum(max(0,j-1) for j in matches)
c = sum(max(0,(1<<j)-4) for j in matches)
bounds = (plane+line_point, e+line_point, c)
assert (W,bounds)==(241,(173,46,4))

# Sum over complete strings, including unused suffix bits.
H = A = B = C = 0
for bits in product((0,1),repeat=6):
    weight = prod(1 if s else di-1 for s,di in zip(bits,d,strict=True))
    for j in range(6):
        m = 1 << sum(bits[:j])
        if m >= t[j]:
            H += Fraction(r*weight*(m-t[j]),d[j])
            A += Fraction(r*weight*m,d[j])
        elif 2*m == t[j]:
            B += Fraction(r*weight*m,d[j])
        else:
            assert 4*m == t[j]
            C += Fraction(r*weight*m,d[j])
assert (D,H,A,B,C)==(5496491,205272,3682524,12586530,3006720)
gap = (D-H)*W - A*bounds[0] - B*bounds[1] - C*bounds[2]

# Independent computation directly in units of total charge.
counts = [1]
total = 0
for di,ti in zip(d,t,strict=True):
    total *= di
    for k,n in enumerate(counts):
        m = 1 << k
        upper = ((m-ti)*241+m*173 if m>=ti else m*46 if 2*m==ti else 4*m)
        total += 6*n*upper
    counts = [(di-1)*v+w for v,w in zip(counts+[0],[0]+counts,strict=True)]
assert sum(counts)==D
assert gap == D*W-total == 47099867 > 0
print("D,H,A,B,C:",*[int(x) for x in (D,H,A,B,C)])
print("required",D*W,"upper",total,"gap",gap,"scaled gap",gap/D)
print("PASS p=11 r=6 n=9 prefix obstruction")
