#!/usr/bin/env python3
"""Exact verification of a support JSON (downward closure, all-used degree,
Hall-negation assignment, capacity)."""
import json
import sys
from fractions import Fraction
from itertools import combinations
from math import prod

from univariate_common import caps_univariate, q_sequence


def weight(T, q):
    return Fraction(1, prod(q[i - 1] for i in T))


def verify(path):
    d = json.loads(open(path).read())
    q = d["q"]
    n = len(q)
    c = caps_univariate(q)
    sel = [tuple(T) for T in d["selected"]]
    S = set(sel)
    assert len(S) == len(sel), "duplicate directions"
    D = [0] * n
    for T in sel:
        assert len(T) >= 2 and all(1 <= i <= n for i in T)
        for i in T:
            D[i - 1] += 1
    need = [(x + 3) // 4 for x in q]
    assert all(D[i] >= need[i] for i in range(n)), (D, need)
    # downward closure: every subset of size>=2 of a used direction is used
    assert all(S2 in S for T in sel if len(T) >= 3 for k in range(2, len(T))
               for S2 in combinations(T, k)), "not downward closed"
    # assignment from JSON
    assign = d["assignment"]
    loads = [0] * n
    for T in sel:
        key = ",".join(map(str, T))
        assert key in assign, key
        i = assign[key]
        assert i in T
        loads[i - 1] += 1
    assert all(loads[i] <= c[i] for i in range(n)), (loads, c)
    assert len(sel) == sum(c), (len(sel), sum(c))
    W = sum(weight(T, q) for T in sel)
    assert W > Fraction(1, 4), W
    assert any(len(T) >= 3 and 13 in T for T in sel)
    print("file", path)
    print("n", n, "q", q)
    print("c", c, "sum c", sum(c), "|Delta|", len(sel))
    print("sizes", {k: sum(1 for T in sel if len(T) == k) for k in sorted(set(map(len, sel)))})
    print("D", D)
    print("need", need, "all-used degree PASS")
    print("downward closure PASS")
    print("assignment loads", loads, "caps", c, "PASS")
    print("W =", W, " 4W =", 4 * W, " W>1/4 PASS")
    print("high-arity direction through 13 PASS")
    return d


if __name__ == "__main__":
    verify(sys.argv[1] if len(sys.argv) > 1 else "downset_cpsat_support.json")
