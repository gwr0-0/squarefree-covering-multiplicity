# p1=7, r=4: finite lower bound and failed 4-cover search

> **Update (ROUND-45):** an explicit 5-admissible cover at n=5 exists
> (`erdos7-p7r5-cover-result.md`), giving `r*(n)<=5` for all `n>=5`.
> Combined with this report: `r*(n)=5` for `5<=n<=10`, and
> `4 <= r*_infty(7) <= 5`.  The finite no-4 result and search below stand.

*2026-12-22. Work dirs `.oma/scratch/n7-r1/{p7r4dist,p7r4cover}`. No commit.*

## 0. Verdict

No change to `4 ≤ r*_infty(7) ≤ 6` globally, but two new finite facts.

1. **No 4-admissible cover for p1=7, n≤10.**  For `q_i=p_i−4` and
   `r=4`, an explicit stage-dependent distortion schedule at n=10 gives

   ```
   U_10^{(4)} = 928138856/940355325 = 0.9870086672... < 1.
   ```

   By scalar distortion and lifting, this proves `r*(n)≥5` for n≤10 at
   p1=7 (no 4-cover).  The numerical infimum crosses 1 at n=11:
   `m_10≈0.9870087`, `m_11≈1.0502085` (heavily searched but not proved
   globally).  Thus the scalar distortion method proves no-4 only through
   n=10; beyond n=11 it is inconclusive.
2. **No 4-cover found at n=6.**  The first capacity-allowed 4-cover target
   `q=(3,7,9,13,15,19)`, |F|=700,245, has best verified family with
   **109,690 holes** (15.6645%; 84.335% coverage), after corrected weighted
   greedy, pair-LNS and ruin-and-recreate.  This is `[searched]`; it does not
   prove nonexistence (indeed the n=10 distortion bound already proves no
   4-cover at n=6).
3. Direct slicing of the p1=5,n=8 3-cover gives p1=7,n=6/7 slices with max
   direction multiplicity at least 6 (exact enumeration of slices), so no
   direct 4-admissible slice exists.

Hence p1=7 remains `4 ≤ r*_infty(7) ≤ 6`; the exact value is open.

---

## 1. r=4 adaptive distortion

For `q_i=p_i−4`, a 4-admissible cover implies

```
1 ≤ U_n^{(4)}(c) = Σ_j c_j E[(4(2^{K_{j-1}}−1)/q_j − (1−1/c_j))_+],
B_i ~ Bernoulli(c_i/q_i), 1≤c_i≤q_i.
```

At n=10 the exact schedule
`c=(1,1,1,13/9,15/11,19/15,25/13,9/5,11/7,37/9)` gives the exact rational
`928138856/940355325<1`.  Since a cover at n≤10 lifts to n=10, no 4-cover
exists for any n≤10 at p1=7; i.e. `r*(n)≥5` there.

Numerically the infimum `m_n=inf_c U_n^{(4)}(c)` is nondecreasing; searches
give

```
n:   6        10        11
m:   0.6490   0.9870087 1.0502085
```

(n=6,10 are rigorous schedule values; n=11 numerical infimum only).
At n=11 an optimizer finds `U_11≈1.0502085`, with schedule
`k=(0,0,0,1,1,1,2,2,2,2,3)`,
`c=(1,1,1,13/9,15/11,19/15,25/13,9/5,11/7,37/25,39/11)`, exact value
`110644325768/105354624375 >1`.
At n=6 fixed-c optimum is still ~1.00185, while adaptive c reaches 0.649.
If `m_11>1` could be proved globally, that would only establish that this
scalar test cannot exclude 4-covers for n≥11; it is not a no-4 theorem.

## 2. Search at n=6 for a 4-cover

Definitions: q=(3,7,9,13,15,19), |F|=700245, 57 non-singleton directions,
4 boxes each =228 boxes plus 24 singletons for the full box.

Best exact family:

```
holes free = 109690 / 700245 = 0.15664517
full box same, max mult 6; 57 dirs x4
```

Search path: greedy starts ~127k–160k holes; corrected weighted
squeaky-wheel single-direction sweeps reached 111,305; coupled 4+4 pair-LNS
to 111,039; ruin-and-recreate to 109,690.  Final is 1-opt and tested-pair
local optimum (possible pair pool limited); diagnostics show overlap mass far
below what a cover would require.  No zero family; no claim of impossibility
(search only; and a rigorous no4 at n≤10 comes from the exact distortion
certificate, not from this search).

## 3. Files

* `.oma/scratch/n7-r1/p7r4dist/FINDINGS.md`, scripts/logs.
* `.oma/scratch/n7-r1/p7r4cover/FINDINGS.md`, best_p7r4.init, verifiers/logs.

**Scope.** `r*_infty(5)=3` unchanged. `4≤r*_infty(7)≤6` unchanged. Official
Erdős–Selfridge untouched.
