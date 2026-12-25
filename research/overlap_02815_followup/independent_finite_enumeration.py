#!/usr/bin/env python3
"""Independent finite enumeration for PROOF.md sections 2--5.

No author module is imported.  The code enumerates actual assignments (not a
formula for a theoretical number), fits rational probability weights, computes
the two insertion marginals and their joint event, and checks the weighted
inequality (2) as well as all small-system consequences of Theorems 1 and 2.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
import json

C = F(563, 2000)
THEOREM2 = [(F(272, 1000), F(827, 1000)),
            (F(280, 1000), F(818, 1000)),
            (C, F(816, 1000))]

stats = Counter()
failures = []
check_labels = Counter()
UV_FAILURE = [None]


def ck(cond, label):
    stats['checks_total'] += 1
    check_labels[label] += 1
    if not cond:
        stats['checks_failed'] += 1
        failures.append(label)
        raise AssertionError(label)


def params(n):
    X = F(1, n)
    a = 1 - 2 * C * (1 - 2 * X)
    k = F(37345, 100000) + F(565, 1000) * X - F(4, 10) * X * X
    return a, k


def weight(t, a, k):
    p = 2 * k / 3
    if a * t <= p:
        return (1 - k + a * t) / (1 - a * t / 2)
    return F(1)


def normalize(raw):
    weights = []
    for row in raw:
        s = sum(row, F(0))
        weights.append([F(x, s) for x in row])
    return weights


def spec_key(weights, edges):
    return (tuple(tuple((x.numerator, x.denominator) for x in row) for row in weights),
            tuple(sorted(edges)))


def make_edges(n, pair_sets):
    return tuple(sorted((i, x, j, y)
                        for (i, j), cells in pair_sets.items()
                        for x, y in cells))


def test_system(raw_weights, pair_sets):
    stats['iterations_systems_seen'] += 1
    weights = normalize(raw_weights)
    n = len(weights)
    # pair_sets uses numeric global indices.
    edge_set = set((i, x, j, y) for (i, j), cells in pair_sets.items()
                   for (x, y) in cells)
    key = spec_key(weights, edge_set)
    if key in seen_specs:
        stats['duplicate_inputs'] += 1
    seen_specs.add(key)
    stats['distinct_inputs'] = len(seen_specs)
    stats['zero_mass_atoms_seen'] += sum(1 for row in weights for w in row if w == 0)

    def forbidden(i, x, j, y):
        if i < j:
            return (i, x, j, y) in edge_set
        return (j, y, i, x) in edge_set

    pair_mass = {}
    for i, j in combinations(range(n), 2):
        s = F(0)
        for x, wx in enumerate(weights[i]):
            for y, wy in enumerate(weights[j]):
                if forbidden(i, x, j, y):
                    s += wx * wy
        pair_mass[i, j] = s
    budget = max(pair_mass.values(), default=F(0))
    if budget > C / F(n):
        stats['inadmissible_systems'] += 1
        return
    stats['admissible_systems'] += 1
    stats['zero_mass_atoms_in_admissible'] += sum(
        1 for row in weights for w in row if w == 0)
    if budget < C / F(n):
        stats['strictly_unsaturated_systems'] += 1
    if all(v == 0 for v in pair_mass.values()):
        stats['empty_relation_systems'] += 1
    total_atoms = sum(len(row) for row in weights)
    stats['systems_with_zero_mass'] += int(any(w == 0 for row in weights for w in row))

    a, k = params(n)
    full = tuple(range(n))
    subsets = []
    for m in range(n + 1):
        subsets.extend(combinations(full, m))

    rows = {}
    z = {}
    for S in subsets:
        S = tuple(S)
        valid = []
        space_size = 1
        for i in S:
            space_size *= len(weights[i])
        # Every tuple in the actual product space is visited once.
        stats['subset_assignment_visits'] += space_size
        for ass in product(*(range(len(weights[i])) for i in S)):
            vals = dict(zip(S, ass))
            ok = True
            for i, j in combinations(S, 2):
                if forbidden(i, vals[i], j, vals[j]):
                    ok = False
                    break
            if ok:
                wgt = F(1)
                for i, x in zip(S, ass):
                    wgt *= weights[i][x]
                valid.append((ass, wgt))
        rows[S] = valid
        z[S] = sum((wgt for _, wgt in valid), F(0))
        m = len(S)
        ck(z[S] > 0, 'z_positive')
        W = sum((z[tuple(sorted(set(S) - {i}))] for i in S), F(0)) if m else F(0)
        ck(W <= 2 * m * z[S], 'W_le_2mz')
        for i in S:
            Zi = z[tuple(sorted(set(S) - {i}))]
            ck(z[S] >= (1 - 2 * (m - 1) * budget) * Zi, 'ratio')
        if m <= n:
            for cval, bval in THEOREM2:
                if budget <= cval / n:
                    stats['theorem2_subset_checks'] += 1
                    ck(z[S] >= bval ** m, 'theorem2_count')
        stats['subsets_checked'] += 1

    # Direct counts for the full set.
    Sfull = full
    size = len(Sfull)
    idx = {v: p for p, v in enumerate(Sfull)}
    # degree[i][x][j] = marginal probability in V_j conflicting with (i,x)
    degree = {}
    for i in full:
        for x in range(len(weights[i])):
            for j in full:
                if i == j:
                    continue
                degree[i, x, j] = sum((weights[j][y] for y in range(len(weights[j]))
                                       if forbidden(i, x, j, y)), F(0))

    participation = Counter()
    unique = Counter()
    tval = {}
    blocked_w = {}
    integral = F(0)
    Nhist = Counter()
    for i in full:
        rest = tuple(v for v in Sfull if v != i)
        restpos = {v: p for p, v in enumerate(rest)}
        zi = z[rest]
        for x in range(len(weights[i])):
            blocked = F(0)
            for ass, rw in rows[rest]:
                stats['blocking_old_assignment_visits'] += 1
                J = []
                for j in rest:
                    y = ass[restpos[j]]
                    if forbidden(i, x, j, y):
                        J.append((j, y))
                Nhist[len(J)] += 1
                if J:
                    blocked += rw
                    for j, y in J:
                        participation[i, x, j, y] += rw
                        if len(J) == 1:
                            unique[i, x, j, y] += rw
            t = blocked / zi
            blocked_w[i, x] = blocked
            tval[i, x] = t
            stats['t_zero_visits'] += int(t == 0)
            stats['t_one_visits'] += int(t == 1)
            p = 2 * k / 3
            stats['at_equal_p_visits'] += int(a * t == p)
            stats['at_ge_p_visits'] += int(a * t >= p)
            stats['zero_blocked_atoms'] += int(blocked == 0)
            integral += blocked * weights[i][x] * weight(t, a, k)

    rhs = F(0)
    rhs_with_uv = F(0)
    cap_exact = F(0)
    for i, j in combinations(full, 2):
        K = tuple(v for v in Sfull if v not in (i, j))
        Kpos = {v: p for p, v in enumerate(K)}
        zK = z[K]
        qij = pair_mass[i, j]
        cap_exact += zK * ((2 - k) * qij + 3 * qij * qij / k)
        for x in range(len(weights[i])):
            for y in range(len(weights[j])):
                if not forbidden(i, x, j, y):
                    continue
                stats['forbidden_points_visited'] += 1
                stats['rho_old_assignment_visits'] += len(rows[K])
                ma = mb = both = F(0)
                for ass, rw in rows[K]:
                    stats['rho_old_assignment_visits'] += 0  # counted in bulk above
                    A = all(not forbidden(i, x, v, ass[Kpos[v]]) for v in K)
                    B = all(not forbidden(j, y, v, ass[Kpos[v]]) for v in K)
                    if A:
                        ma += rw
                    if B:
                        mb += rw
                    if A and B:
                        both += rw
                u, v, rho = ma / zK, mb / zK, both / zK
                ck(0 <= rho <= min(u, v), 'rho_range')
                ck(participation[i, x, j, y] == weights[j][y] * mb, 'participation_identity')
                ck(participation[j, y, i, x] == weights[i][x] * ma, 'participation_reverse')
                ck(unique[i, x, j, y] == weights[j][y] * both, 'unique_identity')
                ck(unique[j, y, i, x] == weights[i][x] * both, 'unique_reverse')
                tx, sy = tval[i, x], tval[j, y]
                d, e = degree[i, x, j], degree[j, y, i]
                ck((z[tuple(v for v in full if v != i)] / zK) * tx <= 1 - u + d,
                   'conditional_insertion_1')
                ck((z[tuple(v for v in full if v != j)] / zK) * sy <= 1 - v + e,
                   'conditional_insertion_1_reverse')
                ck(a * tx <= 1 - u + d and a * sy <= 1 - v + e, 'a_insertion_bounds')
                wt, ws = weight(tx, a, k), weight(sy, a, k)
                upper = (wt * (v + rho) + ws * (u + rho)) / 2
                upper_max = (wt * (v + min(u, v)) + ws * (u + min(u, v))) / 2
                rhs_bound = 2 - k + 3 * d * e / k
                ck(upper <= upper_max, 'rho_cap_in_lemma5')
                ck(upper_max <= rhs_bound, 'lemma5_actual')
                rhs += weights[i][x] * weights[j][y] * zK * upper
                rhs_with_uv += weights[i][x] * weights[j][y] * zK * (
                    wt * (v + u * v) + ws * (u + u * v)) / 2
                posmass = weights[i][x] * weights[j][y] > 0
                if posmass:
                    stats['positive_mass_forbidden_points'] += 1
                    stats['rho_ne_uv_positive'] += int(rho != u * v)
                    stats['rho_lt_uv_positive'] += int(rho < u * v)
                    stats['rho_gt_uv_positive'] += int(rho > u * v)
                    stats['rho_zero_positive'] += int(rho == 0)
                    stats['rho_eq_min_positive'] += int(rho == min(u, v))
                    stats['rho_lt_min_positive'] += int(rho < min(u, v))
                    stats['rho_eq_uv_positive'] += int(rho == u * v)
                    stats['rho_gt_0_lt_uv_positive'] += int(0 < rho < u * v)
                else:
                    stats['zero_marginal_forbidden_points'] += 1
                stats['equality_in_lemma5'] += int(upper == rhs_bound)
                stats['violations_if_rho_replace_by_uv'] += int(
                    (wt * (v + u * v) + ws * (u + u * v)) / 2 > rhs_bound)
    cap_budget = sum((z[tuple(v for v in full if v not in (i, j))]
                      * ((2 - k) * budget + 3 * budget * budget / k)
                      for i, j in combinations(full, 2)), F(0))
    ck(integral <= rhs, 'weighted_lemma2_left_le_right')
    ck(rhs <= cap_exact, 'rhs_exact_cap')
    ck(cap_exact <= cap_budget, 'cap_budget')
    stats['mutant_rho_uv_rhs_lt_lhs_systems'] += int(integral > rhs_with_uv)
    stats['mutant_rho_uv_rhs_lt_true_rhs_systems'] += int(rhs_with_uv < rhs)
    if integral > rhs_with_uv and UV_FAILURE[0] is None:
        UV_FAILURE[0] = {
            'weights': [[str(x) for x in row] for row in weights],
            'relations': {f'{i}-{j}': sorted([x, y] for x, y in cells)
                          for (i, j), cells in pair_sets.items()},
            'integral': str(integral), 'rhs_true': str(rhs),
            'rhs_uv': str(rhs_with_uv),
        }
    stats['equality_weighted_lemma2'] += int(integral == rhs)
    stats['blocking_N0'] += Nhist[0]
    stats['blocking_N1'] += Nhist[1]
    stats['blocking_N2'] += Nhist[2]
    stats['blocking_N3plus'] += sum(v for key, v in Nhist.items() if key >= 3)
    stats['max_N_seen'] = max(stats['max_N_seen'], max(Nhist, default=0))


def masks_for_sizes(sz_i, sz_j):
    cells = [(x, y) for x in range(sz_i) for y in range(sz_j)]
    for mask in range(1 << len(cells)):
        yield {cells[p] for p in range(len(cells)) if (mask >> p) & 1}


def exhaustive_n2(prof_a, prof_b):
    labels=[(0,1)]
    for ra in masks_for_sizes(len(prof_a), len(prof_b)):
        stats['candidate_iterations'] += 1
        test_system([prof_a, prof_b], {labels[0]: ra})


def exhaustive_n3(profiles):
    profiles = [list(map(F, p)) for p in profiles]
    pair_labels = [(0, 1), (0, 2), (1, 2)]
    masks01 = list(masks_for_sizes(len(profiles[0]), len(profiles[1])))
    masks02 = list(masks_for_sizes(len(profiles[0]), len(profiles[2])))
    masks12 = list(masks_for_sizes(len(profiles[1]), len(profiles[2])))
    from itertools import product as iproduct
    for r01, r02, r12 in iproduct(masks01, masks02, masks12):
        stats['candidate_iterations'] += 1
        test_system(profiles, {(0, 1): r01, (0, 2): r02, (1, 2): r12})


seen_specs = set()

# n=2 exhaustive families.
for pa, pb in [([1, 3], [1, 3]), ([1, 3], [0, 1]), ([0, 1], [0, 1]),
               ([1, 3, 9], [1, 3, 9])]:
    exhaustive_n2(pa, pb)

# n=3 exhaustive binary families.
for profiles in (([1, 9], [1, 9], [1, 9]),
                 ([0, 1], [0, 1], [0, 1]),
                 ([1, 1], [1, 1], [1, 1]),
                 ([1, 3], [1, 3], [1, 3])):
    exhaustive_n3(profiles)

# Curated n=4 systems: nonuniform weights, one zero-mass atom, triple blocker,
# unsaturated budgets, positive and negative correlation, empty relation.
P4 = [[0, 1, 1, 3]] * 4  # probabilities 0, .2, .2, .6
curated = [
    {},  # empty
    {(0, 1): {(1, 1)}},  # single edge, mass .04
    {(0, 1): {(1, 1)}, (0, 2): {(1, 1)}, (0, 3): {(1, 1)},
     (1, 2): {(1, 2)}},  # N=3 blocker and negative correlation
    {(0, 1): {(1, 1)}, (0, 2): {(1, 1)}, (0, 3): {(1, 1)},
     (1, 2): {(1, 2)}, (1, 3): {(1, 1)}},  # positive correlation
    {(0, 1): {(0, 0)}, (0, 2): {(1, 0)}},  # zero-marginal forbidden cells only
]
for ps in curated:
    stats['candidate_iterations'] += 1
    test_system(P4, ps)

# Add a second weight profile with tiny but nonzero weights for correlation variants.
P4b = [[0, 1, 2, 7], [0, 1, 2, 7], [0, 1, 2, 7], [0, 1, 2, 7]]
# probabilities 0,.1,.2,.7; chosen .1*.1 edges cost .01, and .1*.2=.02.
for ps in [
    {(0, 1): {(1, 1)}, (0, 2): {(1, 1)}, (0, 3): {(1, 1)},
     (1, 2): {(1, 2)}},
    {(0, 1): {(1, 1)}, (0, 2): {(1, 1)}, (0, 3): {(1, 1)},
     (1, 2): {(1, 2)}, (1, 3): {(1, 1)}},
]:
    stats['candidate_iterations'] += 1
    test_system(P4b, ps)

stats['distinct_inputs'] = len(seen_specs)
stats['assertion_labels'] = dict(sorted(check_labels.items()))
print(json.dumps(dict(stats), indent=2, sort_keys=True))
print('FIRST_RHO_UV_FAILURE', json.dumps(UV_FAILURE[0], sort_keys=True))
print('INDEPENDENT FINITE ENUMERATION PASS')
