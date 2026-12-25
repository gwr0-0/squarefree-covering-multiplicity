"""Small exhaustive checks for the research draft. Standard Python 3.11+, no packages.
Run python3 checks.py or add --scan for the optional diagnostic table.
The proof of the asymptotic result does not use this script.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, log, prod
import sys


def primes(n):
    a = bytearray([1]) * (n + 1)
    for i in range(2, isqrt(n) + 1):
        if a[i]:
            a[i*i::i] = bytes(1 + (n - i*i)//i)
    return [i for i in range(2, n+1) if a[i]]


def greedy(P, r):
    credit = 0
    for v in reversed(P):
        a = v - r - credit
        if a <= 0:
            return True
        credit += r // a
    return False


def construct(P, r):
    # Immediate deletions, independently of the deferred-credit recurrence.
    lists = {u: list(range(r, u)) for u in P}
    classes = [(u, a) for u in P for a in range(r)]
    for v in reversed(P):
        if not lists[v]:
            break
        for u in P:
            if u >= v:
                break
            num = min(len(lists[u]), r // len(lists[v]))
            for a in lists[u][:num]:
                for b in lists[v]:
                    # Find the residue by direct search in this small test.
                    z = next(x for x in range(a, u*v, u) if x % v == b)
                    classes.append((u*v, z))
            del lists[u][:num]
    return classes, lists


def periods():
    for p in [2, 3, 5, 7, 11, 13, 17]:
        P = [u for u in primes(2*p) if u >= p]
        period = prod(P)
        wins = []
        for r in range(1, p+1):
            classes, choices = construct(P, r)
            assert len(set(classes)) == len(classes)
            assert max(Counter(m for m, _ in classes).values()) <= r
            hits = bytearray(period)
            for m, a in classes:
                assert 0 <= a < m and period % m == 0
                hits[a::m] = bytes([1]) * (period // m)
            holes = hits.count(0)
            assert (holes == 0) == greedy(P, r)
            assert holes == prod(map(len, choices.values()))
            if not holes:
                wins.append(r)
        assert wins == list(range(min(wins), p+1))
        print('exact full periods: p =', p, 'period =', period, 'all budgets checked, greedy minimum =', min(wins))


def box_checker(counts):
    # Toy alphabets modulo 4, 3, 5. At 2 this includes genuine nesting of powers.
    # The test varies the cutoff; its slot counts need not match the asymptotic choice.
    domains = [(0, 1, 2, 3), (0, 1, 2), (0, 1, 2, 3, 4)]
    # A class fixes a nonempty subset at each prime it uses.
    classes = [
        {0:(0,2), 1:(1,)}, {0:(2,), 1:(0,)}, {0:(1,3), 1:(2,)},
        {1:(0,), 2:(2,)}, {1:(0,), 2:(0,)},
        {0:(0,2), 2:(1,)}, {0:(1,3), 2:(4,)},
        {0:(0,), 2:(3,)}, {0:(3,), 2:(3,)},
        {0:(2,), 1:(0,), 2:(4,)}, {0:(0,2), 1:(2,), 2:(3,)}
    ]
    slots = [(i,j) for i, n in enumerate(counts) for j in range(n)]
    # Store each possible assignment as a bit. Set operations test every assignment.
    all_values = list(product(*(domains[i] for i, j in slots)))
    full = (1 << len(all_values))-1
    masks = {(slot,a):sum(1 << j for j,x in enumerate(all_values) if x[pos]==a)
             for pos,slot in enumerate(slots) for a in domains[slot[0]]}
    good = full
    for v in range(1,3):
        rules = [c for c in classes if max(c)==v]
        single = []
        for h in range(counts[v]):
            options = []
            for c in rules:
                lower = [u for u in c if u<v]
                for pick in product(*(range(counts[u]) for u in lower)):
                    tests = {(u,j):set(c[u]) for u,j in zip(lower,pick)}
                    tests[v,h] = set(c[v])
                    options.append(tests)
            single.append(options)
        failure = 0
        repeated = disjoint = 0
        for seq in product(*single):
            box = {}
            for tests in seq:
                for slot, allowed in tests.items():
                    if slot in box:
                        repeated += 1
                    box[slot] = box.get(slot, allowed) & allowed
            if any(not allowed for allowed in box.values()):
                disjoint += 1
                continue
            active = full
            for slot, allowed in box.items():
                active &= sum(masks[slot,a] for a in allowed)
            failure |= active
        if counts[v] >= 2:
            assert repeated and disjoint
        # Evaluate blocking directly without the witness product construction.
        for j,x in enumerate(all_values):
            row = dict(zip(slots,x))
            lost = all(any(row[v,h] in c[v] and all(
                any(row[u,t] in c[u] for t in range(counts[u])) for u in c if u<v)
                for c in rules) for h in range(counts[v]))
            assert lost == bool(failure >> j & 1)
        good &= ~failure
    # Decode the first unblocked candidate at each prime.
    for j,x in enumerate(all_values):
        if not (good >> j & 1):
            continue
        row = dict(zip(slots,x))
        chosen = [next(row[v,h] for h in range(counts[v]) if not any(
            row[v,h] in c[v] and all(any(row[u,t] in c[u] for t in range(counts[u]))
            for u in c if u<v) for c in classes if max(c)==v)) for v in range(3)]
        assert not any(all(chosen[u] in c[u] for u in c) for c in classes)
    assert 0 < good.bit_count() < len(all_values)
    print('exact slots:', counts, 'assignments =',len(all_values),'decodable =', good.bit_count())


def maps():
    # Compare exhaustive exponent/list assignments with the product over slots.
    for u in (2, 3, 7):
        for m in (1, 2, 3):
            for k in (2, 3, 4):
                s, A = F(9, 4), 3
                direct = F()
                for row in product(range(1+m*A),repeat=k):
                    maximum = [0]*m
                    for x in row:
                        if x:
                            slot,exp0=divmod(x-1,A)
                            maximum[slot]=max(maximum[slot],exp0+1)
                    direct += prod(F(1,u**(a-1))/s for a in maximum if a)
                coeff = {j:sum(F(a**j-(a-1)**j, u**(a-1)) for a in range(1,A+1))
                         for j in range(1,k+1)}
                grouped = sum(prod(coeff[row.count(h)]/s for h in set(row) if h)
                              for row in product(range(m+1),repeat=k))
                assert direct == grouped
    print('exact local exponent sums: 27 cases')


def scan():
    # The recurrence is exact. Centering and taking logarithms are numerical.
    from bisect import bisect_left, bisect_right
    ps=primes(20_001_000)
    for base in (100,1000,10000,100000,1000000,10000000):
        i=bisect_left(ps,base)
        p=ps[i]
        P=ps[i:bisect_right(ps,2*p)]
        lo,hi=0,p
        while hi-lo>1:
            mid=(lo+hi)//2
            if greedy(P,mid):
                hi=mid
            else:
                lo=mid
        assert greedy(P,hi) and not greedy(P,hi-1)
        print('p =',p,'r_greedy =',hi,'saving =',p-hi,
              'centered (numerical) =',round((p-hi)*log(p)/p-log(log(p)),6))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Use Python without -O to run checks.')
    periods()
    for m in ((1,1,2),(1,2,2),(1,1,3),(1,3,3)):
        box_checker(m)
    maps()
    print('PASS: finite checks only')
    if '--scan' in sys.argv:
        scan()
