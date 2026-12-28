#!/usr/bin/env python3
"""Verify the saved candidate-hole witnesses and the fibre union bound.

Checks, for each candidate:
  - every saved 12-tuple is a genuine A-hole (numpy exact box scan);
  - U = sum_{T nonempty} 4*max_p #{x: x_T=p} is recomputed and equals saved;
  - U < 100?  (the target is 49*F at F=2000).
"""
import json
import itertools
from collections import Counter
from pathlib import Path
import numpy as np

from p12_candidate import load_chosen

HERE = Path(__file__).resolve().parent
BASE = HERE / "p12_construct_round4"


def verify_candidate_boxes(holes_np, boxes):
    for S, p in boxes:
        m = np.ones(holes_np.shape[0], dtype=bool)
        for k, i in enumerate(S):
            m &= (holes_np[:, i] == p[k])
            if not m.any():
                break
        assert not m.any(), (S, p)


def compute_U(holes):
    U = 0
    for k in range(1, 13):
        for T in itertools.combinations(range(12), k):
            c = Counter(tuple(x[i] for i in T) for x in holes)
            U += 4 * max(c.values())
    return U


def main():
    d = json.load(open(HERE / "screen_candidates.json"))
    for name, rec in d.items():
        holes = [tuple(x) for x in rec["holes"]]
        F = len(holes)
        assert F == rec["F"] and len(set(holes)) == F
        fam, boxes, Q12 = load_chosen(str(BASE / name))
        verify_candidate_boxes(np.array(holes, dtype=np.int64), boxes)
        U = compute_U(holes)
        assert U == rec["U_all"] and 49 * F == rec["target"]
        assert rec["obstruction"] == (U < 49 * F)
        print(name, "F", F, "U", U, "target", 49 * F,
              "ratio", round(U / (49 * F), 6), "obstruction", U < 49 * F)
    print("PASS: all saved candidate holes verified and all U values recomputed")


if __name__ == "__main__":
    main()
