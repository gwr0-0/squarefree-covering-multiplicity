#!/usr/bin/env python3
"""Independent audit of the S6d support bound and exact-sum plane thresholds.

Uses the accepted S6d score/gap checker (artifacts/slice_n12/check.py) for the
S6d functionals only.  Table loading, support counts, robust filtering,
coverage quantifier and threshold arithmetic are implemented here.
"""
from __future__ import annotations
import ast, json, sys, importlib.util
from fractions import Fraction
from itertools import product
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'artifacts/slice_n12'))
import check as S
_spec = importlib.util.spec_from_file_location('joint_prefix_check', str(ROOT / 'artifacts/joint_prefix/check.py'))
J = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(J)

D, H = S.D, S.H
CORR = D // 9
Q0 = ((0, 4, 0), (0, 4, 1), (0, 4, 2), (0, 4, 3))
Q0SET = set(Q0)
E0 = '1111222244454647'
RAYS = S.RAYS
B_INDEX = S.B_INDEX

LEVELS = {}
for row in (ROOT / 'artifacts/joint_prefix/levels.txt').read_text().splitlines():
    if row.strip():
        c, h, v = row.split()
        LEVELS[c] = (int(h), v)
ROOTS = sorted(c for c in LEVELS if len(c) == 16)
EDGE = {c: tuple(zip(map(int, c[8::2]), map(int, c[9::2]))) for c in ROOTS}
assert len(ROOTS) == 458

def parse_code(code):
    parts = code.split(':')
    root = parts[0]
    fixed = ()
    if len(parts) > 1 and parts[1]:
        s = parts[1]
        fixed = tuple(tuple(map(int, s[i:i+3])) for i in range(0, len(s), 3))
    alloc = tuple(map(int, parts[2])) if len(parts) > 2 and parts[2] else None
    return root, fixed, alloc

records = []  # dict(code,root,fixed,alloc,w,g,M,src)
def add(code, w, g, src):
    root, fixed, alloc = parse_code(code)
    w = np.asarray(w, dtype=np.int64)
    assert w.shape == S.SHAPE
    M = int(w.max())
    records.append(dict(code=code, root=root, fixed=fixed, alloc=alloc,
                        w=w, g=int(g), M=M, src=src))

# 994 published S6d tables
for row in (ROOT / 'artifacts/slice_n12/tables.txt').read_text().splitlines():
    code, text = row.split()
    root, fixed, alloc = parse_code(code)
    w = S.expand(EDGE[root], fixed, text)
    add(code, w, int(S.gap(w, len(fixed), alloc)), 'published')

# 113 promoted h=5 root tables
T15 = (1, 1, 1, 1, 0, 0, 0)
UU = (2, 2, 2, 2, 0, 0, 0, 0, 0)
for code, (h, vals) in LEVELS.items():
    if len(code) != 16 or h != 5:
        continue
    wd = J.expand(T15, UU, EDGE[code], list(map(int, vals.split(','))))
    w = np.zeros(S.SHAPE, dtype=np.int64)
    for p, v in wd.items():
        w[p] = v
    add(code, w, int(S.gap(w, 0, None)), 'promoted_h5')

# 4 accepted root tables
for row in (ROOT / 'research/rstar7_p12_exclusion/data/accepted_root_tables.txt').read_text().splitlines():
    if not row.strip():
        continue
    root, text = row.split()[:2]
    w = S.expand(EDGE[root], (), text)
    add(root, w, int(S.gap(w, 0, None)), 'accepted_root')

# 439 accepted specified-point tables
for f in sorted((ROOT / 'research/rstar7_p12_exclusion/data/robust_accepts').glob('accept_*.txt')):
    key, text = f.read_text().strip().split()[:2]
    root, scode = key.split(':')
    fixed = tuple((int(scode[i]), int(scode[i+1]), int(scode[i+2]))
                  for i in range(0, len(scode), 3))
    w = S.expand(EDGE[root], fixed, text)
    add(key, w, int(S.gap(w, len(fixed), None)), 'accept:' + f.name)

# 4 supplements
supp = json.load(open(ROOT / 'research/rstar7_p12_exclusion_repair/data/supplementary_robust_tables.json'))
for rec in supp['tables']:
    alloc = tuple(rec['allocation'])
    code = f"{E0}:040041042043:{alloc[0]}{alloc[1]}{alloc[2]}"
    w = S.expand(EDGE[E0], Q0, rec['weights'])
    add(code, w, int(S.gap(w, 4, alloc)), 'supplement')

nbase = len(records)
codes_base = len(set(r['code'] for r in records))
robust_records = [r for r in records if r['g'] - CORR * r['M'] > 0]
robust_codes = set(r['code'] for r in robust_records)
print('baseline records/codes:', nbase, codes_base, 'robust records/codes:', len(robust_records), len(robust_codes))
assert nbase == 1554 and codes_base == 1364
assert len(robust_records) == 1306, len(robust_records)

# Support bound over ALL roots and all fixed sets appearing in any table.
pair_sets = set()
for r in records:
    pair_sets.add((r['root'], r['fixed']))
# refined support uses E0,Q0
pair_sets.add((E0, Q0))
maxR, maxR_arg = -1, None
plane_max = {0: 0, 1: 0, 2: 0}
for root, fixed in pair_sets:
    fp = S.free_points(EDGE[root])
    R = [p for p in fp if p not in fixed]
    if len(R) > maxR:
        maxR, maxR_arg = len(R), (root, fixed)
    for i in range(3):
        cnt = {}
        for p in R:
            cnt[p[i]] = cnt.get(p[i], 0) + 1
        m = max(cnt.values()) if cnt else 0
        if m > plane_max[i]:
            plane_max[i] = m
max_free_root = max(len(S.free_points(EDGE[r])) for r in ROOTS)
print('max |R(E,P)| over all table codes:', maxR, 'arg', maxR_arg, 'plane maxima', plane_max,
      'max free(E)', max_free_root)
assert maxR == 121 and plane_max == {0: 59, 1: 23, 2: 17}

# Old robust table thresholds: required p = D * sum_plane(w) / g.
tau_old = {}
for i in range(3):
    for v in range((3, 7, 9)[i]):
        tau_old[(i, v)] = Fraction(0)
for r in robust_records:
    w, g = r['w'], r['g']
    assert g > 0
    for i in range(3):
        # plane sums along axis i
        for v in range(w.shape[i]):
            sm = int(np.take(w, v, axis=i).sum())
            req = Fraction(D * sm, g) if sm else Fraction(0)
            if req > tau_old[(i, v)]:
                tau_old[(i, v)] = req
tau_old_i = {i: max(tau_old[(i, v)] for v in range((3, 7, 9)[i])) for i in range(3)}
print('old robust thresholds max over plane values:', {i: (str(x), float(x)) for i, x in tau_old_i.items()})

# Refined tables: build weights from group keys, independently.
ref = json.load(open(ROOT / 'research/rstar7_p12_exclusion_repair/data/refined_tables.json'))
used_y = {y for y, z in EDGE[E0]} | {p[1] for p in Q0}
used_z = {z for y, z in EDGE[E0]} | {p[2] for p in Q0}
# free points not in Q0
ref_free = [p for p in S.free_points(EDGE[E0]) if p not in Q0SET]
assert len(ref_free) == 109

def build_w(rec):
    vals = rec['values']
    keys = [ast.literal_eval(k) for k in rec['keys']]
    assert len(vals) == len(keys) and len(keys) == 44
    mp = {tuple(k): int(v) for k, v in zip(keys, vals)}
    w = np.zeros(S.SHAPE, dtype=np.int64)
    seen = set()
    for x, y, z in ref_free:
        gkey = (x, y if y in used_y else 10 + int(y < 4),
                z if z in used_z else 10 + int(z < 4))
        if gkey not in mp:
            raise ValueError(('missing refined key', gkey))
        w[x, y, z] = mp[gkey]
        seen.add(gkey)
    assert seen == set(mp), ('unused refined keys', set(mp) - seen)
    return w

refs = []
Bs = [b for b in product(range(5), repeat=0)] if False else None
def compositions(total, n):
    if n == 1:
        yield (total,)
        return
    for i in range(total + 1):
        for rest in compositions(total - i, n - 1):
            yield (i,) + rest
Bs = list(compositions(4, 7))
Cs = list(compositions(4, 9))
Bmat = np.array(Bs, dtype=np.int64)
Cmat = np.array(Cs, dtype=np.int64)
assert Bmat.shape == (210, 7) and Cmat.shape == (495, 9)
coverage = np.zeros((len(Bs), len(Cs)), dtype=np.int64)
min_self_margin = None
min_q_margin = None
for rec in ref['tables']:
    w = build_w(rec)
    assert int(w.max()) == 100000 and rec['M'] == 100000
    assert all(w[x, y, z] == 0 for x, y, z in Q0)
    W = int(w.sum())
    M = int(w.max())
    assert M == 100000 and int(w[0, 4, 8]) == 100000
    nz = int((w > 0).sum())
    assert nz <= 109, nz
    vals = S.scores(w)
    # maxima per ray and the (0,1,0) score array
    other = sum(int(vals[ri].max()) * sc for ri, sc in enumerate(RAYS.values()))
    base = (D - H) * W - other - (S.A + S.B + S.C) * M
    first = vals[B_INDEX]
    Tmat = np.zeros((7, 9), dtype=np.int64)
    for j in range(7):
        for k in range(9):
            Tmat[j, k] = int(sum(rec['a'][i] * first[i, j, k] for i in range(3)))
    Xself = int(sum(rec['B'][j] * rec['C'][k] * Tmat[j, k] for j in range(7) for k in range(9)))
    assert Xself == rec['T'], (Xself, rec['T'])
    gap_own = Fraction(base) - Fraction(CORR * Xself, 16)
    assert gap_own == Fraction(*rec['gap']), (gap_own, rec['gap'])
    margin_own = gap_own - CORR * M
    assert margin_own == Fraction(*rec['margin'])
    assert margin_own > 0
    min_self_margin = margin_own if min_self_margin is None or margin_own < min_self_margin else min_self_margin
    # q robustness over all 109 holes (weight <= M makes q0 worst)
    mq = min(gap_own - CORR * int(w[x, y, z]) for x, y, z in ref_free)
    assert mq > 0
    min_q_margin = mq if min_q_margin is None or mq < min_q_margin else min_q_margin
    refs.append(dict(rec=rec, w=w, base=int(base), T=Tmat, gap_own=gap_own, S=W, M=M))
print('refined tables:', len(refs), 'min self margin', min_self_margin, 'min q margin', min_q_margin)

# Coverage over all (b,c), using exact integer 16*(base - CORR*M) - CORR*X > 0.
for rec, w in []:
    pass
# precompute A_t = 16*base - CORR*X(b,c)
A_mats = []
N_planes = {}
for t in refs:
    X = Bmat @ t['T'] @ Cmat.T
    assert int(np.abs(X).max()) < 2**62
    A = (16 * t['base'] - CORR * X).astype(np.int64)
    # check no int64 overflow
    assert A.dtype == np.int64
    assert int(np.abs(A).max()) < 2**63 - 1
    A_mats.append(A)
    # q-robust mask at each pair
    mask = A > 16 * CORR * t['M']
    coverage += mask.astype(np.int64)
    # plane sums
    w = t['w']
    for i in range(3):
        for v in range(w.shape[i]):
            sm = int(np.take(w, v, axis=i).sum())
            N_planes[(id(t), i, v)] = 16 * D * sm
print('coverage min/max:', int(coverage.min()), int(coverage.max()), 'uncovered:', int((coverage == 0).sum()))
assert int(coverage.min()) > 0

# Report's (own-pair) refined threshold: max_{t,v} D*S_t/g_t(own)
tau_ref_own = {}
for i in range(3):
    for v in range((3, 7, 9)[i]):
        tau_ref_own[(i, v)] = Fraction(0)
for t in refs:
    w, g = t['w'], t['gap_own']
    for i in range(3):
        for v in range(w.shape[i]):
            sm = int(np.take(w, v, axis=i).sum())
            if sm:
                req = Fraction(D * sm, g)
                if req > tau_ref_own[(i, v)]:
                    tau_ref_own[(i, v)] = req
tau_ref_own_i = {i: max(tau_ref_own[(i, v)] for v in range((3, 7, 9)[i])) for i in range(3)}
tau_report_i = {i: max(tau_old_i[i], tau_ref_own_i[i]) for i in range(3)}
print('refined own-pair thresholds:', {i: (str(x), float(x)) for i, x in tau_ref_own_i.items()})
print('report-style (old + refined own) thresholds:', {i: (str(x), float(x)) for i, x in tau_report_i.items()})

# True refined-branch threshold, per plane:
#   max_{(b,c)} min_{t q-robust at (b,c)} [16 D S_t / (16 base_t - CORR X_t(b,c))]
# The min over q-robust tables is the best table the census may select for that (b,c).
tau_ref_true = {}
debug_candidates = {}
for i in range(3):
    for v in range((3, 7, 9)[i]):
        best = np.full((len(Bs), len(Cs)), np.inf, dtype=np.float64)
        # index of best table for each pair (for exact verification)
        which = np.full((len(Bs), len(Cs)), -1, dtype=np.int16)
        for ti, t in enumerate(refs):
            Ne = N_planes[(id(t), i, v)]
            A = A_mats[ti]
            mask = A > 16 * CORR * t['M']
            ratio = np.where(mask, Ne / A.astype(np.float64), np.inf)
            take = ratio < best
            best = np.where(take, ratio, best)
            which = np.where(take, ti, which)
        fmax = float(best.max())
        # exact-verify all pairs within 2e-5 of float max (float error is far smaller)
        tol = max(1e-7, abs(fmax) * 1e-12) + 1e-5
        cands = np.argwhere(best >= fmax - tol)
        exact = Fraction(0)
        exact_pair = None
        for bi, ci in cands:
            val = None
            for ti, t in enumerate(refs):
                Ne = N_planes[(id(t), i, v)]
                A = int(A_mats[ti][bi, ci])
                if A > 16 * CORR * t['M']:
                    r = Fraction(Ne, A)
                    if val is None or r < val:
                        val = r
            assert val is not None
            if val > exact:
                exact = val
                exact_pair = (int(bi), int(ci))
        # also compare to the float argmax exact value
        bi, ci = np.unravel_index(int(np.argmax(best)), best.shape)
        val = None
        for ti, t in enumerate(refs):
            Ne = N_planes[(id(t), i, v)]
            A = int(A_mats[ti][bi, ci])
            if A > 16 * CORR * t['M']:
                r = Fraction(Ne, A)
                if val is None or r < val:
                    val = r
        assert val is not None
        if val > exact:
            exact, exact_pair = val, (int(bi), int(ci))
        # float vs exact sanity
        assert abs(float(exact) - fmax) < 1e-4, (i, v, float(exact), fmax)
        tau_ref_true[(i, v)] = exact
        debug_candidates[(i, v)] = (exact_pair, float(exact), len(cands))
tau_ref_true_i = {i: max(tau_ref_true[(i, v)] for v in range((3, 7, 9)[i])) for i in range(3)}
print('TRUE refined-branch thresholds by coord:', {i: (str(x), float(x)) for i, x in tau_ref_true_i.items()})
print('TRUE combined thresholds (old + refined quantifier):')
for i in range(3):
    vals = {v: max(tau_old[(i, v)], tau_ref_true[(i, v)]) for v in range((3, 7, 9)[i])}
    mx = max(vals.values())
    print(' coord', i, 'max', str(mx), float(mx), 'per-v', {v: (str(x), float(x)) for v, x in vals.items()})

# Check all k=1 bad triples against the report-style and true thresholds.
status = json.load(open(ROOT / 'research/p7_allslab_threshold/data/bad_triple_status.json'))
k1_all = sorted(t for t in json.load(open(ROOT / 'research/p7_allslab_threshold/data/slab_threshold_extension.json'))['c3_bad_sets']
                if sum(1 for x in t if x <= 3) == 1)
# p_T
import math
d = {4: 9, 5: 11, 6: 15, 7: 13, 8: 15, 9: 21, 10: 25, 11: 11, 12: 15}
def pT(T):
    r = 1
    for x in T:
        if x >= 4: r *= d[x]
    return r
rep_thr = {0: 331, 1: 132, 2: 102}
print('k1 bad triples:', len(k1_all))
for label, use_true in [('report_int_threshold', False), ('true_quantifier', True)]:
    closed = []
    for T in k1_all:
        i = [x for x in T if x <= 3][0] - 1
        p = pT(T)
        if use_true:
            ok = all(p * tau_ref_true[(i, v)].denominator > tau_ref_true[(i, v)].numerator or p > float(tau_ref_true[(i, v)]) for v in range((3, 7, 9)[i]))
            # exact all-plane check including old
            ok = all(p * max(tau_old[(i, v)], tau_ref_true[(i, v)]).denominator > max(tau_old[(i, v)], tau_ref_true[(i, v)]).numerator
                     for v in range((3, 7, 9)[i]))
        else:
            ok = p > rep_thr[i]
        if ok: closed.append(T)
    print(label, 'S6d-passing k1 triples:', len(closed))
    if label == 'true_quantifier':
        true_closed = closed
        print('true S6d closed:', true_closed)

# Save exact results for the report and other scripts.
out = {
    'roots': len(ROOTS),
    'max_abs_R': maxR,
    'max_R_arg': [maxR_arg[0], list(maxR_arg[1])],
    'plane_max': {str(k): v for k, v in plane_max.items()},
    'max_free_E': max_free_root,
    'baseline_records': nbase,
    'baseline_codes': codes_base,
    'robust_records': len(robust_records),
    'robust_codes': len(robust_codes),
    'old_threshold_by_coord': {str(i): str(tau_old_i[i]) for i in range(3)},
    'report_threshold_by_coord': {str(i): str(tau_report_i[i]) for i in range(3)},
    'true_refined_threshold_by_coord': {str(i): str(tau_ref_true_i[i]) for i in range(3)},
    'true_combined_threshold_by_coord': {
        str(i): str(max(max(tau_old[(i, v)], tau_ref_true[(i, v)]) for v in range((3, 7, 9)[i])))
        for i in range(3)},
    'true_combined_threshold_per_plane': {
        f'{i},{v}': str(max(tau_old[(i, v)], tau_ref_true[(i, v)]))
        for i in range(3) for v in range((3, 7, 9)[i])},
    'refined_coverage_min': int(coverage.min()),
    'refined_coverage_max': int(coverage.max()),
    'k1_true_s6d_closed': [list(t) for t in true_closed],
}
json.dump(out, open(ROOT / '.work/p7_allslab_threshold_audit/s6d_threshold_results.json', 'w'), indent=1)
print('PASS AUDIT S6D THRESHOLDS')
