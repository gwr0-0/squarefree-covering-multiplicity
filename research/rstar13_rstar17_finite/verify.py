#!/usr/bin/env python3
"""Exact checks for the finite p=13 and p=17 results in this package.

Checks:
  * p=13, n=3, r=11 free-box cover and its full B_3(13) extension;
  * p=13, n=4, r=10 free-box cover and its full B_4(13) extension;
  * the elementary r=10, n=3 obstruction proving r_13^*(3)=11;
  * p=17, n=3, r=13 free-box cover and its full B_3(17) extension;
  * the union-bound capacity 288/385<1 proving r_17^*(3)=13.

Only the standard library is used.  Run from the repository root:
    python3 -B research/rstar13_rstar17_finite/verify.py
"""
from __future__ import annotations

import itertools
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"


def check_cover(label: str, filename: str, n: int, r: int, p: tuple[int, ...]) -> None:
    q = tuple(x - r for x in p)
    record = json.loads((DATA / filename).read_text())
    assert record["n"] == n and record["r"] == r, (label, "n/r mismatch")
    assert tuple(record.get("q", q)) == q, (label, record.get("q"), q)
    boxes = []
    for row in record["chosen"]:
        direction = tuple(sorted(int(x) for x in row["direction"]))
        pattern = tuple(int(x) for x in row["pattern"])
        assert len(direction) == len(pattern) and len(direction) >= 2, (label, row)
        assert len(set(direction)) == len(direction), (label, "duplicate coordinate")
        for i, value in zip(direction, pattern):
            assert 0 <= i < n and 0 <= value < q[i], (label, row, q)
        boxes.append((direction, pattern))
    assert len(set(boxes)) == len(boxes), (label, "duplicate box")
    counts = Counter(direction for direction, _ in boxes)
    assert max(counts.values()) <= r, (label, counts)

    def holes_in(moduli: tuple[int, ...]) -> tuple[int, int, int]:
        by_direction: dict[tuple[int, ...], set[tuple[int, ...]]] = {}
        for direction, pattern in boxes:
            by_direction.setdefault(direction, set()).add(pattern)
        directions = tuple(by_direction)
        holes = 0
        maximum = 0
        total = 0
        for point in itertools.product(*[range(x) for x in moduli]):
            total += 1
            coverage = sum(
                tuple(point[i] for i in direction)
                in by_direction[direction]
                for direction in directions
            )
            if coverage == 0:
                holes += 1
            maximum = max(maximum, coverage)
        return total, holes, maximum

    free_total, free_holes, free_max = holes_in(q)
    assert free_holes == 0, (label, "free holes", free_holes)
    print(
        f"{label}: free N={free_total} holes=0 max={free_max} "
        f"boxes={len(boxes)} max/dir={max(counts.values())}"
    )

    # Extend the singleton-free free-box cover to a full-box cover by adding
    # the r singleton boxes per coordinate outside the free box.
    full_boxes = list(boxes)
    for i in range(n):
        for value in range(q[i], p[i]):
            full_boxes.append((tuple([i]), (value,)))
    full_counts = Counter(direction for direction, _ in full_boxes)
    assert max(full_counts.values()) <= r, (label, full_counts)
    boxes = full_boxes
    full_total, full_holes, full_max = holes_in(p)
    assert full_holes == 0, (label, "full holes", full_holes)
    print(
        f"{label}: full N={full_total} holes=0 max={full_max} "
        f"boxes={len(full_boxes)} max/dir={max(full_counts.values())}"
    )


def p13_n3_obstruction() -> None:
    """Every 10-admissible family on Q_3(q=(3,7,9)) has a hole.

    a_x = number of {1,2}-patterns at x, b_x = number of {1,3}-patterns.
    After these boxes, layer x has (7-a_x)(9-b_x) uncovered cells.  At most
    ten {2,3}-boxes can remove ten cells from that layer, and at most ten
    {1,2,3}-boxes can cover ten further cells in total.  The integer minimum
    below is 11, so no 10-admissible cover exists.
    """
    best = 10**9
    witness = None
    for a in itertools.product(range(8), repeat=3):
        if sum(a) > 10:
            continue
        for b in itertools.product(range(10), repeat=3):
            if sum(b) > 10:
                continue
            value = sum(max(0, (7 - a[i]) * (9 - b[i]) - 10) for i in range(3))
            if value < best:
                best, witness = value, (a, b)
    assert best == 11, (best, witness)
    print(
        "p=13 n=3 r=10 obstruction: min guaranteed uncovered after "
        f"{{1,2}},{{1,3}},{{2,3}} is {best}>10; witness {witness}; PASS"
    )


def p17_n3_capacity() -> None:
    q = (5, 7, 11)
    capacity = 12 * (
        Fraction(1, q[0] * q[1])
        + Fraction(1, q[0] * q[2])
        + Fraction(1, q[1] * q[2])
        + Fraction(1, q[0] * q[1] * q[2])
    )
    assert capacity == Fraction(288, 385) and capacity < 1
    print(f"p=17 n=3 r=12 capacity {capacity} < 1; PASS")


def main() -> None:
    check_cover("p=13 n=3 r=11", "p13_n3_r11.json", 3, 11, (13, 17, 19))
    check_cover("p=13 n=4 r=10", "p13_n4_r10.json", 4, 10, (13, 17, 19, 23))
    p13_n3_obstruction()
    check_cover("p=17 n=3 r=13", "p17_n3_r13.json", 3, 13, (17, 19, 23))
    p17_n3_capacity()
    print("PASS rstar13_rstar17_finite")


if __name__ == "__main__":
    main()
