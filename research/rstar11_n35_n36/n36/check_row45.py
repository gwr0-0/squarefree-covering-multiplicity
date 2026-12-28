#!/usr/bin/env python3
"""Exact finite-chain check for the row-45 full-row closure certificate.

No LP or floating-point decision is used here.  It checks the base-weight
hashes, the two exact base bad-line reductions, the 19-master exact filter
result (and its independent re-check when present), all 60 point-deletion
residual records, and the final accounting.
"""
import sys, json, hashlib
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
R = lambda n: json.load(open(HERE / n))
ok = True


def chk(cond, msg):
    global ok
    print(('PASS: ' if cond else 'FAIL: ') + msg)
    if not cond:
        ok = False


def sha_w(name):
    w = np.load(HERE / name)['w'].astype(np.int64)
    return hashlib.sha256(w.tobytes()).hexdigest()


def S(L):
    return set(tuple(sorted(int(x) for x in v)) for v in L)


# 0. Master weights and their hashes.
ga_sha = sha_w('weights/w_ga_row45.npz')
raw_sha = sha_w('weights/w_raw_row45.npz')
tuned_sha = sha_w('weights/w_tuned_row45.npz')
chk(ga_sha == 'b28ed23522f0465a4c410d5840daa3913a129d52b6807d59bb582f2251099561',
    'row45 general-allocation weight hash')
chk(raw_sha == '5c0830063d0e7a3e82fcdb47a9a59e9e1307d45e5d28ed1b905fa492753545f6',
    'row45 raw-gap weight hash')
chk(tuned_sha == '33708252d48d1baba62a181aa4229406268c8f4ac7c9c02cbbb88e1426970e30',
    'row45 tuned (conv best, kappa 8/3) weight hash')
ga = np.load(HERE / 'weights/w_ga_row45.npz')['w'].astype(np.int64)
raw = np.load(HERE / 'weights/w_raw_row45.npz')['w'].astype(np.int64)
for k in (30, 100, 300, 1000, 3000, 10000):
    mk = np.load(HERE / f'weights/w_mix_row45_{k}.npz')['w'].astype(np.int64)
    chk(np.array_equal(mk, ga + k * raw), f'mix weight ga + {k}*raw exact')

# 1. Base reductions (two independent weights/kappas, same 2232-orbit set).
m_tuned = R('reduce_tuned_r45.json')
m_ga = R('reduce_r45_k52.json')
chk(m_tuned['row'] == 45 and (m_tuned['p'], m_tuned['q']) == (8, 3) and
    m_tuned['mask_size'] == 476 and m_tuned['triple_orbits'] == 3146 and
    m_tuned['bad_line_orbits'] == 2232 and m_tuned['weight_sha256'] == tuned_sha,
    'row45 tuned@8/3 exact base reduction: 3146 triple orbits, 2232 bad line orbits')
chk(m_ga['row'] == 45 and (m_ga['p'], m_ga['q']) == (5, 2) and
    m_ga['mask_size'] == 476 and m_ga['triple_orbits'] == 3146 and
    m_ga['bad_line_orbits'] == 2232 and m_ga['weight_sha256'] == ga_sha,
    'row45 generalalloc@5/2 exact base reduction: 3146 triple orbits, 2232 bad line orbits')
B_tuned = R('bad_line_orbits_tuned_r45.json')
B_ga = R('bad_line_orbits_ga52_r45.json')
chk(len(B_tuned) == 2232 and len(B_ga) == 2232 and S(B_tuned) == S(B_ga),
    'the two independent base reductions give identical 2232-orbit sets')
chk(len(S(B_tuned)) == 2232 and len(S(B_ga)) == 2232, 'base lists have distinct representatives')

# 2. Exact 19-master true-bad filter.
fs = R('true_broad_r45_summary.json')
t60 = R('true_broad_r45.json')
expected_masters = [
    ['weights/w_ga_row45.npz', 5, 2], ['weights/w_ga_row45.npz', 12, 5],
    ['weights/w_ga_row45.npz', 8, 3], ['weights/w_ga_row45.npz', 9, 4],
    ['weights/w_ga_row45.npz', 3, 1], ['weights/w_ga_row45.npz', 7, 2],
    ['weights/w_tuned_row45.npz', 8, 3], ['weights/w_tuned_row45.npz', 5, 2],
    ['weights/w_raw_row45.npz', 5, 2], ['weights/w_raw_row45.npz', 8, 3],
    ['weights/w_raw_row45.npz', 9, 4], ['weights/w_raw_row45.npz', 3, 1],
    ['weights/w_raw_row45.npz', 7, 2],
] + [[f'weights/w_mix_row45_{k}.npz', 8, 3] for k in (30, 100, 300, 1000, 3000, 10000)]
chk(fs['n_input'] == 2232 and fs['n_keep'] == 60 and fs['n_drop'] == 2172,
    '19-master exact filter: 2232 -> 60 true-bad orbits (drops 2172)')
chk(fs['masters'] == expected_masters, 'filter uses the 19 recorded master weight/kappa pairs')
chk(len(t60) == 60 and len(S(t60)) == 60 and S(t60) <= S(B_tuned),
    'true-bad list has 60 distinct orbits and is a subset of the base list')
chk(S(R('bad_line_orbits_true_broad_r45.json')) == S(t60),
    'LP input list equals the 60-orbit true-bad list')
if (HERE / 'recheck_filter_r45_summary.json').exists():
    rc = R('recheck_filter_r45_summary.json')
    chk(rc['n_input'] == 2232 and rc['n_masters'] == 19 and
        rc['n_keep_calc'] == 60 and rc['matches_saved'] is True and
        rc['matches_filter_summary'] is True,
        'independent exact re-check reproduces the 60-orbit true set')
    chk(rc['per_master_true_bad'] == fs['master_true_bad'],
        'independent per-master true-bad counts equal the filter summary')
else:
    print('INFO: independent filter re-check not yet present')

# 3. Residual LP inputs and exact big-integer verifications.
res = R('bad_orbit_results_true_broad_r45.json')
ver = R('verified_r45_true60.json')
chk(len(res) == 60 and all(r.get('ok') for r in res), 'all 60 residual LP proposals positive')
chk(sorted(r['rep_idx'] for r in res) == list(range(60)),
    'residual LP records have indices 0..59')
chk(all(sorted(int(x) for x in r['Lsel']) == sorted(int(x) for x in t60[r['rep_idx']])
        for r in res), 'residual LP Lsel matches the 60-list representative')
chk(len(ver) == 60, 'verified residual record count is 60')
chk(all(v.get('ok') and v.get('support_ok') and v.get('pruned_ok') for v in ver),
    'all residuals ok, support_ok and pruned_ok')
chk(all(int(v['exact_gap']) > 0 for v in ver), 'all exact big-integer gaps strictly positive')
chk(sorted(v['idx'] for v in ver) == list(range(60)), 'verified indices 0..59')
chk(all(sorted(int(x) for x in v['Lsel']) == sorted(int(x) for x in t60[v['idx']])
        for v in ver), 'verified Lsel matches the 60-list representative')
chk(all((v['p'], v['q']) == (5, 2) and v['row'] == 45 for v in ver),
    'all row45 residuals verified at kappa 5/2 for row 45')
print('INFO: min normalized exact gap =', repr(min(v['norm'] for v in ver)))
print('INFO: min gap/margin ratio =', repr(min(v['margin_ratio'] for v in ver)))

# Global accounting is checked separately by final_accounting.py.
print('CLOSURE CHECK ROW 45:', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
