#!/usr/bin/env python3
"""Exact checks for the residual-slack overload lower bound.

Generates primes, forms q_i=p_i-4, evaluates the new non-overload bound
U_i(n), compares with the previous bound 4(n-1), and checks the weak LYM
inequality against the full saturated upper bound.  Standard library only.
"""
from fractions import Fraction
from itertools import combinations
from math import comb, prod


def primes(count):
    out = []
    x = 2
    while len(out) < count:
        ok = True
        d = 2
        while d * d <= x:
            if x % d == 0:
                ok = False
                break
            d += 1
        if ok:
            out.append(x)
        x += 1
    return out


P = [p for p in primes(50) if p >= 7][:45]
Q = [p - 4 for p in P]
assert Q[:14] == [3,7,9,13,15,19,25,27,33,37,39,43,49,55]


def tau(q, i, n):
    """Number of twin-prime gaps q[j+1]-q[j]=2 for j=i..n-1, 1-based i."""
    return sum(q[j] - q[j - 1] == 2 for j in range(i, n))


def U_new(q, i, n):
    # 1-based i. Positions j<i have slack 0; positions j>=i have slack gap.
    return 4 * (i - 1) + sum(4 // (q[j] - q[j - 1] + 1)
                              for j in range(i, n))


def U_tau(q, i, n):
    return 4 * (i - 1) + tau(q, i, n)


def overload_lower(q, n):
    return [max(0, q[i - 1] - U_new(q, i, n)) for i in range(1, n + 1)]


def old_overload_lower(q, n):
    return [max(0, q[i - 1] - 4 * (n - 1)) for i in range(1, n + 1)]


for n in (13, 14, 15, 16, 18, 20, 25, 30):
    q = Q[:n]
    for i in range(1, n + 1):
        assert U_new(q, i, n) == U_tau(q, i, n), (n, i)
    U = [U_new(q, i, n) for i in range(1, n + 1)]
    Om = overload_lower(q, n)
    Oold = old_overload_lower(q, n)
    assert all(a >= b for a, b in zip(Om, Oold)), (n, Om, Oold)
    total = sum(Om)
    hb = (total + n - 1) // n
    hd = (total + 4 * n - 1) // (4 * n)
    if n <= 20:
        print('n =', n)
        print('  U_i =', U)
        print('  new overload lower bounds =', Om)
        print('  old nonoverload capacity q_i-4(n-1) =', [q[i - 1] - 4 * (n - 1) for i in range(1, n + 1)])
        print('  sum =', total, ' high boxes >=', hb, ' high directions >=', hd)
        if n == 13:
            assert Om == [0] * 12 + [1]
        if n == 14:
            assert Om == [0] * 12 + [1, 3]
        if n == 20:
            print('  n=20 new positive coordinates:',
                  [(i + 1, v) for i, v in enumerate(Om) if v])

# LYM upper bound for a compressed cover: even the full saturated b_S=4
# satisfies it strictly at the listed n, so that antichain inequality cannot
# contradict coverage.
for n in (8, 13, 14, 20):
    q = Q[:n]
    F = sum(Fraction(4, prod(q[i] for i in S) * comb(n, len(S)))
            for k in range(2, n + 1) for S in combinations(range(n), k))
    print('n=', n, 'full-saturation LYM upper =', F, '=', float(F), '< 1')
    assert F < 1

# The n=13 new bound adds nothing beyond the known last-coordinate bound.
q = Q[:13]
assert overload_lower(q, 13) == [0] * 12 + [1]
print('n=13: new residual-slack bound reduces to the known L_13 >= 1 only.')
print('n=14: new bound gives L_13 >= 1 and L_14 >= 3.')
print('ALL CHECKS PASS')
