"""Lower bound on a restricted proof method's numerical objective. Standard library."""
from fractions import Fraction
from itertools import product

TAIL = (17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101)


def uniform_bound():
    """A subsolution of the backward inequalities for every fixed schedule."""
    counts = [0]*4
    for x in product(range(3), range(7), range(9)):
        counts[x.count(0)] += 1
    if counts != [96, 76, 16, 1]:
        raise AssertionError(counts)
    costs = [Fraction(0)] * (len(TAIL) + 1)
    for prime in reversed(TAIL):
        q = prime - 4
        lower = []
        for r, (v, w) in enumerate(zip(costs, costs[1:])):
            if w < v:
                raise AssertionError("nonmonotone continuation")
            load = [4*(2**(r+i)-1) for i in range(4)]
            candidates = {0, q-1} | {s for s in load if s < q}

            def value(t):
                extra = sum(n*max(0, z-t) for n, z in zip(counts, load))
                return v + (w - v + Fraction(extra, 189))/(q-t)
            lower.append(min(map(value, candidates)))
        costs = lower
    return costs[0]


if __name__ == "__main__":
    bound = uniform_bound()
    if bound <= Fraction(1000299, 1000000):
        raise AssertionError(bound)
    print("Lower bound for the uniform-center average:", bound)
    print("PASS method limitation n>=23 in increasing tail order")
