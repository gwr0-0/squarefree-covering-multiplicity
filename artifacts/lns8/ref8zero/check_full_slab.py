#!/usr/bin/env python3
"""Independent exact full-B coverage check by five NumPy slabs.

B = prod_i Z/p_i has 1,078,282,205 points.  We never rely on the free-box
equivalence: for each value a0 in Z/5 we allocate the (7,11,13,17,19,23,29)
slab and add every one of the 765 boxes that meets that slab.  The JSON file
is decoded directly.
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
N = 8


def main():
    t_start = time.perf_counter()
    with open(LNS8 / "best_family8.json", "r", encoding="utf-8") as f:
        fam = json.load(f)
    t_load = time.perf_counter()

    Bsize = math.prod(P)
    assert Bsize == 1_078_282_205
    slab_shape = P[1:]

    # Decode once, keeping row/class structure directly from JSON.
    decoded = []
    for S, m, cls in fam:
        bits = frozenset(i for i in range(N) if (S >> i) & 1)
        assert 1 <= len(bits) <= N and m == math.prod(P[i] for i in sorted(bits))
        assert 1 <= len(cls) <= 3
        decoded.append((bits, tuple(cls)))
    assert len(decoded) == 255 and sum(len(cls) for _, cls in decoded) == 765

    total_visits = 0
    total_holes = 0
    total_points = 0
    global_hist = {}
    max_cov = 0
    slab_times = []
    t_after_load = t_load

    for a0 in range(P[0]):
        ts = time.perf_counter()
        cov = np.zeros(slab_shape, dtype=np.uint8)
        for bits, cls in decoded:
            for c in cls:
                if 0 in bits:
                    if c % P[0] != a0:
                        continue
                idx = []
                for i in range(1, N):
                    if i in bits:
                        idx.append(c % P[i])
                    else:
                        idx.append(slice(None))
                sel = tuple(idx)
                view = cov[sel]
                if isinstance(view, np.ndarray):
                    total_visits += view.size
                    np.add(view, np.uint8(1), out=view, casting="unsafe")
                else:
                    total_visits += 1
                    cov[sel] = view + np.uint8(1)

        slab_size = int(np.prod(slab_shape))
        holes = int(np.count_nonzero(cov == 0))
        covered = int(np.count_nonzero(cov))
        assert holes + covered == slab_size
        smax = int(cov.max())
        max_cov = max(max_cov, smax)
        hist = np.bincount(cov.reshape(-1), minlength=smax + 1)
        for k, v in enumerate(hist):
            global_hist[k] = global_hist.get(k, 0) + int(v)
        total_holes += holes
        total_points += slab_size
        slab_times.append(time.perf_counter() - ts)
        print(
            f"slab a0={a0}: size={slab_size} holes={holes} "
            f"max_cov={smax} hist={[int(x) for x in hist]} "
            f"elapsed={slab_times[-1]:.6f}s"
        )
        del cov

    t_end = time.perf_counter()
    hist_list = [global_hist.get(k, 0) for k in range(max_cov + 1)]
    weighted = sum(k * hist_list[k] for k in range(len(hist_list)))
    assert total_points == Bsize
    assert total_holes == 0
    assert sum(hist_list) == Bsize
    assert weighted == total_visits == 3_035_719_785
    assert max_cov == 8

    lns8_log = (LNS8 / "verify8_full_best.log").read_text(encoding="utf-8")
    m_max = re.search(r"max coverage multiplicity:\s*(\d+)", lns8_log)
    assert m_max and int(m_max.group(1)) == max_cov

    print("PASS independent NumPy exact full-B slab coverage check")
    print(f"full box size |B| = {Bsize}; slabs = {P[0]} of shape {slab_shape}")
    print(f"boxes represented in decoded JSON = 765")
    print(f"total point visits (sum of full-B box volumes) = {total_visits}")
    print(f"holes full = {total_holes} / {Bsize}")
    print(f"covered = {Bsize - total_holes}; nonzero fraction = {(Bsize-total_holes)/Bsize:.12f}")
    print(f"minimum coverage on B = {next(k for k, v in enumerate(hist_list) if v > 0)}")
    print(f"maximum coverage on B = {max_cov}")
    print("coverage histogram = " + " ".join(f"{k}:{v}" for k, v in enumerate(hist_list) if v))
    print(f"histogram total = {sum(hist_list)}; weighted coverage sum = {weighted}")
    print(f"weighted sum equals total box volumes: {weighted == total_visits}")
    print(f"matches lns8 full-box max coverage multiplicity: {max_cov}")
    print(
        f"timing: load={t_load - t_start:.6f}s slabs_total={sum(slab_times):.6f}s "
        f"wall_total={t_end - t_start:.6f}s"
    )
    print(
        f"platform = {sys.platform}; ru_maxrss = "
        f"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss} "
        f"(bytes on macOS, KiB on Linux)"
    )


if __name__ == "__main__":
    main()
