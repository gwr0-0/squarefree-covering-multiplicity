"""Exact rational evaluation of U_11^{(4)} at the optimal C=4.8 kink schedule."""
from fractions import Fraction as F
from math import prod

# p_i - 4 for p = 7,11,13,17,19,23,29,31,37,41,43
q = [F(x) for x in (3, 7, 9, 13, 15, 19, 25, 27, 33, 37, 39)]
k = [0, 0, 0, 1, 1, 1, 2, 2, 2, 2, 3]
n = len(q)
c = [q[i] / (q[i] - 4 * (2 ** k[i] - 1)) for i in range(n)]
delta = [1 - 1 / c[i] for i in range(n)]

# exact Poisson-binomial DP over K=0..n-1
P = [F(0)] * (n + 1)
P[0] = F(1)
terms = []
for j in range(n):
    term = F(0)
    for m in range(n + 1):
        if P[m] == 0:
            continue
        a = F(4) * (F(2) ** m - 1) / q[j]
        val = a - delta[j]
        if val > 0:
            term += c[j] * P[m] * val
    terms.append(term)
    if j < n - 1:
        p = c[j] / q[j]
        Q = [F(0)] * (n + 1)
        for m in range(n + 1):
            if P[m] == 0:
                continue
            Q[m] += P[m] * (1 - p)
            if m + 1 <= n:
                Q[m + 1] += P[m] * p
        P = Q

U = sum(terms, F(0))
print("c      =", [str(x) for x in c])
print("delta  =", [str(x) for x in delta])
print("terms  =")
for j, t in enumerate(terms):
    print(j, "q=", q[j], "term=", float(t), "exact=", t)
print("U_11 exact fraction numerator digits:", len(str(U.numerator)), "denominator digits:", len(str(U.denominator)))
print("U_11 =", U)
print("U_11 float =", float(U))
print("U_11 > 1 :", U > 1, "  U_11 - 1 =", float(U - 1))
