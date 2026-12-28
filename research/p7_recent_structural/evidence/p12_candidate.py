#!/usr/bin/env python3
"""Load/validate a P12 candidate npz as boxes on Q12 (indices 0..11)."""
import json
import sys
from pathlib import Path
import numpy as np
import qbox

HERE = Path(__file__).resolve().parent


def load_chosen(path):
    d = np.load(path, allow_pickle=True)
    Q = [int(x) for x in d["Q"]]
    chosen = d["chosen"]
    fam = {}
    boxes = []
    for mask, pats in chosen:
        bits = tuple(i for i in range(len(Q)) if (int(mask) >> i) & 1)
        pats = [tuple() if x is None else x for x in pats]
        for code in pats:
            vals = []
            c = int(code)
            for i in bits:
                vals.append(c % Q[i])
                c //= Q[i]
            assert c == 0
            pat = tuple(vals)
            fam.setdefault(bits, []).append(pat)
            boxes.append((bits, pat))
    return fam, boxes, Q


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else str(HERE.parent / "p12_construct_round4" / "opt2M_p6.npz")
    fam, boxes, Q12 = load_chosen(path)
    print("input", path)
    print("Q12", Q12)
    print("directions", len(fam), "boxes", len(boxes))
    from collections import Counter
    ar = Counter(len(S) for S in fam)
    pc = Counter(len(p) for p in fam.values())
    print("arity -> dirs", dict(sorted(ar.items())))
    print("patterns-per-direction counts", dict(sorted(pc.items())))
    maxp = max(len(p) for p in fam.values())
    # Structural checks relative to Q13=A-free boxes: directions avoid 13.
    seen = set()
    for S, pats in fam.items():
        assert all(0 <= i < 12 for i in S) and len(S) >= 2
        assert len(pats) <= 4, (S, len(pats))
        for p in pats:
            assert len(p) == len(S)
            assert all(0 <= v < int(Q12[i]) for v, i in zip(p, S))
            assert (S, tuple(p)) not in seen
            seen.add((S, tuple(p)))
    print("structural checks PASS; max boxes/direction", maxp)
    json.dump({"input": path, "Q12": Q12, "directions": len(fam),
               "boxes": len(boxes), "max_per_dir": maxp,
               "arity_counts": dict(ar), "pattern_count_hist": dict(pc)},
              open(HERE / "A_structure.json", "w"), indent=1)


if __name__ == "__main__":
    main()
