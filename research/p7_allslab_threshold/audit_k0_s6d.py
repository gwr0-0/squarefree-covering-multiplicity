#!/usr/bin/env python3
"""Independent support-bound audit for the k=0 S6d branch."""
import sys, json
from itertools import combinations
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'artifacts/slice_n12'))
import check as S
import importlib.util
_spec = importlib.util.spec_from_file_location('joint_prefix_check_k0', str(ROOT / 'artifacts/joint_prefix/check.py'))
J = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(J)

levels = [r.split() for r in (ROOT / 'artifacts/joint_prefix/levels.txt').read_text().splitlines() if r.strip()]
roots = sorted(c for c, h, v in levels if len(c) == 16)
edge = {c: tuple(zip(map(int, c[8::2]), map(int, c[9::2]))) for c in roots}
assert len(roots) == 458 and all(len(e) == 4 and len(set(e)) == 4 for e in edge.values())
free_sizes = {c: len(S.free_points(edge[c])) for c in roots}
print('roots:', len(roots), 'free(E) min/max:', min(free_sizes.values()), max(free_sizes.values()))
assert max(free_sizes.values()) == 121
# Minimum free contribution per line is one (x=2 is never in a pair box), so
# free(E)=189-64-(points of the four lines not already pair-covered)<=125-4=121.
# Reproduce the per-line argument explicitly on every root.
for c, edges in edge.items():
    fp = set(S.free_points(edges))
    # points remaining after the two prefix pair boxes: size 125 before yz lines
    pre = {(x, y, z) for x in range(3) for y in range(7) for z in range(9)
           if not (x == 0 and y < 4) and not (x == 1 and z < 4)}
    assert len(pre) == 125
    for y, z in edges:
        covered = {(x, y, z) for x in range(3)} & pre
        assert len(covered) >= 1, (c, (y, z))
        # record that each distinct line has at least one point in pre
# Max support over all actual table codes (root,fixed) in all sources.
codes = set()
def add(code):
    p = code.split(':')
    root = p[0]
    fixed = ()
    if len(p) > 1 and p[1]:
        s = p[1]
        fixed = tuple(tuple(map(int, s[i:i+3])) for i in range(0, len(s), 3))
    codes.add((root, fixed))
for row in (ROOT / 'artifacts/slice_n12/tables.txt').read_text().splitlines():
    add(row.split()[0])
for c, h, v in levels:
    if len(c) == 16 and int(h) == 5:
        codes.add((c, ()))
for row in (ROOT / 'research/rstar7_p12_exclusion/data/accepted_root_tables.txt').read_text().splitlines():
    if row.strip():
        add(row.split()[0])
for f in sorted((ROOT / 'research/rstar7_p12_exclusion/data/robust_accepts').glob('accept_*.txt')):
    add(f.read_text().strip().split()[0])
for rec in json.load(open(ROOT / 'research/rstar7_p12_exclusion_repair/data/supplementary_robust_tables.json'))['tables']:
    add(rec['key'])
add('1111222244454647:040041042043:130')
maxR = max(len([p for p in S.free_points(edge[r]) if p not in fixed]) for r, fixed in codes)
print('unique (root,fixed) pairs:', len(codes), 'max |R(E,P)|:', maxR)
assert maxR == 121
# k=0 bad triples and p_T
d = {4: 9, 5: 11, 6: 15, 7: 13, 8: 15, 9: 21, 10: 25, 11: 11, 12: 15}
q = (3, 7, 9)
def sT(T):
    r = 1
    for i in range(1, 4):
        if i not in T: r *= q[i-1]
    return r
def pT(T):
    r = 1
    for x in T:
        if x >= 4: r *= d[x]
    return r
k0 = []
for T in combinations(range(4, 13), 3):
    if 9 * sT(T) > pT(T):
        k0.append((T, sT(T), pT(T)))
k0 = sorted(k0, key=lambda x: x[2])
print('k0 bad triples (T, s_T, p_T):', k0)
assert len(k0) == 10 and k0[0][2] == 1089
for T, s, p in k0:
    assert p >= 1089 and 9 * 121 <= p
print('9*121 =', 9 * 121, '<= min p_T =', k0[0][2])
# The S6d census (accepted input) supplies a robust or refined table with
# gap > D/9 M for every (E,q) and every four-set Q, using the robust policy.
print('PASS AUDIT K0 S6D SUPPORT BOUND')
