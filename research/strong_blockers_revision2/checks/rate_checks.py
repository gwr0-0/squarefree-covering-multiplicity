"""Finite identities in BALANCED_RATE.md. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def balanced(n, bias):
    # Each pair sums to 4. Opposite points of an even cycle split equally.
    return [[0 if i == j else 2 + bias * ((2*((j-i) % n) < n)
                                           - (2*((j-i) % n) > n))
             for j in range(n)] for i in range(n)]


def verify(n, a, bias, counts):
    # h_n=a/10 and c=2 h_n(1-h_n) n/(n-1), on both sides of c_*.
    h = Q(a, 10)
    c = 2*h*(1-h)*n/(n-1)
    assert 0 < c < Q(1, 2)
    assert (c > Q(2, 5) if a == 7 else c < Q(39, 100))
    w = balanced(n, bias)
    row = 2*(n-1)
    assert all(sum(r) == row for r in w)
    assert all(sum(r) == row for r in zip(*w))
    assert all(0 <= w[i][j] <= 4 and w[i][j]+w[j][i] == 4
               for i in range(n) for j in range(i))
    # Each part has denominator 10*row, ordinary weight a*row and
    # weight (10-a)*w[j][i] on the label pointing from i to j.
    ordinary = a*row
    labels = [[(10-a)*w[j][i] for j in range(n)] for i in range(n)]
    den = 10*row
    assert all(ordinary+sum(r) == den for r in labels)
    assert all(Q(ordinary*(labels[i][j]+labels[j][i]), den**2) == c/n
               for i in range(n) for j in range(i))
    grouped = [0]*(n+1)
    first, second = [0]*n, [0]*n
    for mask in range(1 << n):
        A = [i for i in range(n) if (mask >> i) & 1]
        k = len(A)
        loads = [sum(w[j][i] for j in A) for i in range(n)]
        assert sum(loads[i] for i in A) == 2*k*(k-1)
        weight = prod((10-a)*loads[i] for i in A)
        assert weight <= (2*(10-a)*(k-1))**k
        grouped[k] += ordinary**(n-k)*weight
        # A from independent membership at x=1/3, denominator 3^n.
        for i, load in enumerate(loads):
            first[i] += 2**(n-k)*load
            second[i] += 2**(n-k)*load**2
        counts["subsets"] += 1
    for i in range(n):
        assert Q(first[i], 3**n) == Q(row, 3)
        assert Q(second[i], 3**n)-Q(row**2, 9) == Q(2*sum(w[j][i]**2 for j in range(n)), 9)
    if bias == 0:
        for k in range(n+1):
            assert grouped[k] == comb(n, k)*ordinary**(n-k)*(2*(10-a)*(k-1))**k
    if n == 7:
        # Independently enumerate all positive-weight values. i denotes
        # ordinary at part i, while j != i points to j.
        choices = [[i]+[j for j in range(n) if labels[i][j]] for i in range(n)]
        direct = [0]*(n+1)
        for values in product(*choices):
            counts["assignments"] += 1
            if any(j != i and values[j] == j for i,j in enumerate(values)):
                continue
            k = sum(i != j for i,j in enumerate(values))
            direct[k] += prod(ordinary if i == j else labels[i][j] for i,j in enumerate(values))
        assert direct == grouped
    counts["systems"] += 1
    counts["asymmetric"] += int(bias != 0)
    return sum(grouped)


if __name__ == "__main__":
    counts = Counter()
    for n in range(7, 13):
        for a in (7, 8):
            sym, mild, directed = [verify(n, a, bias, counts) for bias in range(3)]
            assert 0 < directed <= sym and 0 < mild <= sym
    assert counts["systems"] == 36 and counts["asymmetric"] == 24
    assert counts["assignments"] == 2*(2*7**7+4**7)
    for name in sorted(counts):
        print(name, counts[name])
    print("BALANCED RATE CHECKS PASS")
