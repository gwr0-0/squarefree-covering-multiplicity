"""Exact small examples. Python 3.10+ standard library, no author imports."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod, factorial
from random import Random

if not __debug__:
    raise SystemExit('Assertions required')

rng = Random(283500)
a, M, slope = map(F, ('.433', '.08', '.3825'))
zero, one = F(0), F(1)
stats = Counter()

def phi_upper(b,k):
    # Positive-term denominator underestimates exp(b).
    return b-k+sum((k-i)*b**i/factorial(i) for i in range(k))/sum(
        b**i/factorial(i) for i in range(28))

def cost(t,u,v,rho,d):
    A=max(zero,1+M-M/t) if t else zero
    lam=F('.15') if t<=F('.6') else zero
    cut=min(1-v+d*(1-u),a*t*v)
    return A*((v+rho)/2-lam*a*t/2*(v-rho)+lam*cut),cut

def test(mu,edges):
    coords=tuple(range(len(mu)))
    pairs=list(combinations(coords,2))
    assert all(sum(row)==1 and min(row)>=0 for row in mu)
    def banned(i,x,j,y):
        return (x,y) in edges[i,j] if i<j else (y,x) in edges[j,i]
    def vals(i):
        return range(len(mu[i]))
    def hit(i,x,state):
        return sum(banned(i,x,j,y) for j,y in state.items())
    tab={}
    for deleted in [()]+[(i,) for i in coords]+pairs:
        keep=[j for j in coords if j not in deleted]
        rows=[]
        for values in product(*(vals(i) for i in keep)):
            stats['assignments']+=1
            state=dict(zip(keep,values))
            mass=prod((mu[i][state[i]] for i in keep),start=one)
            if mass and not any(banned(i,state[i],j,state[j]) for i,j in combinations(keep,2)):
                rows.append((state,mass))
        z=sum((w for state,w in rows),zero)
        if not z and deleted:
            stats['singular']+=1
            return
        tab[deleted]=z,[(state,w/z) for state,w in rows]
    stats['systems']+=1
    zi={i:tab[i,][0] for i in coords}
    z2={(i,j):tab[tuple(sorted((i,j)))][0] for i in coords for j in coords if j!=i}
    low=min(zi[i]/z2[i,j] for i,j in z2)
    admissible=low>=a
    stats['ratio_ok']+=int(admissible)
    ts={}
    for i in coords:
        for x in vals(i):
            ts[i,x]=sum((mass for state,mass in tab[i,][1] if hit(i,x,state)),zero)
    Dtot=Counter()
    Ttot=Counter()
    Ltot=zero
    pp=[sum((mu[i][x]*mu[j][y] for x,y in edges[i,j]),zero) for i,j in pairs]
    bglobal=sum(pp,zero)/len(mu)
    cap=max(pp)
    LHS=zero
    RHS=zero
    for i in coords:
        for x in vals(i):
            ns=Counter()
            for state,mass in tab[i,][1]:
                ns[hit(i,x,state)]+=mass
            t=1-ns[0]
            q=t-ns[1]
            tail=sum((max(n-2,0)*p for n,p in ns.items()),zero)
            stats['positive_triple']+=int(tail>0 and mu[i][x]>0)
            loss=direction=ell_total=sm_v=sm_rho=triple=zero
            ds=[]
            for j in coords:
                if i==j:continue
                old=tab[tuple(sorted((i,j)))][1]
                rj=zi[i]/z2[i,j]
                d=sum((mu[j][y] for y in vals(j) if banned(i,x,j,y)),zero)
                ds.append(d)
                for y in vals(j):
                    if not banned(i,x,j,y):continue
                    u=v=rho=p=zero
                    for state,mass in old:
                        n=hit(i,x,state)
                        ok=not hit(j,y,state)
                        if not n:u+=mass
                        if ok:v+=mass
                        if not n and ok:rho+=mass
                        if n>=2 and ok:p+=mass
                    e=sum((mu[i][w] for w in vals(i) if banned(i,w,j,y)),zero)
                    s=ts[j,y]
                    assert rj*t<=1-u+d
                    factor=mu[j][y]/rj
                    loss+=factor*(1-v)
                    sm_v+=factor*v
                    sm_rho+=factor*rho
                    triple+=factor*p
                    if not admissible:continue
                    G,ell=cost(t,u,v,rho,d)
                    rev,_=cost(s,v,u,rho,e)
                    assert p>=a*q*v-ell
                    direction+=factor*G
                    ell_total+=factor*ell
                    r=min(zi[i],zi[j])/z2[i,j]
                    bound=2-F('.366')-slope*(r-a)+40*d*e
                    assert 0<=G<=v and G+rev<=bound
                    # Squared version of the alternative cap,
                    # tested separately with K0 + .001.
                    h=2+M*(1+r/2)-F('.001')+40*d*e-G-rev
                    assert h>=0 and h*h>=2*M*r*(3+M)
                    stats['directed_cells']+=1
                    stats['positive_pair_correction']+=int(mu[i][x]*factor>0 and
                        G<(max(zero,1+M-M/t) if t else zero)*(v+rho)/2)
                    if i<j:
                        RHS+=mu[i][x]*mu[j][y]*z2[i,j]*bound
            assert sm_v==t+q+tail and sm_rho==t-q
            assert triple==sum(n*p for n,p in ns.items() if n>=3) and triple<=3*tail
            if admissible:
                assert a*q*sm_v-ell_total<=triple
                A=max(zero,1+M-M/t) if t else zero
                assert direction>=A*t
                LHS+=zi[i]*mu[i][x]*A*t
                if t<=F('.6') and A and mu[i][x]>0:
                    stats['cannot_omit_ell']+=int(direction-A*F('.15')*ell_total<A*t)
                    stats['positive_change_in_row']+=int(direction<A*(sm_v+sm_rho)/2)
            bern=[one]
            for d in ds:
                bern=[(bern[h] if h<len(bern) else 0)*(1-d)+(bern[h-1] if h else 0)*d
                      for h in range(len(bern)+1)]
            Ltot+=mu[i][x]*loss
            for k in (1,2,3):
                D=sum(sorted(ds,reverse=True)[k:],zero)
                T=sum((max(n-k,0)*p for n,p in ns.items()),zero)
                indep=sum((max(n-k,0)*p for n,p in enumerate(bern)),zero)
                assert phi_upper(D,k)<=indep<=T+loss and T<=D/low
                Dtot[k]+=mu[i][x]*D
                Ttot[k]+=mu[i][x]*T
                stats['local_tests']+=1
                stats['needs_loss']+=int(T<indep and mu[i][x]>0)
                stats['nonzero_trim']+=int(D>0 and mu[i][x]>0)
    for k in (1,2,3):
        avg=Dtot[k]/len(mu)
        assert 4*max(bglobal-avg,zero)**2<=cap*k*k
        assert phi_upper(avg,k)<=(Ttot[k]+Ltot)/len(mu)
        stats['global_nonzero']+=int(4*bglobal*bglobal>k*k*cap)
        stats['global_k2_nonzero']+=int(k==2 and bglobal*bglobal>cap)
    if admissible:
        assert LHS<=RHS

for n in range(3,9):
    for mode in range(5):
        mu=[[F(1,7),F(6,7)] for i in range(n)]
        edges={p:set() for p in combinations(range(n),2)}
        for i,j in edges:
            if mode==0 or (mode==1 and i==0):edges[i,j].add((0,0))
            if mode==2 and i==0:edges[i,j].add((1,0))
            if mode==3 and j==i+1:edges[i,j].add((1,0))
            if mode==4:edges[i,j].add((0,1))
        test(mu,edges)
for n in (3,4,5):
    for repeat in range(22):
        mu=[[F(1,16),F(rng.randrange(5),16)] for i in range(n)]
        for row in mu:row.append(1-sum(row))
        edges={p:set() for p in combinations(range(n),2)}
        for i,j in edges:
            for x,y in product(range(3),repeat=2):
                if (x,y)!=(2,2) and rng.randrange(5)==0: edges[i,j].add((x,y))
        test(mu,edges)
for n in (8,9,10):
    # Independent leaves for a central value, and a clique of rare values.
    for mode in range(3):
        r=[F(1,25),F(1,4),F(1,3)][mode]
        mu=[[r,1-r] for i in range(n)]
        edges={(i,j):{(0,0)} if mode or i==0 else set() for i,j in combinations(range(n),2)}
        test(mu,edges)
test([[F(3,4),F(1,4)]]*4,{p:{(0,0)} for p in combinations(range(4),2)})
print(dict(stats))
assert all(stats[k]>0 for k in ('needs_loss','positive_triple','positive_pair_correction',
                                  'ratio_ok','nonzero_trim','cannot_omit_ell','global_k2_nonzero','positive_change_in_row'))
print('PASS')
