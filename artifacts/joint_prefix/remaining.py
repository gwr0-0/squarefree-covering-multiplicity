"""Check the yz and xyz budgets for the remaining n=12 shape. Python 3.11+."""
from collections import Counter
from itertools import product
from pathlib import Path

from check import D, H, expand, gap5, key, normalize

T = (1,)*4 + (0,)*3
U = (2,)*4 + (0,)*5


def choices():
    """Try every possible additional edge before reducing by symmetry."""
    level = {()}
    pairs = list(product(range(7), range(9)))
    for b in range(5):
        yield b, level
        if b < 4:
            level = {normalize(T, U, edges + (pair,)) for edges in level
                     for pair in pairs if pair not in edges}


def main():
    rows = Path(__file__).with_name("levels.txt").read_text(encoding="ascii").splitlines()
    data = {}
    for row in rows:
        code, lower, values = row.split()
        if code in data:
            raise ValueError("duplicate key")
        data[code] = int(lower), list(map(int, values.split(",")))

    margins = []
    for b, level in choices():
        counts = Counter()
        for edges in sorted(level):
            code = key(T, U, edges)
            lower, values = data.pop(code)
            if not 2 <= lower <= 5:
                raise ValueError((code, lower))
            w = expand(T, U, edges, values)
            # gap5 charges four xyz deletions. Test at most lower-1 instead.
            margin = gap5(w, 0) + 5*(D-H)*(5-lower)*max(w.values())
            if margin <= 0:
                raise ValueError((code, margin))
            margins.append(margin)
            counts[lower] += 1
            if lower <= 4:
                outside = sum(y >= 4 or z >= 4 for y, z in edges)
                if b + lower < 6 or outside < 2:
                    raise ValueError(("failed corollary", code, lower))
        print("yz =", b, "bounds 2,3,4,5:", [counts[i] for i in range(2, 6)])
    if data or len(margins) != 585:
        raise ValueError("unexpected case list")
    print("minimum 5*gap for xyz bounds =", min(margins))
    print("PASS n=12 b+c>=6 and at least two yz lines outside the 4 by 4 block")


if __name__ == "__main__":
    main()
