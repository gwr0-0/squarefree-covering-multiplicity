"""Exact small-model tests for the deletion and incidence arguments.
Standard library, Python 3.11+. All domains below have counting measure.
The checks use their actual finite deficits and do not assume a PNT bound.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from random import Random

if not __debug__:
    raise SystemExit("Enable assertions.")

stats = Counter()


def subsets(S):
    return (frozenset(T) for j in range(len(S)+1)
            for T in combinations(sorted(S), j))


def inspect(sizes, edges, other, weights, cut):
    """Check a whole good set S and all deletion contexts by enumeration."""
    S = frozenset(range(len(sizes)))
    dom = [range(n) for n in sizes]
    a = list(map(Q, weights))
    t = max(1, max(map(len, edges.values())))
    relation = {}
    boxes = list(other)
    for (i,j), rows in edges.items():
        assert i < j
        relation[i,j] = set(rows)
        relation[j,i] = {(b,c) for c,b in rows}
        boxes += [{i:{c},j:{b}} for c,b in rows]

    def occurs(x, box):
        return all(x.get(i) in vals for i,vals in box.items())

    ok = {}
    R = {}
    for T in subsets(S):
        ids = sorted(T)
        ok[T] = []
        for row in product(*(dom[i] for i in ids)):
            x = dict(zip(ids,row))
            if not any(occurs(x,box) for box in boxes):
                ok[T].append(x)
        if not ok[T]:
            return False
        for i in T:
            R[T,i] = Q(len(ok[T]),len(ok[T-{i}]))
            if R[T,i] < a[i]:
                return False

    def mean(K, f):
        return sum((Q(f(x)) for x in ok[K]), Q(0))/len(ok[K])

    def available(x,i,c):
        return not any(occurs(x | {i:c}, box) for box in boxes)

    def extensions(x,i):
        return sum(available(x,i,c) for c in dom[i])

    def degree(i,j,b):
        return sum(y == b for c,y in relation[i,j])

    def charge(box,i):
        return len(box[i])*prod(Q(len(box[j]))/a[j] for j in box if j!=i)

    def marginal_cost(i,j,T):
        return mean(T-{i},lambda x: degree(i,j,x[j])) if j in T else Q(0)

    def excess(x,i):
        return sum(sum(occurs(x | {i:c},box) for box in boxes)
                   - int(not available(x,i,c)) for c in dom[i])

    D, error = {}, {}
    for T in subsets(S):
        for i in T:
            K = T-{i}
            assert mean(K,lambda x: extensions(x,i)) == R[T,i]
            budget = sum(t/a[j] for j in S-{i}) + sum(
                charge(b,i) for b in other if i in b)
            # Replace the theorem's upper allowance by the true unused budget.
            error[T,i] = budget - sizes[i] + R[T,i]
            for j in S-{i}:
                loss = t/a[j] - marginal_cost(i,j,T)
                D[T,i,j] = loss
                assert loss >= (t-len(relation[i,j]))/a[j]
                if j in K:
                    assert loss >= t/a[j]*(1-a[j]/R[K,j])
            overlap = mean(K,lambda x: excess(x,i))
            assert sum(D[T,i,j] for j in S-{i}) + overlap <= error[T,i]
            stats['deletions'] += 1
            stats['positive overlap'] += int(overlap>0)
    mass = kept = bad = Qtotal = Etotal = both = whole = Q(0)
    for z in S:
        J = S-{z}
        h = [mean(J,lambda x: available(x,z,c)) for c in dom[z]]
        assert sum(h)==R[S,z]
        n = [Q(0)]*sizes[z]
        Qtotal += t/a[z]*R[S,z]
        Etotal += t/a[z]*error[S,z]
        for y in J:
            K = J-{y}
            edge = relation[z,y]
            hold = [mean(K,lambda x: available(x,z,c)) for c in dom[z]]
            assert sum(1-hold[c] for c,b in edge) <= a[z]*D[S,y,z]
            assert sum(hold[c] for c,b in edge)/R[S-{y},z] == marginal_cost(y,z,S)
            whole += Q(t)*len(edge)/(a[y]*a[z])
            def new_bound(i,j,c):
                return sum(prod(Q(len(box[l]))/a[l] for l in box if l!=i)
                           for box in boxes if i in box and j in box and c in box[i])

            # A small analogue of the moment bound: use the true positive part
            # for an arbitrary proper subset of the other coordinates.
            remote = set(sorted(K)[:1])
            U = sum((t/a[w] for w in remote), Q(0))
            def count(x):
                return sum(degree(y,w,x[w]) for w in remote)
            plus = mean(K,lambda x: max(Q(0),count(x)-U))
            for c in dom[z]:
                old = lambda x: not available(x,z,c)
                # Compare the same event before and after adding y. The event
                # on J ignores y, so evaluate it on the projection back to K.
                weighted = mean(K,lambda x: old(x)*extensions(x,y))
                projected = mean(J,lambda x: old({w:x[w] for w in K}))
                assert weighted == projected * R[J,y]
                assert weighted <= (sizes[y]-U)*(1-hold[c]) + plus + error[J,y]
                g = new_bound(z,y,c)
                assert 1-h[c] <= projected + g
                stats['change of measure'] += 1
                stats['nonconstant reweighting'] += int(projected != 1-hold[c])
            for c,b in edge:
                if new_bound(z,y,c) <= cut:
                    n[c] += 1/a[y]
                    mass += t/(a[y]*a[z])
                    bad += t*(1-h[c])/(a[y]*a[z])
                elif new_bound(y,z,b) > cut:
                    both += t/(a[y]*a[z])
        assert sum(max(Q(0),x-(1-y)) for x,y in zip(n,h)) <= error[S,z]
        kept += t/a[z]*sum(min(x,1-y) for x,y in zip(n,h))
    assert 2*mass >= whole-both  # "both" counts both orientations
    assert kept >= mass-Etotal
    assert bad*(kept+Qtotal) >= kept**2
    stats['positive retained mass'] += int(kept>0)
    stats['two-way deletions'] += int(both>0)
    return True


def main():
    indices = list(combinations(range(3),2))
    potential = [(ij,ab) for ij in indices for ab in product(range(2),repeat=2)]
    for mask in range(1<<len(potential)):
        edges = {ij:set() for ij in indices}
        for i,(ij,ab) in enumerate(potential):
            if mask & (1<<i):
                edges[ij].add(ab)
        stats['graphs'] += 1
        stats['good graphs'] += inspect([2]*3,edges,[],[1]*3,Q(1))
    rng = Random(6725)
    for _ in range(90):
        sizes = [3,4,3,4]
        edges = {}
        for i,j in combinations(range(4),2):
            allpairs = list(product(range(sizes[i]),range(sizes[j])))
            edges[i,j] = set(rng.sample(allpairs, rng.randint(0,3)))
        other = [{0:{2}}, {1:{1,2},2:{0},3:{1}}, {0:{1},1:{3},3:{0,3}}]
        other.append(other[-1])
        stats['mixed instances'] += 1
        stats['good mixed instances'] += inspect(
            sizes,edges,other,[1,Q(4,3),1,Q(3,2)],Q(5,4))
    assert stats['graphs']==4096 and stats['mixed instances']==90
    assert min(stats.values())>0 and stats['good mixed instances']>=10
    for key, value in sorted(stats.items()):
        print(key, value)
    print("PASS: finite identities on good sets only")


if __name__ == '__main__':
    main()
