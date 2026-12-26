#!/usr/bin/env python3
"""Independent finite checks for the first-round audit.

These checks were written only from the statements and derivations in
transversals.tex.  They do not import or read the authors' check programs.
All arithmetic used for the claimed inequalities is exact except for the
explicitly numerical checks of analytic formulas.
"""

from fractions import Fraction as F
from itertools import product
import math
import random


def approx_equal(a, b, tol=1e-12):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def check_analytic_identities():
    cstar = 2 * math.e / (1 + math.e) ** 2
    assert approx_equal(cstar, 0.3932238664829637)
    for j in range(1, 49):
        c = j / 100.0
        s = math.sqrt(1 - 2 * c)
        h = (1 + s) / 2
        t = (1 - h) / h
        assert approx_equal(h * (1 - h), c / 2)
        assert approx_equal(h * t, 1 - h)
        if c < cstar:
            assert math.e * t < 1
            # The formal critical point lies below the allowed interval.
            assert 1 - 1 / (math.e * t) < 0
            assert 0.0 >= -(1 - 0.0) * math.log(1 - 0.0) + 0.0 * math.log(t)
        elif c > cstar:
            assert math.e * t > 1
            assert math.log(t) + 1 / (math.e * t) > 0
            # This is the asserted maximum of f_t.
            xt = 1 - 1 / (math.e * t)
            fxt = -(1 - xt) * math.log(1 - xt) + xt * math.log(t)
            assert approx_equal(fxt, math.log(t) + 1 / (math.e * t))
            claimed = (1 - h) * math.exp(h / (math.e * (1 - h)))
            assert approx_equal(h * math.exp(fxt), claimed)
    print("[NUMERICAL PASS] h/t/c* identities and the two branches of max f_t")


def balanced_circle(n, c):
    """Balanced matrix for odd n, with w_ij=c/n clockwise."""
    w = [[F(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for d in range(1, (n - 1) // 2 + 1):
            j = (i + d) % n
            w[i][j] = c / n
    return w


def check_balanced_rate():
    for n in (3, 5, 7):
        for c in (F(1, 5), F(1, 4)):
            w = balanced_circle(n, c)
            bn = float(c * (n - 1) / (2 * n))
            # Pair sums and both marginals.
            for i in range(n):
                assert sum(w[i]) == c * (n - 1) / (2 * n)
                assert sum(w[j][i] for j in range(n)) == c * (n - 1) / (2 * n)
                for j in range(n):
                    if i == j:
                        assert w[i][j] == 0
                        continue
                    assert w[i][j] + w[j][i] == c / n
            cf = float(c) * (1 - 1 / n)
            hn = (1 + math.sqrt(1 - 2 * cf)) / 2
            assert approx_equal(float(c) * (n - 1) / (2 * n), hn * (1 - hn))
            z = 0.0
            for mask in range(1 << n):
                A = [i for i in range(n) if mask >> i & 1]
                term = 1.0
                for i in A:
                    si = sum(w[j][i] for j in A)
                    term *= float(si) / hn**2
                z += term
                # The displayed AGM upper display, at its sharpest form.
                k = len(A)
                if k:
                    assert sum(sum(w[j][i] for j in A) for i in A) == c * k * (k - 1) / (2 * n)
                    agm = (float(c * (k - 1)) / (2 * n * hn * hn)) ** k
                    assert term <= agm + 1e-12
                    assert agm <= (
                        ((float(c) * (1 - 1 / n) / (2 * hn * hn)) * k / n) ** k
                    ) + 1e-12
            # z is Z_w / h_n^n by (2.1); the stated finite bounds are
            # h_n^n <= Z_w <= (n+1) h_n^n, hence 1 <= z <= n+1.
            assert 1.0 - 1e-10 <= z <= n + 1 + 1e-10
    print("[NUMERICAL PASS] balanced circle construction, subset sums, AGM display, finite bounds")


def random_pair_sum_matrix(n, c, rng):
    w = [[F(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            # A grid of fractions in [0,c/n].
            a = F(rng.randint(0, 8), 8) * c / n
            w[i][j] = a
            w[j][i] = c / n - a
    return w


def balance_by_lemma_construction(w, c):
    """Follow the direct/two-step transfers in the proof of Lemma 12."""
    n = len(w)
    w = [row[:] for row in w]
    bn = c * (n - 1) / (2 * n)
    original_l1 = sum(abs(sum(row) - bn) for row in w)
    initial = sum(sum(abs(x) for x in row) for row in w)
    l1_change = F(0)

    for _iteration in range(100000):
        D = [sum(row) for row in w]
        highs = [i for i in range(n) if D[i] > bn]
        lows = [j for j in range(n) if D[j] < bn]
        if not highs:
            break
        i = highs[0]
        j = lows[0]
        x = min(D[i] - bn, bn - D[j])
        needed = x

        # Direct path.
        y = min(x, w[i][j])
        if y:
            w[i][j] -= y
            w[j][i] += y
            x -= y
            l1_change += 2 * y

        # Two-step paths, each on its own disjoint two unordered pairs.
        for k in range(n):
            if k == i or k == j or x == 0:
                continue
            y = min(x, w[i][k], w[k][j])
            if y:
                w[i][k] -= y
                w[k][i] += y
                w[k][j] -= y
                w[j][k] += y
                x -= y
                l1_change += 4 * y
        if x != 0:
            raise AssertionError(("transfer capacity failed", i, j, needed, x))

    assert all(sum(row) == bn for row in w)
    for i in range(n):
        for j in range(n):
            if i != j:
                assert w[i][j] >= 0
                assert w[i][j] + w[j][i] == c / n
                assert sum(w[t][i] for t in range(n)) == bn
    final_l1 = sum(abs(w[i][j] - copy) for i, row in enumerate(w) for j, copy in enumerate(row))
    # Included to keep the intended comparison explicit.
    _ = initial
    assert final_l1 <= l1_change <= 2 * original_l1
    return original_l1, final_l1


def check_flow_transfer():
    rng = random.Random(20261226)
    cases = 0
    for n in range(3, 9):
        for c in (F(1, 5), F(2, 5), F(1, 2)):
            for _ in range(20):
                w = random_pair_sum_matrix(n, c, rng)
                balance_by_lemma_construction(w, c)
                cases += 1
    print(f"[PASS] Lemma 12 transfer algorithm on {cases} exact rational matrices")


def check_kl_estimate():
    rng = random.Random(2026122602)
    cases = 0
    for _ in range(5000):
        c = rng.uniform(0.001, 0.499)
        b = c / 2
        delta = b / 2
        t = rng.uniform(0, 1)
        q = rng.uniform(0, max(1 - t, 0))
        if t == 0:
            continue
        v = 1 - delta * t
        p = v * q
        if q == 0:
            kl = 0.0
        elif q == 1:
            continue
        else:
            kl = p * math.log(p / q) + (1 - p) * math.log((1 - p) / (1 - q))
        bound = delta * delta * t * t * q / (1 - q)
        assert kl <= bound + 2e-13
        assert bound <= delta * delta * t + 1e-14
        cases += 1
    print(f"[NUMERICAL PASS] Bernoulli relative-entropy bound on {cases} scale tests")


def binom_excess(qs):
    """Exact distribution of sum Binomial(1,q_i), q_i Fractions."""
    dist = [F(1)]
    for q in qs:
        nd = [F(0)] * (len(dist) + 1)
        for k, p in enumerate(dist):
            nd[k] += p * (1 - q)
            nd[k + 1] += p * q
        dist = nd
    excess = sum(max(0, k - 1) * p for k, p in enumerate(dist))
    return sum(qs), excess


def check_one_source_excess():
    rng = random.Random(2026122603)
    cases = 0
    for m in range(1, 8):
        for _ in range(200):
            qs = [F(rng.randint(1, 9), 20) for _ in range(m)]
            I, excess = binom_excess(qs)
            J = I - max(qs)
            if J <= 0:
                continue
            if I <= 2:
                assert J * J / 16 <= excess
            else:
                assert I / 2 <= excess
            cases += 1
    print(f"[PASS] pointwise single-source excess bounds on {cases} exact Bernoulli laws")


def forbidden_union_size(edges, source_values, source_part, target_part, qsize):
    """Number of target values forbidden by a list of source values."""
    out = set()
    for value in source_values:
        out.update(j for j in range(qsize) if edges[source_part][target_part][value][j])
    # parts are indexed 0,1 only in this check
    return len(out)


def condition2_holds(edges, earlier, terminal, qsize):
    # Track positions, not just values: two positions may carry the same value.
    exposed = {(0, 1, terminal[0]), (1, 1, terminal[1])}
    hidden = {(0, 0, earlier[0]), (1, 0, earlier[1])}
    changed = True
    while changed:
        changed = False
        for item in list(hidden):
            i, _position, value = item
            hit = any(
                part == 1 - i and edges[part][i][source_value][value]
                for part, _p, source_value in exposed
            )
            if hit:
                hidden.remove(item)
                exposed.add(item)
                changed = True
    return not hidden


def check_reverse_exposure_exhaustive():
    """Exhaust all 2-part, K=2, q=2 directed arrow systems and thresholds."""
    q = 2
    # each of the two directions has a 2x2 0/1 incidence matrix
    thresholds = (F(0), F(1, 2), F(1))
    total = 0
    for bits in range(1 << 8):
        e01 = [[bool((bits >> (2 * a + b)) & 1) for b in range(q)] for a in range(q)]
        e10 = [[bool((bits >> (4 + 2 * a + b)) & 1) for b in range(q)] for a in range(q)]
        edges = [[None, e01], [e10, None]]
        terminal = (0, 0)
        masses_list = []
        for earlier in product(range(q), repeat=2):
            # bool condition2, and the two forbidden-union masses.
            if not condition2_holds(edges, earlier, terminal, q):
                continue
            source_sets = [
                (earlier[0], terminal[0]),
                (earlier[1], terminal[1]),
            ]
            masses = (
                F(forbidden_union_size(edges, source_sets[1], 1, 0, q), q),
                F(forbidden_union_size(edges, source_sets[0], 0, 1, q), q),
            )
            masses_list.append(masses)
        for u0 in thresholds:
            for u1 in thresholds:
                # Lemma 8 bounds the UNION event, so sum over all successful
                # earlier assignments before comparing with u0*u1.
                event_prob = F(0)
                for masses in masses_list:
                    if masses[0] <= u0 and masses[1] <= u1:
                        event_prob += F(1, 4)
                assert event_prob <= u0 * u1
                total += 1
    print(f"[PASS] Lemma 8 by exhaustive 2-part K=2 q=2 test "
          f"({total} aggregated threshold comparisons)")


def check_extension_recovery():
    rng = random.Random(2026122604)
    systems = 0
    for n in (3, 4):
        for _ in range(200):
            qsizes = [rng.choice((2, 3)) for _ in range(n)]
            # Product masses are uniform, so subset size controls pair density.
            forbidden = [[set() for _ in range(n)] for _ in range(n)]
            for i in range(n):
                for j in range(i + 1, n):
                    cells = [(a, b) for a in range(qsizes[i]) for b in range(qsizes[j])]
                    maxcells = int(F(1, 4) * len(cells) / n)
                    maxcells = (len(cells) // (4 * n)) if n else 0
                    chosen = rng.sample(cells, rng.randint(0, maxcells))
                    for a, b in chosen:
                        forbidden[i][j].add((a, b))
                        forbidden[j][i].add((b, a))
            # Avoidance probabilities for this n only; use all subsets.
            Z = {}
            for mask in range(1 << n):
                S = [i for i in range(n) if mask >> i & 1]
                count = 0
                for assignment in product(*(range(qsizes[i]) for i in S)):
                    pos = {i: assignment[t] for t, i in enumerate(S)}
                    ok = True
                    for a in range(len(S)):
                        for b in range(a + 1, len(S)):
                            if (pos[S[a]], pos[S[b]]) in forbidden[S[a]][S[b]]:
                                ok = False
                                break
                        if not ok:
                            break
                    if ok:
                        count += 1
                denom = math.prod(qsizes[i] for i in S)
                Z[tuple(S)] = F(count, denom)
            for mask in range(1, 1 << n):
                S = [i for i in range(n) if mask >> i & 1]
                for i in S:
                    T = tuple(j for j in S if j != i)
                    assert Z[tuple(S)] >= F(1, 2) * Z[T]
            systems += 1
    print(f"[PASS] recovery ratio >= 1/2 on {systems} exact small random systems")


def main():
    check_analytic_identities()
    check_balanced_rate()
    check_flow_transfer()
    check_kl_estimate()
    check_one_source_excess()
    check_reverse_exposure_exhaustive()
    check_extension_recovery()


if __name__ == "__main__":
    main()
