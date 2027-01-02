"""Integer replay for prefix I. Python 3.11+, NumPy, and GCC or Clang on Linux/macOS."""
from collections import defaultdict
import ctypes
from functools import cache
from itertools import product
from math import prod
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

HERE = Path(__file__).resolve().parent
Q = (13, 15, 19, 25, 27, 33, 37, 39, 43, 49)
SCALE = 10**9
COUNTS = np.array([(a, b, 4-a-b) for a in range(5) for b in range(5-a)])
TRIPLES = np.array(list(product(range(15), repeat=3)))
OBSERVED = (1, 2, 4)  # physical masks, tail coordinates numbered from zero


def compile_loops(tmp):
    path = Path(tmp) / "enumerate.so"
    subprocess.run([os.environ.get("CC", "cc"), "-std=c11", "-O3", "-fPIC", "-shared",
                    str(HERE / "enumerate.c"), "-o", str(path)], check=True)
    lib = ctypes.CDLL(str(path))
    i32 = np.ctypeslib.ndpointer(dtype=np.int32, flags="C_CONTIGUOUS")
    i64 = np.ctypeslib.ndpointer(dtype=np.int64, flags="C_CONTIGUOUS")
    u64 = np.ctypeslib.ndpointer(dtype=np.uint64, flags="C_CONTIGUOUS")
    lib.prices.argtypes = [i32, i32, i32, i32, i64, i64]
    lib.prices.restype = None
    lib.survivors.argtypes = [ctypes.c_int, i64, i64, i64, u64]
    lib.survivors.restype = ctypes.c_int64
    return lib


def geometry():
    groups = defaultdict(list)
    for x, y, z in product(range(3), range(7), range(9)):
        if (x == 0 and y < 4) or (x == 1 and z < 4):
            continue
        if y == 4 and (4 <= z < 8 or (x == 0 and z < 4)):
            continue
        groups[x, (0 if y < 4 else min(y, 5)), (0 if z < 4 else 4 if z < 8 else 8)].append((x, y, z))
    orbits = [groups[g] for g in sorted(groups)]
    sizes = list(map(len, orbits))
    assert len(groups) == 17 and sum(sizes) == 109
    tag = np.repeat(np.arange(17, dtype=np.int32), sizes)
    pts = np.array([p for orbit in orbits for p in orbit])
    reps = ((0, 1, 2), (0, 4, 5), (0, 4, 8))
    # All plane counts in a block are placed at its least value.
    planes = np.zeros((3375, 109), np.int32)
    for i in range(3):
        for j, rep in enumerate(reps[i]):
            planes[:, pts[:, i] == rep] += COUNTS[TRIPLES[:, i], j, None]
    pure = np.flatnonzero(COUNTS.max(axis=1) == 4)
    corners = np.flatnonzero(np.isin(TRIPLES, pure).all(axis=1)).astype(np.int32)
    assert corners.shape == (27,) and planes.max() <= 12
    lines = np.zeros((1, 109), np.int32)
    for a, b in ((1, 2), (0, 2), (0, 1)):
        hits = np.array([(pts[:, a] == v) & (pts[:, b] == w)
                         for v, w in product(reps[a], reps[b])])
        lines = (lines[:, None, :] + hits).reshape(-1, 109)
    assert lines.shape == (729, 109) and lines.max() == 3
    return sizes, (lines, tag, planes, corners)


@cache
def coefficients(key):
    order = key[:3] + tuple(range(3, 10))
    theta = key[3:]
    assert sorted(order) == list(range(10)) and len(theta) == 10
    d = [Q[i]-t for i, t in zip(order, theta, strict=True)]
    assert min(theta) >= 0 and min(d) >= 1
    physical = [None]*1023
    for j, t in enumerate(theta):
        den = 512*prod(d[:j+1])
        rows = []
        for bits in range(1 << j):
            m = 1 << bits.bit_count()
            scale = (512//m)*prod(d[i]-1 for i in range(j) if not (bits >> i) & 1)
            rows.append([scale*max(0, m*(r+4)-4-t) for r in range(29)])
        # Sum over all successful supersets of each earlier subset.
        for i in range(j):
            for mask in range(1 << j):
                if not (mask >> i) & 1:
                    for r in range(29):
                        rows[mask][r] += rows[mask | (1 << i)][r]
        for mask, row in enumerate(rows):
            b = (1 << order[j]) + sum(1 << order[i] for i in range(j) if (mask >> i) & 1)
            assert physical[b-1] is None
            physical[b-1] = [(x*SCALE + den-1)//den for x in row]
    assert all(row is not None and 0 <= row[0] <= row[-1] <= 28*SCALE for row in physical)
    return np.array(physical, dtype=np.int64)


def tables():
    bank = defaultdict(list)
    for line in (HERE / "weights.txt").read_text(encoding="ascii").splitlines():
        i, *data = map(int, line.split())
        assert len(data) == 30 and min(data[13:]) >= 0
        bank[i].append((tuple(data[:13]), data[13:]))
    assert set(bank) == set(range(100)) and sum(map(len, bank.values())) == 950
    assert len({key for rows in bank.values() for key, w in rows}) == 186
    return [bank[i] for i in range(100)]


def prices(lib, sizes, config, rows):
    mass = sum(sum(a*b for a, b in zip(w, sizes, strict=True)) for key, w in rows)
    assert 0 < 2*28*SCALE*mass < 2**63
    fee = sum(coefficients(key)[:, None, :]*np.array(w, dtype=np.int64)[None, :, None]
              for key, w in rows)
    assert fee.shape == (1023, 17, 29) and np.all(np.diff(fee, axis=2) >= 0)
    out = np.empty(1023 + 3*3375, np.int64)
    lib.prices(*config, fee, out)
    assert all(out[b-1] == 0 for b in OBSERVED) and out.min() >= 0
    need = mass*SCALE - sum(map(int, out[:1023]))
    values = out[1023:].reshape(3, 3375)
    assert abs(need) + 3*int(values.max()) < 2**63
    return need, values


def restricted(need, values):
    # Hold the x counts fixed. A node closes only if one table bounds
    # every completion of the remaining y,z counts at that node.
    grids = values.reshape(3, len(need), 15, 225)
    targets = TRIPLES[COUNTS[TRIPLES, 2].sum(axis=1) <= 1]
    assert len(targets) == 425
    total = [0]*4
    margin = []

    def visit(fixed, remaining, depth):
        worst = fixed + sum(grid.max(axis=1) for grid in remaining)
        if worst.min() < 0:
            total[depth] += 1
            margin.append(-int(worst.min()))
            return
        assert remaining, "an allocation survives"
        # Split first where the most children close immediately.
        trials = [(worst-grid.max(axis=1))[:, None]+grid for grid in remaining]
        i = min(range(len(trials)), key=lambda a: np.count_nonzero(trials[a].min(axis=0) >= 0))
        best = trials[i].min(axis=0)
        closed = best < 0
        if closed.any():
            total[depth+1] += int(closed.sum())
            margin.append(-int(best[closed].max()))
        for col in np.flatnonzero(~closed):
            visit(fixed+remaining[i][:, col], remaining[:i]+remaining[i+1:], depth+1)

    for t in targets:
        visit(-need, [grids[j, :, a, :] for j, a in enumerate(t)], 0)
    mass = sum(n*225**(3-i) for i, n in enumerate(total))
    assert mass == 4841015625 and min(margin) > 0
    assert total == [348, 17248, 17309, 3600] and min(margin) == 13381706679
    print("Restricted:", mass, "excluded; node counts", total, "minimum integer gap", min(margin))


def example(need, values):
    # This allocation survives the tables. It does not specify a cover.
    indices = [1354, 1084, 3154]
    counts = COUNTS[TRIPLES[indices]]
    assert counts.tolist() == [
        [[1, 1, 2], [0, 0, 4], [0, 4, 0]],
        [[0, 4, 0], [3, 0, 1], [0, 4, 0]],
        [[4, 0, 0], [0, 0, 4], [0, 4, 0]],
    ]
    excess = sum(values[j, :, i] for j, i in enumerate(indices)) - need
    assert int(excess.min()) == 303404937169959
    print("Surviving allocation with two x=2 entries:", indices)


def census(lib, need, values):
    # Order only affects the number of bitset intersections performed.
    average_order = values.sum(axis=2, dtype=object).sum(axis=0) - 3375*need.astype(object)
    order = np.argsort(average_order)
    first, second, third = np.ascontiguousarray(values[:, order])
    key = np.ascontiguousarray(need[order, None]-first)
    rank = np.argsort(third, axis=1)
    assert third.shape == (100, 3375)
    suffix = np.zeros((100, 3376, 53), dtype=np.uint64)
    suffix[np.arange(100)[:, None], np.arange(3375), rank//64] = np.uint64(1) << (rank % 64).astype(np.uint64)
    reverse = suffix[:, ::-1]
    np.bitwise_or.accumulate(reverse, axis=1, out=reverse)
    left = lib.survivors(100, key, second, np.sort(third, axis=1), suffix)
    print("Full census:", 3375**3-left, "excluded,", left, "remaining")
    assert left == 496858875


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    scratch = HERE.parents[1] / ".work"
    scratch.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=scratch) as tmp:
        lib = compile_loops(tmp)
        sizes, config = geometry()
        results = [prices(lib, sizes, config, rows) for rows in tables()]
        need = np.array([s for s, _ in results], dtype=np.int64)
        values = np.stack([v for _, v in results], axis=1)
        restricted(need[:69], values[:, :69])
        example(need, values)
        census(lib, need, values)
    print("PASS: prefix I requires at least two x=2 boxes across x4,x5,x6")


if __name__ == "__main__":
    main()
