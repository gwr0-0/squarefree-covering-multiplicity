"""Python 3.10+ standard library. All checks use integers and fractions."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import comb

if not __debug__:
    raise SystemExit("activate assertions, do not run with -O")

# Hsu, single-conflict-complete-graphs/paper.tex, lines 137--143, 160.
rows=['00 00 10 00 20 10 10','11 01 22 01 01 11','20 11 01 20 20',
      '10 02 22 12','01 01 11','20 20','12']
labels='ABC ADE ADB BAF ADE CAB BAF BDA'.split()
edges=[(i,j,int(a),int(b)) for i,row in enumerate(rows)
       for j,(a,b) in enumerate(row.split(),start=i+1)]
assert [(i,j) for i,j,a,b in edges]==list(combinations(range(8),2))
assert all(len(set(row))==3 for row in labels)
assert all(labels[i][a]==labels[j][b] for i,j,a,b in edges)
hist=Counter(sum(z[i]==a and z[j]==b for i,j,a,b in edges)
             for z in product(range(3),repeat=8))
assert sum(hist.values())==3**8 and min(hist)>0
assert sum(k*v for k,v in hist.items())==28*3**6
print('Hsu histogram',sorted(hist.items()),'assignments',sum(hist.values()))
# u_8 <= 1/8 follows from n u_n via recurrence or direct rational bracketing.
lo=hi=F(1)
for n in range(3,9):
    def root(u,upper):
        a,b=0,10**12
        while a+1<b:
            m=(a+b)//2
            v=F(m,10**12)
            if u*(1-v)**2>=v:a=m
            else:b=m
        return F(b if upper else a,10**12)
    lo,hi=root(lo,False),root(hi,True)
assert hi<F(1,9)
print('u8 interval',lo,hi,'strictly below 1/9')
# Pair vs average vs pointwise. n=8, c=1/4.
n=8
delta=F(1,32)
# In a single pair, all first values conflict with a quarter of the second.
assert sum(j==0 for i,j in product(range(3),range(4)))*F(1,12)==F(1,4)>delta
# One atom of mass delta in row 0 blocks each of seven whole rows.
assert (n-1)*delta<F(1,4) and (n-1)>F(1,2)
# One pair of binary variables conflicts exactly on equal bits.
assert sum(i==j for i,j in product(range(2),repeat=2))*F(1,4)==F(1,2)>delta
# For the symmetric construction choose h=7/8 and label mass 1/56.
h,l=F(7,8),F(1,56)
assert h+7*l==1 and 2*h*l==delta and h>F(1,2)
print('three budget examples OK')
# Prefix counts in the grouped-choice construction. Check insertion bounds
# without approximating any conditional probabilities.
def groups(r,D):
    n=r*D+1
    table=[]
    for i in range(n):
        other=[j for j in range(n) if i!=j]
        table.append({j:t//D for t,j in enumerate(other)})
    def valid(z,i):
        return all(z[i]!=table[i][j] or z[j]!=table[j][i] for j in range(i))
    def visit(z):
        nonlocal calls
        calls+=1
        i=len(z)
        cnt[i]+=1
        if i<n:
            for x in range(r):
                if valid(z+(x,),i):visit(z+(x,))
    calls=0
    cnt=[0]*(n+1)
    visit(())
    assert calls==sum(cnt)
    for i in range(n):
        R=F(cnt[i+1],cnt[i]*r)
        if 4*D<=r:
            assert R>=F(1,2)
            assert 1-R>=F(i,r**2)*(1-F(2*D,r))-F(4*r*comb(D,2),r**3)
        if D==1 and i:
            assert cnt[i+1]==r*cnt[i]-i*cnt[i-1]
    print('grouped choices r D',r,D,'valid prefixes',cnt)
for r,D in [(4,1),(5,1),(6,1),(2,2),(3,2),(4,2)]:
    groups(r,D)
# Exact pair and triple tests for all choices of one distinguished vertex i
# and one or two other vertices in the r=8,D=2 block. No full count claimed.
r,D=8,2
parts=list(range(1+r*D))
def group(i,j):return (j-(j>i))//D
count=0
for i in parts:
    for j,k in combinations([a for a in parts if a!=i],2):
        assert sum(x==group(i,j) and y==group(j,i) and x==group(i,k) and z==group(k,i)
                   for x,y,z in product(range(r),repeat=3))==int(group(i,j)==group(i,k))
        count+=1
print('triple tables r=8 D=2',count)
# Soft defect inequality on 2x2 matrices, including non-binary intensities.
cases=0
for f in product([F(i,4) for i in range(5)],repeat=4):
    row=[(f[0]+f[1])/2,(f[2]+f[3])/2]
    col=[(f[0]+f[2])/2,(f[1]+f[3])/2]
    if max(row+col)>F(1,2):continue
    q=sum(f)/4
    defect=F(0)
    for i,j in product(range(2),repeat=2):
        x,y,v=row[i],col[j],f[2*i+j]
        defect+=(v*(2*(F(1,2)-x)*(F(1,2)-y)+F(1,4)-x*y)+(1-v)*x*y)/4
    assert defect>=q/4-q*q
    cases+=1
print('soft matrix comparisons',cases)
# Birthday construction bounds. Riemann sum at left endpoints >= integral.
from math import factorial
e0=sum(F(1,factorial(i)) for i in range(19))
e1=e0+F(20,19*factorial(19))
assert F(87201052,10**8)<F(64,27)/e1<F(64,27)/e0<F(87201053,10**8)
assert (4*F(85355339,10**8)-2)**2<2<(4*F(85355340,10**8)-2)**2
for n in range(2,101):
    r=4*n
    assert F(factorial(r),factorial(r-n)*r**n)>(F(64,27)/e0)**n
print('J and h exact intervals OK; 99 finite birthday counts')
# The two averaging inequalities are equalities at this constant assignment.
for n in range(3,2049):
    s=F(n-1,n-2)
    a=F(1,n-2)
    c=F(n,4*(n-2))
    assert s<=2 and a<=1 and 4*c/n==a*(2-s+a)
    assert 4*c/n*(n-1)**2==s*(2*(n-1)-(n-2)*s)
print('uniform certificate equality n=3..2048')
print('PASS')
