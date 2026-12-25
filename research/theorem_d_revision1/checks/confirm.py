"""Supplementary finite checks, Python 3.11+, standard library. Run without -O.
The single-position data reproduce the referee's Random(77) stream.
This supplement uses no imports from the paper or the review scripts.
"""
from itertools import product, permutations, combinations_with_replacement
from fractions import Fraction as Q
from math import isqrt, log
from random import Random
from collections import Counter


def expand(rules, n, v):
    """Enumerate boxes as maps from slots to allowed sets, without seeing x."""
    choices = []
    for rule in rules:
        if max(rule) != v:
            continue
        low = [u for u in rule if u != v]
        for indices in product(*(range(n[u]) for u in low)):
            small = {(u, h): rule[u] for u, h in zip(low, indices)}
            choices.append((small, rule[v]))
    boxes, conflicts = [], 0
    for witnesses in product(choices, repeat=n[v]):
        box = {}
        for j, (small, at_v) in enumerate(witnesses):
            box[v, j] = at_v
            for slot, allowed in small.items():
                box[slot] = box.get(slot, allowed) & allowed
        if all(box.values()):
            boxes.append(box)
        else:
            conflicts += 1
    return boxes, conflicts


def compare(domains, n, rules, unary=(), original=None):
    """Evaluate a direct row scan and an explicit union for every v and x."""
    slots = [(u, j) for u, length in enumerate(n) for j in range(length)]
    boxes = []
    res = Counter()
    for v in range(len(n)):
        group, clashes = expand(rules, n, v)
        res['clashes'] += clashes
        boxes.append(group)
    for assignment in product(*(domains[u] for u, _ in slots)):
        x = dict(zip(slots, assignment))
        lists = [[x[u, j] for j in range(length)] for u, length in enumerate(n)]
        ban = any(x[u, 0] in vals for u, vals in unary)
        available = []
        for v, row in enumerate(lists):
            # A row matches a slot if every smaller coordinate test has a
            # witness somewhere on its list. The positions need not be unique.
            blocked_values = set()
            for rule in rules:
                if max(rule) == v and all(
                        any(y in rule[u] for y in lists[u]) for u in rule if u < v):
                    blocked_values.update(rule[v])
            good = [a for a in row if a not in blocked_values]
            available.append(good)
            union = any(all(x[i] in allowed for i, allowed in b.items()) for b in boxes[v])
            assert union == (not good), (v, x, rules)
            res['comparisons'] += 1
            res['blocked'] += int(union)
        if all(available) and not ban:
            # Check every choice of an unblocked value, including the original
            # rules that were removed when the unary restrictions were added.
            for vals in product(*available):
                assert not any(all(vals[u] in A for u, A in rule.items())
                               for rule in (rules if original is None else original))
                res['decodings'] += 1
            res['survive'] += 1
        res['assignments'] += 1
        res['unary_hits'] += int(ban)
    return res


def witnesses():
    rng = Random(77)
    counts = Counter()
    for _ in range(80):
        t = rng.randint(2, 3)
        domains = [range(rng.randint(2, 4)) for _ in range(t)]
        rules = []
        for _ in range(rng.randint(3, 9)):
            supp = sorted(rng.sample(range(t), rng.randint(1, t)))
            rules.append({i: {rng.choice(domains[i])} for i in supp})
        counts.update(compare(domains, (1,)*t, rules))
    assert counts['assignments'] == 1648 and 0 < counts['blocked'] < counts['comparisons']
    assert counts['comparisons'] == 4618
    print('single-position sample', dict(sorted(counts.items())))
    # Prime powers 2^2, 3, 5 with p=2, m=3. The cutoff B=8/3
    # makes only 2 early. This tests the encoding, not the gap bound.
    # A residue mod 2 may intersect a higher-power singleton or clash.
    domains = (range(4), range(3), range(5))
    rules = [
        {0: {0, 2}, 2: {0}}, {0: {0, 2}, 2: {1}},
        {0: {0, 2}, 2: {2}}, {0: {1, 3}, 2: {3}},
        {0: {0, 2}, 1: {1}}, {0: {1}, 1: {0}}, {0: {2}, 1: {2}},
        {0: {1}, 2: {4}}, {0: {3}, 2: {0}}, {1: {1}, 2: {1}},
        {0: {1, 3}, 1: {2}, 2: {4}}, {0: {0}, 1: {0}, 2: {2}},
    ]
    for k in (2, 3):
        groups = {}
        for i, row in enumerate(rules):
            # A simple pair of modulus 2v has no test at the other
            # late prime, and the early test is one full parity class.
            if len(row) == 2 and 0 in row and len(row[0]) == 2:
                y = min(row[0])
                assert row[0] == {y, y + 2}
                groups.setdefault((max(row), y), []).append(i)
        bans, removed = [], set()
        for (j, y), ids in groups.items():
            v = (2, 3, 5)[j]
            threshold = (1 - Q(1, k**2)) * (v - 2)
            if len(ids) >= threshold:
                bans.append((0, {y, y + 2}))
                removed.update(ids)
        assert removed == {0, 1, 2, 4}
        assert bans == [(0, {0, 2})] * 2  # two charges at the same residue
        kept = [row for i, row in enumerate(rules) if i not in removed]
        for cut in (False, True):
            data = compare(domains, (1, k, k), kept if cut else rules,
                           bans if cut else [], rules)
            assert data['assignments'] == 4 * 15**k
            assert data['comparisons'] == 3 * data['assignments']
            assert data['clashes'] > 0 and 0 < data['survive'] < data['assignments']
            assert data['unary_hits'] == (data['assignments']//2 if cut else 0)
            print('multi', k, 'unary', cut, dict(sorted(data.items())))


def real_order(order, r, start):
    credit = Q(start)
    for u in order:
        if credit >= u - r:
            return None  # infinite credit
        credit += r / (u - r - credit)
    return credit


def orders():
    cases = perms = 0
    for p in (11, 13, 17, 19):
        primes = [x for x in range(p, 2*p + 1)
                  if all(x % d for d in range(2, isqrt(x) + 1))]
        assert len(primes) >= 4
        for r in range(max(2, p//3), p):
            for i in range(1, 5):
                prepaid = sum(r // (v - p) for v in primes[i:])
                top = real_order(reversed(primes[:i]), r, prepaid)
                for perm in permutations(primes[:i]):
                    alt = real_order(perm, r, prepaid)
                    assert top is None or (alt is not None and alt <= top)
                    perms += 1
                cases += 1
    assert (cases, perms) == (168, 1386)
    print('distinct (p,r,prefix) cases', cases, 'orders', perms)


def cap_grid():
    # Use the same base tuple for all four slack values. Work in units
    # of 1/6^k on both sides so that all steps are exact integers.
    count = 0
    for k in range(2, 6):
        for n in range(7):
            for row in combinations_with_replacement(range(13), n):
                left = sum(min(a, 6)**k for a in row)
                for slack in range(4):
                    whole, rem = divmod(sum(row) + slack, 6)
                    assert left <= whole * 6**k + rem**k
                    count += 1
    assert count == 434112
    print('fixed denominator-six tests', count)


def endpoints():
    # Verify each reported threshold with all primes up to 2*p included.
    # The two signs follow from exact integer comparisons. D is numerical.
    gamma = 0.5772156649015329
    for base, p, r in [(100, 101, 79), (1000, 1009, 800), (10000, 10007, 8205),
                       (100000, 100003, 83803), (1000000, 1000003, 852236)]:
        sieve = bytearray([1]) * (2*p + 1)
        sieve[:2] = bytes(2)
        for i in range(2, isqrt(2*p) + 1):
            if sieve[i]:
                sieve[i*i::i] = bytes((2*p - i*i)//i + 1)
        primes = [i for i in range(p, 2*p + 1) if sieve[i]]

        def wins(budget):
            available = budget
            for q in reversed(primes):
                if available >= q:
                    return True
                available += budget // (q - available)
            return False

        assert sieve[p] and not any(sieve[base:p])
        assert wins(r) and not wins(r - 1)
        d = (p - r) * log(p)/p - log(log(p))
        print('p', p, 'additional primes', [q for q in primes if q > 2*base],
              'threshold', r, 'D (numerical)', round(d, 6),
              'absolute error', round(abs(d - (gamma - 1)), 6))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    witnesses()
    orders()
    cap_grid()
    endpoints()
    print('PASS: finite checks only')
