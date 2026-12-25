"""Small finite checks. Python 3.10+, standard library. Not a proof for all n."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from random import Random
from collections import Counter
if not __debug__:
    raise SystemExit("Enable assertions")
stats=Counter()
c,a,r,beta=map(Q,['.272','.456','.35','.15'])
k=a*r*(2-r)
C=1/k+1/(2*k*(1-k))
def weight(t):
    return 1-max(k-a*t,0)-(1-a)*max(beta-t/2,0)
def edge(t,s,u,v,d,e,q):
    assert 0<=q<=1-a and (a+q)*t<=1-u+d and (a+q)*s<=1-v+e
    assert 0<=weight(t)<=1 and t*weight(t)>=t-a*r*r*(1-t)
    assert weight(t)*v+weight(s)*u<=2-k+C*d*e-beta*q
    stats['scalar checks']+=1
    stats['would fail without de']+=int(weight(t)*v+weight(s)*u>2-k-beta*q)
    g=lambda t: 1-max(k-a*t,0)
    stats['would fail with old weight']+=int(g(t)*v+g(s)*u>2-k+C*d*e-beta*q)

def system(mu,E):
    n=len(mu)
    V=tuple(range(n))
    pairs=list(combinations(V,2))
    delta=c/n
    def bad(i,x,j,y):
        return (i,x,j,y) in E if i<j else (j,y,i,x) in E
    def values(i):
        return range(len(mu[i]))
    d={(i,x,j):sum((mu[j][y] for y in values(j) if bad(i,x,j,y)),Q(0))
        for i in V for j in V if i!=j for x in values(i)}
    for i,j in pairs:
        assert sum(mu[i][x]*d[i,x,j] for x in values(i))<=delta
    full=frozenset(V)
    good={}
    Z={}
    for m in range(n+1):
        for A in combinations(V,m):
            S=frozenset(A)
            rows=[]
            for row in product(*(values(i) for i in A)):
                f=dict(zip(A,row))
                if not any(bad(i,f[i],j,f[j]) for i,j in combinations(A,2)):
                    rows.append((f,prod((mu[i][f[i]] for i in A),start=Q(1))))
            good[S]=rows
            Z[S]=sum(w for _,w in rows)
            assert Z[S]>=Q('.818')**m and sum(Z[S-{i}] for i in S)<=2*m*Z[S]
            assert all(Z[S]>=(1-2*delta*(m-1))*Z[S-{i}] for i in S)
            stats['subsets']+=1
    z=Z[full]
    zi=[Z[full-{i}] for i in V]
    zij=lambda i,j:Z[full-{i,j}]
    l=[1-a*w/z for w in zi]
    assert all(0<=x<=1-a for x in l)
    t={};u={}
    for i in V:
        for x in values(i):
            def insert(S):
                return sum((w for f,w in good[S] if not any(bad(i,x,j,y) for j,y in f.items())),Q(0))/Z[S]
            t[i,x]=1-insert(full-{i})
            for j in full-{i}:
                u[i,x,j]=insert(full-{i,j})
    wsum=sum(zi)
    P=Q(0)
    for i,j in pairs:
        q=min(zi[i],zi[j])/zij(i,j)-a
        P+=delta*zij(i,j)*q/wsum
        for x,y in product(values(i),values(j)):
            if bad(i,x,j,y):
                edge(t[i,x],t[j,y],u[i,x,j],u[j,y,i],d[i,x,j],d[j,y,i],q)
                stats['actual forbidden points']+=1
    assert beta*P<= (1+a*r*r)*n*z/wsum -1+(n-1)*((2-k)*delta+C*delta**2)
    for size in range(1,n+1):
        for H in combinations(V,size):
            wh=sum(zi[i] for i in H)
            X=delta*sum(zij(i,j) for i,j in combinations(H,2))/wh
            L=sum(l[i] for i in H)/size
            eta=a*L/(1-L)
            assert eta==size*z/wh-a
            assert max(a*max(X-eta,0)**2-eta,0)**2<=delta*X**2
            assert 2*X>=1-a-eta-(n-size)*delta/a
            stats['arbitrary H']+=1
    # Verify the normalization and finite diagonal correction without assuming failure.
    mean=sum(l)/n
    E=sum(min(x,y) for x,y in product(l,repeat=2))/(n*n)
    assert E==sum((2*(n-i)-1)*x for i,x in enumerate(sorted(l)))/(n*n)
    h=1-2*a
    assert 2*(1-mean)*P/c>=h-(1+h)*mean+E-h*(1-mean)/n
    stats['systems']+=1

def main():
    # For given t,s,d,e,q these are the largest allowed u,v.
    points=list(map(Q,('0','.05','.12','.27','.3','.35','.52','.7','1')))
    costs=[Q(0),Q('.01'),k*(1-k)/(2-k),Q('.2'),k,Q('.4'),Q(1)]
    for t,s,d,e,q in product(points,points,costs,costs,[0,Q('.01'),Q('.18'),1-a]):
        edge(t,s,min(1,1+d-(a+q)*t),min(1,1+e-(a+q)*s),d,e,q)
    rng=Random(272818)
    for n in range(3,7):
        for _ in range(24):
            mu=[]
            for i in range(n):
                weights=[rng.randint(1,9),rng.randint(10,30),rng.randint(31,80)]
                mu.append(tuple(Q(x,sum(weights)) for x in weights))
            E=set()
            for i,j in combinations(range(n),2):
                room=c/n
                cells=list(product(range(3),repeat=2))
                rng.shuffle(cells)
                for x,y in cells:
                    if rng.randrange(5) and mu[i][x]*mu[j][y]<=room:
                        E.add((i,x,j,y))
                        room-=mu[i][x]*mu[j][y]
            system(mu,E)
    assert min(stats.values())>0
    for key in sorted(stats):
        print(key,stats[key])
    print("FINITE TESTS PASS")
if __name__=='__main__':
    main()
