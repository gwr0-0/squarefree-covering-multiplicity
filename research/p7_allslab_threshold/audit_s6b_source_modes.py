#!/usr/bin/env python3
"""Check k=0/k=1 S6b closures under base, base+new, and all sources."""
import sys, json, time
from pathlib import Path
from functools import lru_cache
from itertools import combinations
sys.path.insert(0, str(Path(__file__).resolve().parent))
import s6b_lib as L
ROOT = Path(__file__).resolve().parents[2]
base, new, s14 = L.load_tables()
ROOTS_NON = tuple(r for r in (L.key(t, u, ()) for t, u in L.shapes()) if r != '11112222')
D = L.D

def run(mode, k0=True, k1_triples=()):
    @lru_cache(maxsize=None)
    def tabs(code):
        root, edges = L.parts(code)
        t, u = L.root_tu(root)
        srcs = []
        if base.get(code) is not None:
            srcs.append(list(map(int, base[code].split(','))))
        if mode in ('base_new', 'all') and code in new:
            srcs.append(list(map(int, new[code].split(','))))
        if mode == 'all' and code in s14:
            srcs.append(s14[code]['weights'])
        out = []
        for vals in srcs:
            w = L.expand(t, u, edges, vals)
            g = L.gap5(w, 4 - len(edges))
            sums = []
            for i in range(3):
                arr = [0] * (3, 7, 9)[i]
                for p, val in w.items():
                    arr[p[i]] += val
                sums.append(tuple(arr))
            out.append((g, tuple(sums)))
        return tuple(out)
    if k0:
        @lru_cache(maxsize=None)
        def ok0(code):
            for g, sums in tabs(code):
                if g * 1089 > 5 * D * sums[0].__len__() * 0:
                    pass
            # total sum is sum over all coordinates; sum of z-plane sums
            for g, sums in tabs(code):
                S = sum(sums[2])
                if g * 1089 > 5 * D * S:
                    return True
            root, edges = L.parts(code)
            if len(edges) >= 4:
                return False
            return all(ok0(c) for c in L.children(code))
        failures = [r for r in ROOTS_NON if not ok0(r)]
        print('mode', mode, 'k0 failures', len(failures), failures[:3])
    if k1_triples:
        @lru_cache(maxsize=None)
        def best(code, i, v):
            bestv = None
            for g, sums in tabs(code):
                if g <= 0: continue
                S = sums[i][v]
                if S == 0: return ('inf',)
                den = 5 * D * S
                if bestv is None or g * bestv[1] > bestv[0] * den:
                    bestv = (g, den)
            return bestv
        @lru_cache(maxsize=None)
        def ok(code, i, v, p):
            b = best(code, i, v)
            if b is not None:
                if b[0] == 'inf': return True
                if b[0] * p > b[1]: return True
            root, edges = L.parts(code)
            if len(edges) >= 4: return False
            return all(ok(c, i, v, p) for c in L.children(code))
        q = (3, 7, 9); d = {4:9,5:11,6:15,7:13,8:15,9:21,10:25,11:11,12:15}
        closed = []
        for T in k1_triples:
            i = [x for x in T if x <= 3][0] - 1
            p = 1
            for x in T:
                if x >= 4: p *= d[x]
            if all(all(ok(r, i, v, p) for r in ROOTS_NON) for v in range((3,7,9)[i])):
                closed.append(T)
        print('mode', mode, 'k1 closed', len(closed), 'of', len(k1_triples))
        return closed

# k0
run('base')
run('base_new')
run('all')

# k1: all 76 bad triples
q=(3,7,9)
def sT(T):
    r=1
    for i in range(1,4):
        if i not in T: r*=q[i-1]
    return r
def pT(T):
    r=1; d={4:9,5:11,6:15,7:13,8:15,9:21,10:25,11:11,12:15}
    for x in T:
        if x>=4: r*=d[x]
    return r
k1=[T for T in combinations(range(1,13),3) if sum(1 for i in T if i<=3)==1 and 9*sT(T)>pT(T)]
assert len(k1)==76
for mode in ('base','base_new','all'):
    t=time.time(); closed=run(mode, k0=False, k1_triples=k1); print('  time',mode,time.time()-t)
