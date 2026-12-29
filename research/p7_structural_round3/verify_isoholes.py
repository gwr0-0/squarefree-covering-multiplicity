#!/usr/bin/env python3
"""Exact integer verification of all S6b integer certificates and of the node aggregation.

For every table in s6b_rows.json, re-expand the integer weight vector with the tracked
artifacts/joint_prefix/check.py and recompute gap5, M and gap5/(5M).  Then reproduce the
1380-node DFS and the legal union/padding rule |E union E0| <= 4, using only the
integer-verified ratios.  All arithmetic here is exact Python integer / Fraction.
"""
import importlib.util, json
from fractions import Fraction
from pathlib import Path
from collections import defaultdict
from math import gcd

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('J', ROOT/'artifacts'/'joint_prefix'/'check.py')
J = importlib.util.module_from_spec(spec); spec.loader.exec_module(J)
HERE = Path(__file__).resolve().parent


def parse(code):
    t = tuple(map(int, code[:4])) + (0,)*3
    u = tuple(map(int, code[4:8])) + (0,)*5
    edges = tuple((int(code[i]), int(code[i+1])) for i in range(8, len(code), 2))
    return t, u, edges


def main():
    recs = json.loads((HERE/'s6b_rows.json').read_text())
    assert len(recs) == 1243
    ratios = {}
    worst_row = None
    for code, r in recs.items():
        t, u, edges = parse(code)
        ws = r['weights']
        assert all(isinstance(v, int) and v >= 0 for v in ws), code
        assert len(ws) == r['ng'], code
        w = J.expand(t, u, edges, ws)
        g5 = J.gap5(w, 4-len(edges))
        M = max(w.values())
        assert g5 == r['int_gap5'] and M == r['int_M'], (code, g5, M)
        assert g5 > 0, code
        ratio = Fraction(g5, 5*M)
        assert str(ratio) == r['int_ratio'], (code, ratio, r['int_ratio'])
        ratios[code] = ratio
        if worst_row is None or ratio < worst_row[0]:
            worst_row = (ratio, code, g5, M)
    print('all', len(ratios), 'integer certificates verified; worst table:', worst_row,
          'float', float(worst_row[0]))

    data = dict(row.split() for row in (ROOT/'artifacts'/'joint_prefix'/'weights.txt').read_text().splitlines())
    nodes = set()
    def visit(t, u, edges):
        code = J.key(t, u, edges)
        if code in nodes:
            return
        nodes.add(code)
        if data.get(code, '-') != '-':
            return
        assert len(edges) < 4
        yid, zid = J.groups(t, u, edges)
        for y in sorted(set(yid)):
            for z in sorted(set(zid)):
                p = (yid.index(y), zid.index(z))
                if p not in edges:
                    visit(t, u, J.normalize(t, u, edges+(p,)))
    for t, u in J.shapes():
        if J.key(t, u, ()) != '11112222':
            visit(t, u, ())
    assert len(nodes) == 1380

    byroot = defaultdict(list)
    for code, ratio in ratios.items():
        E = set(parse(code)[2])
        byroot[code[:8]].append((E, ratio, code))
    per_b = {b: [] for b in range(5)}
    worst = None
    for code in sorted(nodes):
        root = code[:8]
        E0 = set((int(code[i]), int(code[i+1])) for i in range(8, len(code), 2))
        best = None
        for E, ratio, tcode in byroot[root]:
            if len(E | E0) <= 4 and (best is None or ratio > best[0]):
                best = (ratio, tcode)
        assert best is not None, code
        per_b[len(E0)].append((best[0], code, best[1]))
        if worst is None or best[0] < worst[0]:
            worst = (best[0], code, best[1])
    print('nodes', len(nodes))
    print('worst node:', worst, 'float', float(worst[0]))
    for b in range(5):
        mn = min(per_b[b])
        print('b', b, 'count', len(per_b[b]), 'min', mn, 'float', float(mn[0]),
              'ceil', -((-mn[0].numerator)//mn[0].denominator))
    assert worst[0] == Fraction(4368656020, 9) and worst[1] == '11112244'
    # ceil(4368656020/9)=485406225
    assert -((-worst[0].numerator)//worst[0].denominator) == 485406225
    print('PASS S6b integer certificates; new lower bound 485406225')
    # print bottleneck weights
    print('bottleneck weights', recs['11112244']['weights'], 'gap5', recs['11112244']['int_gap5'],
          'M', recs['11112244']['int_M'])


if __name__ == '__main__':
    main()
