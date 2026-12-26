#!/usr/bin/env python3
"""Exact pure-Python verification of the p=11, r=8, n=4 free-box cover.

The normalized free box has sizes q_i = p_i - r = (3,5,9,11).
A box in direction S fixes its coordinates to the mixed-radix value in its
JSON list.  We enumerate every free-box point and the full box after adding
the r singleton boxes per coordinate.  No sampling is used.
"""
from __future__ import annotations

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path


def require(condition: bool, message: str) -> None:
    """Fail explicitly even under ``python -O`` (unlike a bare assert)."""
    if not condition:
        raise SystemExit(f"FAIL p=11 r=8 n=4 verification: {message}")


def main() -> None:
    witness = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name(
        "best_p11_r8_n4.json"
    )
    data = json.loads(witness.read_text(encoding="utf-8"))
    P = data["P"]
    r = data["r"]
    n = data["n"]
    q = data["q"]
    require(
        P == [11, 13, 17, 19] and r == 8 and n == 4 and q == [3, 5, 9, 11],
        "unexpected P, r, n or q",
    )

    directions: dict[int, list[int]] = {}
    for key, values in data["boxes"].items():
        require(key.isdigit(), f"non-integer direction key {key!r}")
        S = int(key)
        require(2 <= S.bit_count() <= n and 1 <= S < (1 << n), f"bad direction {S}")
        require(S not in directions, f"duplicate direction {S}")
        require(isinstance(values, list) and 1 <= len(values) <= r, f"bad box list for {S}")
        require(len(set(values)) == len(values), f"duplicate box in direction {S}")
        size = 1
        for i in range(n):
            if S >> i & 1:
                size *= q[i]
        require(all(0 <= b < size for b in values), f"box id out of range for {S}")
        directions[S] = values

    def decode(S: int, b: int) -> dict[int, int]:
        vals: dict[int, int] = {}
        for i in range(n):
            if S >> i & 1:
                vals[i] = b % q[i]
                b //= q[i]
        require(b == 0, f"mixed-radix overflow for direction {S}")
        return vals

    boxes = [(S, decode(S, b)) for S, bs in directions.items() for b in bs]
    total_boxes = len(boxes)
    max_per_dir = max(len(v) for v in directions.values())
    require(len(directions) == 11, f"expected 11 directions, got {len(directions)}")
    require(total_boxes == 61, f"expected 61 boxes, got {total_boxes}")
    require(max_per_dir == 8, f"expected max 8 per direction, got {max_per_dir}")

    def check(domain_sizes: list[int], extra_singletons: bool) -> tuple[int, list[int]]:
        hist: dict[int, int] = {}
        holes = 0
        for point in itertools.product(*(range(a) for a in domain_sizes)):
            coverage = 0
            for _, fixed in boxes:
                if all(point[i] == v for i, v in fixed.items()):
                    coverage += 1
            if extra_singletons:
                coverage += sum(1 for i in range(n) if point[i] >= q[i])
            hist[coverage] = hist.get(coverage, 0) + 1
            if coverage == 0:
                holes += 1
        return holes, [hist.get(k, 0) for k in range(max(hist) + 1)]

    free_holes, free_hist = check(q, False)
    full_holes, full_hist = check(P, True)
    print(f"witness = {witness}")
    print(f"directions = {len(directions)} boxes = {total_boxes} max_per_direction = {max_per_dir}")
    print(f"free box: N={sum(free_hist)} holes={free_holes} hist={free_hist}")
    print(f"full box: N={sum(full_hist)} holes={full_holes} hist={full_hist}")
    require(free_holes == 0, f"free-box holes = {free_holes}")
    require(full_holes == 0, f"full-box holes = {full_holes}")
    require(free_hist == [0, 804, 560, 105, 16], f"unexpected free hist {free_hist}")
    require(
        full_hist == [0, 4940, 18776, 18337, 4136],
        f"unexpected full hist {full_hist}",
    )
    require(max_per_dir <= r, f"direction multiplicity {max_per_dir} exceeds {r}")
    require(
        max(k for k, v in enumerate(full_hist) if v) <= r,
        "full-box multiplicity exceeds r",
    )

    # For r <= 7 the union bound already excludes a cover at n=4.
    capacities = []
    for rr in range(1, 8):
        qq = [p - rr for p in P]
        product = Fraction(1)
        total = Fraction(0)
        for size in qq:
            product *= Fraction(size + 1, size)
            total += Fraction(1, size)
        capacities.append(rr * (product - 1 - total))
    require(all(c < 1 for c in capacities), f"some r<=7 capacity is >= 1: {capacities}")
    require(
        capacities[-1] == Fraction(2779, 2880),
        f"wrong r=7 capacity {capacities[-1]}",
    )
    print("union-bound capacities r=1..7: " + " ".join(str(c) for c in capacities))
    print("all capacities < 1; r=7 capacity = 2779/2880")
    print("PASS p=11 r=8 n=4 exact free- and full-box verification")


if __name__ == "__main__":
    main()
