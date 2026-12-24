# `r*_infty(5) = 3`: a verified 3-admissible cover at n=8

*2026-12-22. Discovery dir `.oma/scratch/n7-r1/lns8/`; independent adversarial
audit `.oma/scratch/n7-r1/ref8zero/REFEREE.md`: PASS WITH CORRECTIONS.  No
commit.*

## 0. Final result

**[proved + verified]**

```
r*(n) >= 3 for every n          (all-n no-2 theorem, erdos7-distortion-alln-result.md)
r*(8) <= 3                      (explicit 3-admissible cover, this report)
```

By the cylinder lifting monotonicity (`r*(n)` is non-increasing in n), the
second line gives `r*(n)<=3` for every `n>=8`. Hence

```
r*(n) = 3 for every n >= 8,
r*_infty(5) := lim_n r*(n) = 3 .
```

Thus the central value of Problem A in `erdos7-critical-multiplicity.md` is
**settled**: `r*_infty(5)=3`.  In particular the longstanding conjectured
lower half `>=3` was proved for all n and the newly found cover gives the
matching upper bound.

This does **not** solve the official Erdős–Selfridge / Erdős #7 odd covering
problem.  The box family uses every direction modulus three times (it is
`3`-admissible, not distinct); the odd-covering reduction also involves
prime-power/exponent bookkeeping.  No claim is made for `r*_infty(p_1)` with
`p_1>5`; the construction is at `p_1=5`.  (The all-n lower bound holds for all
`p_1>=5`.)

---

## 1. The cover at n=8

Primes and free-box sizes:

```
p = (5,7,11,13,17,19,23,29),
q = p-3 = (2,4,8,10,14,16,20,26),
|F| = prod q_i = 74,547,200,
|B| = prod p_i = 1,078,282,205.
```

The saved family `lns8/best_family8.json` has

* 255 directions (all nonempty subsets of [8]), each with exactly 3 boxes;
* 765 distinct boxes = 247 non-singleton directions x 3 + 8 singleton
  directions x 3;
* singleton rows are exactly `[1<<i, p_i, [0,1,2]]` (covering all points
  where some coordinate is in {0,1,2});
* each non-singleton box fixes every coordinate in its direction to a
  residue in `[3,p_i-1]`; these are ordinary coordinate boxes (CRT
  consistency checked).

Exact verification, reproduced independently by the lead and by the
adversarial referee:

```
free box F (74,547,200 points):       0 holes, max coverage 7
full box B (1,078,282,205 points):    0 holes, max coverage 8
```

Free-box coverage histogram (sum = 74,547,200):

```
0:0
1:26612599   2:25459408   3:15826784   4:5625497
5:954863     6:66078      7:1971
```

Files:

* `lns8/best_family8.json` (canonical full-box CRT representation),
  SHA-256 `ee653a3552581b1eef0c154146479e6b0585161d4007948c641d4b54781a7a5c`;
* `lns8/best_family8.init8`, SHA-256
  `d1f005bdb2c8b7d32f7e4311704140060841d1d1001f4792a941f35aed0cd085`;
* `lns8/verify8_free_best.log`, `verify8_full_best.log`,
  `verify_json8_structural.log`.

Independent checks:

* the lead's own Python/numpy rebuild from JSON enumerated 741 non-singleton
  boxes (152,698,335 point visits) on the 74,547,200 free points: **0 holes**;
* re-running the supplied free verifier: 0 holes in ~0.5 s;
* re-running the full-box verifier over all 1,078,282,205 points: 0 holes,
  max multiplicity 8 in ~7 s;
* `ref8zero` independently used slab-wise NumPy enumeration over the whole
  full box: 0 holes, 3,035,719,785 visits, 5.3 s; structure/CRT cross-format
  checks all pass.  Verdict PASS WITH CORRECTIONS.

One phrase in the discovery report needs the referee's correction:
non-singleton boxes are not literally contained in `F` as subsets of `B`
(unfixed coordinates may take 0,1,2).  What is true is that their
restrictions to `F` cover `F`; points outside `F` are already covered by the
singleton rows.  The direct full-box verification settles this and the final
result is unchanged.

## 2. How it was found

`lns8` continued the large-neighborhood attack after correcting the weighted
acceptance bug found in `lns7` (see `erdos7-lns4-result.md`).  Memory-safe
compressed arrays were essential:

* lift the verified n=7 1841-hole family to n=8: `1841*26 = 47,866` holes;
* sparse new-direction greedy/pair LNS reduced this to 673 holes;
* memory-safe weighted greedy with squeaky-wheel weights: 673 -> 121 -> 19 ->
  1 hole;
* a coupled two-direction repair from the 1-hole family found a pair
  replacement with `bestCov=47=E` and produced **0 holes**;
* all final claims are exact enumerations, not heuristic counts.

Search details, intermediate counts and code are in
`.oma/scratch/n7-r1/lns8/FINDINGS.md`.

## 3. Status

* **Solved:** `r*_infty(5)=3`, and `r*(n)=3` for all `n>=8` (by lifting).
* **Known earlier:** `r*(2)=r*(3)=r*(4)=4`; for `n=5,6,7` `r*(n)` is 3 or 4
  by finite search/known lower bound; not decided here.  The value
  `r*(n)=3` at n=8 is new; the previous measured statement "r*(n)=4 for
  n<=8" is superseded (at n=8).
* **Still open:** official Erdős–Selfridge / Erdős #7; `r*_infty(p_1)` for
  larger `p_1`; `omega(L)>=10`; the old B1/CDL targets.
