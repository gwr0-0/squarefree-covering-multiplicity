"""Python 3.10+, stdlib. Finite checks of TREE.md and BRIDGES.md; no downloads."""
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import isqrt, comb, prod
if not __debug__:
    raise SystemExit("assertions must be enabled")
scale = 10**28

def op(x,y,upper):
    # monotone in both endpoints. Outward rounding on integer grid.
    a=(x-y)**2+4*scale**2
    r=isqrt(a)
    assert r*r<=a<(r+1)**2
    if upper:
        return (x+y+r+(r*r!=a)+1)//2
    return (x+y+r)//2

def leaf_paths(t, path=()):
    if t is None:
        yield dict(path)
    else:
        for side in (0,1):
            yield from leaf_paths(t[side],path+((tuple(v for u,v in path),side),))

N=16
trees={1:[(None,0,0,True)]}
states=cores=shapes=0
for n in range(2,N+1):
    records=trees[n]=[]
    for i in range(1,1+n//2):
        for ix,(a,la,ha,ca) in enumerate(trees[i]):
            for iy,(b,lb,hb,cb) in enumerate(trees[n-i]):
                if i==n-i and iy<ix: continue
                t=(a,b)
                records.append((t,op(la,lb,False),op(ha,hb,True),i==1 and ca and cb))
                shapes+=1
                if n>7:continue
                paths=list(leaf_paths(t))
                assert len(paths)==n
                for l,r in combinations(paths,2):
                    assert sum(l[q]!=r[q] for q in l.keys() & r.keys())==1
                # Check all choices for the full tree, and each one-leaf deletion.
                for omit in range(-1,n):
                    pp=[p for j,p in enumerate(paths) if omit!=j]
                    ok=0
                    for sel in product(*pp):
                        states+=1
                        if all(sel[i]!=sel[j] or pp[i][sel[i]]==pp[j][sel[j]]
                               for i,j in combinations(range(len(sel)),2)):
                            ok+=1
                    assert bool(ok)==(omit>=0)
                    cores+=1
    # Wedderburn-Etherington numbers, counting unlabeled rooted full binary trees.
    assert len(records)==[0,1,1,1,2,3,6,11,23,46,98,207,451,983,2179,4850,10905][n]
    best,=[l for _,l,h,is_comb in records if is_comb]
    assert all(is_comb or h<best for _,l,h,is_comb in records)
print("trees",shapes,"n_max",N,"full_and_deleted_systems",cores,"all_choices",states)
# Four clauses, two variables, all sign combinations. Each choice picks one literal.
signs=list(product([0,1],repeat=2))
for omit in range(-1,4):
    pp=[p for j,p in enumerate(signs) if omit!=j]
    viable=[sel for sel in product([0,1],repeat=len(pp)) if all(sel[i]!=sel[j] or
            pp[i][sel[i]]==pp[j][sel[j]] for i,j in combinations(range(len(sel)),2))]
    assert bool(viable)==(omit>=0)
print("two_components_four_parts PASS")
# Ordered-domain 2x2 minors for n=4, one ordinary and three differently targeted labels.
# In part i one ordinary symbol i, other indices denote target parts.
def good(i,j,x,y): return int(not ((x==j and y==j) or (x==i and y==i)))
I=range(4)
count=0
for a in permutations(I):
    for j in I[1:]:
        if j in (a[0],a[-1]):continue
        for b in permutations(I):
            assert any(good(0,j,x,y)*good(0,j,X,Y)<good(0,j,x,Y)*good(0,j,X,y)
                       for x,X in combinations(a,2) for y,Y in combinations(b,2))
            count+=1
print("ordered_minor_obstructions",count)
# Exact clique-density profile comparisons at rational parameters chosen via h.
cases=0
small=0
weak=0
for n in (4,30,60,100,200):
    for h in [F(4,5),F(7,8),F(9,10)]:
        ell=(1-h)/(n-1)
        c=2*h*ell*n
        assert 0<c<F(1,2)
        for k in range(2,n):
            # probability of a clique among k prespecified distinct parts
            z=sum(comb(k,m)*h**(k-m)*(ell*(n-k+m-1))**m for m in range(k+1))
            l=k//2
            half=sum(comb(k-l,m)*h**m*(1-h)**(k-l-m)*(1-ell*m)**l for m in range(k-l+1))
            ratio=F(n-k,n)*F(n,n-1)**k
            assert 0<z<=half<=1
            if half>ratio:weak+=1
            if z>ratio:small+=1
            if n>=30:assert z<=ratio
            if n==200 and h==F(4,5):assert half<=ratio
            cases+=1
print('fixed_order_clique_comparisons',cases,'half_bound_above_zero_branch',weak,'actual_above_zero_branch',small)
assert small>0 and weak>small
print("PASS")
