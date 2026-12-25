"""Exact tiny tests. Python 3.10+ standard library. No author modules."""
from collections import Counter, defaultdict
from itertools import product, combinations
from math import prod
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

stats = Counter()


def tables(n, edges):
    # Bit mask of forbidden values at j given one value x at i.
    f = [[[0] * n for _ in range(2)] for _ in range(n)]
    for i,x,j,y in edges:
        assert i != j and not (f[j][y][i] >> x & 1)
        f[i][x][j] |= 1 << y
    return f


def blocked(f, lists, lens):
    out = [0]*len(lists)
    for j,l in enumerate(lens):
        for y in lists[j][:l]:
            for i,b in enumerate(f[j][y]):
                out[i] |= b
    return tuple(out)


def trace(f, lists, K, T, skip=-1):
    n = len(lists)
    lens = tuple(int(i != skip) for i in range(n))
    ans=[]
    for t in range(T+1):
        masks = blocked(f, lists, lens)
        ans.append((lens, masks))
        lens = tuple(l+int(0 < l < K and (masks[i] >> lists[i][l-1]) & 1)
                     for i,l in enumerate(lens))
    return ans


def peeling(f, lists, lens):
    n=len(lists)
    revealed=[{lens[i]-1} for i in range(n)]
    changed=True
    rounds=0
    while changed:
        changed=False
        masks=[0]*n
        for i in range(n):
            for k in revealed[i]:
                for j,m in enumerate(f[i][lists[i][k]]):
                    masks[j] |= m
        for i in range(n):
            for k in range(lens[i]-1):
                if k not in revealed[i] and masks[i] >> lists[i][k] & 1:
                    changed=True
                    revealed[i].add(k)
        rounds+=int(changed)
    return all(len(r)==b for r,b in zip(revealed,lens)),rounds


def hits(masks,i,x):
    return masks[i] >> x & 1


def actual(f, lists, K, T, upper):
    n=len(lists)
    lens=[1]*n
    for t in range(T):
        assert all(a<=b for a,b in zip(lens,upper[t][0]))
        current=[lists[i][l-1] for i,l in enumerate(lens)]
        alive=[l<K for l in lens]
        moved=[]
        for i in range(n):
            for j in range(n):
                if alive[i] and alive[j] and hits(f[i][current[i]],j,current[j]):
                    alive[j]=False
                    moved.append(j)
        for i,j in product(range(n),repeat=2):
            if alive[i] and alive[j]:
                assert not hits(f[i][current[i]],j,current[j])
        for j in moved:
            lens[j]+=1
    assert all(a<=b for a,b in zip(lens,upper[-1][0]))
    assert peeling(f,lists,lens)[0]
    stats['actual_replacements'] += sum(lens)-n


def shortest_cycle(f, lists, root):
    active={root}
    for d in range(1,len(lists)+1):
        active={j for i in active for x in lists[i] for j in range(len(lists))
                if any(hits(f[i][x],j,y) for y in lists[j])}
        if root in active:
            return d
    return 10**6


def forward(n,edges,w,K,T):
    f=tables(n,edges)
    den=[sum(v) for v in w]
    total=prod(d**K for d in den)
    stats['forward_systems']+=1
    if all(4*n*sum(w[i][x]*w[j][y] for i,x,j,y in edges if {i,j}=={a,b})
           <=den[a]*den[b] for a,b in combinations(range(n),2)):
        stats['within_budget']+=1
    def weight(i,mask):
        return sum(w[i][x] for x in range(2) if mask>>x&1)
    double=[0]*n
    predicted=[F(0)]*n
    # Check the exact first two shot identity in STABILITY section 3.
    for j,y in product(range(n),range(2)):
        hit=1-prod(1-F(sum(w[k][u]*hits(f[k][u],j,y) for u in range(2)),den[k])
                   for k in range(n) if k!=j)
        for i,x in product(range(n),range(2)):
            if hits(f[j][y],i,x):
                q=F(sum(w[j][u]*hits(f[j][u],i,x) for u in range(2)),den[j])
                predicted[i]+=F(w[i][x]*w[j][y],den[i]*den[j])*hit*q
    seen=Counter()
    for lists in product(tuple(product(range(2),repeat=K)),repeat=n):
        stats['full_stack_assignments']+=1
        mass=prod(w[i][x] for i,row in enumerate(lists) for x in row)
        upper=trace(f,lists,K,T)
        actual(f,lists,K,T,upper)
        for j in range(n):
            if upper[1][0][j]>=2:
                x,y=lists[j][:2]
                for i in range(n):
                    double[i]+=mass*weight(i,f[j][x][i]&f[j][y][i])
        for i in range(n):
            rem=trace(f,lists,K,T,i)
            cycle=shortest_cycle(f,lists,i)
            if cycle <= n:
                stats['cyclic_root_visits']+=1
            for t,((lens,masks),(l2,m2)) in enumerate(zip(upper,rem)):
                assert all(a<=b for a,b in zip(l2,lens))
                assert not m2[i] & ~masks[i]
                if cycle>t+1:
                    assert all(hits(masks,i,x)==hits(m2,i,x) for x in lists[i])
                    stats['off_stack_difference']+=int(masks[i]!=m2[i])
                elif any(hits(masks,i,x)!=hits(m2,i,x) for x in lists[i]):
                    stats['cycle_exception_needed']+=1
            if not peeling(f,lists,upper[-1][0])[0]:
                stats['nonpeelable_upper_root_visits']+=1
            for k in range(upper[-1][0][i]):
                seen[i,k,lists[i][k]]+=mass
    for i in range(n):
        assert F(double[i],total*den[i])==predicted[i]
        stats['positive_double_terms']+=int(double[i]>0)
        for k in range(K):
            assert seen[i,k,0]*w[i][1]==seen[i,k,1]*w[i][0]
    stats['double_identities']+=n


def reverse(n,edges,w,lens):
    # For every terminal vector and every attainable threshold, sum over
    # all earlier entries by direct enumeration, without generating uniforms.
    f=tables(n,edges)
    caps=[sorted({0,sum(z),*z}) for z in w]
    seen=defaultdict(Counter)
    for lists in product(*(tuple(product(range(2),repeat=k)) for k in lens)):
        stats['reverse_stack_assignments']+=1
        ok,depth=peeling(f,lists,lens)
        if not ok:
            continue
        stats['peelable']+=1
        stats['multi_round_peelable']+=int(depth>=2)
        masks=blocked(f,lists,lens)
        cap=tuple(sum(w[i][x] for x in range(2) if mask>>x&1)
                  for i,mask in enumerate(masks))
        y=tuple(row[-1] for row in lists)
        mass=prod(w[i][x] for i,row in enumerate(lists) for x in row[:-1])
        seen[y][cap]+=mass
    for masses in seen.values():
        for u in product(*caps):
            lhs=sum(m for a,m in masses.items() if all(b<=c for b,c in zip(a,u)))
            rhs=prod(c**(k-1) for k,c in zip(lens,u))
            assert lhs<=rhs
            stats['positive_bounds']+=int(lhs>0)
            stats['positive_equalities']+=int(lhs>0 and lhs==rhs)


def run():
    # Three rows, all choices of zero or one oriented point in each relation.
    choices=[]
    for i,j in combinations(range(3),2):
        choices.append([None]+[(a,x,b,y) for a,b in [(i,j),(j,i)]
                               for x,y in product(range(2),repeat=2)])
    w=[(1,3),(2,5),(1,6)]
    for tup in product(*choices):
        es=[e for e in tup if e]
        reverse(3,es,w,(2,2,2))
        if all(e is not None and e[1]==e[3]==0 for e in tup) or not es:
            forward(3,es,w,3,4)
    cycle=[(0,0,1,0),(1,0,2,0),(2,0,0,0)]
    for es in [cycle,cycle+[(0,1,2,1),(2,1,0,0),(1,1,0,1)]]:
        reverse(3,es,w,(3,3,3))
        forward(3,es,w,3,5)
    es=[(0,0,1,0),(1,0,0,1),(1,1,2,0),(2,0,3,0),(3,1,1,1),(0,1,3,1)]
    reverse(4,es,w+[(3,4)],(3,2,2,3))
    forward(4,es,w+[(3,4)],2,4)
    # Three simultaneous deaths on a cycle. Terminals all 1 do not kill
    # any position, so monotone-prefix updates alone would not suffice.
    f=tables(3,cycle)
    lists=((0,1),)*3
    assert trace(f,lists,2,1)[1][0]==(2,2,2)
    assert not peeling(f,lists,(2,2,2))[0]
    for key in ['within_budget','cycle_exception_needed','positive_double_terms',
                'positive_equalities','multi_round_peelable','nonpeelable_upper_root_visits']:
        assert stats[key]>0,key
    for k in sorted(stats):
        print(k,stats[k])
    print('STACK CHECKS PASS')


if __name__=='__main__':
    run()
