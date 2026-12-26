"""Isolated replay of Revision 3 referee matrices, standard library only.

The matrix generator and transfers are extracted from the referee's
independent_first_round_checks.py (SHA-256 in FOLLOWUP.md).
Preserve a frozen input and compare it to the returned matrix entry by
entry. The sum of the absolute changes of row sums is also a lower bound.
"""
from fractions import Fraction as F
from itertools import combinations
import random

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def random_pair_sum_matrix(n, c, rng):
    w = [[F(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            # A grid of fractions in [0,c/n].
            a = F(rng.randint(0, 8), 8) * c / n
            w[i][j] = a
            w[j][i] = c / n - a
    return w


def balance_by_lemma_construction(w, c):
    """Follow the direct/two-step transfers in the proof of Lemma 12."""
    n = len(w)
    before = tuple(tuple(row) for row in w)
    w = [list(row) for row in before]
    bn = c * (n - 1) / (2 * n)
    original_l1 = sum(abs(sum(row) - bn) for row in w)
    l1_change = F(0)

    for _iteration in range(100000):
        D = [sum(row) for row in w]
        highs = [i for i in range(n) if D[i] > bn]
        lows = [j for j in range(n) if D[j] < bn]
        if not highs:
            break
        i = highs[0]
        j = lows[0]
        x = min(D[i] - bn, bn - D[j])
        needed = x

        # Direct path.
        y = min(x, w[i][j])
        if y:
            w[i][j] -= y
            w[j][i] += y
            x -= y
            l1_change += 2 * y

        # Two-step paths, each on its own disjoint two unordered pairs.
        for k in range(n):
            if k == i or k == j or x == 0:
                continue
            y = min(x, w[i][k], w[k][j])
            if y:
                w[i][k] -= y
                w[k][i] += y
                w[k][j] -= y
                w[j][k] += y
                x -= y
                l1_change += 4 * y
        if x != 0:
            raise AssertionError(("transfer capacity failed", i, j, needed, x))

    assert all(sum(row) == bn for row in w)
    for i in range(n):
        for j in range(n):
            if i != j:
                assert w[i][j] >= 0
                assert w[i][j] + w[j][i] == c / n
                assert sum(w[t][i] for t in range(n)) == bn
    final_l1 = sum(abs(w[i][j] - copy) for i, row in enumerate(before) for j, copy in enumerate(row))
    assert original_l1 <= final_l1 <= l1_change <= 2 * original_l1
    assert (final_l1 == 0) == (original_l1 == 0)
    return original_l1, final_l1


def instances():
    rng = random.Random(20261226)
    for n in range(3, 9):
        for c in (F(1, 5), F(2, 5), F(1, 2)):
            for _ in range(20):
                yield random_pair_sum_matrix(n, c, rng), c


def extreme_cases():
    n, c = 4, F(2, 5)
    pairs = tuple(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        w = [[F(0)] * n for _ in range(n)]
        for bit, (i, j) in enumerate(pairs):
            w[i][j] = (mask >> bit & 1) * c / n
            w[j][i] = c / n - w[i][j]
        yield w, c


def run(name, inputs, size):
    total = nonzero = sharp = 0
    for w, c in inputs:
        dev, change = balance_by_lemma_construction(w, c)
        total += 1
        nonzero += change > 0
        sharp += change == 2 * dev and dev > 0
    assert total == size and nonzero > 0
    print(name, "total", total, "nonzero distances", nonzero, "positive upper equalities", sharp)


if __name__ == "__main__":
    run("Seeded", instances(), 360)
    run("Extreme", extreme_cases(), 64)
