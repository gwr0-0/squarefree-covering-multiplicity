"""Rational checks of the tilt, matrix repair and asymmetric extremizers."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
rng = Random(132991)
stats = Counter()


def balance(p, c, threshold):
    n=len(p)
    target=c*(n-1)/(2*n)
    a=[row[:] for row in p]
    for i,j in combinations(range(n),2):
        gap=c/n-a[i][j]-a[j][i]
        assert gap>=0
        a[i][j]+=gap/2
        a[j][i]+=gap/2
    bad={i for i in range(n) if abs(sum(a[i])-target)>threshold}
    for i,j in combinations(range(n),2):
        if i in bad or j in bad:
            a[i][j]=a[j][i]=c/(2*n)
    e=[sum(row)-target for row in a]
    d=max(map(abs,e))
    gamma=4*d/c
    # The proof uses this step only for gamma <= 1.
    assert 0<=gamma<=1
    for i,j in combinations(range(n),2):
        for r,t in [(i,j),(j,i)]:
            a[r][t]=(1-gamma)*a[r][t]+gamma*c/(2*n)+(1-gamma)*(e[t]-e[r])/n
        assert min(a[i][j],a[j][i])>=0 and a[i][j]+a[j][i]==c/n
    assert all(sum(row)==target for row in a)
    assert all(sum(col)==target for col in zip(*a))
    stats['partially_reset']+=int(0<len(bad)<n)
    stats['nonzero_mixture']+=int(gamma>0)
    stats['matrices']+=1
    return a


def balanced_examples():
    for n in range(4,9):
        h=Q(9,10)
        c=2*h*(1-h)*n/(n-1)
        assert c<=Q(1,4)
        for _ in range(36):
            p=[[Q(0)]*n for i in range(n)]
            for i,j in combinations(range(n),2):
                p[i][j]=c/n*Q(rng.randrange(101),100)
                p[j][i]=(c/n-p[i][j])*Q(rng.randrange(75,101),100)
            w=balance(p,c,c/9)
            z=Q(0)
            for k in range(n+1):
                for a in combinations(range(n),k):
                    term=h**(n-k)*prod(sum(w[j][i] for j in a)/h for i in a)
                    bound=h**(n-k)*(c*(k-1)/(2*n*h))**k
                    assert term<=bound
                    stats['strict_amgm']+=int(term<bound)
                    stats['subsets']+=1
                    z+=term
            assert h**n<=z<=sum(comb(n,k)*h**(n-k)*
                               (c*(k-1)/(2*n*h))**k for k in range(n+1))
            if n<=5 and _<3:
                # 0 = ordinary. Label j+1 points to j. Zero mass self labels omitted.
                states=[[(0,h)]+[(j+1,w[j][i]/h) for j in range(n)
                                  if w[j][i]] for i in range(n)]
                full=0
                for x in product(*states):
                    stats['full_assignments']+=1
                    if all(t==0 or x[t-1][0]!=0 for t,_mass in x):
                        full+=prod(m for t,m in x)
                assert full==z


def tilt(n):
    # Each row has two ordinary values. A label forbids only value 1
    # of its target row. Some rows have almost no labels.
    r=range(n)
    a=[Q(rng.choice((54,61,72,89,95,98)),100) for i in r]
    ordinary=[(ai-Q(1,18),Q(1,18)) for ai in a]
    ell=[[Q(0) if i==j else (1-a[i])/(n-1) for j in r] for i in r]
    p=[[ell[j][i]*ordinary[i][1] for j in r] for i in r]
    assert all(p[i][j]+p[j][i]<=Q(1,4*n) for i,j in combinations(r,2))
    g=[Q(9,10)]*n
    assert all(g[i]<=1-sum(p[j][i]/g[j] for j in r) for i in r)
    beta,delta,eps=Q(1,10),Q(1,1000),Q(1,50)
    B={i for i in r if g[i]-a[i]>=beta}
    v=[1-delta if i in B else Q(1) for i in r]
    G=[max(a[i],g[i]+delta*sum((p[j][i]/g[j] for j in B),Q(0))) for i in r]
    prob=[(v[i]*ordinary[i][0]/G[i],v[i]*ordinary[i][1]/G[i],
           1-v[i]*a[i]/G[i]) for i in r]
    assert all(sum(row)==1 and min(row)>=0 for row in prob)
    moments=[[Q(0),Q(0),Q(0)] for i in r]
    weighted=raw=zero=Q(0)
    for x in product(range(3),repeat=n):
        stats['tilted_patterns']+=1
        T=[1-a[i]-sum(ell[i][j] for j in r if x[j]==1) for i in r]
        assert min(T)>=0
        P=prod(prob[i][x[i]] for i in r)
        atom=prod((T[i]+eps if x[i]==2 else ordinary[i][x[i]]) for i in r)
        raw+=atom
        zero+=prod((T[i] if x[i]==2 else ordinary[i][x[i]]) for i in r)
        for i in r:
            moments[i][0]+=P*T[i]
            moments[i][1]+=P*T[i]**2
            if x[i]==2:
                moments[i][2]+=P*T[i]
        if P:
            converted=P*prod(((T[i]+eps)/prob[i][2] if x[i]==2 else G[i]/v[i])
                             for i in r)
            assert converted==atom
            weighted+=converted
    assert 0<weighted<=raw<=zero*(1+2*eps)**n
    for i in r:
        m,m2,star=moments[i]
        assert m==1-a[i]-sum(v[j]*p[j][i]/G[j] for j in r)
        assert star==prob[i][2]*m
        assert 0<=m2-m*m<=Q(1,4*n)/Q(7,10)
        if prob[i][2]>0:
            assert m>=G[i]-a[i]>0
            stats['positive_star']+=1
        else:
            stats['zero_star']+=1
        if i in B:
            q=a[i]/G[i]
            assert delta**2*q/(1-q)<=delta**2/beta
            stats['tilted_rows']+=1
    stats['tilt_systems']+=1


balanced_examples()
for size in range(4,7):
    for trial in range(10):
        tilt(size)
assert all(stats[k]>0 for k in ['strict_amgm','zero_star','positive_star',
                                'partially_reset','nonzero_mixture','tilted_rows'])
for k in sorted(stats):
    print(k,stats[k])
print('STABILITY CHECKS PASS')
