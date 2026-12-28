#!/usr/bin/env python3
"""Shared exact utilities for the p=7, r=4, n=13 high-arity search.

Free box Q_n = prod_i [q_i], q_i = p_i - 4, p_i the consecutive primes from 7.
A direction is a nonempty subset S of [n].  A box (S, pattern) fixes x_i to
pattern[i] for i in S.  A family is admissible if it has <= r boxes per
direction.  All arithmetic in this module is exact (integers / Fraction).
"""
from fractions import Fraction
from itertools import combinations

P = (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
Q = tuple(p - 4 for p in P)
N = 13
R = 4


def directions(n=N, min_size=2):
    """All directions of size >= min_size."""
    for size in range(min_size, n + 1):
        for S in combinations(range(n), size):
            yield S


def capacity(q=Q, max_size=None, arities=None):
    """Exact union-bound capacity sum_{S in arities,|S|>=2} 4/prod q_i."""
    from math import prod
    tot = Fraction(0)
    if arities is None:
        arities = range(2, (max_size or len(q)) + 1)
    for k in arities:
        for S in combinations(range(len(q)), k):
            tot += Fraction(4, prod(q[i] for i in S))
    return tot


def check_family(family, q=Q):
    """family: dict direction(tuple) -> list of patterns(tuples).

    Returns (ok, nboxes, max_per_dir).  Checks patterns are in range,
    direction sizes >= 2, and at most R boxes per direction.
    """
    maxc = 0
    nb = 0
    for S, pats in family.items():
        S = tuple(S)
        if len(S) < 2 or len(set(S)) != len(S) or any(not (0 <= i < len(q)) for i in S):
            return False, nb, maxc
        seen = set()
        for pat in pats:
            if len(pat) != len(S):
                return False, nb, maxc
            if any(not (0 <= v < q[i]) for v, i in zip(pat, S)):
                return False, nb, maxc
            if tuple(pat) in seen:
                return False, nb, maxc
            seen.add(tuple(pat))
        maxc = max(maxc, len(pats))
        nb += len(pats)
        if len(pats) > R:
            return False, nb, maxc
    return True, nb, maxc


def boxes_from_family(family):
    """Flat list of (S, pattern) for the exact oracle."""
    out = []
    for S, pats in family.items():
        for pat in pats:
            out.append((tuple(S), tuple(pat)))
    return out


def family_from_cegis_json(path):
    """Load the b13_cegis/greedy candidate format.

    The stored dict has a 'family' mapping 'i,j,...' -> list of patterns.
    """
    import json
    d = json.load(open(path))
    fam = {}
    for k, pats in d["family"].items():
        S = tuple(int(t) for t in k.split(","))
        fam[S] = [tuple(p) for p in pats]
    return fam


def load_my_family(path):
    import json
    d = json.load(open(path))
    fam = {}
    for k, pats in d["family"].items():
        S = tuple(int(t) for t in k.split(","))
        fam[S] = [tuple(p) for p in pats]
    return fam


def save_family(path, family, extra=None):
    import json
    d = {"q": list(Q), "family": {",".join(map(str, S)): [list(p) for p in pats]
                                  for S, pats in sorted(family.items())}}
    if extra:
        d.update(extra)
    with open(path, "w") as f:
        json.dump(d, f)
    return path


if __name__ == "__main__":
    print("q =", Q)
    print("|Q13| =", __import__("math").prod(Q))
    print("capacity pairs =", capacity(arities=[2]))
    print("capacity pairs+triples =", capacity(arities=[2, 3]))
    print("capacity all =", capacity())
