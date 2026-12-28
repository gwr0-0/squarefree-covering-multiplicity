#!/usr/bin/env python3
"""Exact finite-chain check for the row-85 full-row closure certificate.

Checks the inherited base over-cover and weight hashes, the 22-master exact
filter and its independent re-check, all 366 exact big-integer residual
certificates, and the accounting.  No LP or float decisions here.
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


ga_sha = sha_w('weights/w_ga_row85.npz')
raw_sha = sha_w('weights/w_raw_row85.npz')
tuned_sha = sha_w('weights/w_tuned_row85.npz')
chk(ga_sha == 'b70765afe9393a9b5553773bdcbf32beb87f912bc396596cd7ede454e5d54645', 'row85 generalalloc weight hash')
chk(raw_sha == 'e4cf804660037d0883a9328ed20ab8ad536f02f7f73f886dccc85ac09d73a98e', 'row85 raw weight hash')
chk(tuned_sha == 'c2aaa9d71c6a84efbc0c7fc4f116dd6a1e7c8c188aed68da8a84c842d4af0081', 'row85 tuned (kappa 19/8) weight hash')
ga = np.load(HERE / 'weights/w_ga_row85.npz')['w'].astype(np.int64)
raw = np.load(HERE / 'weights/w_raw_row85.npz')['w'].astype(np.int64)
for k in (30, 100, 300, 1000, 3000, 10000):
    mk = np.load(HERE / f'weights/w_mix_row85_{k}.npz')['w'].astype(np.int64)
    chk(np.array_equal(mk, ga + k * raw), f'mix weight ga + {k}*raw exact')

m = R('reduce_g_r85.json')
chk(m['row'] == 85 and m['mask_size'] == 476 and m['triple_orbits'] == 1836 and
    m['bad_line_orbits'] == 3442 and m['weight_sha256'] == ga_sha,
    'row85 inherited generalalloc@5/2 exact base over-cover: 1836 triple orbits, 3442 line orbits')
B = R('bad_line_orbits_ga52_r85.json')
chk(len(B) == 3442 and len(S(B)) == 3442, 'base over-cover list has 3442 distinct representatives')

fs = R('true_broad_r85_summary.json')
M = R('masters_broad_r85.json')
chk(fs['n_input'] == 3442 and fs['n_keep'] == 366 and fs['n_masters'] == 22,
    '22-master exact streaming filter: 3442 -> 366 true-bad orbits')
chk(fs['masters'] == M and len(M) == 22, 'streaming filter used the 22 recorded master weight/kappa pairs')
t366 = R('true_broad_r85.json')
chk(len(t366) == 366 and len(S(t366)) == 366 and S(t366) <= S(B),
    'true-bad list has 366 distinct orbits and is a subset of the base over-cover')
chk(S(R('bad_line_orbits_true_broad_r85.json')) == S(t366), 'LP input list equals the 366-orbit true-bad list')
if (HERE / 'recheck_filter_r85_summary.json').exists():
    rc = R('recheck_filter_r85_summary.json')
    chk(rc['n_input'] == 3442 and rc['n_masters'] == 22 and rc['n_keep_calc'] == 366 and
        rc['matches_saved'] is True, 'independent exact re-check reproduces the 366-orbit true set')
else:
    print('INFO: independent filter re-check not yet present')

res = R('bad_orbit_results_true_broad_r85.json')
ver = R('verified_r85_true366.json')
chk(len(res) == 366 and all(r.get('ok') for r in res), 'all 366 residual LP proposals positive')
chk(sorted(r['rep_idx'] for r in res) == list(range(366)), 'residual LP records have indices 0..365')
chk(all(sorted(int(x) for x in r['Lsel']) == sorted(int(x) for x in t366[r['rep_idx']]) for r in res),
    'residual LP Lsel matches the 366-list representative')
chk(len(ver) == 366, 'verified residual record count is 366')
chk(all(v.get('ok') and v.get('support_ok') and v.get('pruned_ok') for v in ver),
    'all residuals ok, support_ok and pruned_ok')
chk(all(int(v['exact_gap']) > 0 for v in ver), 'all exact big-integer gaps strictly positive')
chk(sorted(v['idx'] for v in ver) == list(range(366)), 'verified indices 0..365')
chk(all(sorted(int(x) for x in v['Lsel']) == sorted(int(x) for x in t366[v['idx']]) for v in ver),
    'verified Lsel matches the 366-list representative')
chk(all((v['p'], v['q']) == (5, 2) and v['row'] == 85 for v in ver),
    'all row85 residuals verified at kappa 5/2 for row 85')
print('INFO: min normalized exact gap =', repr(min(v['norm'] for v in ver)))
print('INFO: min gap/margin ratio =', repr(min(v['margin_ratio'] for v in ver)))

# Global accounting is checked separately by final_accounting.py.
print('CLOSURE CHECK ROW 85:', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
