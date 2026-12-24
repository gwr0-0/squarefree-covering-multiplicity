"""Exact direct-slice tests of the verified p1=5,n=8 3-cover against p1=7.

Reads ../lns8/best_family8.json read-only.  All output is inside this dir.
"""
import json, math, collections, itertools

P = [5, 7, 11, 13, 17, 19, 23, 29]
COMMON = list(range(1, 7))  # primes 7,11,13,17,19,23

raw = json.load(open('../lns8/best_family8.json'))
assert len(raw) == 255

rows = []
for mask, M, rs in raw:
    assert M == math.prod(P[i] for i in range(8) if (mask >> i) & 1)
    assert len(rs) == 3
    rows.append((mask, rs))

# expand to 765 boxes; res[i] = residue on coordinate i if i in direction
boxes = []
for mask, rs in rows:
    for r in rs:
        res = {i: r % P[i] for i in range(8) if (mask >> i) & 1}
        # non-singleton boxes never use 0,1,2 on their own coordinates
        if bin(mask).count('1') >= 2:
            assert all(v >= 3 for v in res.values())
        else:
            i = next(iter(res))
            assert res[i] in (0, 1, 2)
        boxes.append(res)
assert len(boxes) == 765

def project(survivors, common):
    """Return Counter over directions of DISTINCT projected boxes."""
    fam = set()
    for res in survivors:
        T = tuple(i for i in common if i in res)
        key = (T, tuple(res[i] for i in T))
        fam.add(key)
    cnt = collections.Counter(T for T, r in fam)
    return cnt, len(fam), fam

def slice_boxes(fixed, common):
    out = []
    for res in boxes:
        ok = True
        for i, v in fixed.items():
            if i in res and res[i] != v:
                ok = False; break
        if not ok:
            continue
        # keep only boxes with nonempty projected direction
        if not any(i in res for i in common):
            continue
        out.append(res)
    return out

print("=== one-coordinate slice: p1=7,n=7 (coords 1..7, primes 7..29) ===")
for a in (3, 4):
    surv = slice_boxes({0: a}, list(range(1, 8)))
    cnt, nf, fam = project(surv, list(range(1, 8)))
    print("x_5=", a, "distinct boxes", nf, "dirs", len(cnt),
          "mult dist", sorted(collections.Counter(cnt.values()).items()),
          "max", max(cnt.values()))

print()
print("=== two-coordinate slice: p1=7,n=6 (coords 1..6, primes 7..23) ===")
best = None
allmx = []
for a in (3, 4):
    for b in range(3, 29):
        surv = slice_boxes({0: a, 7: b}, COMMON)
        cnt, nf, fam = project(surv, COMMON)
        mx = max(cnt.values())
        # singleton directions include original 0,1,2 rows of p1=5 cover
        single_counts = {i: cnt[(i,)] for i in COMMON}
        rec = (mx, a, b, nf, sorted(collections.Counter(cnt.values()).items()),
               single_counts)
        allmx.append(rec)
        if best is None or mx < best[0]:
            best = rec
print("number of slices tested:", len(allmx))
print("min over slices of max direction multiplicity:", best[0])
print("attained e.g.", best)
print("min over slices of max singleton-direction multiplicity:",
      min(max(r[5].values()) for r in allmx))
print("range of max multiplicity:", min(r[0] for r in allmx), max(r[0] for r in allmx))

print()
print("=== three-coordinate slice: p1=7,n=5 (coords 1..5, primes 7..19) ===")
best5 = None
for a in (3, 4):
    for b in range(3, 21):      # p=23
        for c in range(3, 29):  # p=29
            surv = slice_boxes({0: a, 6: b, 7: c}, list(range(1, 6)))
            cnt, nf, fam = project(surv, list(range(1, 6)))
            mx = max(cnt.values())
            if best5 is None or mx < best5[0]:
                best5 = (mx, a, b, c, nf, sorted(collections.Counter(cnt.values()).items()))
print("min over slices of max direction multiplicity:", best5[0], "at", best5)
