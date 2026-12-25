"""Exact checks for LABEL_FULL.md. Python 3.10+, standard library, assertions on."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
from random import Random

if not __debug__:
    raise SystemExit("assertions required")

rng = Random(721003)
out = Counter()
c, delta, s, H = F(9,25), F(1,10), F(3,10), F(3,5)
L = 1-delta
assert L*L-2*c == s*s and 2*H == L+s
# Ordinary values have keys 0 and 1. Keys >= 2 are labels.
def check(mu, edges):
    n = len(mu)
    I = range(n)
    pairs = list(combinations(I,2))
    a = [u[0]+u[1] for u in mu]
    ell, b, p = Counter(), Counter(), Counter()
    target = [set() for _ in I]
    for i,u in enumerate(mu):
        assert sum(u.values()) == 1 and min(u.values()) >= 0
    for i,x,j,y in edges:
        assert i!=j and x>=2 and y in (0,1)
        target[i].add((x,j))
        p[i,j]+=mu[i][x]*mu[j][y]
        b[i,j,y]+=mu[i][x]
    for i in I:
        for x,j in target[i]:
            ell[i,j]+=mu[i][x]
    D = max([F(1)]+[sum(ell[i,j] for j in I) for i in I])
    out['multi_target'] += any(len(t)>len({x for x,j in t}) for t in target)
    out['D_above_one'] += D>1
    assert all(p[i,j]+p[j,i]<=c/n for i,j in pairs)
    # Directed acyclic examples converge exactly after <= n steps.
    # The cyclic example has a separately prescribed exact solution.
    cyclic = any(i>j for i,x,j,y in edges)
    g = [F(4,5) if cyclic else F(1)]*n
    for _ in range(n+1):
        old = g
        g = [max(a[i], L-sum(p[i,j]/old[j] for j in I)) for i in I]
        assert all(s<=g[i]<=old[i] for i in I)
        assert H*sum(1/x for x in g)<=n
    assert old==g
    r = [g[i]-a[i] for i in I]
    X = [{0:u[0]/g[i],1:u[1]/g[i],None:r[i]/g[i]} for i,u in enumerate(mu)]
    q = Counter()
    for i in I:
        var=F()
        for j in I:
            if j==i: continue
            m = sum(pr*b[i,j,x] for x,pr in X[j].items())
            assert m==p[i,j]/g[j]
            var+=sum(pr*(b[i,j,x]-m)**2 for x,pr in X[j].items())
            q[i,j]=X[i][None]*sum(pr for x,pr in X[j].items() if b[i,j,x]>r[i]+delta/2)
            assert q[i,j]<=p[i,j]/(g[i]*g[j])
            if q[i,j]:
                assert ell[i,j]>delta/2
                out['nonzero_q']+=1
        assert var<=c*D/(s*n)
        if r[i]>0:
            assert 1-a[i]-sum(p[i,j]/g[j] for j in I)==r[i]+delta
    w = {(i,j):q[i,j]+q[j,i] for i in I for j in I}
    for j in I:
        assert sum(q[i,j] for i in I)<=1-s/g[j]
        assert sum(q[j,i]>0 for i in I)<=2*D/delta
        assert max(w[i,j] for i in I)<=c/(n*s*s)
    d = [sum(w[i,j] for j in I) for i in I]
    rho = [s/2 if v>s/8 else 1-s/4 for v in d]
    full = (1<<n)-1
    Y=Counter()
    value=F()
    for row in product(*X):
        pr = prod(X[i][row[i]] for i in I)
        if not pr: continue
        out['latent']+=1
        bad = set()
        factor=pr
        for i in I:
            if row[i] is not None: continue
            for j in I:
                if b[i,j,row[j]]>r[i]+delta/2:
                    bad.add((1<<i)|(1<<j))
            T=1-a[i]-sum(b[i,j,row[j]] for j in I)
            real=sum((mu[i][x] for x in mu[i] if x>=2 and
                      all((i,x,j,row[j]) not in edges for j in I)), F())
            assert real>=max(0,T)
            out['strict_union']+=real>T
            out['negative_T']+=T<0
            if T<delta/4 and all(b[i,j,row[j]]<=r[i]+delta/2 for j in I):
                dif=[b[i,j,row[j]]-p[i,j]/g[j] for j in I if j!=i]
                assert sum(dif)>r[i]+3*delta/4 and sum(dif)-max(dif)>delta/4
                out['joint_tail']+=1
            factor*=real/r[i]
        value+=factor
        for mask in range(full+1):
            if all(mask&e!=e for e in bad):
                Y[mask]+=pr
    z=F()
    for row in product(*mu):
        out['states']+=1
        if not any(row[i]==x and row[j]==y for i,x,j,y in edges):
            z+=prod(mu[i][row[i]] for i in I)
    assert prod(g)*value<=z
    if all(r): assert prod(g)*value==z
    assert Y[0]==1
    # Test the induction only where the finite sufficient conditions hold.
    ok=all(sum(w[i,j]/rho[j] for j in I)<=1-rho[i] for i in I)
    for mask in range(1,full+1):
        for i in I:
            if not mask>>i&1: continue
            prev=mask^(1<<i)
            assert 0<=Y[prev]-Y[mask]<=sum(w[i,j]*Y[prev^(1<<j)] for j in I if prev>>j&1)
            if ok: assert Y[mask]>=rho[i]*Y[prev]
            out['subset_steps']+=1
    out['finite_gate']+=ok
    out['nontrivial_gate']+=ok and Y[full]<1
    out['cyclic']+=cyclic
    out['systems']+=1

for n in range(2,6):
    for _ in range(16):
        mu=[]; edges=set()
        for i in range(n):
            small=F(rng.randint(1,5),100)
            tag=F(rng.choice([0,12,18,24,40,65,90]),100)
            mu.append({0:small,1:1-small-tag,2:tag/2,3:tag/2})
        for i,j in combinations(range(n),2):
            for x in (2,3):
                if rng.randrange(2):edges.add((i,x,j,0))
        check(mu,edges)
check([{0:F(4,15),1:F(13,30),2:F(3,10)} for _ in range(3)],
      {(i,2,(i+1)%3,0) for i in range(3)})
check([{0:F(0),1:F(19,25),2:F(3,25),3:F(3,25)}]+
      [{0:F(1,20),1:F(19,20)} for _ in range(2)],{(0,2,1,0),(0,3,2,0)})
print(dict(out))
assert all(out[k] for k in ['cyclic','multi_target','nonzero_q','strict_union','negative_T','joint_tail','nontrivial_gate'])
print("PASS")
