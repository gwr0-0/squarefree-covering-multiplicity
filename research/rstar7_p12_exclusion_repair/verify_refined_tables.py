#!/usr/bin/env python3
"""Independent pure-Python integer verification of the refined S6d certificate.

Reads data/refined_tables.json (the 20 valid refined tables; two generated
tables with invalid C metadata were discarded), and verifies with Python ints only:

  * metadata (a=(1,3,0), B,C sums 4, 44 group keys, weights in [0,100000]);
  * exact refined gap/margin of each of the 20 legal tables;
  * q-robustness for all 109 holes q in R(E0)\\Q0;
  * coverage of all 210*495=103950 y4/z4 count pairs (b,c), sum b=sum c=4.

The score kernel is reimplemented from the accepted S6d formula using Python
ints (no NumPy scores, no floats).  As a cross-check only, it is compared to
check.scores on every table; the comparison is not used by any decision.

This script writes nothing.
"""
from __future__ import annotations

import glob
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "artifacts" / "slice_n12"))
import check as S  # accepted base checker, used for constants/cross-check only

D, H = S.D, S.H
A, B, C = S.A, S.B, S.C
CORR = D // 9
RAYS = S.RAYS
CAPS = (1, 3, 3)
E0 = "1111222244454647"
Q0 = ((0, 4, 0), (0, 4, 1), (0, 4, 2), (0, 4, 3))
Q0_SET = set(Q0)
QPT = (0, 4, 8)


def uses(edges):
    return {y for y, z in edges}, {z for y, z in edges}


EDGE = ((4, 4), (4, 5), (4, 6), (4, 7))
FREE = S.free_points(EDGE)
assert len(FREE) == 113 and all(p in FREE for p in Q0)
assert QPT in FREE


def group_keys():
    used_y, used_z = uses(EDGE)
    for x, y, z in Q0:
        used_y.add(y)
        used_z.add(z)
    keys, seen = [], {}
    for x, y, z in FREE:
        if (x, y, z) in Q0_SET:
            continue
        g = (x, y if y in used_y else 10 + int(y < 4),
             z if z in used_z else 10 + int(z < 4))
        if g not in seen:
            seen[g] = len(keys)
            keys.append(g)
    return keys


KEYS = group_keys()
assert len(KEYS) == 44


def compositions(total, n):
    if n == 1:
        yield (total,)
        return
    for i in range(total + 1):
        for rest in compositions(total - i, n - 1):
            yield (i,) + rest


def build_weight(rec):
    """Expand a 44-group record to a 3x7x9 flat Python-int list."""
    vals = rec["values"]
    assert set(rec["keys"]) == set(map(str, KEYS)) or rec["keys"] == [str(k) for k in KEYS]
    idx = {str(k): i for i, k in enumerate(KEYS)}
    used_y, used_z = uses(EDGE)
    for x, y, z in Q0:
        used_y.add(y)
        used_z.add(z)
    w = [0] * 189
    for x, y, z in FREE:
        if (x, y, z) in Q0_SET:
            continue
        g = (x, y if y in used_y else 10 + int(y < 4),
             z if z in used_z else 10 + int(z < 4))
        w[(x * 7 + y) * 9 + z] = int(vals[idx[str(g)]])
    return w


def score_all(w):
    """Return {(a,b,c): max_v S_{a,b,c}(v)} and the full (0,1,0) array.

    Direct port of the accepted S6d score formula to Python ints.  The
    accepted checker's ``lines[i]`` is the array of axis-i line sums
    ``w.sum(axis=i)`` (indexed by the other two coordinates), while
    ``planes`` are the three coordinate-slice sums.
    """
    M = max(w)
    # axis-parallel line sums
    S0 = [[0] * 9 for _ in range(7)]   # line along x, indexed [y][z]
    S1 = [[0] * 9 for _ in range(3)]   # line along y, indexed [x][z]
    S2 = [[0] * 7 for _ in range(3)]   # line along z, indexed [x][y]
    # coordinate-slice sums
    P0 = [0] * 3
    P1 = [0] * 7
    P2 = [0] * 9
    for x in range(3):
        for y in range(7):
            for z in range(9):
                v = w[(x * 7 + y) * 9 + z]
                S0[y][z] += v
                S1[x][z] += v
                S2[x][y] += v
                P0[x] += v
                P1[y] += v
                P2[z] += v
    Mline = (max(max(row) for row in S0),
             max(max(row) for row in S1),
             max(max(row) for row in S2))
    # maxima of linear[i] over the varying coordinate k (k != i)
    LM = {
        (0, 1): [max(S0[y][z] for y in range(7)) for z in range(9)],
        (0, 2): [max(S0[y][z] for z in range(9)) for y in range(7)],
        (1, 0): [max(S1[x][z] for x in range(3)) for z in range(9)],
        (1, 2): [max(S1[x][z] for z in range(9)) for x in range(3)],
        (2, 0): [max(S2[x][y] for x in range(3)) for y in range(7)],
        (2, 1): [max(S2[x][y] for y in range(7)) for x in range(3)],
    }

    maxima = {}
    first_values = None
    for triple, scale in RAYS.items():
        a, b, c = triple
        ab = a + b
        # MAX over coordinate k of through[i]=(a+b)*S_i+c*w, holding the
        # other two coordinates.  Expand each to a flat 189 array.
        TH = {}
        # (i,k) -> function of held coordinates; build using local loops
        arr = [0] * 189
        for x in range(3):
            for z in range(9):
                arr[(x * 7 + 0) * 9 + z] = max(
                    ab * S0[y][z] + c * w[(x * 7 + y) * 9 + z] for y in range(7))
        # broadcast (0,1) over y
        for x in range(3):
            for y in range(7):
                for z in range(9):
                    arr[(x * 7 + y) * 9 + z] = arr[(x * 7 + 0) * 9 + z]
        TH[(0, 1)] = arr
        arr = [0] * 189
        for x in range(3):
            for y in range(7):
                val = max(ab * S0[y][z] + c * w[(x * 7 + y) * 9 + z] for z in range(9))
                for z in range(9):
                    arr[(x * 7 + y) * 9 + z] = val
        TH[(0, 2)] = arr
        arr = [0] * 189
        for y in range(7):
            for z in range(9):
                val = max(ab * S1[x][z] + c * w[(x * 7 + y) * 9 + z] for x in range(3))
                for x in range(3):
                    arr[(x * 7 + y) * 9 + z] = val
        TH[(1, 0)] = arr
        arr = [0] * 189
        for x in range(3):
            for y in range(7):
                val = max(ab * S1[x][z] + c * w[(x * 7 + y) * 9 + z] for z in range(9))
                for z in range(9):
                    arr[(x * 7 + y) * 9 + z] = val
        TH[(1, 2)] = arr
        arr = [0] * 189
        for y in range(7):
            for z in range(9):
                val = max(ab * S2[x][y] + c * w[(x * 7 + y) * 9 + z] for x in range(3))
                for x in range(3):
                    arr[(x * 7 + y) * 9 + z] = val
        TH[(2, 0)] = arr
        arr = [0] * 189
        for x in range(3):
            for z in range(9):
                val = max(ab * S2[x][y] + c * w[(x * 7 + y) * 9 + z] for y in range(7))
                for y in range(7):
                    arr[(x * 7 + y) * 9 + z] = val
        TH[(2, 1)] = arr

        LMflat = {}
        for key, vals in LM.items():
            i, k = key
            arr = [0] * 189
            for x in range(3):
                for y in range(7):
                    for z in range(9):
                        if i == 0 and k == 1:
                            val = vals[z]
                        elif i == 0 and k == 2:
                            val = vals[y]
                        elif i == 1 and k == 0:
                            val = vals[z]
                        elif i == 1 and k == 2:
                            val = vals[x]
                        elif i == 2 and k == 0:
                            val = vals[y]
                        else:
                            val = vals[x]
                        arr[(x * 7 + y) * 9 + z] = val
            LMflat[key] = arr

        best_center = None
        first = [] if triple == (0, 1, 0) else None
        for x in range(3):
            for y in range(7):
                for z in range(9):
                    vid = (x * 7 + y) * 9 + z
                    v = w[vid]
                    S = (S0[y][z], S1[x][z], S2[x][y])
                    plane = P0[x] + P1[y] + P2[z]
                    excess = S[0] + S[1] + S[2] - v
                    best = 0
                    for mask in range(8):
                        charge = c * M if mask == 0 else 0
                        for i in range(3):
                            if (mask >> i) & 1:
                                charge += ab * S[i] + c * v
                            else:
                                opt = a * Mline[i] + b * CAPS[i] * M
                                for k in range(3):
                                    if k == i:
                                        continue
                                    if (mask >> k) & 1:
                                        val = TH[(i, k)][vid]
                                    else:
                                        val = ab * LMflat[(i, k)][vid]
                                    if val > opt:
                                        opt = val
                                charge += opt
                        if charge > best:
                            best = charge
                    sc = a * plane + b * excess + best
                    if first is not None:
                        first.append(sc)
                    if best_center is None or sc > best_center:
                        best_center = sc
        maxima[triple] = best_center
        if first is not None:
            first_values = first
    assert first_values is not None
    return maxima, first_values


def cross_check(rec, w):
    """Compare our pure-int scores with accepted check.scores (not decisive)."""
    import numpy as np
    wn = np.array(w, dtype=np.int64).reshape(3, 7, 9)
    vals = S.scores(wn)
    maxima = {}
    for i, triple in enumerate(RAYS):
        maxima[triple] = int(vals[i].max())
    first = [int(vals[S.B_INDEX][x, y, z])
             for x in range(3) for y in range(7) for z in range(9)]
    return maxima, first


def main():
    data = json.load(open(HERE / "data" / "refined_tables.json"))
    assert data["root"] == E0
    assert data["x4_allocation"] == [1, 3, 0]
    valid, dropped = [], data["dropped"]
    assert len(dropped) == 2 and all(d["C_sum"] == 3 for d in dropped)
    for rec in data["tables"]:
        name = rec.get("source_file", "table")
        assert rec["a"] == [1, 3, 0], (name, rec["a"])
        assert len(rec["B"]) == 7 and len(rec["C"]) == 9
        assert sum(rec["B"]) == 4 and sum(rec["C"]) == 4, name
        assert len(rec["keys"]) == 44 and len(rec["values"]) == 44
        assert all(0 <= v <= 100000 for v in rec["values"])
        valid.append((name, rec))
    assert len(valid) == 20, len(valid)

    # precompute all (b,c) pairs
    Bs = list(compositions(4, 7))
    Cs = list(compositions(4, 9))
    assert len(Bs) == 210 and len(Cs) == 495
    cov = [[0] * len(Cs) for _ in range(len(Bs))]

    rows = []
    max_mismatch = 0
    total_tables = 0
    min_margin_self = None
    min_margin_q = None
    for name, rec in valid:
        w = build_weight(rec)
        maxima, first = score_all(w)
        # independent cross-check with accepted score kernel
        cm, cf = cross_check(rec, w)
        assert maxima == cm, (name, [k for k in maxima if maxima[k] != cm[k]][:3])
        assert first == cf, name
        M = max(w)
        W = sum(w)
        assert M == 100000 and rec["M"] == 100000
        assert w[(QPT[0] * 7 + QPT[1]) * 9 + QPT[2]] == 100000 == rec["wq"]
        assert all(w[(x * 7 + y) * 9 + z] == 0 for x, y, z in Q0)
        assert all(0 <= v <= M for v in w)
        other = sum(maxima[tri] * sc for tri, sc in RAYS.items())
        base = (D - H) * W - other - (A + B + C) * M
        # T_{jk} = sum_i a_i S_{0,1,0}(i,j,k), a=(1,3,0)
        T = [[sum(rec["a"][i] * first[(i * 7 + j) * 9 + k] for i in range(3))
              for k in range(9)] for j in range(7)]
        assert rec["T"] == sum(rec["B"][j] * rec["C"][k] * T[j][k]
                              for j in range(7) for k in range(9)), name
        Xself = sum(rec["B"][j] * rec["C"][k] * T[j][k]
                    for j in range(7) for k in range(9))
        first_frac = Fraction(CORR * Xself, 16)
        assert first_frac == Fraction(*rec["first_term"]), (name, first_frac, rec["first_term"])
        gap_frac = Fraction(base) - first_frac
        assert gap_frac == Fraction(*rec["gap"]), (name, gap_frac, rec["gap"])
        m0 = gap_frac - CORR * rec["wq"]
        assert m0 == Fraction(*rec["margin"]), (name, m0, rec["margin"])
        assert gap_frac - CORR * M > 0, name
        # q robustness: every hole in R(E0)\Q0
        margins_q = [gap_frac - CORR * w[(x * 7 + y) * 9 + z]
                     for x, y, z in FREE if (x, y, z) not in Q0_SET]
        assert len(margins_q) == 109
        assert min(margins_q) > 0
        min_margin_q = min(min_margin_q, min(margins_q)) if min_margin_q is not None else min(margins_q)
        min_margin_self = min(min_margin_self, m0) if min_margin_self is not None else m0
        # coverage of all y4/z4 count pairs at q0 (robustness makes it all q)
        base_m = base - CORR * M
        ys = [[sum(Cc[k] * T[j][k] for k in range(9)) for j in range(7)]
              for Cc in Cs]
        covered = 0
        for bi, Bb in enumerate(Bs):
            for ci, yv in enumerate(ys):
                X = sum(Bb[j] * yv[j] for j in range(7))
                if 16 * base_m - CORR * X > 0:
                    cov[bi][ci] += 1
                    covered += 1
        rows.append(dict(file=name, B=rec["B"], C=rec["C"], W=W, M=M,
                         first_term=str(first_frac), gap=str(gap_frac),
                         margin_at_q0=str(m0), min_margin_over_109_q=str(min(margins_q)),
                         robust_margin=str(gap_frac - CORR * M),
                         covered_pairs=covered, uncovered_pairs=len(Bs) * len(Cs) - covered))
        total_tables += 1

    uncovered = sum(1 for row in cov for v in row if v == 0)
    cover_hist = Counter(v for row in cov for v in row)
    assert uncovered == 0, (
        "refined S6d tables do not cover all y4/z4 count pairs: "
        f"{uncovered} uncovered"
    )
    assert min(cover_hist) > 0, min(cover_hist)
    Bsup = [sum(1 for x in b if x) for b in Bs]
    Csup = [sum(1 for x in c if x) for c in Cs]
    by_support = {}
    for sb in range(1, 5):
        for sc in range(1, 5):
            vals = [cov[bi][ci] for bi in range(len(Bs)) for ci in range(len(Cs))
                    if Bsup[bi] == sb and Csup[ci] == sc]
            by_support[f"{sb}x{sc}"] = dict(n=len(vals), min=min(vals), max=max(vals),
                                            zero=sum(1 for v in vals if v == 0))
    singleton_vals = [cov[bi][ci] for bi in range(len(Bs)) for ci in range(len(Cs))
                      if Bsup[bi] == 1 and Csup[ci] == 1]
    out = dict(
        n_json=22, n_valid=len(valid), n_dropped=len(dropped),
        dropped=dropped,
        n_B=len(Bs), n_C=len(Cs), n_pairs=len(Bs) * len(Cs),
        uncovered=uncovered,
        coverage_histogram=dict(sorted(cover_hist.items())),
        min_coverage=min(cover_hist), max_coverage=max(cover_hist),
        singleton_pairs=dict(n=len(singleton_vals), min=min(singleton_vals),
                             max=max(singleton_vals),
                             zero=sum(1 for v in singleton_vals if v == 0)),
        by_support=by_support,
        min_self_margin=str(min_margin_self),
        min_margin_over_109_q=str(min_margin_q),
        rows=rows,
    )
    print("valid refined tables", len(valid), "dropped metadata", dropped)
    print("pairs", len(Bs) * len(Cs), "uncovered", uncovered,
          "coverage min/max", min(cover_hist), max(cover_hist),
          "hist", dict(sorted(cover_hist.items())))
    print("singleton pairs", out["singleton_pairs"])
    print("by_support", json.dumps(by_support))
    print("min_self_margin", min_margin_self)
    print("min_margin_over_109_q", min_margin_q)
    for row in rows:
        print(row["file"], "B", row["B"], "C", row["C"],
              "margin_q0", row["margin_at_q0"], "robust", row["robust_margin"],
              "covered", row["covered_pairs"])
    print("PASS refined S6d tables: 20 q-robust integer tables cover all 103950 (b,c) pairs")


if __name__ == "__main__":
    main()
