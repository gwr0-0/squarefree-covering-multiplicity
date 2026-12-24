"""Exact rational evaluation of U_10^{(4)} at the best n=10 schedule."""
from fractions import Fraction as F

q = [F(x) for x in (3, 7, 9, 13, 15, 19, 25, 27, 33, 37)]
k = [0, 0, 0, 1, 1, 1, 2, 2, 2, 3]
n = len(q)
c = [q[i] / (q[i] - 4 * (2 ** k[i] - 1)) for i in range(n)]
d = [1 - 1 / c[i] for i in range(n)]

P = [F(0)] * (n + 1)
P[0] = F(1)
terms = []
for j in range(n):
    t = F(0)
    for m in range(n + 1):
        if P[m]:
            a = F(4) * (F(2) ** m - 1) / q[j]
            if a - d[j] > 0:
                t += c[j] * P[m] * (a - d[j])
    terms.append(t)
    p = c[j] / q[j]
    Q = [F(0)] * (n + 1)
    for m in range(n + 1):
        if P[m]:
            Q[m] += P[m] * (1 - p)
            if m + 1 <= n:
                Q[m + 1] += P[m] * p
    P = Q

U = sum(terms, F(0))
print("c =", c)
print("terms =", [float(x) for x in terms])
print("U_10 exact =", U, " float =", float(U), " U_10 < 1 :", U < 1)
print("1 - U_10 =", float(1 - U))
