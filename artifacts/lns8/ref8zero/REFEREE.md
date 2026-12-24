# Independent referee report — zero-hole 3-admissible family at `n=8` (`lns8`)

*2026-12-22. Referee directory: `.oma/scratch/n7-r1/ref8zero/`. I wrote only
inside this directory; I did not modify any `lns8` artifact and made no commit.*

## Verdict

**PASS WITH CORRECTIONS.** The mathematical claim is genuine and independently
confirmed: `best_family8.json` is a **3-admissible family of boxes on**
`B_8 = prod Z/p_i`, `p=(5,7,11,13,17,19,23,29)`, with **765 distinct boxes**
(exactly 3 in each of the 255 directions), **0 holes on all 1,078,282,205
points of `B_8`**, and **0 holes on the shifted free box**
`F = prod {3,...,p_i-1}` of size **74,547,200**.

The corrections are documentary, not numerical or logical:

1. A non-singleton box with all fixed residues in `[3,p_i-1]` does **not**
   literally lie entirely inside `F` as a subset of `B_8`, because its
   unconstrained coordinates still range over all of `Z/p_i` (including
   `0,1,2`). What is true (and sufficient) is that its **restriction to `F`**
   is a valid nonempty box. The overstatement in `lns8/FINDINGS.md` lines
   72–76 (“hence lies entirely inside the shifted free box”) should be replaced
   by “hence its restriction to the shifted free box is the induced box”.
   This does not affect the result: the full-`B_8` cover was verified directly,
   both by `lns8` and independently here.
2. The consequence is about the **squarefree box Problem A**: it establishes
   `r*_infty(5)=3` in that box model. It does **not** solve official
   Erdős–Selfridge / Erdős #7 (odd distinct covering systems). Any summary
   should carry that qualification; see §4 below.

Small documentation nit: `lns8/sha256_best8.txt` records hashes for `.json`
and `.init8` but not `.txt`, although `FINDINGS.md` refers to hashes for the
final files. I computed the `.txt` hash below. No files were changed.

---

## 1. Structural, CRT, size and cross-format audit

Independent script: `audit_structural.py`; output: `audit_structural.log`.
It reads `best_family8.json` directly, without using `make_json8.py` or any
`lns8` verifier. It separately decodes `best_family8.init8` and
`best_family8.txt` and compares both to the JSON.

Inputs and SHA-256 (independently recomputed):

```
ee653a3552581b1eef0c154146479e6b0585161d4007948c641d4b54781a7a5c  best_family8.json
d1f005bdb2c8b7d32f7e4311704140060841d1d1001f4792a941f35aed0cd085  best_family8.init8
4cb3c81633811b1badcf666ea4f918d9de6bfe0dd0b42c6c969175c8e493f691  best_family8.txt
```

The first two match `sha256_best8.txt`; no `lns8` input changed during audit.

Findings (all checks are exact assertions in the script):

```
PASS structural/CRT audit (independent implementation)
primes p = (5,7,11,13,17,19,23,29); q = p-3 = (2,4,8,10,14,16,20,26)
|B| = 1078282205; |F| = 74547200; |B\F| = 1003735005
JSON rows = 255; distinct masks = 255
singleton rows = 8, boxes = 24
non-singleton rows = 247, boxes = 741
total distinct boxes = 765; class-count histogram = {3:255}
non-singleton directions by |S| = {2:28, 3:56, 4:70, 5:56, 6:28, 7:8, 8:1}
singleton rows are exactly [1<<i, p_i, [0,1,2]] for i=0,...,7
non-singleton fixed-residue constraints = 3048
per-coordinate fixed-residue min = (3,3,3,3,3,3,3,3)
per-coordinate fixed-residue max = (4,6,10,12,16,18,22,28)
CRT reconstructions checked = 765; all exact
init8 -> JSON: 247/247 directions, 741/741 boxes agree
txt -> JSON: 255/255 masks, 765/765 boxes agree
```

Details:

* Every direction is a nonempty subset of `[8]`; all 255 masks occur once, so
  no direction is repeated. Every row has exactly 3 distinct classes, so the
  maximum is 3 per direction and the family is **exactly 3-admissible**
  (all 255 directions, including singleton directions, have 3 boxes).
* For every row `[S,m,[c_1,..,c_k]]`, `m = prod_{i in S} p_i`, every `c_j` lies
  in `[0,m-1]`, all classes in a row are distinct, and independently
  reconstructing `c_j` from its residues `c_j mod p_i` via CRT reproduces it.
  Thus all 765 `(S,c)` box identities are distinct.
* For all 247 non-singleton directions, every fixed coordinate residue is in
  `[3,p_i-1]`; the minima/maxima by coordinate are listed above. The 8
  singleton directions are exactly `S={i}`, `m=p_i`, classes `{0,1,2}`.
* Every box has positive integral cardinality. In `B`,
  `|box| = |B| / prod_{i in S} p_i = |B|/m`; range `[1,215656441]`, with
  singleton-box volume sum `2,264,733,708`, non-singleton-box volume sum
  `770,986,077`, and grand total
  `3,035,719,785 = sum_v v * (#points covered v times)` (confirmed by the
  independent full-box check). A non-singleton box's restriction to `F` has
  size `|F| / prod_{i in S} q_i`, range `[1,9318400]`; summed over all 741
  non-singleton boxes this is `152,698,335` point visits, confirmed by the
  independent free-box histogram. Singleton boxes have empty intersection
  with `F` because their fixed value is in `{0,1,2}`.
* There are no duplicate boxes or repeated directions.

## 2. Independent exact coverage checks

Neither check uses an `lns8` executable or C verifier. Both read
`best_family8.json` directly in Python/NumPy (Python 3, NumPy 2.5.5).

### 2.1 Free box `F` — `check_free.py` / `check_free.log`

A `uint8` array of shape `(2,4,8,10,14,16,20,26)` is allocated
(74,547,200 points). Each of the 741 non-singleton boxes is added by basic
multidimensional slicing at coordinates `(c mod p_i) - 3`, leaving other axes
free. (Singleton boxes are empty on `F`, as asserted by the script.) The
0-dimensional full-direction boxes are handled explicitly.

```
PASS independent NumPy exact free-box coverage check
shape = (2,4,8,10,14,16,20,26); |F| = 74547200
non-singleton boxes added = 741; singleton rows skipped = 8
total point visits = 152698335
holes = 0 / 74547200
covered = 74547200; nonzero fraction = 1.000000000000
minimum coverage = 1; maximum coverage = 7
coverage histogram = 0:0 1:26612599 2:25459408 3:15826784 4:5625497 5:954863 6:66078 7:1971
histogram total = 74547200; weighted coverage sum = 152698335
weighted sum equals total point visits: True
histogram exactly matches lns8 verify8_free_best.log: True
timing: load=0.000159s alloc=0.000007s fill(741 boxes)=0.047310s
        count+histogram=0.307056s total=0.354532s
peak RSS = 773177344 bytes (macOS)
```

Thus every point of `F` is covered; the full multiplicity distribution agrees
with the one reported by `lns8`.

### 2.2 Full box `B` — `check_full_slab.py` / `check_full_slab.log`

As a second, logically independent exact check, the full box was enumerated
without using the free-box reduction: split `B` by the first coordinate
`a_0 in Z/5` into five `uint8` slabs of shape `(7,11,13,17,19,23,29)`
(215,656,441 points each), and add every one of the 765 boxes meeting that
slab. Total work is the full 3,035,719,785 point visits.

```
slab a0=0: holes=0 max_cov=8
slab a0=1: holes=0 max_cov=8
slab a0=2: holes=0 max_cov=8
slab a0=3: holes=0 max_cov=7
slab a0=4: holes=0 max_cov=7
PASS independent NumPy exact full-B slab coverage check
|B| = 1078282205; 5 slabs of shape (7,11,13,17,19,23,29)
boxes represented = 765
total point visits = 3035719785
holes full = 0 / 1078282205
covered = 1078282205; nonzero fraction = 1.000000000000
minimum coverage = 1; maximum coverage = 8
full coverage histogram = 1:109184884 2:328342738 3:369460850 4:204139754
                          5:58495934 6:8184687 7:466797 8:6561
histogram total = 1078282205; weighted sum = 3035719785
weighted sum equals total box volumes: True
maximum coverage matches lns8 full-box max multiplicity: True
timing: load=0.000293s slabs_total=5.294850s wall_total=5.295627s
peak RSS = 2175565824 bytes (macOS)
```

So the zero-hole result holds directly on the full box, not merely via a
deduction from the free box. No point of `B` is uncovered.

## 3. Why covering `F` (and the singleton rows) gives a cover of `B`

Let `F = {x in B : x_i in {3,...,p_i-1} for every i}`, identified with
`prod Z/q_i` by `x_i -> x_i-3`. This is a shifted box, not a subgroup of `B`.

* The 24 singleton boxes are the sets `{x_i = a}` for each coordinate `i` and
  `a in {0,1,2}`. Their union is exactly
  `B \ F = {x : some x_i in {0,1,2}}`. Its size by inclusion–exclusion is
  `1,003,735,005 = |B|-|F|`, and every singleton box is disjoint from `F`.
  Hence every point outside `F` is covered by a singleton row.
* Each non-singleton box fixes only coordinates in its direction `S` to
  residues in `[3,p_i-1]`; therefore its intersection with `F` is the induced
  box `{(x_i-3)_{i in S} = (r_i-3)_{i in S}}` on `prod Z/q_i`, and it is
  nonempty. Its full-box version may also contain points outside `F` on free
  coordinates; that is harmless and is exactly why “lies entirely inside `F`”
  is the wrong wording. Restricting the 741 non-singleton boxes to `F`, the
  independent free-box check shows all 74,547,200 points of `F` are covered.
  Together with the singleton rows this covers all of `B`; the full-box check
  confirms this directly without relying on the argument.
* Admissibility: there are at most 3 boxes in each direction (in fact exactly
  3 in each of all 255 directions). Thus the family is 3-admissible; it is not
  a 2-admissible family.

## 4. Consequence for `r*_infty(5)` and relation to official Erdős #7

**The box result implies `r*_infty(5) = 3`.** The all-`n` theorem in
`erdos7-distortion-alln-result.md` (independently audited in
`.oma/scratch/n7-r1/refdist1/REFEREE.md`) states that for every `n` and all distinct odd primes
`p_1<...<p_n` with `p_1>=5`, no 2-admissible box family covers `B_n`. Hence
`r*_infty(5) >= 3`. The present verified family is a 3-admissible cover at
`n=8` with `p_1=5`; covering families lift upward by leaving any appended
coordinate free, and admissibility is preserved. Under the definition pinned
in `.oma/scratch/rstar5/REPORT.md` (`r*_infty(p_1) = lim_n r*(n) = inf_n r*(n)`, the
minimum `r` attained at some rank with smallest prime `p_1`), this gives
`r*_infty(5) <= 3`, hence `r*_infty(5)=3`.

There is **no contradiction** with any proved earlier result:

* The all-`n` no-2 theorem is consistent with (and supplies the lower bound
  for) this conclusion.
* Earlier statements in `erdos7-critical-multiplicity.md` that “`r=3` covers
  nothing through `n=8`” were explicitly labelled **measured/searched**, not
  proved. Those searches are superseded by this explicit construction. The
  earlier verified `n=7` 3121-hole search bound is unaffected (a cover at
  rank 8 does not imply one at rank 7 by this construction). No earlier
  proved impossibility of a 3-admissible cover at `n=8` was found.
* The limit conclusion `r*_infty(5)=3` does not require deciding `r*(n)` at
  smaller ranks or claiming `r*(n)=3` for all `n>=5`; lifting gives the upper
  bound for ranks `>=8` and the all-`n` lower bound gives the rest of the
  limit.

**Official Erdős–Selfridge / Erdős #7 is untouched.** This family is a finite
coordinate-box cover of the specific finite product `B_8`, with at most 3
residue classes per direction. The 255 direction moduli
`m_S = prod_{i in S} p_i` are distinct across directions, but each is repeated
3 times (different residue classes); it is **not** a covering system of the
integers with pairwise distinct moduli. The box model is a fibre-wise
squarefree residual of the standard reduction, not equivalent to Erdős #7
(the reduction additionally needs excess-budget and 3-adic bookkeeping; see
`erdos7-critical-multiplicity.md` §1 and §6). Thus the construction settles
box Problem A / the critical multiplicity limit, and proves no official
odd-distinct covering-system conjecture.

## 5. Reproduce

From the repository root:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 .oma/scratch/n7-r1/ref8zero/audit_structural.py
PYTHONDONTWRITEBYTECODE=1 python3 .oma/scratch/n7-r1/ref8zero/check_free.py
PYTHONDONTWRITEBYTECODE=1 python3 .oma/scratch/n7-r1/ref8zero/check_full_slab.py
```

The corresponding logs are the three `*.log` files in this directory. All
three scripts exited 0; the reported assertions are enforced in code.
