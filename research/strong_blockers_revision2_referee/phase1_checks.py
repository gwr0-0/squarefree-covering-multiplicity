#!/usr/bin/env python3
"""Independent phase-1 finite checks, using only the reviewer's own code.

Not imported from, and does not execute, any author program. All exact arithmetic
uses fractions.Fraction. Finite checks are sanity checks only; they do not replace
the general proof.
"""
from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations, product
import hashlib
import json
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent / "phase1_checks.json"


class QSqrt:
    """Element a + b*sqrt(D) of Q(sqrt(D)), represented exactly."""
    __slots__ = ("a", "b", "D")

    def __init__(self, a, b=0, D=0):
        self.a = F(a)
        self.b = F(b)
        self.D = F(D)

    @classmethod
    def rational(cls, x):
        return cls(x, 0, 0)

    def _same_D(self, other):
        if not isinstance(other, QSqrt):
            other = QSqrt(other, 0, self.D)
        if self.D != other.D:
            raise ValueError("different quadratic fields")
        return other

    def __add__(self, other):
        other = self._same_D(other)
        return QSqrt(self.a + other.a, self.b + other.b, self.D)

    __radd__ = __add__

    def __neg__(self):
        return QSqrt(-self.a, -self.b, self.D)

    def __sub__(self, other):
        return self + (-self._same_D(other))

    def __rsub__(self, other):
        return self._same_D(other) - self

    def __mul__(self, other):
        other = self._same_D(other)
        return QSqrt(
            self.a * other.a + self.b * other.b * self.D,
            self.a * other.b + self.b * other.a,
            self.D,
        )

    __rmul__ = __mul__

    def inverse(self):
        den = self.a * self.a - self.b * self.b * self.D
        if den == 0:
            raise ZeroDivisionError
        return QSqrt(self.a / den, -self.b / den, self.D)

    def __truediv__(self, other):
        other = self._same_D(other)
        return self * other.inverse()

    def __rtruediv__(self, other):
        return self._same_D(other) / self

    def __pow__(self, k):
        if k < 0:
            return self.inverse() ** (-k)
        ans = QSqrt(1, 0, self.D)
        base = self
        while k:
            if k & 1:
                ans = ans * base
            base = base * base
            k >>= 1
        return ans

    def __eq__(self, other):
        other = self._same_D(other)
        return self.a == other.a and self.b == other.b

    def __float__(self):
        return float(self.a) + float(self.b) * math.sqrt(float(self.D))

    def __str__(self):
        return f"({self.a}+{self.b}sqrt({self.D}))"


def hval(c):
    # ds = sqrt(1-2c), h=(1+ds)/2, exact in Q(sqrt(1-2c)).
    D = 1 - 2 * c
    return (QSqrt(1, 1, D)) / 2


def subset_balanced_value(w, h):
    """Exact normalized avoidance Z/h^n from the displayed subset formula."""
    n = len(w)
    q = h * h
    total = QSqrt(0, 0, h.D)
    for mask in range(1 << n):
        A = [i for i in range(n) if mask >> i & 1]
        term = QSqrt(1, 0, h.D)
        for i in A:
            term *= QSqrt(sum((w[j][i] for j in A), F(0)), 0, h.D) / q
        total += term
    return total


def exact_balanced_avoidance(w, h):
    # Direct independent-choice expansion over category {O} union {L_j}.
    # This uses no subset rewriting.
    n = len(w)
    probs = []
    for i in range(n):
        # ordinary plus targets j; target i is never used
        row = [("O", i, h)]
        for j in range(n):
            if j != i:
                row.append(("L", j, w[j][i] / h))
        probs.append(row)
    total = QSqrt(0, 0, h.D)
    for choice in product(*probs):
        ok = True
        for i in range(n):
            if choice[i][0] == "L":
                tgt = choice[i][1]
                if choice[tgt][0] != "L":
                    ok = False
                    break
        if ok:
            term = QSqrt(1, 0, h.D)
            for _, _, p in choice:
                term *= p
            total += term
    return total


def check_balanced_instances():
    c = F(1, 4)
    out = []
    for n in range(2, 7):
        h = hval(c * F(n - 1, n))
        # symmetric saturated balanced matrix: each unordered pair split 1/2,1/2
        w = [[F(0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                w[i][j] = c / (2 * n)
                w[j][i] = c / (2 * n)
        b = h * (1 - h)
        row = [sum(w[i], F(0)) for i in range(n)]
        col = [sum((w[i][j] for i in range(n)), F(0)) for j in range(n)]
        assert all(x == b for x in row + col)
        tag = subset_balanced_value(w, h)
        direct = exact_balanced_avoidance(w, h)
        assert tag * h ** n == direct
        val = float(tag)
        assert 1 - 1e-10 <= val <= n + 1 + 1e-10
        out.append({"n": n, "h": str(h), "Z_over_h_n": str(tag), "float": val})
    # Asymmetric saturated n=6: cyclic allocation of each pair.
    n = 6
    c = F(1, 5)
    h = hval(c * F(n - 1, n))
    w = [[F(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            # deterministic, genuinely asymmetric split
            a = F((i + 2 * j) % 5, 10) * c / n
            w[i][j] = a
            w[j][i] = c / n - a
    # This matrix need not be balanced; only tag identity is being checked.
    tag = subset_balanced_value(w, h)
    direct = exact_balanced_avoidance(w, h)
    assert tag * h ** n == direct
    out.append({"n": n, "asymmetric_tag_identity": True, "Z_over_h_n": str(tag)})
    return out


def check_circular_balanced():
    # Paper's odd-n circular construction.
    out = []
    for n in (3, 5, 7):
        c = F(1, 4)
        h = hval(c * F(n - 1, n))
        b = h * (1 - h)
        w = [[F(0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for d in range(1, (n + 1) // 2):
                w[i][(i + d) % n] = c / n
        assert all(w[i][j] + w[j][i] == c / n for i in range(n) for j in range(n) if i != j)
        assert all(sum(w[i], F(0)) == b for i in range(n))
        assert all(sum((w[i][j] for i in range(n)), F(0)) == b for j in range(n))
        out.append(n)
    return out


def check_flow_lemma_small():
    """Exhaust small n=4 integer matrices with pair sum 2.

    Scaling pair masses by 2 keeps target b_n integer. Brute-force a balanced
    output and compare minimum L1 with the lemma's guaranteed bound.
    """
    n = 4
    pair_sum = 2
    b = F(pair_sum * (n - 1), 2)  # row b_n for pair sum=c/n=2: (n-1)*pair_sum/2
    assert b == F(3)
    pairs = list(combinations(range(n), 2))
    balanced = []
    for direction in product(range(pair_sum + 1), repeat=len(pairs)):
        w = [[0 for _ in range(n)] for _ in range(n)]
        for (i, j), x in zip(pairs, direction):
            w[i][j] = x
            w[j][i] = pair_sum - x
        if all(sum(w[i]) == b for i in range(n)):
            balanced.append(tuple(tuple(row) for row in w))
    assert balanced
    violations = []
    tested = 0
    for direction in product(range(pair_sum + 1), repeat=len(pairs)):
        w = [[0 for _ in range(n)] for _ in range(n)]
        for (i, j), x in zip(pairs, direction):
            w[i][j] = x
            w[j][i] = pair_sum - x
        D = [sum(row) for row in w]
        orig_l1 = sum(abs(x - b) for x in D)
        bound = 2 * orig_l1
        best = min(sum(abs(w[i][j] - u[i][j]) for i in range(n) for j in range(n)) for u in balanced)
        tested += 1
        if best > bound:
            violations.append((w, best, bound))
    assert not violations
    return {"tested": tested, "balanced_count": len(balanced), "violations": 0}


def check_kl_inequality():
    """Floating-point guard for the specific Bernoulli reverse-KL estimate.

    The inputs are exact rationals; the comparison is transcendental, so the
    numerical margin is checked with a small tolerance.
    """
    checked = 0
    worst = F(0)
    # q is Q_i, eps=delta*t_i; p=q(1-eps), with t_i <= q? Actually 1-Q >= t.
    for q_num in range(1, 20):
        q = F(q_num, 20)
        # t in (0,1-q], epsilon=delta*t, delta=b/2 <=1/8; use several deltas.
        for t_num in range(1, 21):
            t = F(t_num, 20)
            if t > 1 - q:
                continue
            for delta in (F(1, 4), F(1, 8), F(1, 16)):
                eps = delta * t
                p = q * (1 - eps)
                # compute with natural logs as high-precision floats, then compare
                def klf(a, z):
                    if a == 0:
                        return -math.log(float(1-z)) if z < 1 else 0.0
                    if a == 1:
                        return math.log(float(a/z)) if z > 0 else 0.0
                    return float(a)*math.log(float(a/z)) + float(1-a)*math.log(float((1-a)/(1-z)))
                lhs = klf(p, q)
                rhs1 = float(eps * eps * q / (1 - q))
                rhs2 = float(delta * delta * t)
                if lhs > rhs1 + 2e-12 or rhs1 > rhs2 + 2e-12:
                    raise AssertionError((q, t, delta, lhs, rhs1, rhs2))
                worst = max(worst, lhs - rhs1)
                checked += 1
    return {"checked": checked, "violations": 0, "max_lhs_minus_rhs1": float(worst)}


def check_numeric_identities():
    out = []
    for c in (F(0), F(1, 10), F(1, 8), F(1, 4), F(3, 8), F(1, 2)):
        h = hval(c)
        b = h * (1 - h)
        assert b == c / 2
        out.append([str(c), str(h)])
    return "checked symbolic h(1-h)=c/2 on a finite rational grid"


def check_reverse_exposure_small():
    """Exhaust n=2, Bernoulli parts, K=2 for Lemma 8.

    Directed cross-part arrow systems can contain arrows in both directions.
    The terminal values are fixed; the possible earlier values are enumerated.
    """
    n = 2
    vals = (0, 1)
    # Each ordered cross-part edge is a boolean.  There are 8 possible edges.
    positions = [2 * i + a for i in range(n) for a in vals]
    edges = [(u, v) for u in positions for v in positions
             if u // 2 != v // 2]
    us = [F(k, 4) for k in range(5)]
    checked = 0
    violations = 0
    # Count event memberships separately for each fixed case.
    for bits in range(1 << len(edges)):
        arrows = {edges[e] for e in range(len(edges)) if bits >> e & 1}
        for kappa in product((1, 2), repeat=n):
            counts = [[0] * 25 for _ in range(1)]
            total = 0
            for terminals in product(vals, repeat=n):
                earlier_count = [kappa[i] - 1 for i in range(n)]
                draws = list(product(*[vals for i in range(n)
                                       for _ in range(earlier_count[i])])) \
                    if sum(earlier_count) else [()]
                for earlier in draws:
                    total += 1
                    at = 0
                    pre = []
                    for i in range(n):
                        cnt = earlier_count[i]
                        pre.append(tuple(earlier[at:at + cnt]) + (terminals[i],))
                        at += cnt
                    masses = []
                    for i in range(n):
                        union = set()
                        for j in range(n):
                            if j != i:
                                for a in pre[j]:
                                    for b in vals:
                                        if (2 * j + a, 2 * i + b) in arrows:
                                            union.add(b)
                        masses.append(F(len(union), 2))
                    exposed = set(2 * i + terminals[i] for i in range(n))
                    pending = [2 * j + a for j in range(n) for a in pre[j][:-1]]
                    changed = True
                    while changed:
                        changed = False
                        new = []
                        for z in pending:
                            if any((q, z) in arrows for q in exposed):
                                exposed.add(z)
                                changed = True
                            else:
                                new.append(z)
                        pending = new
                    if pending:
                        continue
                    for iu, u1 in enumerate(us):
                        for iv, u2 in enumerate(us):
                            if masses[0] <= u1 and masses[1] <= u2:
                                counts[0][5 * iu + iv] += 1
            for iu, u1 in enumerate(us):
                for iv, u2 in enumerate(us):
                    lhs = F(counts[0][5 * iu + iv], total)
                    rhs = (u1 ** earlier_count[0]) * (u2 ** earlier_count[1])
                    checked += 1
                    if lhs > rhs:
                        violations += 1
                        raise AssertionError((bits, kappa, u1, u2, lhs, rhs))
    return {"arrow_systems": 1 << len(edges), "checks": checked, "violations": violations}


def main():
    report = {
        "balanced_instances": check_balanced_instances(),
        "circular_odd_n": check_circular_balanced(),
        "flow_lemma_n4": check_flow_lemma_small(),
        "kl_grid": check_kl_inequality(),
        "numeric_identities": check_numeric_identities(),
        "reverse_exposure_small": check_reverse_exposure_small(),
    }
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))
    print("phase1 independent finite checks: PASS")


if __name__ == "__main__":
    main()
