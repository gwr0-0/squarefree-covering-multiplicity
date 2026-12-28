#!/usr/bin/env python3
"""Shared exact utilities for the univariate Hall-load study.

All arithmetic on weights is exact (fractions.Fraction).  Directions are
1-based tuples of coordinates, matching the mathematical write-up.
"""
from fractions import Fraction
from itertools import combinations
from math import prod


def is_prime(x):
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    d = 3
    while d * d <= x:
        if x % d == 0:
            return False
        d += 2
    return True


def first_primes(count, start=2):
    out = []
    x = start
    while len(out) < count:
        if is_prime(x):
            out.append(x)
        x += 1
    return out


def q_sequence(n):
    """q_i = p_i - 4 for the first n primes p_i >= 7."""
    return [p - 4 for p in first_primes(n, 7)]


def directions(n, min_size=2, max_size=None):
    if max_size is None:
        max_size = n
    for k in range(min_size, max_size + 1):
        for T in combinations(range(1, n + 1), k):
            yield T


def dir_weight(T, q):
    return Fraction(1, prod(q[i - 1] for i in T))


def caps_univariate(q):
    """Hall capacities for the cap-4 (or cap-b) univariate theorem.

    For 4-admissible support the theorem negates iff there is an assignment
    of each used T to i(T) in T with 4*m_i < q_i, i.e. m_i <= floor((q_i-1)/4).
    """
    return [(x - 1) // 4 for x in q]


def caps_two_orientation(q):
    """Load budgets for a low-load 2-orientation: 2*l_i < q_i."""
    return [(x - 1) // 2 for x in q]


def product_of_first(q, k):
    if k > len(q):
        return None
    return prod(q[:k])


def truncate_directions_for_exact_greedy(n, q, K, threshold):
    """Return True if every direction of size > K has weight < threshold.

    This is used to certify that a greedy scan that only enumerated
    directions of size <= K could not have missed a higher-weight direction.
    """
    if K >= n:
        return True
    return Fraction(1, product_of_first(q, K + 1)) < threshold
