"""Exact checks for the revision. Python 3.11+, standard library, no -O."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial

if not __debug__:
    raise SystemExit("Enable assertions.")


def upper_exp(x):
    assert 0 < x < 2
    return (sum(x**j / factorial(j) for j in range(24))
            + x**24 / factorial(24) / (1-x/25))


def constants():
    x = Q(1,1000)
    assert 1 + x + x**2/2 > Q("1.001")
    assert Q("1.05") * upper_exp(x) < Q("1.051051")
    assert upper_exp(Q("1.051051")) < Q("2.861")
    assert Q("1.05") / (1-x) < Q("1.052")
    assert upper_exp(Q("1.052")) < 3
    loss = Q(18,10**6) + Q(1,10**5) + Q(1,10**5)
    assert Q(".003")+loss == Q(".003038") < Q(".0031")
    print("Exact exponential bounds and all three errors passed.")


def restore():
    # K consists of two binary coordinates of unit atom masses.
    # Exclude (1,1), so the two extension ratios in K are 3/2.
    # At the new position, each zero blocks mass t, with half in common.
    K = [(x,y) for x,y in product(range(2),repeat=2) if x*y == 0]
    t, eps = Q(1,10**6), Q("0.0031")
    q = 48 + Q(11,10)*t
    masses = [t/2,t/2,t/2,q-3*t/2]
    a, aw = q, Q(3,2)
    U = 2*t/aw
    assert U <= q-a+eps and q-U <= 48
    assert t*U <= Q("0.0000021")
    rows = []
    for x,y in K:
        sets = [{0,1} if not x else set(), {1,2} if not y else set()]
        union = set.union(*sets)
        A = sum(m for c,m in enumerate(masses) if c not in union)
        Y = sum(sum(masses[c] for c in s) for s in sets)
        O = Y - (q-A)
        assert O >= 0
        rows.append((A,Y,O))
    R,EY,EO = (sum(col)/len(K) for col in zip(*rows))
    e = R-a+eps
    assert R < a and 0 < EO and U-EY+EO <= e
    plus = sum(max(Q(0),Y-U) for A,Y,O in rows) / len(K)
    assert 0 < plus < Q(".003")
    worst = Q(0)
    for mask in product([0,1],repeat=len(K)):
        lhs = sum(row[0]*v for row,v in zip(rows,mask)) / len(K)
        prob = Q(sum(mask),len(K))
        assert lhs <= (q-U)*prob+plus+(U-EY)+EO <= 48*prob+Q(".003")+e
        worst = max(worst,lhs-48*prob)
    assert worst == Q(1,15000000)
    print("Lemma 3 local assumptions, 8 events, R_i < a_i, max excess over 48 P(D):",worst)


def appendix():
    # Good counting-measure system with three distinct pairs of forbidden
    # endpoints, so that the left side of Lemma 4 is strictly positive.
    G = (0,1,2)
    values = range(10)
    a, t = Q("9.795"), Q(1)
    assert 2*t/a <= 10-a  # epsilon = 0
    # In part i the endpoint reserved for j is the value j.
    def avoid(x):
        return all((x[i],x[j]) != (j,i) for i,j in combinations(x,2))
    def good_rows(T):
        assignments = (dict(zip(T,row)) for row in product(values,repeat=len(T)))
        return [x for x in assignments if avoid(x)]
    rows = {T:good_rows(T) for n in range(4) for T in combinations(G,n)}
    for T in rows:
        for i in T:
            U = tuple(j for j in T if i != j)
            assert Q(len(rows[T]),len(rows[U])) >= a
    h, R = {}, {}
    for i in G:
        K = tuple(j for j in G if j != i)
        R[i] = Q(len(rows[G]),len(rows[K]))
        for c in values:
            h[i,c] = Q(sum(avoid(x | {i:c}) for x in rows[K]),len(rows[K]))
        assert sum(h[i,c] for c in values) == R[i]
    W = 3*t/a
    E = sum(t*(R[i]-a)/a for i in G)
    F = E/a
    Qtotal = sum(t*R[i]/a for i in G)
    H0 = (W**2-3*(t/a)**2-E)/2-E
    assert H0 > 0
    C, kappa = 10, 1/a  # q_i=10, integral of g_ij equals 1/a
    # t=1 so sqrt(t)=1. Every orientation is a tie.
    for bits in product([0,1],repeat=3):
        L = {(i,j) if bit else (j,i) for (i,j),bit in zip(combinations(G,2),bits)}
        A = len(L)*t/a**2
        B = sum(t*(1-h[i,j])/a**2 for i,j in L)
        Aprime = sum(t/a*min(1/a,1-h[i,j]) for i,j in L)
        assert Aprime >= A-E >= H0
        assert B <= kappa*W**2/2 + C*F + E
        assert H0**2/(H0+Qtotal) <= Aprime**2/(Aprime+Qtotal) <= B
    print("Lemma 4, 8 tie choices, positive H0:", H0)
    # Asymmetric rectangular incidence functions, including ties.
    for mask in range(1<<6):
        left, right = [Q(1,3),Q(2,3)], [Q(3,4),Q(1,5),Q(1,20)]
        edges = [(i,j) for i,j in product(range(2),range(3)) if mask & (1<<(3*i+j))]
        g = [sum(right[j] for u,j in edges if u==i) for i in range(2)]
        f = [sum(left[i] for i,v in edges if v==j) for j in range(3)]
        area = sum(left[i]*right[j] for i,j in edges)
        cost = sum(left[i]*right[j]*min(g[i],f[j]) for i,j in edges)
        assert cost**2 <= area**3
    print("64 asymmetric weighted relations passed.")


if __name__ == "__main__":
    constants()
    restore()
    appendix()
