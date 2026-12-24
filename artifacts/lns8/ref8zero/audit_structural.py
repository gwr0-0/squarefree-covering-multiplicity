#!/usr/bin/env python3
"""Independent structural/CRT audit of lns8/best_family8.{json,init8,txt}.

This script only reads lns8 artifacts and the public theorem/definition notes;
all outputs go to stdout (captured inside ref8zero/).
"""

import hashlib
import itertools
import json
import math
import resource
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
LNS8 = ROOT / ".oma" / "scratch" / "n7-r1" / "lns8"
P = (5, 7, 11, 13, 17, 19, 23, 29)
Q = tuple(p - 3 for p in P)
N = 8


def is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    t0 = time.perf_counter()
    json_path = LNS8 / "best_family8.json"
    init8_path = LNS8 / "best_family8.init8"
    txt_path = LNS8 / "best_family8.txt"

    Bsize = math.prod(P)
    Fsize = math.prod(Q)
    assert Bsize == 1_078_282_205
    assert Fsize == 74_547_200

    with open(json_path, "r", encoding="utf-8") as f:
        fam = json.load(f)
    assert isinstance(fam, list)

    expected_single = {1 << i for i in range(N)}
    expected_non = {S for S in range(1, 256) if S.bit_count() >= 2}
    assert len(expected_single) == 8 and len(expected_non) == 247

    by_dir = {}
    box_identities = set()
    single_dirs = set()
    non_dirs = set()
    counts = {"single_rows": 0, "non_rows": 0, "single_boxes": 0, "non_boxes": 0}
    by_popcount = {}
    min_residue = {i: None for i in range(N)}
    max_residue = {i: None for i in range(N)}
    fixed_residue_constraints = 0
    crt_checks = 0
    sum_vol_B_single = 0
    sum_vol_B_non = 0
    sum_vol_F_non = 0
    volB_min = volB_max = None
    volF_min = volF_max = None
    class_counts_hist = {}

    for row_idx, row in enumerate(fam):
        assert isinstance(row, list) and len(row) == 3, ("bad row shape", row_idx)
        S, m, cls = row
        assert is_int(S) and 1 <= S <= 255, ("bad direction", row_idx, S)
        assert is_int(m), ("m not int", row_idx)
        assert isinstance(cls, list) and all(is_int(c) for c in cls), ("bad cls", row_idx)

        bits = [i for i in range(N) if (S >> i) & 1]
        m_expected = math.prod(P[i] for i in bits)
        assert m == m_expected, ("modulus mismatch", S, m, m_expected)
        assert 1 <= len(cls) <= 3, ("box count outside 1..3", S, len(cls))
        assert len(set(cls)) == len(cls), ("duplicate class in direction", S, cls)
        assert all(0 <= c < m for c in cls), ("class outside Z/m", S, cls, m)
        assert S not in by_dir, ("direction repeated in JSON", S)
        by_dir[S] = row
        for c in cls:
            assert (S, c) not in box_identities
            box_identities.add((S, c))
        class_counts_hist[len(cls)] = class_counts_hist.get(len(cls), 0) + 1

        # Independent CRT reconstruction of every class from its residues.
        for c in cls:
            computed = 0
            for i in bits:
                r = c % P[i]
                Mi = m // P[i]
                inv = pow(Mi, -1, P[i])
                computed = (computed + r * Mi * inv) % m
            assert computed == c, ("CRT reconstruction failed", S, c)
            crt_checks += 1

        if len(bits) == 1:
            counts["single_rows"] += 1
            counts["single_boxes"] += len(cls)
            single_dirs.add(S)
            i = bits[0]
            assert m == P[i]
            assert sorted(cls) == [0, 1, 2], ("singleton row is not {0,1,2}", S, cls)
            volB = Bsize // m
            sum_vol_B_single += len(cls) * volB
            volB_min = volB if volB_min is None else min(volB_min, volB)
            volB_max = volB if volB_max is None else max(volB_max, volB)
        else:
            assert len(cls) == 3, ("non-singleton row does not have 3 boxes", S, len(cls))
            counts["non_rows"] += 1
            counts["non_boxes"] += len(cls)
            non_dirs.add(S)
            by_popcount[len(bits)] = by_popcount.get(len(bits), 0) + 1
            qprod = math.prod(Q[i] for i in bits)
            assert Fsize % qprod == 0
            volB = Bsize // m
            volF = Fsize // qprod
            assert volB * m == Bsize and volF * qprod == Fsize
            assert volF > 0 and volB > 0
            sum_vol_B_non += len(cls) * volB
            sum_vol_F_non += len(cls) * volF
            volB_min = volB if volB_min is None else min(volB_min, volB)
            volB_max = volB if volB_max is None else max(volB_max, volB)
            volF_min = volF if volF_min is None else min(volF_min, volF)
            volF_max = volF if volF_max is None else max(volF_max, volF)
            for c in cls:
                for i in bits:
                    r = c % P[i]
                    assert 3 <= r <= P[i] - 1, (
                        "non-singleton fixed residue outside [3,p_i-1]",
                        S,
                        c,
                        i,
                        r,
                    )
                    min_residue[i] = r if min_residue[i] is None else min(min_residue[i], r)
                    max_residue[i] = r if max_residue[i] is None else max(max_residue[i], r)
                    fixed_residue_constraints += 1

    assert single_dirs == expected_single, ("singleton masks not exactly the 8 unit masks")
    assert non_dirs == expected_non, ("non-singleton masks not exactly all |S|>=2 masks")
    assert len(fam) == 255 == len(by_dir)
    assert counts == {
        "single_rows": 8,
        "non_rows": 247,
        "single_boxes": 24,
        "non_boxes": 741,
    }, counts
    assert len(box_identities) == 765
    assert class_counts_hist == {3: 255}
    assert fixed_residue_constraints == 3 * sum(
        S.bit_count() for S in expected_non
    ) == 3048

    # Every coordinate's residues in non-singleton boxes, and the singleton union.
    assert all(min_residue[i] == 3 for i in range(N))
    assert all(max_residue[i] == P[i] - 1 for i in range(N))
    # Inclusion-exclusion for the union of the 24 singleton boxes.
    single_union = 0
    for k in range(1, N + 1):
        for T in itertools.combinations(range(N), k):
            Tset = set(T)
            cnt = 3**k * math.prod(P[i] for i in range(N) if i not in Tset)
            single_union += cnt if k % 2 == 1 else -cnt
    assert single_union == Bsize - Fsize == 1_003_735_005

    # Every non-singleton box's restriction to F has the stated volume.  Its
    # full-B volume is Bsize / m; singleton boxes have full-B volume Bsize/p_i.
    # (A singleton box has empty intersection with F.)
    expected_visits_F = sum_vol_F_non
    assert expected_visits_F == sum(
        3 * Fsize // math.prod(Q[i] for i in range(N) if (S >> i) & 1)
        for S in expected_non
    )

    # Load and independently decode .init8 (mixed radix over coordinates in S,
    # digits are residues minus 3 in coordinates 0..7 ascending).
    init_map = {}
    init_lines = 0
    with open(init8_path, "r", encoding="utf-8") as f:
        for raw in f:
            toks = raw.split()
            if not toks:
                continue
            init_lines += 1
            assert len(toks) == 4, ("bad init8 line", init_lines, raw)
            S, b0, b1, b2 = map(int, toks)
            assert S in expected_non and S not in init_map
            bits = [i for i in range(N) if (S >> i) & 1]
            m = math.prod(P[i] for i in bits)
            qp = math.prod(Q[i] for i in bits)
            cs = []
            for b in (b0, b1, b2):
                assert 0 <= b < qp, ("init8 box id outside radix range", S, b, qp)
                t2 = b
                crt = 0
                for i in bits:
                    digit = t2 % Q[i]
                    t2 //= Q[i]
                    r = digit + 3
                    assert 3 <= r < P[i]
                    Mi = m // P[i]
                    inv = pow(Mi, -1, P[i])
                    crt = (crt + r * Mi * inv) % m
                assert t2 == 0
                assert 0 <= crt < m
                cs.append(crt)
            assert len(set(cs)) == 3
            init_map[S] = (m, tuple(sorted(cs)))
    assert init_lines == 247 and set(init_map) == expected_non
    for S in expected_non:
        m_json, cls_json = by_dir[S][1], tuple(sorted(by_dir[S][2]))
        assert init_map[S] == (m_json, cls_json), ("init8/JSON mismatch", S)

    # Load and check .txt rows S m a1 a2 a3.
    txt_map = {}
    txt_lines = 0
    txt_padding = 0
    with open(txt_path, "r", encoding="utf-8") as f:
        for raw in f:
            toks = raw.split()
            if not toks:
                continue
            txt_lines += 1
            assert len(toks) == 5, ("bad txt line", txt_lines, raw)
            S, m, c0, c1, c2 = map(int, toks)
            assert S not in txt_map
            cs = [c0, c1, c2]
            nonneg = [c for c in cs if c != -1]
            assert len(nonneg) >= 1 and all(c >= 0 for c in nonneg)
            assert cs[: len(nonneg)] == nonneg and all(c == -1 for c in cs[len(nonneg) :])
            txt_padding += 3 - len(nonneg)
            bits = [i for i in range(N) if (S >> i) & 1]
            assert m == math.prod(P[i] for i in bits)
            assert len(set(nonneg)) == len(nonneg) and all(0 <= c < m for c in nonneg)
            txt_map[S] = (m, tuple(sorted(nonneg)))
    assert txt_lines == 255 and txt_padding == 0 and set(txt_map) == set(range(1, 256))
    for S, row in by_dir.items():
        assert txt_map[S] == (row[1], tuple(sorted(row[2]))), ("txt/JSON mismatch", S)

    hashes = {
        "best_family8.json": sha256_file(json_path),
        "best_family8.init8": sha256_file(init8_path),
        "best_family8.txt": sha256_file(txt_path),
    }
    saved_hashes = {}
    for line in (LNS8 / "sha256_best8.txt").read_text(encoding="utf-8").splitlines():
        if line.strip():
            hh, name = line.split()
            saved_hashes[name] = hh
    assert hashes["best_family8.json"] == saved_hashes["best_family8.json"]
    assert hashes["best_family8.init8"] == saved_hashes["best_family8.init8"]

    print("PASS structural/CRT audit (independent implementation)")
    print(f"primes p = {list(P)}")
    print(f"free box sizes q = p-3 = {list(Q)}")
    print(f"|B| = prod p_i = {Bsize}")
    print(f"|F| = prod q_i = {Fsize}")
    print(f"|B\\F| = {Bsize - Fsize}; singleton union inclusion-exclusion = {single_union}")
    print(f"JSON rows = {len(fam)}; distinct directions = {len(by_dir)}")
    print(f"singleton rows = {counts['single_rows']}; singleton boxes = {counts['single_boxes']}")
    print(f"non-singleton rows = {counts['non_rows']}; non-singleton boxes = {counts['non_boxes']}")
    print(f"total boxes = {len(box_identities)}; class-count histogram = {class_counts_hist}")
    print(f"non-singleton directions by |S| = {by_popcount}")
    print("all singleton rows are exactly [1<<i, p_i, [0,1,2]] for i=0..7")
    print(
        "all 247 masks with |S|>=2 present; all 8 unit masks present; "
        "no mask repeated; <=3 boxes/direction (exactly 3 each)"
    )
    print(f"non-singleton fixed-residue constraints = {fixed_residue_constraints}")
    print(f"per-coordinate fixed residues min = {[min_residue[i] for i in range(N)]}")
    print(f"per-coordinate fixed residues max = {[max_residue[i] for i in range(N)]}")
    print(f"CRT reconstructions checked = {crt_checks}; all exact")
    print(f"B-box volumes range: [{volB_min}, {volB_max}]")
    print(f"F-restriction volumes range: [{volF_min}, {volF_max}]")
    print(f"sum full-B volumes over singleton boxes = {sum_vol_B_single}")
    print(f"sum full-B volumes over non-singleton boxes = {sum_vol_B_non}")
    print(f"sum full-B volumes over all 765 boxes = {sum_vol_B_single + sum_vol_B_non}")
    print(
        f"sum induced-F volumes over 741 non-singleton boxes = {expected_visits_F} "
        f"(per-point mean {expected_visits_F / Fsize:.12f})"
    )
    print(
        "cross-format checks: init8 -> JSON = 247/247 directions, 741/741 boxes; "
        "txt -> JSON = 255/255 masks, 765/765 boxes"
    )
    for k, v in hashes.items():
        print(f"sha256 {k} = {v}")
    print("stored hash file matches JSON and init8 hashes; txt has no saved hash entry")
    print(
        f"elapsed_seconds = {time.perf_counter() - t0:.6f}; "
        f"platform = {sys.platform}; ru_maxrss = "
        f"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss} "
        "(bytes on macOS, KiB on Linux)"
    )


if __name__ == "__main__":
    main()
