#!/usr/bin/env python3
"""Clean strict all-15 S6d census for all 458 roots.

This script is a fresh census implementation.  It does *not* read any cached
census result.  It rebuilds the table set from raw certificate files, applies
label transport, and uses exact integer margins for every decision.

Policies:
  perq   : a table is used only where its exact per-hole inequality holds.
  robust : only tables with gap-(D/9)*max(w)>0 are used (q-independent).

Table sets:
  baseline : the 1550 tracked records (994 published + 113 h5 + 4 accepted
             roots + 439 accepted specified sets), including non-robust ones.
  supp     : baseline plus four supplementary robust Q0 tables for allocations
             (0,0,4),(0,3,1),(0,4,0),(2,2,0).
  refined  : supp plus the refined S6d rule for allocation (1,3,0)
             at root E0 and canonical depth-4 set Q0.  The rule itself is
             verified independently by verify_refined_tables.py.

At depth 4 the code first tries the allocation-free S6d table (a valid, looser
bound).  If that fails, *all fifteen* allocation tables must pass.  If any
allocation fails, the (E,q) branch is reported missing.  Depth < 4 always uses
the allocation-free old S6d bound.  The only new rule is the refined
allocation-(1,3,0) oracle at E0/Q0; its validity is checked separately by
verify_refined_tables.py (20 q-robust integer tables cover all 103,950
y4/z4 count pairs).  Both scripts are required for the repair proof.

This script writes nothing.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from collections import Counter, defaultdict
from itertools import combinations, permutations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "artifacts" / "slice_n12"))
import check as S  # noqa: E402  (accepted S6d integer score/gap checker)

D = S.D
CORR = D // 9
ALLOCS = [(a, b, 4 - a - b) for a in range(5) for b in range(5 - a)]
E0 = "1111222244454647"
Q0 = ((0, 4, 0), (0, 4, 1), (0, 4, 2), (0, 4, 3))
Q0CODE = "040041042043"


# ----------------------------------------------------------------- raw inputs
LEVELS = {}
for _row in (ROOT / "artifacts" / "joint_prefix" / "levels.txt").read_text().splitlines():
    if _row.strip():
        _code, _h, _vals = _row.split()
        LEVELS[_code] = (int(_h), _vals)
EDGE = {c: tuple(zip(map(int, c[8::2]), map(int, c[9::2])))
        for c in LEVELS if len(c) == 16}
ALL458 = sorted(EDGE)
assert len(ALL458) == 458
assert all(c[:8] == "11112222" for c in ALL458)


def add(table_dict, code, gap, w, src):
    table_dict.setdefault(code, []).append((int(gap), w, int(w.max()), src))


def load_tracked():
    """The 1550-record tracked table set, keeping non-robust tables."""
    tables = {}

    # 994 published S6d tables (robust or not)
    for row in (ROOT / "artifacts" / "slice_n12" / "tables.txt").read_text().splitlines():
        code, text = row.split()
        parts = code.split(":")
        root = parts[0]
        fixed = []
        if len(parts) > 1 and parts[1]:
            s = parts[1]
            fixed = [tuple(map(int, s[i:i + 3])) for i in range(0, len(s), 3)]
        alloc = tuple(map(int, parts[2])) if len(parts) > 2 and parts[2] else None
        w = S.expand(EDGE[root], tuple(fixed), text)
        add(tables, code, int(S.gap(w, len(fixed), alloc)), w, "published")

    # 113 promoted h=5 root tables
    spec = importlib.util.spec_from_file_location(
        "jcheck", str(ROOT / "artifacts" / "joint_prefix" / "check.py"))
    J = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(J)
    T15 = (1, 1, 1, 1, 0, 0, 0)
    UU = (2, 2, 2, 2, 0, 0, 0, 0, 0)
    import numpy as np
    for code, (h, vals) in LEVELS.items():
        if len(code) != 16 or h != 5:
            continue
        E = EDGE[code]
        wd = J.expand(T15, UU, E, list(map(int, vals.split(","))))
        w = np.zeros(S.SHAPE, dtype=np.int64)
        for p, v in wd.items():
            w[p] = v
        add(tables, code, int(S.gap(w, 0, None)), w, "promoted_h5")

    # 4 accepted root tables (tracked)
    for row in (ROOT / "research" / "rstar7_p12_exclusion" / "data" /
                "accepted_root_tables.txt").read_text().splitlines():
        if not row.strip():
            continue
        root, text = row.split()[:2]
        w = S.expand(EDGE[root], (), text)
        add(tables, root, int(S.gap(w, 0, None)), w, "accepted_root")

    # 439 accepted specified-point tables (tracked)
    for f in sorted((ROOT / "research" / "rstar7_p12_exclusion" / "data" /
                     "robust_accepts").glob("accept_*.txt")):
        key, text = f.read_text().strip().split()[:2]
        root, scode = key.split(":")
        fixed = tuple((int(scode[i]), int(scode[i + 1]), int(scode[i + 2]))
                      for i in range(0, len(scode), 3))
        w = S.expand(EDGE[root], fixed, text)
        add(tables, key, int(S.gap(w, len(fixed), None)), w, "accept:" + f.name)
    return tables


def add_supplements(tables):
    """Four robust Q0 tables supplementing the original P12 package."""
    data = json.load(open(HERE / "data" / "supplementary_robust_tables.json"))
    assert len(data["tables"]) == 4
    for rec in data["tables"]:
        a = tuple(rec["allocation"])
        code = f"{E0}:{Q0CODE}:{a[0]}{a[1]}{a[2]}"
        assert rec["key"] == code, (rec["key"], code)
        w = S.expand(EDGE[E0], Q0, rec["weights"])
        gap = int(S.gap(w, 4, a))
        M = int(w.max())
        assert gap - CORR * M > 0, (code, gap, M)
        add(tables, code, gap, w, "supplement")


# ----------------------------------------------------------- canon / transport
def edge_sets(root):
    E = EDGE[root]
    return {y for y, z in E}, {z for y, z in E}


def canon(root, P):
    """Canonical fixed set; edge endpoints stay fixed individually."""
    P = tuple(sorted(P))
    used = [set(side) for side in zip(*EDGE[root])]
    best = None
    for order in permutations(P):
        names = [{i: i for i in side} for side in used]
        image = []
        for x, y, z in order:
            for d, val in enumerate((y, z)):
                if val not in names[d]:
                    names[d][val] = next(
                        i for i in range((7, 9)[d])
                        if (i < 4) == (val < 4) and i not in names[d].values())
            image.append((x, names[0][y], names[1][z]))
        image = tuple(sorted(image))
        if best is None or image < best:
            best = image
    return best


def maps_to(root, P, Spts):
    """All endpoint-fixing block-preserving maps sending labelled P onto Spts."""
    ey, ez = edge_sets(root)
    n = len(P)
    out = []
    for perm in permutations(range(n)):
        my = {e: e for e in ey}
        mz = {e: e for e in ez}
        usedy = set(ey)
        usedz = set(ez)
        ok = True
        for i, p in enumerate(P):
            t = Spts[perm[i]]
            if p[0] != t[0]:
                ok = False
                break
            val, img = p[1], t[1]
            if val in my:
                if my[val] != img:
                    ok = False
                    break
            else:
                if img in ey or (img < 4) != (val < 4) or img in usedy:
                    ok = False
                    break
                my[val] = img
                usedy.add(img)
            val, img = p[2], t[2]
            if val in mz:
                if mz[val] != img:
                    ok = False
                    break
            else:
                if img in ez or (img < 4) != (val < 4) or img in usedz:
                    ok = False
                    break
                mz[val] = img
                usedz.add(img)
        if ok:
            out.append((my, mz))
    return out


def q_images(my, mz, q):
    ys = ([my[q[1]]] if q[1] in my else
          [i for i in range(7) if (i < 4) == (q[1] < 4) and i not in my.values()])
    zs = ([mz[q[2]]] if q[2] in mz else
          [i for i in range(9) if (i < 4) == (q[2] < 4) and i not in mz.values()])
    return [(q[0], y, z) for y in ys for z in zs]


def parse_fixed(code):
    parts = code.split(":")
    if len(parts) < 2 or not parts[1]:
        return ()
    s = parts[1]
    return tuple(tuple(map(int, s[i:i + 3])) for i in range(0, len(s), 3))


# --------------------------------------------------------------------- census
class Census:
    def __init__(self, tables, policy="perq", refined=False, leaf_af=True):
        self.tables = tables
        self.policy = policy
        self.refined = refined
        self.leaf_af = leaf_af
        self.byroot = defaultdict(dict)
        self.robust_codes = set()
        self.stats = Counter()
        self.leaf_stats = Counter()
        for code, infos in tables.items():
            self.byroot[code.split(":")[0]][code] = infos
            if any(g - CORR * M > 0 for g, w, M, src in infos):
                self.robust_codes.add(code)
        self._canon = {}
        self._maps = {}

    def get_canon(self, root, P):
        key = (root, P)
        v = self._canon.get(key)
        if v is None:
            v = canon(root, P)
            self._canon[key] = v
        return v

    def get_maps(self, root, P, Spts):
        key = (root, P, Spts)
        v = self._maps.get(key)
        if v is None:
            v = maps_to(root, P, Spts)
            self._maps[key] = v
        return v

    def table_positive(self, code, infos, root, P, Spts, q):
        if self.policy == "robust":
            return code in self.robust_codes
        if code in self.robust_codes:
            return True
        for gap, w, M, src in infos:
            for my, mz in self.get_maps(root, P, Spts):
                for qq in q_images(my, mz, q):
                    if qq in Spts:
                        continue
                    if gap - CORR * int(w[qq]) > 0:
                        self.stats["perq_hits"] += 1
                        return True
        return False

    def positive(self, root, P, alloc, q):
        """Exact per-q / robust table test at the canonical fixed set."""
        P = tuple(sorted(P))
        Spts = self.get_canon(root, P)
        code = root
        if Spts:
            code += ":" + "".join("".join(map(str, p)) for p in Spts)
        if alloc is not None:
            code += ":" + "".join(map(str, alloc))
        infos = self.byroot.get(root, {}).get(code)
        if not infos:
            return False
        if self.table_positive(code, infos, root, P, Spts, q):
            self.stats["positive_hits"] += 1
            return True
        return False

    def refined_alloc(self, root, Q, alloc, q):
        """Round29 refined rule, applied only where its hypotheses hold."""
        if not (self.refined and root == E0 and alloc == (1, 3, 0)
                and tuple(sorted(Q)) == Q0):
            return False
        self.stats["refined_hits"] += 1
        return True

    def leaf_ok(self, root, Q, q):
        # Allocation-free S6d table: a valid, looser (hence stronger) bound.
        # It implies all fifteen allocation margins are positive, so trying
        # it first does not weaken the strict all-15 quantifier.
        if self.leaf_af and self.positive(root, Q, None, q):
            self.leaf_stats["closed_by_allocation_free"] += 1
            return True
        # Depth-4 oracle: ALL fifteen x4 allocations must pass.  An early
        # positive allocation must not close the branch.
        bad = []
        for alloc in ALLOCS:
            if self.refined_alloc(root, Q, alloc, q):
                self.leaf_stats["closed_by_refined_130"] += 1
                continue
            if not self.positive(root, Q, alloc, q):
                bad.append(alloc)
        if bad:
            self.leaf_stats["failed_all15"] += 1
            return (False, bad)
        self.leaf_stats["closed_by_all15"] += 1
        return True

    def find_missing(self, root, q):
        R = S.free_points(EDGE[root])
        if q not in R:
            return "skip", None
        if self.positive(root, (), None, q):
            return "empty", None
        U = [p for p in R if p != q and not self.positive(root, (p,), None, q)]
        if len(U) < 4:
            return "singletons", None
        U = sorted(U)
        pos2 = {(a, b) for a, b in combinations(U, 2)
                if self.positive(root, (a, b), None, q)}
        pos3 = {(a, b, c) for a, b, c in combinations(U, 3)
                if self.positive(root, (a, b, c), None, q)}

        def rec(start, chosen):
            if len(chosen) == 4:
                Q = tuple(sorted(chosen))
                res = self.leaf_ok(root, Q, q)
                if res is True:
                    return None
                return (Q, res[1])
            if len(U) - start < 4 - len(chosen):
                return None
            for i in range(start, len(U)):
                p = U[i]
                if any(tuple(sorted((c, p))) in pos2 for c in chosen):
                    continue
                cand = chosen + (p,)
                if len(cand) >= 3:
                    if any(tuple(sorted(t)) in pos3
                           for t in combinations(cand, 3)):
                        continue
                got = rec(i + 1, cand)
                if got is not None:
                    return got
            return None

        got = rec(0, ())
        if got is None:
            return "deeper", None
        Q, bad = got
        return "missing_all15", (Q, bad)


def run(tables, policy, refined, roots, leaf_af=True):
    t0 = time.time()
    eng = Census(tables, policy=policy, refined=refined, leaf_af=leaf_af)
    counts = Counter()
    missing = []
    t_load = time.time() - t0
    t0 = time.time()
    for root in roots:
        for q in S.free_points(EDGE[root]):
            st, wit = eng.find_missing(root, q)
            counts[st] += 1
            if st.startswith("missing"):
                if wit is None:
                    missing.append([root, list(q), st, None, None])
                else:
                    Q, bad = wit
                    missing.append([root, list(q), st,
                                    [list(p) for p in Q], [list(a) for a in bad]])
    return dict(policy=policy, refined=refined, leaf_af=leaf_af, nroots=len(roots),
                records=sum(len(v) for v in tables.values()),
                codes=len(tables),
                counts=dict(counts), missing_count=len(missing),
                missing=missing, stats=dict(eng.stats),
                leaf_stats=dict(eng.leaf_stats),
                elapsed_seconds=round(time.time() - t0, 3))


def main():
    t0 = time.time()
    tables = load_tracked()
    baseline = run(tables, "perq", False, ALL458)
    print("baseline strict all-15 perq:",
          baseline["counts"], "missing_all15", baseline["missing_count"])
    assert baseline["missing_count"] == 106
    assert baseline["records"] == 1550 and baseline["codes"] == 1364

    add_supplements(tables)
    refined_p = run(tables, "perq", True, ALL458)
    print("refined strict all-15 perq:",
          refined_p["counts"], "missing_all15", refined_p["missing_count"])
    assert refined_p["missing_count"] == 0
    assert refined_p["counts"] == {"empty": 50779, "singletons": 1946,
                                   "deeper": 901}
    assert refined_p["records"] == 1554 and refined_p["codes"] == 1364

    refined_r = run(tables, "robust", True, ALL458)
    print("refined strict all-15 robust:",
          refined_r["counts"], "missing_all15", refined_r["missing_count"])
    assert refined_r["missing_count"] == 0
    assert refined_r["counts"] == {"empty": 50743, "singletons": 1965,
                                   "deeper": 918}
    print("PASS strict all-15 P(12,4) repair census; "
          f"elapsed {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
