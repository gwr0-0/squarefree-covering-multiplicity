#!/usr/bin/env python3
"""Independent exact-sum S6b closure for all 76 bad k=1 triples."""
from functools import lru_cache
from itertools import combinations
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import s6b_lib as L

ROOT = Path(__file__).resolve().parents[2]
D = L.D
base, new, s14 = L.load_tables()
ROOTS = [L.key(t, u, ()) for t, u in L.shapes()]
ROOTS_NON = tuple(r for r in ROOTS if r != '11112222')
q = (3, 7, 9, 13, 15, 19, 25, 27, 33, 37, 39, 43)
d = {4: 9, 5: 11, 6: 15, 7: 13, 8: 15, 9: 21, 10: 25, 11: 11, 12: 15}
def pT(T):
    r = 1
    for x in T:
        if x >= 4: r *= d[x]
    return r

@lru_cache(maxsize=None)
def node_tables(code):
    root, edges = L.parts(code)
    t, u = L.root_tu(root)
    srcs = []
    if base.get(code) not in (None, '-'):
        srcs.append(('base', list(map(int, base[code].split(',')))))
    if code in new:
        srcs.append(('new', list(map(int, new[code].split(',')))))
    if code in s14:
        srcs.append(('s14', s14[code]['weights']))
    out = []
    for src, vals in srcs:
        w = L.expand(t, u, edges, vals)
        g = L.gap5(w, 4 - len(edges))
        sums = []
        for i in range(3):
            arr = [0] * (3, 7, 9)[i]
            for p, val in w.items():
                arr[p[i]] += val
            sums.append(tuple(arr))
        out.append((src, g, tuple(sums)))
    return tuple(out)

@lru_cache(maxsize=None)
def best_ratio(code, i, v):
    """Return (g, 5D*S) maximizing g/(5D*S); ('inf',) if S=0 and g>0."""
    best = None
    for src, g, sums in node_tables(code):
        if g <= 0:
            continue
        S = sums[i][v]
        if S == 0:
            return ('inf',)
        den = 5 * D * S
        if best is None or g * best[1] > best[0] * den:
            best = (g, den)
    return best

@lru_cache(maxsize=None)
def closes(code, i, v, p):
    b = best_ratio(code, i, v)
    if b is None:
        return False
    if b[0] == 'inf':
        return True
    return b[0] * p > b[1]

@lru_cache(maxsize=None)
def can_close(code, i, v, p):
    if closes(code, i, v, p):
        return True
    root, edges = L.parts(code)
    if len(edges) >= 4:
        return False
    return all(can_close(nc, i, v, p) for nc in L.children(code))

# all bad k=1 triples, from the threshold census
bad3 = []
for T in combinations(range(1, 13), 3):
    s = 1
    for j in range(1, 4):
        if j not in T: s *= q[j-1]
    p = pT(T)
    if 9 * s > p and sum(1 for i in T if i <= 3) == 1:
        bad3.append(T)
assert len(bad3) == 76
print('bad k=1 triples:', len(bad3), flush=True)

closed = []
open_list = []
details = {}
t0 = time.time()
for T in bad3:
    i = [x for x in T if x <= 3][0] - 1
    p = pT(T)
    ok = True
    witness = None
    for v in range((3, 7, 9)[i]):
        for r in ROOTS_NON:
            if not can_close(r, i, v, p):
                ok = False
                witness = (i, v, r)
                break
        if not ok:
            break
    details[T] = dict(p=p, coord=i + 1, ok=ok, witness=witness)
    (closed if ok else open_list).append(T)
    print(T, 'p', p, 'coord', i + 1, ok, witness, flush=True)
print('SUMMARY k1 total', len(bad3), 'closed', len(closed), 'open', len(open_list), 'elapsed', time.time() - t0)
status = json.load(open(ROOT / 'research/p7_allslab_threshold/data/bad_triple_status.json'))
reported = sorted(tuple(x['T']) for x in status['k1'])
print('closed == reported 33:', sorted(closed) == reported)
print('closed:', sorted(closed))
print('open:', sorted(open_list))
assert sorted(closed) == reported and len(closed) == 33 and len(open_list) == 43
# Also compute the best S6d status for these 76 using independently computed thresholds.
s6d = json.load(open(ROOT / '.work/p7_allslab_threshold_audit/s6d_threshold_results.json'))
thr = {int(k): v for k, v in s6d['true_combined_threshold_by_coord'].items()}
# use exact fractions
from fractions import Fraction
thr_f = {int(k): Fraction(v) for k, v in s6d['true_combined_threshold_by_coord'].items()}
s6d_pass = []
for T in bad3:
    i = [x for x in T if x <= 3][0] - 1
    p = pT(T)
    if p * thr_f[i].denominator > thr_f[i].numerator:
        s6d_pass.append(T)
print('S6d-passing k=1 triples (true threshold):', len(s6d_pass))
print('closed by S6b & S6d:', len(set(closed) & set(s6d_pass)))
extra_s6d = sorted(set(s6d_pass) - set(closed))
print('S6d-pass but S6b-fail:', extra_s6d)
assert set(closed) <= set(s6d_pass)
json.dump(dict(closed=[list(t) for t in sorted(closed)],
               open=[list(t) for t in sorted(open_list)],
               s6d_pass=[list(t) for t in sorted(s6d_pass)],
               s6b_fail_s6d_pass=[list(t) for t in extra_s6d],
               details={str(k): v for k, v in details.items()}),
          open(ROOT / '.work/p7_allslab_threshold_audit/s6b_k1_results.json', 'w'), indent=1)
print('PASS AUDIT S6B K1 EXACT-SUM CLOSURE')
