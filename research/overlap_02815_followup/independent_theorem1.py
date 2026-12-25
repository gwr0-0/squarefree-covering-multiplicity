#!/usr/bin/env python3
"""Independent exact arithmetic audit for PROOF.md sections 3--5.

No author module is imported.  All decision inequalities use Fraction.
The script verifies:
  * (3) on 0 <= X <= 1/2 for the stated B=2 parameters;
  * (6) on 0 <= X <= 1/2 via an exact quadratic minorant;
  * the sharp scalar equality example for (5) where p <= a.
"""
from fractions import Fraction as F

C = F(563, 2000)
B = F(2)
T = F(1)
M = F(84, 1000)
A0 = 1 - B * C
SLOPE_A = 2 * B * C
K0 = F(37345, 100000)
K1 = F(565, 1000)
K2 = F(-4, 10)


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def sub(p, q):
    return add(p, [-x for x in q])


def mul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def scale(p, s):
    return trim([s * x for x in p])


def value(p, x):
    ans = F(0)
    for c in reversed(p):
        ans = ans * x + c
    return ans


def positive_by_bernstein(p, left, right):
    """Exact power-to-Bernstein conversion on [left,right].

    Returns unnormalised Bernstein coefficients C(n,j)b_j; positivity is
    equivalent because C(n,j)>0.
    """
    from math import comb
    n = len(p) - 1
    out = []
    for l in range(n + 1):
        s = F(0)
        for i in range(n + 1):
            for j in range(min(i, l) + 1):
                s += (p[i] * comb(i, j) * left ** (i - j) *
                      (right - left) ** j * comb(n - j, l - j))
        out.append(s)
    return out


# a(X)=A0+SLOPE_A X and K(X)=K0+K1 X+K2 X^2
K = [K0, K1, K2]
A = [A0, SLOPE_A]
# k + M(1+a/2)
H = add(K, add([M], scale(A, M / 2)))
# D3(X)=2*a*M*(3+M) - H^2 = RHS-LHS of (3)
D3 = sub(scale(A, 2 * M * (3 + M)), mul(H, H))

# For B=2,T=1,w0=C: y=B^2 C/2=2C.
# P(X)=(1-M)K - 2C(1-X)[(2-K)K+3 C X]
cur = add(scale(K, 2), scale(mul(K, K), -1))
cur = add(cur, [F(0), 3 * C])  # +3 C X
P6 = sub(scale(K, 1 - M), scale(mul([F(1), F(-1)], cur), 2 * C))

print('A(X) =', A)
print('K(X) =', K)
print('(3) RHS-LHS coefficients =', D3)
print('(6) P coefficients =', P6)

# Exact positivity certificates.
assert A[0] == F(437, 1000) and value(A, F(1, 2)) == 1
assert K0 > 0 and K0 + K1 / 2 + K2 / 4 > 0
assert K0 < 1 and value(K, F(1, 2)) < 1
assert K1 + 2 * K2 * F(1, 2) > 0  # K' > 0 on [0,1/2], so max is at 1/2
# D3 has positive first four coefficients except the last negative.
# For 0<=X<=1/2, X^4 <= X^3/2.
D3_lower = [D3[0], D3[1], D3[2], D3[3] + D3[4] / 2]
assert all(x > 0 for x in D3_lower), D3_lower
assert value(D3, F(1, 2)) > 0

# Quartic lower-bound check of P: drop positive p4, majorise negative
# p3 X^3, p5 X^5 by p3 X^2/2, p5 X^2/8.
assert P6[4] > 0 and P6[3] < 0 and P6[5] < 0
V = P6[2] + P6[3] / 2 + P6[5] / 8
assert V > 0 and 4 * P6[0] * V - P6[1] ** 2 > 0
disc = 4 * P6[0] * V - P6[1] ** 2
print('quadratic minorant V =', V)
print('discriminant 4p0V-p1^2 =', disc)

# Independent Newton/Bernstein check of both original polynomials on
# [0,1/128] and [1/128,1/2].
for name, poly in [('D3', D3), ('P6', P6)]:
    for l, r in [(F(0), F(1, 128)), (F(1, 128), F(1, 2))]:
        bc = positive_by_bernstein(trim(poly), l, r)
        assert min(bc) > 0, (name, l, r, min(bc))
        print(name, 'Bernstein interval', l, r, 'all > 0')

# Explicit equality in the scalar lemma (5), when the admissibility
# condition p <= a is met.  k=2/5, a=1 gives p=4/15 <= 1.
k = F(2, 5)
a = F(1)
p = 2 * k / 3
d = e = k / 3
u = v = rho = 1 - k / 3
t = s = p / a
assert 0 < t <= 1 and rho == min(u, v)
assert a * t == p and p == (1 - u) + d and p == (1 - v) + e
assert 0 < k < 1 and a == 1
M_example = F(1, 10)
assert (k + M_example * (1 + a / 2)) ** 2 <= 2 * a * M_example * (3 + M_example)
lhs = F(1, 2) * ((v + rho) * 1 + (u + rho) * 1)
rhs = 2 - k + 3 * d * e / k
assert lhs == rhs
print('scalar equality: k=2/5,a=1,d=e=k/3,u=v=rho=1-k/3,at=as=p; LHS=RHS=', lhs)
print('INDEPENDENT THEOREM-1 ARITHMETIC PASS')
