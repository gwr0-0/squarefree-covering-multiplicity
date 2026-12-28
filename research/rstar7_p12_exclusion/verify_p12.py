#!/usr/bin/env python3
"""Self-contained exact verification of the finite P(12,4) exclusion.

Reads only tracked repository files plus the robust certificates bundled in
this directory.  It does not read any scratch/cached census file.

The proof uses robust S6d test tables only: for a table with exact gap g and
peak M, g - (D/9) M > 0.  Such a table excludes every hole position, so no
canonicalization transport of the hole is needed in the final census.

Conditional on the accepted S6b/S6d theorems and the saturation lemma, a
complete robust-only adaptive census over all 458 four-edge roots gives zero
missing (E,q) pairs.  Hence P(12,4) is impossible.
"""
from __future__ import annotations

import importlib.util
import sys
from collections import Counter, defaultdict
from itertools import combinations, permutations
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "artifacts" / "slice_n12"))
import check as S  # noqa: E402

# The joint-prefix module is the accepted source of the promoted h=5 weights.
_spec = importlib.util.spec_from_file_location(
    "joint_check", ROOT / "artifacts" / "joint_prefix" / "check.py"
)
J = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(J)

D = S.D
CORR = D // 9
T15 = (1, 1, 1, 1, 0, 0, 0)
UU = (2, 2, 2, 2, 0, 0, 0, 0, 0)
ALLOCS = [(a, b, 4 - a - b) for a in range(5) for b in range(5 - a)]
SHAPE = S.SHAPE

LEVELS = {}
for row in (ROOT / "artifacts" / "joint_prefix" / "levels.txt").read_text().splitlines():
    if row.strip():
        code, h, vals = row.split()
        LEVELS[code] = (int(h), vals)
EDGE = {
    c: tuple(zip(map(int, c[8::2]), map(int, c[9::2])))
    for c in LEVELS
    if len(c) == 16
}
ALL458 = sorted(EDGE)
assert len(ALL458) == 458
assert all(c[:8] == "11112222" for c in ALL458)
assert Counter(LEVELS[c][0] for c in ALL458) == {2: 29, 3: 116, 4: 200, 5: 113}


def code_for(root: str, fixed=(), alloc=None) -> str:
    code = root
    if fixed:
        code += ":" + "".join("".join(map(str, p)) for p in fixed)
    if alloc is not None:
        code += ":" + "".join(map(str, alloc))
    return code


def add(tables, code, gap, w, source):
    M = int(w.max())
    if gap - CORR * M <= 0:
        raise AssertionError(f"non-robust table in final exact set: {code} {source}")
    tables.setdefault(code, []).append((int(gap), w, M, source))


def parse_fixed(code):
    if ":" not in code:
        return ()
    s = code.split(":")[1]
    return tuple(tuple(map(int, s[i : i + 3])) for i in range(0, len(s), 3))


def load_tables():
    tables = {}
    stats = Counter()

    # (1) Published S6d tables; retain only robust ones.
    for row in (ROOT / "artifacts" / "slice_n12" / "tables.txt").read_text().splitlines():
        code, text = row.split()
        root = code.split(":")[0]
        E = EDGE[root]
        fixed = parse_fixed(code)
        alloc = tuple(map(int, code.split(":")[2])) if code.count(":") >= 2 else None
        w = S.expand(E, fixed, text)
        gap = int(S.gap(w, len(fixed), alloc))
        M = int(w.max())
        if gaps_robust(gap, M):
            add(tables, code, gap, w, "published")
            stats["published_robust_records"] += 1
        else:
            stats["published_nonrobust_records"] += 1

    # (2) Promoted h=5 tables from tracked levels.txt.
    for code, (h, vals) in LEVELS.items():
        if len(code) != 16 or h != 5:
            continue
        E = EDGE[code]
        wd = J.expand(T15, UU, E, list(map(int, vals.split(","))))
        w = np.zeros(SHAPE, dtype=np.int64)
        for p, v in wd.items():
            w[p] = v
        gap = int(S.gap(w, 0, None))
        if not gaps_robust(gap, int(w.max())):
            raise AssertionError(f"h5 promotion not robust: {code}")
        add(tables, code, gap, w, "promoted_h5")
        stats["promoted_h5_records"] += 1

    # (3) Four earlier accepted robust root tables (bundled).
    for row in (HERE / "data" / "accepted_root_tables.txt").read_text().splitlines():
        if not row.strip():
            continue
        root, text = row.split()[:2]
        E = EDGE[root]
        w = S.expand(E, (), text)
        gap = int(S.gap(w, 0, None))
        if not gaps_robust(gap, int(w.max())):
            raise AssertionError(f"accepted-root table not robust: {root}")
        add(tables, root, gap, w, "accepted_root")
        stats["accepted_root_records"] += 1

    # (4) The 439 new robust specified-point tables.
    files = sorted((HERE / "data" / "robust_accepts").glob("accept_*.txt"))
    assert len(files) == 439, len(files)
    for f in files:
        key, text = f.read_text().strip().split()[:2]
        root, scode = key.split(":")
        fixed = tuple(
            (int(scode[i]), int(scode[i + 1]), int(scode[i + 2]))
            for i in range(0, len(scode), 3)
        )
        w = S.expand(EDGE[root], fixed, text)
        gap = int(S.gap(w, len(fixed), None))
        if not gaps_robust(gap, int(w.max())):
            raise AssertionError(f"accepted table not robust: {f.name}")
        add(tables, key, gap, w, "accept:" + f.name)
        stats["new_accept_records"] += 1

    stats["robust_codes"] = len(tables)
    stats["robust_records"] = sum(len(v) for v in tables.values())
    return tables, stats


def gaps_robust(gap: int, M: int) -> bool:
    return gap - CORR * M > 0


def canon_key(root: str, pts):
    """Canonical fixed set; edge endpoints stay fixed individually."""
    pts = tuple(sorted(pts))
    edges = EDGE[root]
    used = [set(side) for side in zip(*edges)]
    best = None
    for order in permutations(pts):
        names = [{i: i for i in side} for side in used]
        image = []
        for x, y, z in order:
            for d, val in enumerate((y, z)):
                if val not in names[d]:
                    names[d][val] = next(
                        i
                        for i in range((7, 9)[d])
                        if (i < 4) == (val < 4) and i not in names[d].values()
                    )
            image.append((x, names[0][y], names[1][z]))
        image = tuple(sorted(image))
        if best is None or image < best:
            best = image
    return best


def find_missing(root, q, robust_codes, has_deeper):
    R = S.free_points(EDGE[root])
    if q not in R:
        return "skip", None
    if code_for(root, canon_key(root, ())) in robust_codes:
        return "empty", None
    if not has_deeper[root]:
        return "missing_no_deeper", None

    U = [
        p
        for p in R
        if p != q and code_for(root, canon_key(root, (p,))) not in robust_codes
    ]
    if len(U) < 4:
        return "singletons", None

    pos2 = set()
    for a, b in combinations(U, 2):
        if code_for(root, canon_key(root, (a, b))) in robust_codes:
            pos2.add((a, b))
    pos3 = set()
    for a, b, c in combinations(U, 3):
        if code_for(root, canon_key(root, (a, b, c))) in robust_codes:
            pos3.add((a, b, c))

    def rec(start, chosen):
        if len(chosen) == 4:
            Q = tuple(sorted(chosen))
            if code_for(root, canon_key(root, Q)) in robust_codes:
                return None
            for alloc in ALLOCS:
                if code_for(root, canon_key(root, Q), alloc) in robust_codes:
                    return None
            return Q
        if len(U) - start < 4 - len(chosen):
            return None
        for i in range(start, len(U)):
            p = U[i]
            if any(tuple(sorted((c, p))) in pos2 for c in chosen):
                continue
            cand = chosen + (p,)
            if len(cand) >= 3 and any(
                tuple(sorted(t)) in pos3 for t in combinations(cand, 3)
            ):
                continue
            got = rec(i + 1, cand)
            if got is not None:
                return got
        return None

    Q = rec(0, ())
    if Q is None:
        return "deeper", None
    return "missing_witness", Q


def run_census(tables):
    robust_codes = set(tables)
    has_deeper = {
        r: any(c != r for c in robust_codes if c.split(":")[0] == r)
        for r in ALL458
    }
    counts = Counter()
    missing = []
    for root in ALL458:
        for q in S.free_points(EDGE[root]):
            status, Q = find_missing(root, q, robust_codes, has_deeper)
            counts[status] += 1
            if status.startswith("missing"):
                missing.append((root, q, status, Q))
    return counts, missing


def main():
    tables, stats = load_tables()
    assert stats["published_robust_records"] == 746, stats
    assert stats["promoted_h5_records"] == 113, stats
    assert stats["accepted_root_records"] == 4, stats
    assert stats["new_accept_records"] == 439, stats
    assert stats["robust_codes"] == 1302, stats
    assert stats["robust_records"] == 1302, stats
    print(
        "robust table records:",
        stats["robust_records"],
        "(published 746 + h5 113 + accepted-root 4 + new 439)",
    )
    print("robust table codes:", stats["robust_codes"])

    counts, missing = run_census(tables)
    assert not missing, missing[:5]
    total = sum(counts.values())
    assert total == 53626, total
    assert counts == Counter(empty=50743, singletons=1965, deeper=918), counts
    print("all 458 roots / 53,626 (E,q) candidates")
    print("status counts:", dict(counts))
    print("missing: 0")
    print("PASS exact finite P(12,4) exclusion")


if __name__ == "__main__":
    main()
