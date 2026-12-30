#!/usr/bin/env python3
"""Independent S6b node-tree and gap implementation (accepted S6b constants)."""
from itertools import combinations_with_replacement, permutations, product
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json, importlib.util

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location('joint_prefix_check_lib', str(ROOT / 'artifacts/joint_prefix/check.py'))
J = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(J)
D, H, A, B, C = J.D, J.H, J.A, J.B, J.C
GRID = tuple(product(range(3), range(7), range(9)))

def patterns():
    return [v for v in combinations_with_replacement(range(8), 4)
            if sum(x.bit_count() for x in v) == 4]

def image(v, perm):
    return tuple(sorted(sum(((mask >> i) & 1) << perm[i] for i in range(3)) for mask in v))

def shapes():
    pats = patterns()
    out = []
    for t, u in product(pats, repeat=2):
        if (t, u) == min((image(t, p), image(u, p)) for p in permutations(range(3))):
            out.append((t + (0,)*3, u + (0,)*5))
    return out

def normalize(t, u, edges):
    images = []
    for order in permutations(edges):
        names = [{}, {}]
        new = []
        for edge in order:
            for labels, colors, v in zip(names, (t, u), edge):
                if v not in labels:
                    labels[v] = next(i for i, c in enumerate(colors)
                                     if c == colors[v] and i not in labels.values())
            new.append((names[0][edge[0]], names[1][edge[1]]))
        images.append(tuple(sorted(new)))
    return min(images)

def groups(t, u, edges):
    return [[i if any(e[j] == i for e in edges) else 10 + v
             for i, v in enumerate(colors)] for j, colors in enumerate((t, u))]

def expand(t, u, edges, values):
    yid, zid = groups(t, u, edges)
    ids = {}
    w = {}
    for i, j, k in GRID:
        if ((t[j] | u[k]) >> i) & 1 or (j, k) in edges:
            w[i, j, k] = 0
        else:
            index = ids.setdefault((i, yid[j], zid[k]), len(ids))
            w[i, j, k] = values[index]
    if len(ids) != len(values) or min(values) < 0:
        raise ValueError('invalid table')
    return w

def gap5(w, remaining):
    plane = [Counter() for _ in range(3)]
    line = [Counter() for _ in range(3)]
    for p, v in w.items():
        for i in range(3):
            plane[i][p[i]] += v
            line[i][p[:i]+p[i+1:]] += v
    planes = sum(max(d.values()) for d in plane)
    lines = sum(max(d.values()) for d in line)
    excess = joint = 0
    for p, weight in w.items():
        e = sum(line[i][p[:i]+p[i+1:]] for i in range(3)) - weight
        excess = max(excess, e)
        joint = max(joint, 5*e + sum(plane[i][p[i]] for i in range(3)))
    peak = max(w.values())
    mass = sum(w.values()) - remaining * max(line[0].values()) - 4*peak
    return (5*(D-H)*mass - (5*A-D)*planes - 5*(B-D)*excess - D*joint
            - 5*(A+B)*(lines+peak) - 20*C*peak)

def key(t, u, edges):
    return ''.join(map(str, t[:4]+u[:4])) + ''.join(f'{y}{z}' for y, z in edges)

def parts(code):
    s = code[8:]
    return code[:8], tuple((int(s[i]), int(s[i+1])) for i in range(0, len(s), 2))

@lru_cache(maxsize=None)
def root_tu(code):
    for t, u in shapes():
        if key(t, u, ()) == code:
            return t, u
    raise KeyError(code)

@lru_cache(maxsize=None)
def node_data(code):
    root, edges = parts(code)
    t, u = root_tu(root)
    E = set(edges)
    R = [(i, j, k) for i, j, k in GRID if (((t[j] | u[k]) >> i) & 1) == 0 and (j, k) not in E]
    return t, u, edges, R

@lru_cache(maxsize=None)
def children(code):
    root, edges = parts(code)
    t, u = root_tu(root)
    yid, zid = groups(t, u, edges)
    out = []
    seen = set()
    for y, z in product(set(yid), set(zid)):
        pair = (yid.index(y), zid.index(z))
        if pair not in edges:
            ne = normalize(t, u, edges + (pair,))
            nc = key(t, u, ne)
            if nc not in seen:
                seen.add(nc); out.append(nc)
    return tuple(out)

def load_tables():
    base = {}
    for row in (ROOT / 'artifacts/joint_prefix/weights.txt').read_text().splitlines():
        c, v = row.split()
        base[c] = None if v == '-' else v
    new = {}
    for row in (ROOT / 'research/p7_allslab_threshold/data/new_certs.txt').read_text().splitlines():
        c, v = row.split()
        new[c] = v
    s14 = json.load(open(ROOT / 'research/p7_structural_round3/s6b_rows.json'))
    return base, new, s14
