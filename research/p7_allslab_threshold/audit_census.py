#!/usr/bin/env python3
"""Independent census of the threshold 9*s_T <= p_T for all T subset [12]."""
from itertools import combinations
from math import prod
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
q = (3, 7, 9, 13, 15, 19, 25, 27, 33, 37, 39, 43)
d = {4: 9, 5: 11, 6: 15, 7: 13, 8: 15, 9: 21, 10: 25, 11: 11, 12: 15}

def s_T(T):
    return prod(q[i-1] for i in (1, 2, 3) if i not in T)

def p_T(T):
    return prod(d[j] for j in T if j >= 4)

all_info = {}
for size in range(13):
    for T in combinations(range(1, 13), size):
        T = tuple(T)
        s, p = s_T(T), p_T(T)
        all_info[T] = (s, p, 9 * s <= p)

by_size = {}
for size in range(13):
    rows = [v for k, v in all_info.items() if len(k) == size]
    by_size[size] = dict(total=len(rows), good=sum(1 for s, p, g in rows if g), bad=sum(1 for s, p, g in rows if not g))

c3 = [k for k in all_info if len(k) == 3]
good3 = sorted(k for k in c3 if all_info[k][2])
bad3 = sorted(k for k in c3 if not all_info[k][2])
prefix_split = {}
for k in range(4):
    sub = [t for t in c3 if sum(1 for i in t if i <= 3) == k]
    prefix_split[k] = dict(total=len(sub), good=sum(1 for t in sub if all_info[t][2]), bad=sum(1 for t in sub if not all_info[t][2]))

# exact equality locations
eq = sorted(k for k, (s, p, g) in all_info.items() if 9 * s == p)
max_good_ratio = max((s / p, t) for t, (s, p, g) in all_info.items() if len(t) == 3 and g)
min_bad_ratio = min((s / p, t) for t, (s, p, g) in all_info.items() if len(t) == 3 and not g)
# compare against saved round-2 JSON (analysis output)
saved = json.load(open(ROOT / 'research/p7_allslab_threshold/data/slab_threshold_extension.json'))
saved_good = [tuple(x) for x in saved['c3_good_sets']]
saved_bad = [tuple(x) for x in saved['c3_bad_sets']]

checks = {
    'all_4sets_good_and_495': by_size[4]['total'] == 495 and by_size[4]['good'] == 495,
    'c3_106_good_114_bad': by_size[3]['total'] == 220 and by_size[3]['good'] == 106 and by_size[3]['bad'] == 114,
    'c_le2_none_good': all(by_size[c]['good'] == 0 for c in (0, 1, 2)),
    'c_ge5_all_good': all(by_size[c]['good'] == by_size[c]['total'] for c in range(5, 13)),
    'prefix_split_0_74_10_1_32_76_2_0_27_3_0_1': prefix_split == {
        0: dict(total=84, good=74, bad=10), 1: dict(total=108, good=32, bad=76),
        2: dict(total=27, good=0, bad=27), 3: dict(total=1, good=0, bad=1)},
    'all_good3_avoid_coord1': all(1 not in t for t in good3),
    'all_good3_have_at_most_one_prefix': all(sum(1 for i in t if i <= 3) <= 1 for t in good3),
    'saved_good_list_matches': good3 == sorted(saved_good),
    'saved_bad_list_matches': bad3 == sorted(saved_bad),
    'equality_two_sets_1234_and_349': eq == [(1, 2, 3, 4), (3, 4, 9)],
    'max_good_ratio': abs(max_good_ratio[0] - 1/9) < 1e-15 and max_good_ratio[1] == (3, 4, 9),
    'min_bad_ratio': abs(min_bad_ratio[0] - 9/77) < 1e-15,
    'min_bad_ratio_two_sets': sorted(t for t in bad3 if all_info[t][0] * 77 == 9 * all_info[t][1]) == [(2, 5, 9), (2, 9, 11)],
    'max_bad_ratio_sets': sorted(t for t in bad3 if all_info[t][0] == all_info[t][1]) == [(1, 2, 3), (1, 2, 4)],
    'bad3_with_coord1_55': sum(1 for t in bad3 if 1 in t) == 55,
}
print('q =', q)
print('d =', d)
print('by_size =', by_size)
print('c3 prefix split =', prefix_split)
print('equality 9s=p =', eq)
print('max good c3 ratio =', max_good_ratio)
print('min bad c3 ratio =', min_bad_ratio)
print('c3 good count =', len(good3), 'bad count =', len(bad3))
print('good3 =', good3)
print('bad3 =', bad3)
for k, v in checks.items():
    print(('PASS' if v else 'FAIL'), k)
assert all(checks.values())

# k=0/1 bad triple counts and remaining list consistency with round-3 status
status = json.load(open(ROOT / 'research/p7_allslab_threshold/data/bad_triple_status.json'))
k0 = [tuple(r['T']) for r in status['k0']]
k1 = [tuple(r['T']) for r in status['k1']]
rem = [tuple(r['T']) for r in status['remaining']]
assert sorted(k0) == sorted(t for t in bad3 if sum(1 for i in t if i <= 3) == 0)
# status lists are exclusion lists, not an exhaustive k-split: k0 (all k=0 bad),
# k1 (33 newly excluded k=1), remaining (43 k=1 + 27 k=2 + 1 k=3).
assert len(k0) == 10 and all(sum(1 for i in t if i <= 3) == 0 for t in k0)
assert len(k1) == 33 and all(sum(1 for i in t if i <= 3) == 1 for t in k1)
assert len(rem) == 71
assert all(sum(1 for i in t if i <= 3) >= 1 for t in rem)
from collections import Counter
rc = Counter(sum(1 for i in t if i <= 3) for t in rem)
assert rc == {1: 43, 2: 27, 3: 1}, rc
assert len(set(k0) | set(k1) | set(rem)) == 114 and (set(k0) | set(k1) | set(rem)) == set(bad3)
print('PASS k0/k1/remaining partition of the 114 bad triples:', len(k0), len(k1), len(rem), 'remaining k-split', dict(rc))
print('PASS 106 good + 10 k0 + 33 k1 =', 106 + len(k0) + len(k1), 'excluded;', len(rem), 'remaining')
print('PASS AUDIT CENSUS')
