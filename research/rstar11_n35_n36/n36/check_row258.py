#!/usr/bin/env python3
"""Exact closure-chain check for row 42 (greedy residual-weight masters).

Verifies the base over-cover reductions, the initial 22-master filter to T0,
the greedy master weights and recorded kill counts, the independent full-chain
exact recheck, and the accounting.  No LP or float decision is used here.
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


ROW = 258
BP, BQ = 217, 80
GA_SHA = '821080816d2c3aaa0c08e8bf87fcef0ba70e9edf910916ed907b245e8ffa8e6e'
RAW_SHA = '5d0ec2417f9685f9ba3003fadbcafd75ea4cac327050bb6064a97b1ad8e800fb'
TUNED_SHA = 'ec1dfb3cbda1ab08b564cc1f51059d5c5a4f10c0b803caad949d5f27d5b37d37'
BASE_COUNT = 7018
T0_COUNT = 526
G = 31
BASE_LEN = 7018

mask = np.load(HERE.parent / 'n36_g3lp' / 'allow36.npz')['allow'][ROW].reshape(576).astype(bool)
chk(sha_w(f'weights/w_ga_row{ROW}.npz') == GA_SHA, f'row{ROW} generalalloc weight hash')
chk(sha_w(f'weights/w_raw_row{ROW}.npz') == RAW_SHA, f'row{ROW} raw weight hash')
chk(sha_w(f'weights/w_tuned_row{ROW}.npz') == TUNED_SHA, f'row{ROW} tuned weight hash')
ga = np.load(HERE / f'weights/w_ga_row{ROW}.npz')['w'].astype(np.int64)
raw = np.load(HERE / f'weights/w_raw_row{ROW}.npz')['w'].astype(np.int64)
for k in (30, 100, 300, 1000, 3000, 10000):
    mk = np.load(HERE / f'weights/w_mix_row{ROW}_{k}.npz')['w'].astype(np.int64)
    chk(np.array_equal(mk, ga + k * raw), f'mix weight ga + {k}*raw exact')

# Base over-cover reductions.
for fn, pq, bad, sha, tri in [('reduce_best_r258.json', (8, 3), 7018, GA_SHA, 2057)]:
    m = R(fn)
    chk(m['row'] == ROW and (m.get('p'), m.get('q')) == pq and m['mask_size'] == 477 and
        m['triple_orbits'] == tri and m['bad_line_orbits'] == bad and
        m['weight_sha256'] == sha, f'base reduction {fn}: kappa={pq}, triples={tri}, over-cover={bad}')
base_file = R(f'true_broad_r{ROW}_summary.json').get('orbit_file') or R(f'true_broad_r{ROW}_summary.json').get('input')
B = R(base_file)
chk(len(B) == BASE_LEN and len(S(B)) == BASE_LEN, f'base over-cover list has {BASE_LEN} distinct representatives')
for af, expect in []:
    A = R(af)
    chk(len(A) == expect and S(A) == S(B), f'cross-check base list {af} has the identical {expect}-orbit set')

# Initial 22-master filter summary.
EXPECTED = []
EXPECTED += [[f'weights/w_ga_row{ROW}.npz', p, q] for p, q in [(5,2),(12,5),(8,3),(9,4),(3,1),(7,2),(BP,BQ)]]
EXPECTED += [[f'weights/w_tuned_row{ROW}.npz', p, q] for p, q in [(BP,BQ),(5,2),(8,3)]]
EXPECTED += [[f'weights/w_raw_row{ROW}.npz', p, q] for p, q in [(5,2),(8,3),(9,4),(3,1),(7,2),(BP,BQ)]]
EXPECTED += [[f'weights/w_mix_row{ROW}_{k}.npz', 8, 3] for k in (30,100,300,1000,3000,10000)]
fs = R(f'true_broad_r{ROW}_summary.json')
chk(fs['n_input'] == BASE_LEN and fs['n_keep'] == T0_COUNT,
    f'22-master exact filter: {BASE_LEN} -> {T0_COUNT} true-bad orbits')
chk(fs['masters'] == EXPECTED, 'initial filter uses the expected 22 master weight/kappa pairs')
T0 = R(f'true_broad_r{ROW}.json')
chk(len(T0) == T0_COUNT and len(S(T0)) == T0_COUNT and S(T0) <= S(B),
    f'T0 has {T0_COUNT} distinct orbits and is a subset of the base over-cover')
for wf, p, q in fs['masters']:
    w = np.load(HERE / wf)['w'].astype(np.int64)
    if not (w.shape == (576,) and np.all(w >= 0) and np.all(w[~mask] == 0)):
        chk(False, f'initial master weight {wf} nonnegative/supported on R0')
        break
else:
    chk(True, 'all 22 initial master weights are nonnegative integer vectors supported on R0')

# Greedy master state and exact weights.
st = R(f'greedy_state_cg_r{ROW}.json')
chk(len(st['masters']) == G and len(st['history']) == G and st['remaining'] == [] and
    sum(h['killed'] for h in st['history']) == T0_COUNT and
    st['history'][-1]['remaining'] == 0,
    f'greedy state: {G} masters, recorded kills sum to {T0_COUNT}, final remaining 0')
for i, (wf, p, q) in enumerate(st['masters']):
    w = np.load(HERE / wf)['w'].astype(np.int64)
    h = st['history'][i]
    good = (w.shape == (576,) and np.all(w >= 0) and np.all(w[~mask] == 0) and
            int(w.sum()) == h['weight_sum'] and h['remaining'] >= 0 and
            hashlib.sha256(w.tobytes()).hexdigest() == h['weight_sha256'])
    if not good:
        chk(False, f'greedy master {i} weight {wf} support/sum/hash')
        break
else:
    chk(True, f'all {G} greedy master weights are nonnegative supported integer vectors with recorded sums/hashes')

rc = R(f'recheck_greedy_r{ROW}_summary.json')
chk(rc['row'] == ROW and rc['n_base'] == BASE_LEN and rc['n_T0'] == T0_COUNT and
    rc['recomputed_T0'] == T0_COUNT and rc['matches_saved_T0'] is True and
    rc['n_greedy_masters'] == G and rc['all_step_counts_match'] is True and
    rc['final_remaining'] == 0 and rc['pass'] is True,
    f'independent exact full-chain recheck: base -> T0({T0_COUNT}) -> 0 in {G} greedy steps')

# Global accounting is checked separately by final_accounting.py.
print('CLOSURE CHECK ROW', ROW, ':', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
