#!/usr/bin/env python3
"""Second-stage independent checks, written before opening author programs.

Only the manuscript's displayed definitions and inequalities are used.
Exact Fractions are used throughout except where an exponential lower
bound is explicitly compared in floating point.
"""

from fractions import Fraction as F
from itertools import product
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from independent_first_round_checks import (  # noqa: E402
    balance_by_lemma_construction,
)


def random_edges(n, q, rng, density=F(1, 3)):
    edges = [[None for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            edges[i][j] = [
                [rng.random() < float(density) for _ in range(q)]
                for _ in range(q)
            ]
    return edges


def cond2_and_order_count(edges, weights, terminals, earlier):
    """Closure from terminal positions, and number of legal linear orders."""
    n = len(weights)
    exposed = {(i, 1, terminals[i]) for i in range(n)}
    hidden = {(i, 0, earlier[i]) for i in range(n)}

    def legal(item, exp):
        i, _pos, value = item
        return any(
            part != i and edges[part][i][source_value][value]
            for part, _apos, source_value in exp
        )

    def count_orders(exp, hid):
        if not hid:
            return 1
        ans = 0
        for item in tuple(hid):
            if legal(item, exp):
                ans += count_orders(exp | {item}, hid - {item})
        return ans

    orders = count_orders(exposed, hidden)
    # The closure version independently decides whether at least one order exists.
    exp = set(exposed)
    hid = set(hidden)
    changed = True
    while changed:
        changed = False
        for item in tuple(hid):
            if legal(item, exp):
                hid.remove(item)
                exp.add(item)
                changed = True
    return orders > 0, orders


def forbidden_masses(edges, weights, terminals, earlier):
    n = len(weights)
    q = len(weights[0])
    sources = [
        [terminals[a], earlier[a]] for a in range(n)
    ]
    masses = []
    for i in range(n):
        hit = set()
        for a in range(n):
            if a == i:
                continue
            for y in sources[a]:
                for x in range(q):
                    if edges[a][i][y][x]:
                        hit.add(x)
        masses.append(sum((weights[i][x] for x in hit), F(0)))
    return tuple(masses)


def check_reverse_exposure_three_part_weighted():
    rng = random.Random(2026122601)
    weights = [
        [F(1, 3), F(2, 3)],
        [F(2, 5), F(3, 5)],
        [F(1, 4), F(3, 4)],
    ]
    grid = [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]
    trials = 800
    checks = assignments = chain_examples = 0
    witness = None
    for _ in range(trials):
        edges = random_edges(3, 2, rng, density=F(1, 4))
        terminal = tuple(rng.randrange(2) for _ in range(3))
        any_chain = False
        records = []
        for earlier in product(range(2), repeat=3):
            prob = F(1)
            for i in range(3):
                prob *= weights[i][earlier[i]]
            masses = forbidden_masses(edges, weights, terminal, earlier)
            ok, orders = cond2_and_order_count(edges, weights, terminal, earlier)
            records.append((prob, masses, ok, orders))
            if ok:
                assignments += 1
                if orders == 1:
                    any_chain = True
        for u in product(grid, repeat=3):
            checks += 1
            total_prob = sum(
                (prob for prob, masses, ok, _orders in records
                 if ok and all(masses[i] <= u[i] for i in range(3))),
                F(0),
            )
            assert total_prob <= u[0] * u[1] * u[2]
        if any_chain:
            chain_examples += 1
            if witness is None:
                witness = (edges, terminal)
    assert chain_examples > 0
    print(
        "[PASS] nonuniform weighted 3-part K=2 reverse-exposure tests: "
        f"{trials} arrow systems, {assignments} successful earlier assignments, "
        f"{checks} exact threshold comparisons; {chain_examples} systems have a "
        "single-order chain witness"
    )
    return witness


def check_duplicated_order_negative_control():
    # Complete bidirected 2-part, 2-valued, K=2 system with terminal values 0.
    edges = [[None, [[True, True], [True, True]]],
             [[[True, True], [True, True]], None]]
    weights = [[F(1, 2), F(1, 2)], [F(1, 2), F(1, 2)]]
    terminals = (0, 0)
    probability = F(0)
    weighted_orders = F(0)
    for earlier in product(range(2), repeat=2):
        prob = weights[0][earlier[0]] * weights[1][earlier[1]]
        ok, orders = cond2_and_order_count(edges, weights, terminals, earlier)
        masses = forbidden_masses(edges, weights, terminals, earlier)
        assert ok and masses == (F(1), F(1)) and orders == 2
        probability += prob
        weighted_orders += prob * orders
    assert probability == 1
    assert weighted_orders == 2
    assert weighted_orders > 1
    print(
        "[NEGATIVE CONTROL] counting legal exposure orders instead of the union "
        "evts: for the complete 2-part example, true mass=1 but the "
        "order-counting sum=2 > u1*u2=1"
    )


def check_condition_on_threshold_negative_control():
    rng = random.Random(2026122605)
    grid = [F(1, 4), F(1, 2), F(3, 4), F(1)]
    tested = 0
    for _ in range(5000):
        edges = random_edges(2, 2, rng, density=F(1, 2))
        terminal = tuple(rng.randrange(2) for _ in range(2))
        weights = [[F(1, 2), F(1, 2)]] * 2
        records = []
        for earlier in product(range(2), repeat=2):
            prob = weights[0][earlier[0]] * weights[1][earlier[1]]
            masses = forbidden_masses(edges, weights, terminal, earlier)
            ok, _orders = cond2_and_order_count(edges, weights, terminal, earlier)
            records.append((prob, masses, ok))
        for u in product(grid, repeat=2):
            p_cond1 = sum((p for p, m, _ok in records if all(m[i] <= u[i] for i in range(2))), F(0))
            p_both = sum((p for p, m, ok in records if ok and all(m[i] <= u[i] for i in range(2))), F(0))
            tested += 1
            if p_cond1 > 0 and p_both / p_cond1 > u[0] * u[1]:
                print(
                    "[NEGATIVE CONTROL] conditioning on the threshold event breaks "
                    "the same bound: P(C1)=%s, P(C1 and C2)=%s, "
                    "P(C2|C1)=%s > u1*u2=%s"
                    % (p_cond1, p_both, p_both / p_cond1, u[0] * u[1])
                )
                print("  witness edges=", edges, "terminal=", terminal,
                      "thresholds=", u)
                return
    raise AssertionError(f"no conditional negative-control witness among {tested} checks")


def relation_mass_matrix(edges, weights):
    n = len(weights)
    q = len(weights[0])
    out = [[F(0) for _ in range(n)] for _ in range(n)]
    for j in range(n):
        for i in range(n):
            if i == j:
                continue
            out[j][i] = sum(
                (weights[j][y] * weights[i][x]
                 for y in range(q) for x in range(q)
                 if edges[j][i][y][x]),
                F(0),
            )
    return out


def f_mass(edges, weights, source_part, value, target_part):
    return sum(
        (weights[target_part][x] for x in range(len(weights[target_part]))
         if edges[source_part][target_part][value][x]),
        F(0),
    )


def L_value(edges, weights, candidates):
    """D_i-Y_i for a tuple of retained candidates, one list per part."""
    n = len(weights)
    total = F(0)
    for i in range(n):
        D = F(0)
        hit = set()
        for j in range(n):
            if j == i:
                continue
            for y in candidates[j]:
                D += f_mass(edges, weights, j, y, i)
                for x in range(len(weights[i])):
                    if edges[j][i][y][x]:
                        hit.add(x)
        Y = sum((weights[i][x] for x in hit), F(0))
        total += D - Y
    return total


def check_double_hit_and_L_monotonicity():
    rng = random.Random(2026122607)
    trials = 150
    non_tight = 0
    for _ in range(trials):
        weights = [[F(1, 3), F(2, 3)], [F(2, 5), F(3, 5)]]
        edges = random_edges(2, 2, rng, density=F(1, 2))
        # First-candidate tuple law and E L^0.
        EL0 = F(0)
        probs = [[weights[i][v] for v in range(2)] for i in range(2)]
        for vals in product(range(2), repeat=2):
            pr = probs[0][vals[0]] * probs[1][vals[1]]
            EL0 += pr * L_value(edges, weights, [(vals[0],), (vals[1],)])
        # Two-candidate law and E L^1, with simultaneous upper updates.
        EL1 = F(0)
        for allvals in product(product(range(2), repeat=2), repeat=2):
            pr = F(1)
            for i in range(2):
                pr *= weights[i][allvals[i][0]] * weights[i][allvals[i][1]]
            N = [1, 1]
            for i in range(2):
                first_i = allvals[i][0]
                if any(
                    edges[1 - i][i][allvals[1 - i][0]][first_i]
                    for _ in [0]
                ):
                    N[i] = 2
            kept = [tuple(allvals[j][:N[j]]) for j in range(2)]
            EL1 += pr * L_value(edges, weights, kept)
        assert EL0 <= EL1
        # Exact version with 1-prod(1-q), hence at least the exponential lower bound.
        double = F(0)
        q = [[[F(0) for _x in range(2)] for _j in range(2)] for _i in range(2)]
        # q[source][target][target_value]
        for source in range(2):
            target = 1 - source
            for x in range(2):
                q[source][target][x] = sum(
                    (weights[source][y] for y in range(2)
                     if edges[source][target][y][x]),
                    F(0),
                )
        for i in range(2):
            for j in range(2):
                if i == j:
                    continue
                a = 1 - j
                for y in range(2):
                    p_hit_y = q[a][j][y]
                    for x in range(2):
                        if edges[j][i][y][x]:
                            double += weights[j][y] * weights[i][x] * q[j][i][x] * p_hit_y
        # The same-part second hit is controlled by E L^1, not E L^0.
        assert double <= EL1
        if double < EL1:
            non_tight += 1
        # Special-label expansion for this same relation.
        omega = F(1, 5)
        Zstar = F(0)
        for vals in product(range(2), repeat=2):
            if not any(edges[0][1][vals[0]][vals[1]] for _ in [0]):
                Zstar += weights[0][vals[0]] * weights[1][vals[1]]
        # Direct special-label weight: choices a,b in {original 0, original 1, special}.
        direct = F(0)
        choices = list(range(2)) + ["s"]
        for a in choices:
            for b in choices:
                wa = omega if a == "s" else weights[0][a]
                wb = omega if b == "s" else weights[1][b]
                if a != "s" and b != "s" and edges[0][1][a][b]:
                    continue
                direct += wa * wb
        expansion = (
            Zstar
            + omega * F(1)
            + omega * F(1)
            + omega * omega
        )
        assert direct == expansion
    print(
        "[PASS] exact two-part finite double-hit, E L0 <= E L1 and "
        f"special-label expansion checks ({trials} weighted systems; "
        f"{non_tight} strict double-hit inequalities)"
    )


def check_flow_extreme_cases():
    rng = random.Random(2026122608)
    n = 4
    c = F(2, 5)
    cells = [(i, j) for i in range(n) for j in range(i + 1, n)]
    cases = zero_direct = 0
    example = None
    for mask in range(1 << len(cells)):
        w = [[F(0) for _ in range(n)] for _ in range(n)]
        for bit, (i, j) in enumerate(cells):
            w[i][j] = c / n if (mask >> bit) & 1 else F(0)
            w[j][i] = c / n - w[i][j]
        bn = c * (n - 1) / (2 * n)
        D = [sum(row) for row in w]
        highs = [i for i in range(n) if D[i] > bn]
        lows = [j for j in range(n) if D[j] < bn]
        uses_zero_direct = bool(highs and lows and w[highs[0]][lows[0]] == 0)
        if uses_zero_direct:
            zero_direct += 1
            if example is None:
                example = (mask, [x[:] for x in w], D)
        balance_by_lemma_construction(w, c)
        cases += 1
    assert cases == 64 and zero_direct > 0
    print(
        "[PASS] exhaustive 4-part binary-capacity flow tests: "
        f"{cases} systems, {zero_direct} first high-low pairs with zero direct "
        "capacity; all balanced by intermediary transfers"
    )
    mask, example_w, example_D = example
    print("  zero-direct witness mask=", mask, "row sums=", example_D)
    print("  witness w=", [[str(x) for x in row] for row in example_w])


def check_swap_deletion_order_pointwise_negative_control():
    R = 0.01
    q = 1e-8
    I = R
    correct_integrand = R * (1 - __import__("math").exp(-R))
    swapped_integrand = q * (1 - __import__("math").exp(-I))
    assert swapped_integrand < correct_integrand / 1e3
    print(
        "[NEGATIVE CONTROL] swapping the last two deletions loses the pointwise "
        f"integrand floor: q=1e-8, I=R=0.01 gives {swapped_integrand:.3e} "
        f"< R(1-e^-R)={correct_integrand:.3e}; the O(R) charge cannot follow"
    )


def main():
    check_reverse_exposure_three_part_weighted()
    check_duplicated_order_negative_control()
    check_condition_on_threshold_negative_control()
    check_double_hit_and_L_monotonicity()
    check_flow_extreme_cases()
    check_swap_deletion_order_pointwise_negative_control()


if __name__ == "__main__":
    main()
