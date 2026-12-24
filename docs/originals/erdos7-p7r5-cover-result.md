# p1=7: explicit 5-admissible cover at n=5; upper bound drops 6 -> 5

*2026-12-22. Work dir `.oma/scratch/n7-r1/p7r5n5/`. No commit.*

## 0. Verdict

**[proved, by explicit finite verification]**
For `p=(7,11,13,17,19)` there is a **5-admissible squarefree box cover of
`B_5`**.  In normalized form (`q_i=p_i-5=(2,6,8,12,14)`, `|F|=16,128`),
the cover has **84 non-singleton boxes in 17 of the 26 non-singleton
directions** (`16` directions use `5` boxes, one uses `4`).  Adding the five
standard singleton boxes in each coordinate gives 109 boxes on
`B_5=323,323` points.  Exact independent enumeration finds **0 holes**.

Consequently, by lifting,

```
r*(n) <= 5   for every n >= 5    at p1=7.
```

Combined with the previous exact no-4 theorem for `p1=7, n<=10`, this gives

```
r*(n) = 5                 for 5 <= n <= 10,
4 <= r*_infty(7) <= 5,
r*_infty(7)=4  iff  some 4-admissible cover exists at some n >= 11.
```

So this round removes the old `<=6` upper bound.  The remaining uncertainty
is exactly **4 vs 5**; the next prime to try for a 4-cover is `n>=11`, since
`n<=10` is completely excluded by the distortion certificate.  Nothing here
concerns official Erdos #7 / distinct moduli.

---

## 1. The witness

Let `q=p-5=(2,6,8,12,14)`.  The file

`.oma/scratch/n7-r1/p7r5n5/best_p7r5_n5_84.init`

has 26 lines, one for every non-singleton mask `1<=mask<32`, in the format
`mask b0 b1 b2 b3 b4`, with `-1` unused.  Box ids are mixed-radix over the
coordinates in the mask using `q_i` (ascending coordinates).  Its SHA-256 is

```
bf547594f49ec8cd51dde38f61e670ac7c00a1e2fe2148c49c26ba85c09ff68c
```

The nonempty directions are

```
masks with 5 boxes: 3,5,6,7,9,10,11,12,13,14,15,17,18,19,20,22
mask with 4 boxes:  21
all other masks:    0 boxes.
```

Thus 84 non-singleton boxes.  The five singleton boxes of coordinate `i`
use residues `0,1,2,3,4`; the free residues `5,...,p_i-1` are the `q_i`
labels of the normalized free box.

### Exact checks (independent implementations)

1. C search-engine verifier (`./p7r5 verify ...`, log `verify_engine.log`):

```
N=16128 holes=0 boxes=84 dirs=17 maxPerDir=5 dup=0
coverage hist: 1:7901 2:6432 3:1707 4:88
```

2. A pure-Python free-box verifier that enumerates every point of every box
(`verify_pure.py free`, log `verify_free.log`) agrees exactly:
`holes=0`, same histogram.

3. The same pure-Python code also checks the **full** box `B_5` (log
`verify_full.log`).  It adds the 25 singleton boxes and maps free labels
`t -> t+5`:

```
N=323323 holes=0 boxes=109 max=5 min=1
coverage hist: 1:43621 2:128362 3:113252 4:34948 5:3140.
```

The full coverage maximum is 5 (so every direction has at most 5 boxes),
and the histogram sums to 323,323.  Independent finite enumeration is the
only input to the existence claim above.

The witness was found by a marginal-greedy run (`greedy SEED=101, alpha=1`);
the deterministic search log is `g101.out`/`g101.err`.  Other seeds also
find zero-hole families (for example seed 1 gives a 108-box cover,
SHA-256 `3398ff54...`); the search was only the source of the witness, the
proof is the explicit enumeration.

---

## 2. Bounds obtained

### Lifting (standard, `[proved]`)

If an r-admissible cover exists on `B_n(p_1,...,p_n)`, the same boxes
(ignoring the extra coordinate) cover `B_{n+k}` for every `k>=0`, with the
same direction multiplicities.  Therefore `r*(n)` is nonincreasing in `n`.

### Apply the n=5 witness

The witness gives `r*(5)<=5`, hence `r*(n)<=5` for all `n>=5`.

### Apply the previous n<=10 no-4 theorem (`erdos7-p7r4-result.md`)

For `p1=7`, the exact r=4 distortion schedule at n=10 gives
`U_10^{(4)}=928138856/940355325<1`; therefore no 4-admissible cover exists
for any `n<=10`.  Hence `r*(n)>=5` for `n<=10`.

Combining:

* `r*(n)=5` for `5<=n<=10`;
* for `n>=11`, only `4` and `5` remain possible;
* `r*_infty(7) ∈ {4,5}`.  It equals 4 exactly if a 4-cover exists at some
  `n>=11`; otherwise it equals 5.

This improves the global bracket from `4<=r*_infty(7)<=6` to
`4<=r*_infty(7)<=5`.

---

## 3. Status / what remains

* `[proved]` The explicit n=5 witness above and lifting give the new upper
  bound 5.
* `[proved, previous round]` No 4-admissible cover for n<=10 at p1=7.
* `[open]` Does a 4-admissible cover exist at some n>=11 (equivalently is
  `r*_infty(7)=4`)?  If none exists, `r*_infty(7)=5` exactly.
* The scalar r=4 distortion infimum already crosses 1 at n=11
  (`m_10~0.9870`, `m_11~1.0502`, numerical only), so that method does not
  settle n>=11.  A 4-cover at n>=11, if it exists, is the remaining route
  to 4; a new obstruction is needed to prove the alternative.
