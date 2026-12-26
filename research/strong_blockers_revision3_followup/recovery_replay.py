"""Exact all-subset recovery checks. Python 3.10+, standard library only."""
from fractions import Fraction
from itertools import combinations, product
from math import prod
from random import Random

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def instances():
    # All admissible 3-part systems with four uniform values per part.
    weights = ((1, 1, 1, 1),) * 3
    choices = [frozenset()] + [frozenset([x]) for x in product(range(4), repeat=2)]
    pairs = list(combinations(range(3), 2))
    for relations in product(choices, repeat=3):
        yield weights, dict(zip(pairs, relations))


def weighted():
    # Each part has two light values and at least one heavier value.
    # The first two light values suffice for a nonempty relation on every pair.
    rng = Random(380007)
    for n in (3, 4):
        for _ in range(200):
            w = tuple((1, 1, 2) + tuple(rng.randint(1, 4) for _ in range(rng.randint(1, 3)))
                      for i in range(n))
            relations = {}
            for i, j in combinations(range(n), 2):
                remaining = sum(w[i]) * sum(w[j]) // (4 * n)
                cells = list(product(range(len(w[i])), range(len(w[j]))))
                rng.shuffle(cells)
                chosen = set()
                for a, b in cells:
                    cost = w[i][a] * w[j][b]
                    if cost <= remaining:
                        remaining -= cost
                        chosen.add((a, b))
                assert chosen
                relations[i, j] = chosen
            yield w, relations


def verify(name, systems, target, nonempty_target):
    total = nonempty = checks = strict_loss = tight_pairs = 0
    smallest = Fraction(1)
    for w, rel in systems:
        n = len(w)
        pairs = list(combinations(range(n), 2))
        assert set(pairs) == set(rel)
        sizes = list(map(sum, w))
        total += 1
        nonempty += any(rel.values())
        for (i, j), pairs_ij in rel.items():
            mass = sum(w[i][a] * w[j][b] for a, b in pairs_ij)
            assert 4 * n * mass <= sizes[i] * sizes[j]
            tight_pairs += 4 * n * mass == sizes[i] * sizes[j]
        good = {0: 1}
        for mask in range(1, 1 << n):
            indices = [i for i in range(n) if mask >> i & 1]
            internal = list(combinations(indices, 2))
            good[mask] = 0
            for vals in product(*(range(len(w[i])) for i in indices)):
                x = dict(zip(indices, vals))
                if all((x[i], x[j]) not in rel[i, j] for i, j in internal):
                    good[mask] += prod(w[i][x[i]] for i in indices)
            for i in indices:
                prev = good[mask ^ (1 << i)] * sizes[i]
                assert 0 < prev <= 2 * good[mask] and good[mask] <= prev
                checks += 1
                strict_loss += good[mask] < prev
                smallest = min(smallest, Fraction(good[mask], prev))
    assert (total, nonempty) == (target, nonempty_target)
    assert strict_loss > 0 and Fraction(1, 2) <= smallest < 1
    if name == "Weighted":
        assert tight_pairs > 0 and checks == 200 * (3 * 4 + 4 * 8)
    else:
        assert checks == target * 12
    print(name, "systems", total, "with conflicts", nonempty, "saturated pairs", tight_pairs,
          "comparisons", checks, "strict losses", strict_loss, "min ratio", smallest)


if __name__ == "__main__":
    verify("Uniform", instances(), 17**3, 17**3 - 1)
    verify("Weighted", weighted(), 400, 400)
