#!/usr/bin/env python3
"""Independent exact coverage check of F = prod Z/(p_i-3), reading JSON.

This is deliberately not a port of any lns8 C verifier: it parses
best_family8.json directly into a NumPy uint8 coverage array, adds each
non-singleton box by basic multidimensional slicing, then counts every point.
"""

import json
import math
import re
import resource
import sys
import time
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[3]
LNS8 = ROOT / "artifacts" / "lns8"
P = (5, 7, 11, 13, 17, 19, 23, 29)
Q = (2, 4, 8, 10, 14, 16, 20, 26)
N = 8


def main():
    t_start = time.perf_counter()
    with open(LNS8 / "best_family8.json", "r", encoding="utf-8") as f:
        fam = json.load(f)
    t_load = time.perf_counter()

    Fsize = math.prod(Q)
    assert Fsize == 74_547_200
    shape = tuple(Q)
    cov = np.zeros(shape, dtype=np.uint8)
    t_alloc = time.perf_counter()

    boxes = 0
    total_visits = 0
    single_rows = 0
    for S, m, cls in fam:
        bits = [i for i in range(N) if (S >> i) & 1]
        if len(bits) == 1:
            single_rows += 1
            assert m == P[bits[0]] and sorted(cls) == [0, 1, 2]
            continue
        assert len(bits) >= 2 and len(cls) == 3 and m == math.prod(P[i] for i in bits)
        for c in cls:
            assert 0 <= c < m
            idx = [slice(None)] * N
            for i in bits:
                r = c % P[i]
                assert 3 <= r <= P[i] - 1, ("fixed residue outside [3,p_i-1]", S, c, i, r)
                idx[i] = r - 3
            sel = tuple(idx)
            view = cov[sel]
            if isinstance(view, np.ndarray):
                total_visits += view.size
                np.add(view, np.uint8(1), out=view, casting="unsafe")
            else:
                # S = all eight coordinates: a zero-dimensional (single-point) box.
                total_visits += 1
                cov[sel] = view + np.uint8(1)
            boxes += 1
    t_fill = time.perf_counter()

    holes = int(np.count_nonzero(cov == 0))
    covered = int(np.count_nonzero(cov))
    max_cov = int(cov.max())
    hist = np.bincount(cov.reshape(-1), minlength=max_cov + 1)
    hist_list = [int(x) for x in hist]
    weighted_sum = sum(k * hist[k] for k in range(len(hist)))
    t_hist = time.perf_counter()

    assert boxes == 741 and single_rows == 8
    assert int(hist.sum()) == Fsize
    assert covered == Fsize - holes
    assert holes == 0
    assert weighted_sum == total_visits == 152_698_335

    # Compare against the lns8 free-box log's histogram, after computing ours.
    lns8_log = (LNS8 / "verify8_free_best.log").read_text(encoding="utf-8")
    m_hist = re.search(r"coverage histogram:\s*(.*)", lns8_log)
    assert m_hist
    lns8_hist = {}
    for item in m_hist.group(1).split():
        kk, vv = item.split(":")
        lns8_hist[int(kk)] = int(vv)
    ours_hist = {k: v for k, v in enumerate(hist_list)}
    hist_matches = ours_hist == lns8_hist
    assert hist_matches, ("histogram differs from lns8 log", ours_hist, lns8_hist)

    print("PASS independent NumPy exact free-box coverage check")
    print(f"numpy_version = {np.__version__}")
    print(f"input = best_family8.json (parsed directly; not lns8 txt/init8/verifier)")
    print(f"shape = {shape}; |F| = {Fsize}")
    print(f"non-singleton boxes added = {boxes}; singleton rows skipped on F = {single_rows}")
    print(f"total point visits (sum of box volumes) = {total_visits}")
    print(f"holes = {holes} / {Fsize}")
    print(f"covered = {covered}; nonzero fraction = {covered / Fsize:.12f}")
    print(f"minimum coverage on F = {int(cov.min())}; maximum coverage = {max_cov}")
    print(
        "coverage histogram = "
        + " ".join(f"{k}:{hist_list[k]}" for k in range(len(hist_list)))
    )
    print(f"histogram total = {int(hist.sum())}; weighted coverage sum = {weighted_sum}")
    print(f"weighted sum equals total point visits: {weighted_sum == total_visits}")
    print(f"histogram exactly matches lns8 verify8_free_best.log: {hist_matches}")
    print(
        f"timing: load={t_load - t_start:.6f}s alloc={t_alloc - t_load:.6f}s "
        f"fill(741 boxes)={t_fill - t_alloc:.6f}s "
        f"count+histogram={t_hist - t_fill:.6f}s total={t_hist - t_start:.6f}s"
    )
    ru = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(f"platform = {sys.platform}; ru_maxrss = {ru} (bytes on macOS, KiB on Linux)")


if __name__ == "__main__":
    main()
