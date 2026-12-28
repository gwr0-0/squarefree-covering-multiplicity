# p7-relaxed-p12: fixed A plus containing-13 B; CEGIS boundary and an exact fibre-union obstruction for all round-4 A candidates

*Independent scratch subagent `p7-relaxed-p12`, 2026-12-28. All new files are in
`.work/p7_relaxed_p12/`. No Git-tracked file was modified, staged, committed
or pushed. Inputs were the authorised reports and npz candidates of
`.work/p12_construct_round4/` and `.work/p7_highh_round4/`. This is the
squarefree repeated-modulus box-cover checkpoint, not the official
Erdős–Selfridge / Erdős #7 problem.*

## 0. Bottom line

**No Q13 4-cover was constructed and no new lower bound for the general
problem was proved.** `r*∞(7)` remains `[open]` and P(12,4) remains `[open]`.

The main result is an **exact finite obstruction for every saved round-4 A
candidate**:

> For each of the 11 npz candidate families A from round 4, we exhibit a set
> F of 2,000 distinct A-holes on Q12 such that any containing-13 family B
> (directions S={13}∪T, T nonempty, any arity, at most four boxes per
> direction) can cover at most
> \[
>   U(F)=\sum_{\emptyset\ne T\subseteq[12]}4\max_p
>        |\{x\in F:x_T=p\}|
> \]
> points of F×[49].  In every case U(F) is between 41,536 and 43,492, while
> |F×[49]|=49·2,000=98,000. Hence U(F)<49|F| and no B can cover F×[49].
> Therefore none of these 11 A candidates can be completed to a Q13
> 4-cover by adding any containing-13 boxes.

The numbers are exact integer counts; every hole in every F was verified
directly against the corresponding A; `verify_screen.py` independently
recomputes all U values and checks all 22,000 candidate-hole witnesses. This
is a finite-subset obstruction for each fixed A. It does not exclude a
different A (and hence does not exclude a general Q13 cover or P12).

A real-box CEGIS with fixed A=`opt2M_p6` and B directions of sizes 2..4
through 13 (pairs/triples/quads, 298 directions) was also run. It found
exact holes at every solved round and no cover; the master reached 475,006
variables at W=1,568 points (32 complete A-hole fibres) and then timed out.
The fibre union bound above explains why no completion exists for this A;
the CEGIS timeout is only a secondary solver boundary.

## 1. Inputs and exact setup

The P12 target is Q12\Z with
\[
 q=(3,7,9,13,15,19,25,27,33,37,39,43),\quad
 |Q_{12}|=967\,837\,657\,161\,375,
\]
\[
 Z=\{0\}^4\times[15]\times\cdots\times[43],\quad
 |Z|=393\,910\,320\,375.
\]
The Q13 free box is Q13=Q12×[49], with q13=49.

The best saved round-4 candidate is `opt2M_p6.npz` (SHA-256
`aada8cb73bbb7276231004ad22555718175c56a6c1b3755c2beac1fd86bf486e`). Its
`chosen` array was decoded as follows: a direction is a bitmask of [12];
patterns are mixed-radix codes using the coordinate bases in increasing
order. We verified the decoding using the known SAT hole of the candidate
in the round-4 report.

`p12_candidate.py` gives the exact structure of the candidates:

* `opt2M_p6`: 781 directions (66 pairs, 220 triples, 495 quads), exactly
  four boxes in every direction, 3,124 boxes;
* all directions avoid coordinate 13 and have size at least two;
* all patterns are in range and no direction has more than four boxes.

The round-4 report also gives the candidates and their fresh hole rates;
e.g. `opt2M_p6` has 21,465/300,000 = 7.155% fresh holes on target points,
and `all4083_100k_v2` has 27,015/300,000 = 9.005%. Those are not covers.

The 11 npz files screened here are:
`opt2M_p6`, `all4083_100k_v2`, `cart25_all`, `cegis_fib`, `cegis_fib_all`,
`master_W1000_s7_d4`, `opt100k_s11`, `opt100k_long`, `cart100_low`,
`ils_best`, and `pair500k`. (`pair500k` is pair-only.) For each one,
§3 proves that no containing-13 B can complete it.

The containing-13 direction set B is
\[
 \mathcal D_B=\{\{13\}\cup T:\varnothing\ne T\subseteq[12]\}.
\]
It contains 4,095 directions. A B-family has at most four boxes per such
direction. Total B volume capacity is
\[
 \frac{4}{49}\left(\prod_{i=1}^{12}\left(1+\frac1{q_i}\right)-1\right)
 =\frac{2364563452}{19948070961}
 =0.118535945\ldots;
\]
the pairs/triples/quads through 13 alone have capacity
\(0.117449546\ldots\). The A-hole fraction of `opt2M_p6` is about 0.0715,
so the obstruction is **not** the total B volume; it is the per-direction
four-box pattern concentration (the fibre union bound).

## 2. Exact oracle and fixed-A full-fibre CEGIS

### 2.1 Oracle

`sat_oracle.py` is a CP-SAT hole oracle on Q13: one-hot Booleans x_{i,v},
exactly-one per coordinate, and for every box (S,a) the clause
\(\bigvee_{i\in S}(x_i\ne a_i)\). A satisfying assignment is an exact hole;
INFEASIBLE would be a cover of Q13. The model is tiny (sum q_i = 319
one-hot Booleans) plus one clause per box. It was tested on A alone and
returns exact A-holes in hundredths of a second. Every returned hole was
also directly checked against the full family.

We also use the older complete backtracking oracle from `.work/p7_n13_higharity/`
only for the small sanity checks; all main holes below were produced by the
CP-SAT oracle and independently verified directly.

### 2.2 Full-fibre CEGIS

For an A-hole \(x\in Q_{12}\), a Q13 completion needs every slice
\((x,a)\), \(a\in[49]\), covered by B. We therefore use complete 49-point
fibres as witness objects. `cegis_relaxed.py`:

1. fixes A (`opt2M_p6` by default);
2. maintains a set of hard A-hole fibres and a pool of verified A-holes
   (`A_hole_fibers.json`, 200 uniform holes, from `a_holes.py`);
3. solves a CP-SAT master choosing real B boxes in
   \(D_B(K)=\{S\ni13:2\le|S|\le K\}\) (K=4 means 12 pairs, 66 triples,
   220 quads; 298 directions), at most four boxes per direction, covering
   all points in the hard fibres plus guidance fibres;
4. checks admissibility (A and B directions are disjoint because A avoids
   13), then runs the exact SAT oracle on A∪B;
5. adds the full fibre of every new exact A-hole and several more unseen
   pool fibres, and repeats.

No master run returned `INFEASIBLE`; no SAT call returned `INFEASIBLE`; no
cover was found.

### 2.3 Runs

**Pilot** (`cegis_relaxed_k4_pilot.json`, K=4, initial 20 hard fibres,
2 guidance fibres, up to 3 new pool fibres per round, 30 s master limit,
2 CP-SAT workers):

| round | hard fibres | W points | variables | master status | B boxes | total A+B boxes | SAT hole |
|---:|---:|---:|---:|---|---:|---:|---|
| 0 | 20 | 980 | 310,268 | OPTIMAL (18.2 s) | 961 | 4,085 | `(1,6,4,12,8,4,3,14,19,8,27,20,15)` |
| 1 | 24 | 1,176 | 365,393 | FEASIBLE (30.1 s) | 1,127 | 4,251 | `(2,0,0,1,0,0,0,0,0,0,0,0,45)` |
| 2 | 28 | 1,372 | 420,077 | FEASIBLE (30.2 s) | 1,176 | 4,300 | `(2,2,7,9,3,0,4,17,21,5,29,24,5)` |
| 3 | 32 | 1,568 | 475,006 | UNKNOWN (29.6 s) | — | — | — |

The SAT oracle found each listed hole in 0.04–0.15 s and the hole is a
point of Q13 missed by A∪B. A resumed run with the 32 saved fibres and a
90 s master limit (`resume_k4_h32_r1.json`) also returned `UNKNOWN` after
90.23 s. `verify_relaxed_rounds.py cegis_relaxed_k4_pilot.json` checks
three solved rounds, their families and holes, plus all 32 final hard
fibres as genuine A-holes: `verified rounds 3 hard fibres 32 PASS`.

The pilot's final 32-fibre set itself does **not** yield a fibre-union
obstruction: for the K=4 direction set the correct bound is 1,728 > 1,568
(and for all containing-13 directions it is 16,952 > 1,568), so a master
timeout there is not a proof of infeasibility. The proof for A comes
from the separate 2,000-hole sample in §3.

## 3. Exact fibre-union obstruction for every round-4 A

### 3.1 Correct formula

Fix a finite set \(F\) of A-holes. For \(T\ne\varnothing\), let
\(M_T(p)=|\{x\in F:x_T=p\}|\). A B-box of direction \(\{13\}\cup T\) has a
\(T\)-pattern p and a fixed value a at coordinate 13. For each fibre x with
\(x_T=p\), it covers exactly the single slice (x,a). Boxes of the same
direction may share p and use up to four different a values, so for a fixed
T the maximum number of points of F×[49] coverable by all B-boxes of
direction \(\{13\}\cup T\) is at most
\[
   4\max_p M_T(p).
\]
Summing over all nonempty T:
\[
 U(F)=\sum_{\varnothing\ne T\subseteq[12]}4\max_p M_T(p)
\]
is an upper bound on the number of points of F×[49] coverable by any B.
Consequently, if \(U(F)<49|F|\), no containing-13 B can cover F×[49], so A
cannot be completed.

**Correction note.** A quick earlier computation used the sum of the four
largest **distinct** T-pattern counts instead of \(4\max_p M_T(p)\). That is
not valid when q_T is small or when four boxes share a T-pattern with
different 13-values. The numbers here use the correct \(4\max_p\) formula;
the erroneous 1,501<1,568 proposal for the 32-fibre CEGIS set is discarded.
The corrected value at 32 fibres is 1,728>1,568, so that set is not an
obstruction.

### 3.2 Screening all candidates

`screen_candidates.py` (and `screen_more.py`) sample 2,000 distinct uniform
Q12 points that are holes of each candidate A, verify them exactly, and
compute U. All 11 candidates give U<49F:

| candidate | A boxes | F | U(F) | 49F | ratio | obstruction |
|---|---:|---:|---:|---:|---:|---|
| opt2M_p6 | 3,124 | 2,000 | 42,240 | 98,000 | 0.4310 | yes |
| all4083_100k_v2 | 8,181 | 2,000 | 41,832 | 98,000 | 0.4269 | yes |
| cart25_all | 10,205 | 2,000 | 41,564 | 98,000 | 0.4241 | yes |
| cegis_fib | 3,124 | 2,000 | 43,492 | 98,000 | 0.4438 | yes |
| cegis_fib_all | 10,317 | 2,000 | 41,728 | 98,000 | 0.4258 | yes |
| master_W1000_s7_d4 | 808 | 2,000 | 41,536 | 98,000 | 0.4238 | yes |
| opt100k_s11 | 3,124 | 2,000 | 42,108 | 98,000 | 0.4297 | yes |
| opt100k_long | 3,124 | 2,000 | 41,836 | 98,000 | 0.4269 | yes |
| cart100_low | 3,124 | 2,000 | 41,928 | 98,000 | 0.4278 | yes |
| ils_best | 3,124 | 2,000 | 42,008 | 98,000 | 0.4287 | yes |
| pair500k | 264 | 2,000 | 41,788 | 98,000 | 0.4264 | yes |

For `opt2M_p6`, restricting B to pairs/triples/quads through 13 (T sizes
1..3) gives the smaller bound 20,744<98,000, but the all-arity failure is
already enough. The ratio is far from 1: the candidate holes are too
diffuse for the four-box-per-direction B budgets, even though the total
B volume capacity 0.1185 exceeds the A hole fraction (~0.0715).

The actual 12-tuples of all 22,000 holes are saved in
`screen_candidates.json` (`holes` field for each candidate).
`verify_screen.py` reloads every candidate, directly checks every saved
point against all A boxes, recomputes every U from scratch, and confirms
the saved values and the inequalities; it prints
`PASS: all saved candidate holes verified and all U values recomputed`.

### 3.3 Scope and consequence

* This is an exact obstruction for each of the 11 **fixed** A families and
  any containing-13 B (all arities, four boxes per direction).
* It is not a proof that there is no other A with a Q13 completion. The
  necessary condition \(U(F)\ge49|F|\) for every finite subset F of A-holes
  is a concrete filter that any future A must pass.
* It also shows that adding more B direction arities to these A's cannot
  help: the upper bound already includes all 4,095 containing-13 directions.

## 4. What this means for the relaxed route

The round-4 A candidates were optimised to minimise scattered holes on
Q12. The exact fibre bound shows that scattered holes are the wrong shape
for a containing-13 B completion. For example, with 2,000 sampled A-holes
the all-B union bound is only about 43% of the target 49|F|. Total volume
is not the issue; the four-box-per-direction T-pattern concentration is.

The next constructive target is therefore an A whose holes are strongly
concentrated in patterns that B can exploit. An exploratory finite-sample
comparison (not a certificate) gives the scale: hole sets supported on a
subbox with the first two coordinates fixed have fibre-union ratio about
0.77 at F=2,000, while fixing the first three or four coordinates raises it
to about 1.25 and 2.13 respectively. Thus a viable A would need its holes
concentrated on at least a low-dimensional structured set (or an equivalent
pattern concentration), not the ~7% scattered holes of the round-4
candidates. Finding such an A still requires covering most of Q12; the
limiting case where A leaves only Z is precisely the open P(12,4) target
(and B can handle Z by the known slab lift). This explains both why the
present candidates fail and why the relaxed route has not removed the
original P12 difficulty.

A concrete next computation is to modify the P12 optimiser to include the
fibre-union ratio \(U(F)/(49|F|)\) (or a surrogate) as an objective, or to
search directly for an A covering Q12\H for a structured H of volume at
most the B capacity (≤11.85% of Q13; e.g. a fixed-coordinate slab). Any
new A can be screened in under a minute by the exact test of §3 before
attempting B.

## 5. Evidence labels and files

* `[proved]` (elementary): the fibre-union upper bound U(F) and the
  implication U(F)<49|F| ⇒ no B completion for that A.
* `[verified]`: decoding/structural checks of the candidate families;
  direct verification of all 22,000 saved A-holes; all U values and
  inequalities; the CEGIS round families, B-budget/A-disjointness and
  recorded exact holes; `verify_screen.py` and `verify_relaxed_rounds.py`
  both PASS.
* `[computer-assisted]`: CP-SAT master statuses and SAT hole-oracle outputs.
  SAT never returned INFEASIBLE; no cover is claimed.
* `[searched]`: the fixed-A full-fibre CEGIS schedule and the 11-candidate
  screening sample selection.
* `[open]`: P(12,4); any A that passes the fibre filter; any Q13 4-cover;
  `r*∞(7)∈{4,5}`. The official Erdős–Selfridge / Erdős #7 problem is
  unrelated and remains open.

Files (all under `.work/p7_relaxed_p12/`):

* `REPORT.md` — this report.
* `NOTES.md` — working notes and audit trail (including the correction note).
* `p12_candidate.py` — loads and validates candidate npz families A.
* `a_holes.py`, `A_hole_fibers.json`, `A_hole_fibers_2k.json` — uniform
  verified A-hole samples (200 and 2,000) used by the CEGIS/screening.
* `sat_oracle.py` — exact CP-SAT Q13 hole oracle.
* `oracle.py` — copied old complete backtracking oracle for small checks.
* `cegis_relaxed.py` — fixed-A, containing-13 full-fibre CEGIS.
* `cegis_relaxed_k4_pilot.json/log`, `resume_k4_h32_r1.json/log` — CEGIS
  runs and timeouts.
* `verify_relaxed_rounds.py` — checks saved CEGIS rounds and A-hole fibres.
* `screen_candidates.py`, `screen_more.py` — sampling and fibre-union
  screening of the 11 candidates.
* `screen_candidates.json` — all saved 2,000-hole sets and exact bounds.
* `verify_screen.py` — independent re-verification of all screening holes
  and U values.
* `A_structure.json` — structural statistics of `opt2M_p6`.
* `SHA256SUMS.txt` — checksums of scripts and main outputs.

## 6. Reproduction

Run from the repository root (Python 3, NumPy, OR-Tools CP-SAT):

```sh
python3 .work/p7_relaxed_p12/p12_candidate.py \
  .work/p12_construct_round4/opt2M_p6.npz
python3 .work/p7_relaxed_p12/a_holes.py --samples 30000 --need 200 \
  --seed 20261235 --out .work/p7_relaxed_p12/A_hole_fibers.json
python3 .work/p7_relaxed_p12/cegis_relaxed.py --K 4 --rounds 4 \
  --seconds 30 --sat-seconds 60 --hard-fibers 20 --guide-fibers 2 \
  --add-fibers 3 --workers 2 --seed 20261237 \
  --out .work/p7_relaxed_p12/cegis_relaxed_k4_pilot.json
python3 .work/p7_relaxed_p12/verify_relaxed_rounds.py \
  .work/p7_relaxed_p12/cegis_relaxed_k4_pilot.json
python3 .work/p7_relaxed_p12/screen_candidates.py
python3 .work/p7_relaxed_p12/screen_more.py
python3 .work/p7_relaxed_p12/verify_screen.py
```

(All scripts use at most two CP-SAT workers in the solver runs; the
screening/verification scripts are single-threaded.)

## 7. Round-6 addendum: structured hole-shape targets

Round 6 continued the search for an A whose holes could pass the fibre-union
filter and be covered by containing-13 B. Details are in
`round6/REPORT.md` and `round6/shape_search.py/json`.

Summary:

* For product hole sets \(H=\prod_i[s_i]\), the asymptotic fibre-union ratio
  is \((4/49)(\prod_i(1+1/s_i)-1)\); viability requires
  \(\prod_i(1+1/s_i)\ge53/4=13.25\).
* A log-gain DP (grid \(5\cdot10^{-4}\)) found the best product target
  \(s=(1,1,1,4,15,19,25,27,33,37,39,43)\), of exact volume
  \(4/2457=0.1628\%\), exact factor \(15597568/1159839=13.448\ldots\), and
  asymptotic ratio \(1.01617\ldots\). This is a numerical DP optimum on the
  stated grid, not a global proof over all hole shapes.
* Fixed-coordinate subboxes: first-2, first-3 and first-4 fixed have exact
  asymptotic ratios 0.44381, 0.86416 and 1.67485. Thus fixing only three
  coordinates fails asymptotically even though the F=2000 sample ratio is
  1.24767; finite-sample passes must be interpreted with care.
* Non-product slab unions of volume 5.6--9.9% gave F=2000 ratios
  0.733--0.789 (all obstructions). No larger structured target passing the
  filter was found.
* Consequently any passing product target leaves at most 0.1628% of Q12 as
  holes, so A would need to cover at least 99.837% of Q12. The best current
  A (`opt2M_p6`) has 21,532/300,000 = 7.1773% holes on a fresh Q12 sample,
  and all 11 round-4 candidates have F=2000 fibre-union ratios at most
  0.4438. No new A was found that passes the necessary condition.
* An elementary density bound \(|H|/|Q_{12}|<0.093488\) is necessary for any
  completion (from \(\max_p P_H\le\min(1,1/(h q_T))\)); the current
  candidates are below it, so their failure is a pattern/shape obstruction.
* The saved structured fibre samples and product target were independently
  rechecked by `round6/verify_shape.py` (PASS).
* No B CEGIS was rerun for round 6 because no new A passed the filter and
  the old candidates are already excluded by round 5.
