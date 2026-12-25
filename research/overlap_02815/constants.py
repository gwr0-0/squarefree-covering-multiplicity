"""Rational verification of the two hand-checkable polynomial inequalities.
Python 3.10+, standard library.
"""
from fractions import Fraction as Q
from math import comb
if not __debug__:
    raise SystemExit("Enable assertions")

c,M,k,s,d=map(Q,(".2815",".084",".37345",".565",".4"))
a,r=1-2*c,4*c
D,P=[],[]
for i in range(6):
    # Taylor coefficients by convolution.
    K=[k,s,-d,0,0,0]
    H=[k+M*(1+a/2), s+M*r/2, -d,0,0,0]
    L=[a,r,0,0,0,0]
    D.append(2*L[i]*M*(3+M)-sum(H[j]*H[i-j] for j in range(i+1)))
    cur=2*K[i]-sum(K[j]*K[i-j] for j in range(i+1))+3*c*(i==1)
    P.append((1-M)*K[i]-2*c*(cur-(last if i else 0)))
    last=cur
assert s>d and 0<k<k+s/2<1 and 0<a<a+r/2==1
assert D[-1]==0 and min(D[:3])>0 and D[3]+D[4]/2>0 and D[4]<0
v=P[2]+P[3]/2+P[5]/8
assert P[3]<0<P[4] and P[5]<0 and v>0 and 4*P[0]*v>P[1]**2
for name,row in [('D',D),('P',P),('quadratic',[v,4*P[0]*v-P[1]**2])]:
    print(name,' '.join(str(x) for x in row))
    print(name,' '.join(f'{float(x):.14f}' for x in row))
# Alternative coefficient check after x=t/(2+2t), shifting at x=1/64 if needed.
def transformed(row,left,right):
    n=len(row)-1
    return [sum(row[i]*comb(i,j)*left**(i-j)*(right-left)**j*comb(n-j,l-j)
                for i in range(n+1) for j in range(min(i,l)+1)) for l in range(n+1)]
for row in (D,P):
    for left,right in [(0,Q(1,128)),(Q(1,128),Q(1,2))]:
        assert min(transformed(row,left,right))>0
print("PASS: c=563/2000 for every n>=2")
