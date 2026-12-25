"""Check the line-intersection bounds for every choice of three prefix lines."""
from collections import Counter
from itertools import product


def verify():
    grid = tuple(product(range(3), range(7), range(9)))
    center = (0, 0, 0)
    families = []
    for i in range(3):
        family = {}
        for p in grid:
            if p[i] == 0:
                line = frozenset(q for q in grid if q[:i]+q[i+1:] == p[:i]+p[i+1:])
                family[p] = line
        families.append(family)
    # A token at p can pay w(p). A free token can pay up to max(w).
    seen = 0
    for keys in product(*families):
        lines = [f[k] for f, k in zip(families, keys, strict=True)]
        hits = Counter(p for line in lines for p in line)
        centered = {i for i, k in enumerate(keys) if k == center}
        b_fixed = Counter()
        c_fixed = Counter()
        b_free = 0
        c_free = int(not centered)
        for i, k in enumerate(keys):
            bad = [j for j in range(3) if k[j] != 0]
            if len(bad) == 2:
                b_free += (1, 3, 3)[i]
            else:
                b_fixed.update(lines[i])
                if not bad or bad[0] in centered:
                    c_fixed[k] += 1
        b_need = c_need = 0
        for p, count in hits.items():
            s = p.count(0)
            b_need += max(0, max(0, s+count-1) - max(0, s-1) - b_fixed[p])
            c_need += max(0, s+count-3 - c_fixed[p])
        if b_need > b_free or c_need > c_free:
            raise ValueError(keys)
        seen += 1
    if seen != 35721:
        raise ValueError(seen)
    print("PASS line intersection bounds:", seen, "triples")


if __name__ == '__main__':
    verify()
