#!/usr/bin/env python3
"""Cross-check independent S6b tree/gap implementation against accepted data."""
import sys, json, importlib.util
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import s6b_lib as L
ROOT = Path(__file__).resolve().parents[2]
base, new, s14 = L.load_tables()
_spec = importlib.util.spec_from_file_location('accepted_s6b', str(ROOT / 'artifacts/joint_prefix/check.py'))
A = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(A)

roots = [L.key(t, u, ()) for t, u in L.shapes()]
assert len(roots) == 326
# Reproduce the accepted check's visited node set: recurse only where base has '-'.
seen = set()
stack = [r for r in roots if r != '11112222']
while stack:
    c = stack.pop()
    if c in seen:
        continue
    seen.add(c)
    if c not in base:
        raise ValueError(('base missing node', c))
    if base[c] is None:
        stack.extend(L.children(c))
print('visited nodes by base - branch rule:', len(seen), 'base rows:', len(base), 'equal:', seen == set(base))
assert seen == set(base) and len(seen) == 1380

mism = []
n = 0
for code, vals in base.items():
    if vals is None:
        continue
    root, edges = L.parts(code)
    t, u = L.root_tu(root)
    valslist = list(map(int, vals.split(',')))
    w = L.expand(t, u, edges, valslist)
    g = L.gap5(w, 4 - len(edges))
    wa = A.expand(t, u, edges, valslist)
    ga = A.gap5(wa, 4 - len(edges))
    if w != wa or g != ga:
        mism.append((code, 'base', g, ga))
    n += 1
for code, vals in new.items():
    root, edges = L.parts(code)
    t, u = L.root_tu(root)
    valslist = list(map(int, vals.split(',')))
    w = L.expand(t, u, edges, valslist)
    g = L.gap5(w, 4 - len(edges))
    wa = A.expand(t, u, edges, valslist)
    ga = A.gap5(wa, 4 - len(edges))
    if w != wa or g != ga:
        mism.append((code, 'new', g, ga))
    n += 1
for code, rec in s14.items():
    root, edges = L.parts(code)
    t, u = L.root_tu(root)
    w = L.expand(t, u, edges, rec['weights'])
    g = L.gap5(w, 4 - len(edges))
    wa = A.expand(t, u, edges, rec['weights'])
    ga = A.gap5(wa, 4 - len(edges))
    if w != wa or g != ga or g != rec['int_gap5']:
        mism.append((code, 's14', g, ga, rec['int_gap5']))
    n += 1
print('tables cross-checked:', n, 'mismatches:', len(mism), mism[:3])
assert not mism
print('PASS S6B TREE/GAP CROSS-CHECK')
