"""Check two limitations of projected direction counts. Standard library only."""
from fractions import Fraction
from itertools import product

# After the private y and z singleton lists on the three slices.
RECTANGLES = ((3, 9), (7, 5), (7, 9))
Q = (13, 15, 19, 25, 27, 33, 37, 39, 43, 49, 55, 57, 63, 67, 69, 75, 79)
# Indexed by the intersection of the direction with y,z (bits 1 and 2).
COUNTS = ((0, 0, 4), (3, 1, 0), (0, 4, 0), (1, 3, 0))


def fixed_eleven(i):
    q = RECTANGLES[i] + Q[:8]
    powers = (0, 0, 1, 1, 1, 2, 2, 2, 2, 3)
    d = tuple(n-4*(2**k-1) for n, k in zip(q, powers, strict=True))
    total = Fraction(0)
    for j in range(len(q)):
        for mask in range(1 << j):
            p = Fraction(1, d[j])
            for k in range(j):
                p *= Fraction(1 if mask & (1 << k) else d[k]-1, d[k])
            hits = 0
            sub = mask
            while True:
                direction = (1 << j) | sub
                if sub:
                    hits += 4
                if direction not in (1, 2):
                    hits += COUNTS[direction & 3][i]
                if sub == 0:
                    break
                sub = (sub-1) & mask
            total += p*max(0, hits-(q[j]-d[j]))
    return total


def lower(q, hits, zero, one):
    # Lower envelope for a fixed real threshold, including both endpoints.
    def value(t):
        return zero + (one-zero+max(0, hits-t))/(q-t)
    return min(value(t) for t in (0, q-1, min(hits, q-1)))


def twenty(i):
    qy, qz = RECTANGLES[i]
    cost = {}
    for y, z in product(range(2), repeat=2):
        bits = y+2*z
        future = [Fraction(0)]*(len(Q)+1)
        for j in reversed(range(len(Q))):
            # Only at original coordinate 9, change the no-y,z allocation.
            a = list(COUNTS)
            if j+4 == 9:
                a[0] = (0, 3, 1)
            factor = 4*2**(y+z) + sum(a[s][i] for s in range(4) if (s & bits) == s)
            future = [lower(Q[j], (factor << r)-4, v, w)
                      for r, (v, w) in enumerate(zip(future, future[1:]))]
        cost[y, z] = future[0]
    after_y = [lower(qz, y*(4+COUNTS[3][i]), cost[y, 0], cost[y, 1])
               for y in range(2)]
    return lower(qy, 0, *after_y)


if __name__ == '__main__':
    for name, evaluate, expected in (
        ("fixed n=11", fixed_eleven, [1053545, 1012080, 1019563]),
        ("all fixed schedules n>=20", twenty, [1001295, 1007151, 1005968]),
    ):
        values = [evaluate(i) for i in range(3)]
        floors = [v*10**6 // 1 for v in values]
        if floors != expected or min(values) <= 1:
            raise ValueError(values)
        print(name, "millionths rounded down:", floors)
    print("PASS projected integer budget examples")
