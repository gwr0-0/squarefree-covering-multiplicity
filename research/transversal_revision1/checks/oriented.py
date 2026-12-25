"""Exact diagnostics for ORIENTED.md. Python 3, standard library only."""
from fractions import Fraction as F
from itertools import combinations, product


if not __debug__:
    raise SystemExit("Run with Python assertions enabled.")


def constants():
    a, c, n = F(1, 2), F(13, 50), 60000
    W = a * (1 - a) / c
    E = a - (1 - c / a) * W
    M = c / (2 * a) * (W**2 - F(1, n))
    gap = a * M**2 / (M + a) - E
    assert W == F(25, 26) and E == F(1, 26)
    assert gap == F(1262963278561, 2252236818000000)
    assert gap > F(56, 100000) > F(55, 100000)
    assert F(55, 100000)**2 > c**3 / n
    print("Boundary n =", n, "gap before orientation cost =", gap)


def verify(edges, sizes, masses):
    # Test the local inequality (2) on a good S, without assuming a failing b.
    # For these tests n=|S|, and delta is the largest actual forbidden mass.
    n = len(sizes)
    S = tuple(range(n))
    a = F(1, 2)
    V = [range(r) for r in sizes]
    mu = [[F(w, sum(row)) for w in row] for row in masses]
    def hit(i, x, j, y):
        return ((i,x,j,y) if i < j else (j,y,i,x)) in edges
    def allowed(conf):
        return all(not hit(i, conf[i], j, conf[j]) for i,j in combinations(conf,2))
    def sub(T, i):
        return tuple(j for j in T if j != i)
    Z, law = {}, {}
    for k in range(n+1):
        for T in combinations(S,k):
            dist = []
            for vals in product(*(V[i] for i in T)):
                conf = dict(zip(T, vals))
                if not allowed(conf):
                    continue
                p = F(1)
                for i,x in conf.items():
                    p *= mu[i][x]
                dist.append((conf,p))
            Z[T] = sum(p for _,p in dist)
            if any(Z[T] < a * Z[sub(T,i)] for i in T):
                return 0
            law[T] = [(conf,p/Z[T]) for conf,p in dist]
    w = [a * Z[sub(S,i)] / Z[S] for i in S]
    degree = {(i,x,j):sum((mu[j][y] for y in V[j] if hit(i,x,j,y)),F(0))
              for i in S for x in V[i] for j in sub(S,i)}
    delta = max(sum(mu[i][x] * degree[i,x,j] for x in V[i])
                for i,j in combinations(S,2))
    def oriented(i,x,j,y):
        return hit(i,x,j,y) and (degree[i,x,j],i) < (degree[j,y,i],j)
    M = sum(w[i]*w[j]*delta for i,j in combinations(S,2))/(n*a)
    A = B = Q = err = loss = F(0)
    for i in S:
        T = sub(S,i)
        Ri = Z[S]/Z[T]
        ei = Ri - 1 + (n-1)*delta/a
        loss += w[i]*ei/n
        overlap = F(0)
        blocked_count = F(0)
        for x in V[i]:
            h = m = F(0)
            for conf,p in law[T]:
                count = sum(hit(i,x,j,y) for j,y in conf.items())
                h += p * (count == 0)
                m += p * sum(w[j] for j,y in conf.items() if oriented(i,x,j,y))
                overlap += mu[i][x]*p*max(count-1,0)
                blocked_count += mu[i][x]*p*count
            f = min(m,1-h)
            mass = w[i]*mu[i][x]/n
            A += mass*f
            B += mass*f*(1-h)
            Q += mass*h
            for j in T:
                old = sum(p for conf,p in law[sub(T,j)]
                          if any(hit(i,x,k,v) for k,v in conf.items()))
                assert a*(1-h) <= degree[i,x,j]+old
                for y in V[j]:
                    if oriented(i,x,j,y):
                        err += mass*w[j]*mu[j][y]*degree[i,x,j]/a
        assert ei == (n-1)*delta/a - blocked_count + overlap
    assert err**2 <= (F(n-1,2)/a)**2 * delta**3
    assert 0 <= A <= M and Q == a
    assert M-A+a*B <= loss+err
    assert A*A <= B*(A+Q)
    assert a*M*M/(M+a) <= loss+err
    return 1


if __name__ == "__main__":
    constants()
    pairs = [(i,x,j,y) for i,j in combinations(range(3),2)
             for x,y in product(range(2),repeat=2)]
    total = 0
    for masses in ([[1,1]]*3, [[1,2],[3,2],[1,3]]):
        good = 0
        for mask in range(1 << len(pairs)):
            edges = {e for k,e in enumerate(pairs) if mask >> k & 1}
            good += verify(edges, [2]*3, masses)
        total += good
        assert 0 < good < 4096
        print("3 parts of size 2, weights", masses, "good sets checked", good, "/ 4096")
    assert total == 622
    print("Local checks at actual maximum pair mass:", total)
    print("Exact local checks passed. These tests do not prove the theorem.")
