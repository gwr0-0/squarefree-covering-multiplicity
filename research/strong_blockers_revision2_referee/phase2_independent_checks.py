#!/usr/bin/env python3
"""Second-stage reviewer checks. No author code is imported or executed here."""
from __future__ import annotations

from fractions import Fraction as F
from itertools import product
import json
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent / "phase2_independent_checks.json"


def reverse_weighted():
    """Exhaust n=2, two-value, strongly nonuniform spaces, K=3.

    There are 8 possible directed cross-part arrows, hence 256 arrow systems.
    Earlier draws are enumerated exactly; terminal values are fixed.
    """
    n, K = 2, 3
    probs = [F(1, 5), F(4, 5)]
    nodes = [(i, x) for i in range(n) for x in range(2)]
    edges = [(u, v) for u in nodes for v in nodes if u[0] != v[0]]
    thresholds = [F(k, 10) for k in range(11)]
    checks = violations = events = 0
    wrong_checks = wrong_violations = 0
    for bits in range(1 << len(edges)):
        arrows = {edges[e] for e in range(len(edges)) if bits >> e & 1}

        def hit(u, v):
            return (u, v) in arrows

        for kappa in product(range(1, K + 1), repeat=n):
            counts = [kappa[0] - 1, kappa[1] - 1]
            for y1, y2 in product(range(2), repeat=2):
                terms = []
                for earlier in product(range(2), repeat=sum(counts)):
                    pre1 = tuple(earlier[:counts[0]]) + (y1,)
                    pre2 = tuple(earlier[counts[0]:]) + (y2,)
                    pre = [pre1, pre2]
                    mass = F(1)
                    for i in range(n):
                        for a in pre[i][:-1]:
                            mass *= probs[a]
                    events += 1
                    unions = []
                    for i in range(n):
                        u = set()
                        for j in range(n):
                            if j == i:
                                continue
                            for a in pre[j]:
                                for b in range(2):
                                    if hit((j, a), (i, b)):
                                        u.add(b)
                        unions.append(sum((probs[b] for b in u), F(0)))
                    exposed = [(0, y1), (1, y2)]
                    pending = [(0, a) for a in pre1[:-1]] + [(1, a) for a in pre2[:-1]]
                    changed = True
                    while changed:
                        changed = False
                        new = []
                        for z in pending:
                            if any(hit(q, z) for q in exposed):
                                exposed.append(z)
                                changed = True
                            else:
                                new.append(z)
                        pending = new
                    terms.append(((unions[0], unions[1]), not pending, mass))
                for u1 in thresholds:
                    for u2 in thresholds:
                        lhs = sum((m for (m0, m1), ok, m in terms
                                   if ok and m0 <= u1 and m1 <= u2), F(0))
                        rhs = (u1 ** counts[0]) * (u2 ** counts[1])
                        wrong_rhs = (u1 ** (counts[0] + 1)) * (u2 ** (counts[1] + 1))
                        wrong_checks += 1
                        if lhs > wrong_rhs:
                            wrong_violations += 1
                        checks += 1
                        if lhs > rhs:
                            violations += 1
                            raise AssertionError((bits, kappa, (y1, y2), u1, u2, lhs, rhs))
    # Mutation negative control: compare the exact event mass against the
    # deliberately wrong bound with one extra factor u_i in every part.  This
    # is not merely a numeric assertion: the counterfactual inequality is
    # evaluated on every enumerated event case.
    assert wrong_violations > 0
    return {"arrow_systems": 256, "checks": checks, "events": events,
            "violations": violations,
            "negative_control": {
                "mutation": "replace each u_i^(kappa_i-1) by u_i^(kappa_i-1+1)",
                "checks": wrong_checks,
                "counterexamples_to_wrong_bound": wrong_violations,
                "violation_detected": True}}


def kl(a, b):
    if a == 0:
        return -math.log(float(1 - b)) if b < 1 else 0.0
    if a == 1:
        return math.log(float(a / b)) if b > 0 else float("inf")
    return float(a) * math.log(float(a / b)) + float(1 - a) * math.log(float((1 - a) / (1 - b)))


def change_of_measure():
    """Exact test of the Section 7.3 construction with nonuniform, partially
    forbidden rectangles and a fixed rational special-label mass.

    c=19/200, s=9/10, h=19/20, b=19/200.  Each part has one ordinary atom
    (ordinary or vacancy is the whole outer sampling); there are two label
    categories per part.  Logs are evaluated only after exact enumeration.
    """
    c, s, h, b = F(19, 200), F(9, 10), F(19, 20), F(19, 400)
    assert 2 * h - 1 == s and h * (1 - h) == b == c / 2
    g = [F(19, 20), F(23, 25), F(9, 10)]
    a = [F(18, 20), F(22, 25), F(17, 20)]
    ell = [[F(0) for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if i != j:
                ell[i][j] = (1 - a[i]) / 2
    theta = F(1, 10)
    P = [[F(0) for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if i != j:
                P[i][j] = theta * a[i] * ell[j][i]
                assert P[i][j] <= a[i] * ell[j][i]
                assert P[i][j] <= c / 3  # in this synthetic post-deletion matrix
    assert all(sum((P[j][i] / g[j] for j in range(3) if j != i), F(0)) <= 1 - g[i] for i in range(3))
    t = [max(g[i] - a[i], F(0)) for i in range(3)]
    assert all(x > 0 for x in t)
    delta = b / 2
    v = [1 - delta * t[i] for i in range(3)]
    G = [max(a[i], g[i] + delta * sum((t[j] * P[j][i] / g[j]
                                       for j in range(3) if j != i), F(0))) for i in range(3)]
    assert all(g[i] <= G[i] <= 1 for i in range(3))
    zeta = [1 - v[i] * a[i] / G[i] for i in range(3)]
    assert all(0 <= zeta[i] <= 1 for i in range(3))
    assert all((zeta[i] > 0) == (G[i] > a[i]) for i in range(3))
    patterns = []
    for bits in product((0, 1), repeat=3):  # 0 ordinary, 1 vacancy
        prob = F(1)
        for i in range(3):
            prob *= (v[i] * a[i] / G[i]) if bits[i] == 0 else zeta[i]
        T = []
        for i in range(3):
            loss = F(0)
            for j in range(3):
                if j != i and bits[j] == 0:
                    loss += P[j][i] / a[j]
            T.append(1 - a[i] - loss)
        assert min(T) >= 0
        patterns.append((prob, bits, tuple(T)))
    omega = F(1, 2)
    Zomega = F(0)
    ET = [F(0)] * 3
    ET2 = [F(0)] * 3
    for prob, bits, T in patterns:
        term = F(1)
        for i in range(3):
            term *= a[i] if bits[i] == 0 else (T[i] + omega)
            ET[i] += prob * T[i]
            ET2[i] += prob * T[i] * T[i]
        Zomega += term
    # Direct special-label expansion in Z*([n]\S); recompute T on active parts.
    expansion = F(0)
    for S_bits in product((0, 1), repeat=3):
        active = [i for i in range(3) if not S_bits[i]]
        Zrem = F(1) if not active else F(0)
        if active:
            for ablits in product((0, 1), repeat=len(active)):
                prob = F(1)
                for pos, i in enumerate(active):
                    prob *= (v[i] * a[i] / G[i]) if ablits[pos] == 0 else zeta[i]
                term = F(1)
                for pos, i in enumerate(active):
                    if ablits[pos] == 0:
                        term *= a[i]
                    else:
                        loss = F(0)
                        for qpos, j in enumerate(active):
                            if j != i and ablits[qpos] == 0:
                                loss += P[j][i] / a[j]
                        term *= 1 - a[i] - loss
                Zrem += term
        expansion += (omega ** sum(S_bits)) * Zrem
    assert expansion == Zomega, (expansion, Zomega)
    wfloat = float(omega)
    Elog = []
    for i in range(3):
        val = F(0)
        for prob, bits, T in patterns:
            val += prob * T[i]
        # E log is transcendental; enumerate exact probabilities then float.
        Elog.append(sum(float(prob) * math.log(float(T[i]) + wfloat)
                        for prob, bits, T in patterns))
    lower = 0.0
    for i in range(3):
        lower += float(v[i] * a[i] / G[i]) * math.log(float(G[i] / v[i]))
        if zeta[i] > 0:
            lower += float(zeta[i]) * (Elog[i] - math.log(float(zeta[i])))
    assert lower <= math.log(float(Zomega)) + 1e-12
    q = a[0] / G[0]
    kl_val = kl(v[0] * q, q)
    kl_bound = float(delta * delta * t[0] * t[0] * q / (1 - q))
    assert kl_val <= kl_bound + 1e-12
    var_ok = all(ET2[i] - ET[i] * ET[i] <= c / (3 * s) for i in range(3))
    assert var_ok
    assert all(delta * delta * (t[i] ** 2) * (a[i] / G[i]) / (1 - a[i] / G[i]) <= delta * delta * t[i]
               for i in range(3))
    return {"c": str(c), "zeta": [str(x) for x in zeta], "G": [str(x) for x in G],
            "patterns": 8, "jensen_lower": lower, "log_Zomega": math.log(float(Zomega)),
            "exp_Zomega": str(Zomega), "jensen_ok": True, "kl_ok": True,
            "variance_ok": var_ok, "special_expansion_equals_Zomega": True}


def main():
    report = {"reverse_nonuniform": reverse_weighted(),
              "change_of_measure_section_7_3": change_of_measure()}
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))
    print("phase2 independent finite checks: PASS")


if __name__ == "__main__":
    main()
