# p7-n13-higharity: a forced high-arity direction through coordinate 13, real-box CEGIS probes, and a finite union-bound obstruction

> **Archive correction note (2026-12-28).** The final paragraph of §2 below
> overstates the scope: the counting proves the last-coordinate theorem at
> \(n=13\), or more generally at the least dimension \(n\ge13\) admitting a
> cover with \(q_n>4(n-1)\). It is false at a nonminimal \(n\), since a cover
> at \(n-1\) lifts without using coordinate \(n\). The corrected statement
> is in `../REPORT.md` §1; all \(n=13\) conclusions of this report stand.

*Independent scratch subagent `p7-n13-higharity`, 2026-12-28. All new files are
in `.work/p7_n13_higharity/`. No Git-tracked file was modified, staged,
committed or pushed. This concerns the squarefree repeated-modulus box-cover
checkpoint, not the official Erdős–Selfridge / Erdős #7 problem.*

## 0. Bottom line

**No 4-admissible cover of \(B_{13}(7)\) or \(Q_{13}\) was constructed, and no
new non-existence theorem for general covers was proved.** The accepted
status is unchanged:
\[
r_7^*(n)=5\ (5\le n\le12),\qquad 4\le r^*_\infty(7)\le5,\qquad
r^*_\infty(7)\ \texttt{[open]}.
\]

What this directory records:

1. **A sharpened "a high-arity direction is necessary" theorem
   (`[proved]` from accepted S6d and elementary counting).** Every 4-cover of
   \(Q_{13}\) (equivalently every 4-admissible cover of \(B_{13}(7)\), after
   the standard free-box normalization) must use a direction of size at least
   three **that contains coordinate 13**. This sharpens the accepted
   statement that some direction of size \(\ge3\) exists. It is a direct
   combination of the singleton-overload count of `.work/s6e_n13/REPORT.md`
   and the compression-overload collapse of `.work/alln_compression/REPORT.md`;
   no new structural mechanism beyond those reports and S6d is claimed here.
   Thus the high-arity direction is not free to sit anywhere in \([13]\).
2. **A runnable exact hole oracle and a finite-witness CEGIS master for the
   prescribed ansatz** "all pairs plus one prescribed high-arity direction
   \(T\)" (default \(T=\{1,2,13\}\)). The oracle is a complete
   forward-checking backtracking solver; it was checked against brute force
   on 200 random small instances. The master is an OR-Tools CP-SAT covering
   model with at most four real boxes per allowed direction.
3. **Real-box CEGIS runs, with exact verified holes.** Runs A/B/C use all
   pairs plus one prescribed \(T\); Run D uses **all 78 pairs plus all 66
   triples containing coordinate 13** (144 directions). No master was
   infeasible and no cover was found. All selected families are admissible,
   every round has a verified hole, and the saved Run C/D families are
   independently rechecked. Run D reached 437 witness points with
   48,639--72,246 variables; all 8 rounds were `OPTIMAL`, with 4.17--10.32 s
   per round and 2 workers. Run E pushed the same model to 1,005 witness
   points and 85,357--120,521 variables; all 6 rounds were still `OPTIMAL`,
   with the largest round taking 18.02 s (limit 20 s). Runs F--K expanded
   the direction set to all through-13 directions of arity 3..\(K\) for
   \(K=4,5,6,7,13\) (direction counts 364, 859, 1,651, 2,575, 4,161; up to
   641,885 variables and 12.27 s per round). All these rounds were
   `OPTIMAL`, no master was infeasible, and no cover was found. The
   \(K=13\) runs use the **maximal through-13 direction set** (all 4,083
   high-arity directions containing 13, plus all 78 pairs). This is a search
   boundary, not an exclusion.
4. **Fixed-\(P\) fibre diagnostic and finite union-bound obstructions.**
   For a fixed family \(P\) and a direction \(T\), let
   \[
     M(P,T)=\#\{p\in[q_T]:\text{ some hole }x\text{ of }P\text{ has }x_T=p\}.
   \]
   If \(P\) has at most four boxes of direction \(T\), then \(P\) can be
   completed to a cover by adding boxes of direction \(T\) only if
   \(M(P,T)\le4\). For the 312-box pair family of `.work/b13_cegis/` and
   \(T=\{1,2,13\}\), a complete scan of all 1,029 \(T\)-patterns gives the
   exact value \(M(P,T)=802\) (with no oracle timeouts). More strongly,
   using verified hole sets \(H\) up to 100,000 points, exact union bounds
   give:
   * \(H=40,000\): all through-13 directions of sizes 3..13 (4,083
     directions) have \(U_D(H)=30,750<40,000\), so \(P\) cannot be completed
     by any additional boxes whose directions have size at least three and
     contain coordinate 13.
   * \(H=50,000\) (and again \(H=100,000\)): all 286 triples have
     \(U_D(H)=48,027<50,000\) (respectively \(88,500<100,000\)), so \(P\)
     cannot be completed by all triples either.
   * \(H=100,000\) excludes no further at the next level: all triples plus
     all quads give \(U_D(H)=120,751>100,000\), and all directions of size
     \(\ge3\) give \(U_D(H)=180,069>100,000\).
   Hence any completion of \(P\) must use a direction of size at least four
   and must use a direction avoiding coordinate 13. These are fixed-\(P\)
   statements only. A lazy-witness CEGIS with \(P\) fixed and all 286
   triples plus 715 quads (Section 4.7) found no completion in 8 rounds: no
   master was infeasible, and at best it covered 32,609 of 100,000 stored
   holes. A larger-bulk variant (4 rounds, final \(W=624\)) also found no
   completion, at best 33,267 of 100,000.
5. **No pair-only search was rerun.** The pair family in item 4 is imported
   as a fixed input witness family, not re-optimized here.

The general \(r^*_\infty(7)\) question remains open.

## 1. Exact setup and conventions

The consecutive primes starting at \(7\) and the \(r=4\) free sizes are
\[
p=(7,11,13,17,19,23,29,31,37,41,43,47,53),
\qquad q_i=p_i-4,
\]
\[
q=(3,7,9,13,15,19,25,27,33,37,39,43,49),\qquad
|Q_{13}|=\prod_i q_i=47\,424\,045\,200\,907\,375.
\]
A direction is a nonempty subset \(S\subseteq[13]\). A box \((S,a)\) fixes
\(x_i=a_i\) for \(i\in S\) and leaves the other coordinates free. A family
is 4-admissible if each direction has at most four boxes. A cover of
\(Q_{13}\) must meet every point of \(Q_{13}\).

The standard free-box normalization (accepted, S6) says \(B_{13}(7)\) has a
4-admissible cover iff \(Q_{13}\) has a 4-admissible cover using no
singleton directions (all directions have size at least two). We work with
that singleton-free formulation throughout. All arithmetic in
`qbox.py` is exact.

## 2. The forced high-arity direction at coordinate 13

We use only the accepted general \(n=12\) obstruction S6d and elementary
counting; no new SCAL computation is involved.

**Theorem (`[proved]`, from S6d).** Let \(\mathcal F\) be a 4-admissible
singleton-free cover of \(Q_{13}\). Then some box of \(\mathcal F\) has
direction \(T\cup\{13\}\) with \(T\subseteq[12]\), \(|T|\ge2\); in particular
\(\mathcal F\) uses a direction of size at least three containing coordinate
13.

*Proof.* For a coordinate \(i\) and a value \(a\in[q_i]\), let \(A_i\) be the
boxes whose direction avoids \(i\), and let \(P_{i,a}\) be the projections
to \([13]\setminus\{i\}\) of the boxes containing \(i\) with value \(a\) at
coordinate \(i\). Write \(a_{i,T}\) and \(p_{a,T}\) for the numbers of boxes
in \(A_i\), respectively \(P_{i,a}\), of projected direction \(T\).
Since \(\mathcal F\) covers \(Q_{13}\), the family \(A_i\cup P_{i,a}\) covers
\(\prod_{j\ne i}[q_j]\) for every \(a\).

If for a pair \((i,a)\) one has \(a_{i,T}+p_{a,T}\le4\) for every \(T\), and
\(q_{i,a}=\#\{j\ne i:p_{a,\{j\}}\ge1\}=0\), then \(A_i\cup P_{i,a}\) is a
singleton-free 4-admissible cover of the 12-coordinate free box. Adding,
for each coordinate \(j\ne i\), the four singleton boxes fixing the four
values in \([p_j]\setminus[q_j]\) gives a general 4-admissible cover of the
12-prime box on the primes \(\{p_j:j\ne i\}\). That box dominates
\(B_{12}(7)\) coordinatewise, contradicting the monotone form of S6d.
Hence every pair \((i,a)\) satisfies the alternative
\[
\text{(some \(T\) has \(a_{i,T}+p_{a,T}\ge5\))}\quad\text{or}\quad
\text{(some projected singleton \(p_{a,\{j\}}\ge1\))}. \tag{1}
\]
Take \(i=13\). A projected singleton box at slice \(a\) comes from an
original box of direction \(\{j,13\}\) with value \(a\) at 13. Each pair
direction has at most four boxes, so at most \(12\cdot4=48\) of the 49 slices
\(a\) contain a projected singleton box. Therefore some slice \(a\) contains
no projected singleton and must satisfy the overload alternative:
\(a_{13,T}+p_{a,T}\ge5\) for some \(T\ne\varnothing\).

Because the free-box family has no singleton directions, \(a_{13,T}=0\) when
\(|T|=1\). Also \(p_{a,T}\le4\) always (the original direction \(T\cup\{13\}\)
has at most four boxes). Thus \(|T|\ge2\), and \(p_{a,T}\ge1\), so
\(\mathcal F\) contains at least one box of direction \(T\cup\{13\}\).
Its size is \(|T|+1\ge3\) and it contains 13. ∎

**Scope.** The theorem is for the \(n=13\) free box \(Q_{13}\) (equivalently
\(B_{13}(7)\)) and uses S6d. It says the search for a witness may be
restricted to families that contain a direction \(T\) with \(13\in T\),
\(|T|\ge3\); it does not restrict \(T\) to a particular triple. The same
counting extends to the least dimension \(n\ge13\) admitting a cover with
\(q_n=p_n-4>4(n-1)\); it does not apply to a nonminimal \(n\), since a cover
at \(n-1\) lifts without any direction containing \(n\). For \(n=13\) the
inequality is \(49>48\); for \(n=14\) it is \(55>52\). Only the \(n=13\) case
is used below.

*Relation to previous scratch.* `.work/s6e_n13/REPORT.md` proves that at
coordinate 13 at least one slice is overloaded; the compression-overload
collapse in `.work/alln_compression/REPORT.md` identifies the overloaded
slices with values hit by directions of size \(\ge3\). Combining the two
statements yields the explicit restriction that some used high-arity
direction contains coordinate 13, which is used to restrict the ansatz
below. No new structural mechanism beyond those two reports and S6d is
claimed; the non-overloaded case is exactly the "singleton-free slice"
branch of the audit.

*Projection caveat (why this does not prove more).* A tempting iteration is
to delete a coordinate \(i\) that is in no used pair and apply S6d to the
projection. This is invalid on two counts already recorded in the audit:
the projection merges used directions \(R\) and \(R\cup\{i\}\) into one
direction with up to \(4+4=8\) boxes, and pairs incident to \(i\) become
projected singleton directions. The result is not a 4-admissible
singleton-free family. Thus the theorem above does **not** imply that every
coordinate is in a used pair, and does not exclude general free-box covers
with projected singletons (the unresolved hypothesis of audit notice 3).
It only excludes the non-overloaded, singleton-free slice branch used in
(1).

## 3. Exact oracle and prescribed-direction CEGIS model

### 3.1 Exact hole oracle (complete)

`oracle.py` implements a complete backtracking CSP solver for a box family.
For every selected box \((S,a)\) it maintains the clause
\(\bigvee_{i\in S}(x_i\ne a_i)\). It does forward checking/unit propagation
and branches on an unassigned coordinate of smallest domain. If all
coordinates are assigned and no box is matched, it returns a hole. If every
branch fails, it returns `None`, which is an exhaustive certificate that the
family covers the box. It was compared with brute force on 200 small random
instances (`python3 oracle.py`), with complete agreement. A returned point
is also directly rechecked (`verify_hole`).

### 3.2 Master for "all pairs plus prescribed high-arity directions"

`cegis_high.py` builds a CP-SAT master. Inputs:

* allowed directions \(D\): **all** 78 pair directions plus the prescribed
  high-arity direction \(T\) (default \(T=\{1,2,13\}=\) 0-based
  \((0,1,12)\));
* a finite witness set \(W\) of points of \(Q_{13}\);
* a guidance sample \(R\).

Variables are \(y_{S,a}\in\{0,1\}\) for the projections of \(W\cup R\) onto
allowed directions. Constraints: \(\sum_a y_{S,a}\le4\) for every
\(S\in D\); every \(w\in W\) is covered by at least one selected projection;
at least one selected box has direction of size \(\ge3\); objective: maximize
the number of guidance points covered. Two workers, explicit time limit.

The loop then rebuilds a concrete family from the selected boxes, checks
admissibility exactly, and runs the complete oracle. A hole is added to
\(W\), and fresh random points are added. If the oracle returns `None`, the
family is an exact cover. If the master is infeasible for some \(W\), no
family in this restricted ansatz (directions \(D\), four boxes per direction)
covers \(Q_{13}\); that is computer-assisted unless the solver also supplies
an independently checkable certificate (none was extracted). This is a
**restricted** ansatz, not the general problem.

## 4. Runs

The single-\(T\) runs A--C are in `cegis_T012_long.log/json`,
`cegis_T012_mid.log/json` and `cegis_T012_saved.log/json`; for them the
prescribed direction is \(T=(0,1,12)\), i.e. coordinates \(\{1,2,13\}\) in
1-based notation. Runs D and E, in `cegis_all13.log/json` and
`cegis_all13_big.log/json`, allow all 66 triples through coordinate 13.
Every run used 2 CP-SAT workers and 20 s per round, and returned only
explicit holes; every returned family passed the exact admissibility check
(at most four per direction).

### 4.1 Run A (10 rounds)

Initial \(W=100\), guidance 500, add 30 random points per round. All 10
master statuses were `OPTIMAL`. The selected families had 198--285 boxes.
The last round reached \(W=379\) with a master time of 4.01 s. Examples of
exact holes (13-tuples in \(Q_{13}\)) found in this run:

```
round 0: (0,0,0,0,0,0,0,0,1,0,0,0,0)
round 3: (0,1,0,0,0,0,0,0,0,0,0,0,1)
round 9: (0,0,0,0,0,0,0,0,0,0,1,0,0)
```

### 4.2 Run B (8 rounds)

Initial \(W=500\), guidance 500, add 100 per round. All 8 master statuses
were `OPTIMAL`. Selected families had 287--312 boxes (out of the 316
available). The last round reached \(W=1,207\); the master times varied
between 2.45 s and 12.04 s. No master became infeasible and no cover was
found. Examples of exact holes:

```
round 0: (0,0,0,0,0,0,0,0,0,0,0,1,0)
round 4: (0,0,0,0,0,0,0,0,0,0,2,0,1)
round 6: (0,2,0,1,0,1,0,0,0,1,0,0,0)
```

All these points are checked to match no selected box, and the selected
families are admissible. The runs are `[computer-assisted]` for the solver
statuses and `[verified]` for the admissibility/hole checks.

### 4.3 Run C (round families saved for reproduction)

Initial \(W=300\), guidance 500, add 50 per round, 6 rounds, same workers and
time limit. All 6 master statuses were `OPTIMAL`, with 271--315 boxes per
selected family. Each round's actual family and its exact hole are stored in
`cegis_T012_saved.json`. `verify_saved_rounds.py` rereads the file, checks
admissibility and the recorded hole for every round, and prints
`PASS: verified 6 saved round families`. Examples:

```
round 0: (0,0,0,0,0,0,0,1,0,0,0,0,0)
round 2: (0,0,0,0,0,0,1,0,0,0,1,0,0)
round 5: (0,0,0,0,2,0,0,0,0,1,0,0,0)
```

### 4.4 Run D (all pairs plus all 66 triples through coordinate 13)

This run removes the restriction to a single prescribed high-arity
direction. The allowed set is
\[
 D=\{\text{all 78 pairs}\}\ \cup\ \{ \{i,j,13\}:1\le i<j\le12\},
\]
so \(|D|=144\) directions, each with at most four boxes. The master is the
same CP-SAT covering model; variables are the projections of \(W\cup R\)
onto \(D\). Initial \(W=150\), guidance 300, add 40 per round, 8 rounds,
2 workers, 20 s per round. The number of variables per round was
48,639--72,246, and the number of constraints was
\(|D|+|W|+1+|R|\): 144 direction budgets, \(|W|\) witness covering
constraints, one "at least one triple selected" constraint, and 300 guidance
constraints.

All 8 master statuses were `OPTIMAL`; no master was infeasible and no cover
was found. Selected families had 195--438 boxes; every family passed the
exact admissibility check. The master times were 4.17--10.32 s. Each round's
actual family and exact hole are stored in `cegis_all13.json`, so
admissibility and holes can be rechecked independently. Examples of exact
holes in this run:

```
round 0: (0,0,0,0,0,0,0,0,0,0,0,0,0)
round 2: (0,0,0,0,0,0,0,0,1,0,0,0,0)
round 7: (0,1,1,0,0,0,0,0,0,0,0,0,1)
```

Thus allowing all triples through 13 does not give a cover within this
finite witness loop either. This is a broader search than Runs A--C but is
still not the general problem: directions of size at least three that avoid
coordinate 13, and all directions of size at least four, are not allowed.

### 4.5 Run E (larger witness sets, same 144-direction model)

Initial \(W=500\), guidance 400, add 100 per round, 6 rounds, same model
and budgets. Witness sizes were 500, 601, 702, 803, 904, 1,005; variables
were 85,357--120,521. All 6 master statuses were `OPTIMAL`; no master timed
out (the largest round time was 18.02 s against the 20 s limit). Selected
families had 330--483 boxes. Again every family was admissible and every
round had a verified hole. Families and holes are saved in
`cegis_all13_big.json` and pass `verify_saved_rounds.py`
(`PASS: verified 6 saved round families`). Examples of holes:

```
round 0: (0,0,1,1,0,1,0,0,0,0,0,0,0)
round 3: (0,0,0,0,0,0,0,2,0,0,0,0,1)
round 5: (0,0,0,0,0,0,0,0,0,0,0,1,0)
```

The 20 s per-round budget is now nearly saturated at \(W\approx1,000\).
No infeasibility was reached.

### 4.6 Runs F--K: all through-13 directions up to arity \(K\)

`cegis_through13.py` generalizes the allowed set to all pairs plus all
directions \(S\) with \(13\in S\) and \(3\le|S|\le K\). The runs:

| run | \(K\) | directions | rounds | \(W\) | variables | max time (s) | boxes |
|---|---:|---:|---:|---:|---:|---:|---:|
| F | 4 | 364 | 6 | 120--275 | 106,787--154,911 | 5.51 | 188--318 |
| G | 5 | 859 | 6 | 100--205 | 208,227--292,919 | 6.51 | 152--274 |
| H | 6 | 1,651 | 6 | 80--135 | 293,345--379,976 | 8.59 | 113--206 |
| I | 7 | 2,575 | 6 | 60--105 | 357,967--469,293 | 9.28 | 80--158 |
| J | 13 | 4,161 | 5 | 30--54 | 249,057--348,335 | 8.40 | 40--78 |
| K | 13 | 4,161 | 5 | 60--96 | 497,370--641,885 | 12.27 | 76--145 |

Every master status in these runs was `OPTIMAL` (2 workers, 30 s per-round
limit); none was infeasible and no cover was found. The selected families
were admissible and the complete oracle returned an exact hole every round.
Round families and holes are saved in `cegis_k4.json`, `cegis_k5.json`,
`cegis_k6.json`, `cegis_k7.json`, `cegis_k13.json` and
`cegis_k13_big.json`; `verify_saved_rounds.py` passes 6/6 for Runs F--I and
5/5 for Runs J and K. Runs J and K use the maximal through-13 direction set:
all 4,083 directions of size at least three that contain coordinate 13,
together with all 78 pairs. At \(K=13\) the number of available boxes is
\(4\cdot 4161=16,644\); the master selects far fewer (40--145 in these
runs), and the oracle still finds holes.

**Bottleneck.** In the single-\(T\) ansatz of Runs A--C the number of boxes
available is at most \(4(78+1)=316\); in Run D it is at most
\(4(78+66)=576\). The master is feasible on the witness sets tried and the
oracle keeps producing new holes. The failure is the global sharing and
positioning of the four-box budgets, not a local capacity failure on these
witness sets. This is the same phenomenon reported in
`.work/k4_cegis2/REPORT.md`, now with the high-arity direction restricted to
contain coordinate 13 (and in Run D to be a triple).

### 4.7 Run L: fixed \(P\) plus all 286 triples and 715 quads

`cegis_fixedP.py` fixes the 312-box pair family \(P\) and allows all 1,001
high directions of size three and four (286 triples + 715 quads), with at
most four boxes per direction. The initial witness set \(W\) has 300
verified holes from `holes_100k.json`; guidance \(R\) has 150 holes. Each
round adds the oracle's exact hole plus up to 20 currently-uncovered holes
from the stored pool. 8 rounds, 2 workers, 30 s per-round limit. Variables
are the projections of \(W\cup R\) onto the 1,001 directions.

| round | \(W\) | variables | status | objective | time (s) | high boxes | total boxes | pool holes uncovered |
|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 0 | 300 | 438,345 | FEASIBLE | 138 | 30.09 | 393 | 705 | 86,345 |
| 1 | 321 | 459,123 | OPTIMAL | 150 | 18.30 | 455 | 767 | 92,958 |
| 2 | 342 | 478,078 | OPTIMAL | 150 | 18.35 | 3,484 | 3,796 | 67,391 |
| 3 | 363 | 497,463 | OPTIMAL | 150 | 20.82 | 1,789 | 2,101 | 80,775 |
| 4 | 384 | 516,923 | FEASIBLE | 119 | 30.41 | 457 | 769 | 84,688 |
| 5 | 405 | 536,288 | OPTIMAL | 150 | 18.56 | 493 | 805 | 87,443 |
| 6 | 426 | 555,040 | OPTIMAL | 150 | 18.53 | 523 | 835 | 88,616 |
| 7 | 447 | 574,258 | FEASIBLE | 143 | 30.14 | 684 | 996 | 85,457 |

`FEASIBLE` means a feasible incumbent was available at the 30 s limit (not
proved optimal); there was no `INFEASIBLE` or `UNKNOWN` master and no cover.
The witness set grew from 300 to 468. The best pool coverage in these rounds
is round 2: the 3,484 selected high boxes leave 67,391 of the 100,000 stored
holes uncovered, so they cover at most 32,609 pool holes; every other round
leaves at least 80,000 of the 100,000 holes uncovered. The complete oracle
returned an exact hole every round (typically after about 14 search nodes).
All combined families (P plus selected high boxes) are admissible and their
recorded holes are verified; `verify_fixedP_rounds.py cegis_fixedP_100k.json`
checks 8 rounds and all 468 final witness holes against \(P\) (`PASS`).

This run is a search boundary for the fixed-\(P\) triples+quads ansatz, not
an impossibility proof: no master became infeasible, and the best sampled
coverage was far from all holes. It shows that allowing all triples and
quads is not immediately excluded by the earlier volume bounds, but the
lazy-witness loop with these witness sizes did not find a completion.

*Run M (larger bulk additions).* Same fixed \(P\) and 1,001 high directions,
initial \(W=300\), guidance \(R=100\), add up to 80 uncovered pool holes
per round, 4 rounds, 30 s limit, 2 workers. Witness sizes were 300, 381,
462, 543 (final \(W=624\)); variables 390,990--620,210. All 4 master
statuses were `OPTIMAL` (11.25--28.69 s). The selected high families had
378, 442, 3,640, 573 boxes; the pool uncovered counts were 92,825, 88,546,
66,733, 82,709 out of 100,000. Thus the best coverage was 33,267 of the
100,000 stored holes, still far from all; no master was infeasible and no
cover was found. Saved in `cegis_fixedP_100k_big.json`; the companion
verifier checks all 4 round families, their holes and all 624 final witness
holes (`PASS`).

*Interpretation.* Runs L and M are consistent: adding all triples and quads
can produce families that cover a large fraction (about one third) of a
large hole sample, but the lazy-witness loop with these sizes is far from
covering all holes of \(P\). Whether a genuine completion exists remains
open; no finite witness made the master infeasible.

## 5. Fixed-family fibre diagnostic

Let \(P\) be a fixed family and \(T\) a direction. Define
\[
M(P,T)=\#\{p\in[q_T]:\exists x\in Q_{13}\text{ with }x_T=p
\text{ and }x\text{ not covered by }P\}.
\]
If \(P\) has at most four boxes in direction \(T\), then \(P\) plus at most
four \(T\)-boxes covers \(Q_{13}\) only if \(M(P,T)\le4\), because a box of
direction \(T\) fixes exactly one \(T\)-pattern. `fibre_scan.py` exhibits
actual holes with distinct \(T\)-patterns by direct point-by-point checking.

Input family: `.work/b13_cegis/greedy_pair_W10000.json` (SHA-256 recorded in
that directory). It is a **pair-only** 4-admissible family with 78
directions and 312 boxes, trained by that earlier session on a 10,000-point
sample. It is not a cover and was not re-optimized here.

For \(T=(0,1,12)\), \(q_T=3\cdot7\cdot49=1,029\). The saved 300,000-point
scan found 44,268 holes at 802 distinct \(T\)-patterns. Running the complete
oracle on every \(T\)-pattern (`fibre_scan.py --exact`) returns

```
exact: T-patterns with a hole 802 UNKNOWN(node limit) 0 of 1029
```

so the value is exact:
\[
M(P,T)=802,
\]
with an explicit verified hole saved for each of the 802 patterns (the
mapping is `examples_pattern_to_hole` in `fibre_greedypair_T012.json`). The
other 227 \(T\)-patterns are fully covered by the pair family: the oracle
certified no hole in those fibres. Since \(802>4\),

```
P cannot be completed by four boxes of direction T.
```

This is a `[verified]` finite exact statement for this fixed \(P\). It is
**not** a statement about all pair families, nor about other high-arity
directions, and it does not exclude a general 4-cover.

The diagnostic is only a necessary test for the "pairs plus one \(T\)"
ansatz. Even if \(M(P,T)\le4\) for some \(P\), the completion would still
have to satisfy admissibility at direction \(T\) (four boxes) and the usual
compression/sharing constraints.

### 5.2 All triples through 13 (and quads through 13) still do not suffice for this \(P\) \[verified\]

We now allow **all** directions in a set \(D\) at once, each with at most
four boxes. Let \(H\) be a finite set of points that are all holes of the
fixed pair family \(P\) (the 312-box family from
`.work/b13_cegis/greedy_pair_W10000.json`). For \(S\in D\) and a pattern
\(p\), let \(n_S(p)=|\{x\in H:x_S=p\}|\). Put
\[
 U_D(H)=\sum_{S\in D}\ \sum_{\text{four largest }p} n_S(p).
\]
Each box of direction \(S\) fixes one pattern \(p\) and therefore covers
at most \(n_S(p)\) points of \(H\). Hence any family with at most four
boxes in each direction \(S\in D\) covers at most \(U_D(H)\) points of
\(H\). If \(U_D(H)<|H|\), it cannot cover all points of \(H\), so it
cannot extend \(P\) to a cover of \(Q_{13}\).

The set \(H\) consists of 10,000 distinct points produced by uniform random
sampling and saved in `holes_10k.json`; `sample_holes.py` verifies directly
that every point is not covered by any of the 312 pair boxes. The exact
integer values are:

| \(D\) | \(|D|\) | \(U_D(H)\) / \(|H|\) | obstruction? |
|---|---:|---:|---|
| 66 triples containing 13 | 66 | 1,739 / 10,000 = 0.1739 | **yes** |
| all sets through 13 of sizes 3,4 | 286 | 4,263 / 10,000 = 0.4263 | **yes** |
| all sets through 13 of sizes 3,4,5 | 781 | 8,133 / 10,000 = 0.8133 | **yes** |
| all sets through 13 of sizes 3,4,5,6 | 1,573 | 12,451 / 10,000 = 1.2451 | no |
| all 286 triples | 286 | 13,627 / 10,000 = 1.3627 | no |
| all 286 triples + 715 quads | 1,001 | 23,985 / 10,000 = 2.3985 | no |

The first row is the exact finite certificate that **the fixed pair family
\(P\) cannot be completed by any boxes whose directions are the 66 triples
containing coordinate 13**. Thus widening "one prescribed \(T\)" to all
triples through 13 removes that bottleneck for this \(P\) as well: the
obstruction is not the restriction to one \(T\), but the inability of those
higher-arity boxes to cover the holes of \(P\). The next two rows show the
same phenomenon persists after adding all quads and even all 5-sets through
13. The remaining rows show the boundary of this certificate: at 6-sets
through 13, or when all triples (or all triples+quads) are allowed, the
finite union bound is larger than \(|H|\) and gives no obstruction. In
particular, any completion of this \(P\) must either use a direction
through 13 of arity at least six, or use a direction of size at least three
that avoids 13.

`hole_capacity_bound.py` computes these numbers; `hole_capacity_bound_10k.json`
stores the results. The inputs are fixed, the arithmetic is integer, and
every point of \(H\) is verified against the pair family. This is a
`[verified]` statement about the fixed pair family \(P\) and the listed
direction sets only. It says nothing about other pair families, directions
through 13 of size at least six, or directions of size at least three that
avoid 13.

*An elementary volume necessary condition (`[proved]`, union bound).*
Independently of the finite-hole certificate, any pair family \(P\) that is
completed by triples through 13 must satisfy
\[
 |H(P)|/|Q_{13}|\le C:=4\sum_{1\le i<j\le12}\frac1{q_iq_jq_{13}}
 =\frac{18445346147728}{585482039517375}
 =0.0315045465\ldots,
\]
because the at most \(4\cdot66\) triple boxes have total volume
\(C|Q_{13}|\). The analogous volume numbers are
\(0.375662\ldots\) for all 286 triples and \(0.437006\ldots\) for all
directions of size at least three. These are necessary conditions only:
they do not prove that every pair family has a larger hole set. For
comparison, the 300,000-point uniform scan above found 44,268 holes, a
sample density of about 0.1476, far above 0.0315; this is `[numerical]` and
is consistent with the exact finite obstruction for our \(P\).

*A weaker attempt and why it was not used.* A product-subbox hole bound
(choose \(V_i\subseteq[q_i]\) such that no pair box lies in
\(\prod_i V_i\); equivalently a vertex cover of the 312 box-pattern
edges) was computed by `pair_hole_product.py`. The best randomized greedy
gave only \(0.000234\) of \(Q_{13}\), far below the total volume
\(0.0315\) of the 66 triple directions, so that product bound does not
obstruct. The finite-hole union bound above is much stronger.

### 5.3 Larger verified hole sets: all through-13 arities, and all triples, are insufficient for \(P\) \[verified\]

We generated three larger verified hole sets of \(P\):
\(H=40,000\) (`holes_40k.json`), \(H=50,000\) (`holes_50k.json`) and
\(H=100,000\) (`holes_100k.json`), using `sample_holes.py` with different
seeds. `hole_capacity_numpy.py` re-verifies every hole against the 312 pair
boxes and computes the exact union bound \(U_D(H)\) by mixed-radix pattern
counts (int64; the full product \(|Q_{13}|=4.74\times10^{16}<2^{63}\), so
the encoding is exact). Results:

| \(|H|\) | direction set \(D\) | \(|D|\) | \(U_D(H)\) | \(U_D(H)/|H|\) | obstruction? |
|---:|---|---:|---:|---:|---|
| 40,000 | through-13, sizes 3..13 | 4,083 | 30,750 | 0.76875 | **yes** |
| 40,000 | all 286 triples | 286 | 40,063 | 1.001575 | no |
| 40,000 | all directions of size \(\ge3\) | 8,100 | 107,952 | 2.6988 | no |
| 50,000 | through-13, sizes 3..13 | 4,083 | 33,020 | 0.6604 | **yes** |
| 50,000 | all 286 triples | 286 | 48,027 | 0.96054 | **yes** |
| 50,000 | all triples + 715 quads | 1,001 | 69,637 | 1.39274 | no |
| 50,000 | all directions of size \(\ge3\) | 8,100 | 121,061 | 2.42122 | no |
| 100,000 | through-13, sizes 3..13 | 4,083 | 40,916 | 0.40916 | **yes** |
| 100,000 | all 286 triples | 286 | 88,500 | 0.885 | **yes** |
| 100,000 | all triples + 715 quads | 1,001 | 120,751 | 1.20751 | no |
| 100,000 | all directions of size \(\ge3\) | 8,100 | 180,069 | 1.80069 | no |

The first row is the strongest through-13 statement: **the fixed pair family
\(P\) cannot be completed by any boxes whose directions are those of size
at least three containing coordinate 13** (all arities 3..13). The rows for
all 286 triples at \(H=50,000\) and \(H=100,000\) show the analogous
statement for **all triples**, including those avoiding 13: \(P\) cannot be
completed by any triple boxes at all.

Consequently any completion of \(P\) must use at least one direction of
size at least four, and must use at least one high-arity direction avoiding
coordinate 13. The \(H=100,000\) rows stop the certificate: with all
triples plus all quads, and with all directions of size \(\ge3\), the
union bound is already larger than \(|H|\). A larger hole set might still
cross the all-triples-plus-quads level; this was not attempted here.

These are exact finite statements for the fixed pair family \(P\) and the
listed direction sets. They do not exclude a 4-cover with a different pair
layer, nor a general cover using directions of size at least four that avoid
13 in combination with others.

## 6. Evidence labels and scope

* `[proved]` (from accepted S6d): the forced-direction theorem of Section 2;
  the elementary volume necessary condition of Section 5.2.
* `[verified]`: the exact oracle sanity checks; admissibility and
  point-by-point hole checks for all displayed points; the 802 distinct
  \(T\)-patterns of Section 5 are backed by the saved verified hole examples,
  and the complete oracle over all 1,029 patterns gives \(M(P,T)=802\)
  with 0 unknowns; the 10,000 holes of Section 5.2 are individually verified;
  the finite union bounds \(U_D(H)=1,739\), 4,263, 8,133, 12,451, 13,627,
  23,985 (10,000 holes) and the larger-hole bounds 30,750, 40,063, 107,952
  (40,000 holes), 33,020, 48,027, 69,637, 121,061 (50,000 holes), 40,916,
  88,500, 120,751, 180,069 (100,000 holes) are exact integer counts; the
  40,000/50,000/100,000 hole sets are individually verified; the saved
  Run C, D, E and F--K families are rechecked by `verify_saved_rounds.py`
  (6/6, 8/8, 6/6 and 6/6,6/6,6/6,6/6,5/5,5/5 PASS); the Run L and Run M
  combined families, holes and their 468 and 624 final witness holes are
  checked by `verify_fixedP_rounds.py` (PASS).
* `[computer-assisted]`: CP-SAT master statuses and selected box families in
  Section 4 (Runs A--M). The box families and their admissibility are
  independently checked.
* `[searched]`: the finite witness schedules and guidance samples; the
  choice of the prescribed direction \((0,1,12)\); the random hole samples of
  Sections 5.2--5.3; the fixed-\(P\) witness-selection schedule of
  Section 4.7; and the randomized vertex-cover bound of Section 5.2.
* `[open]`: existence of a 4-admissible \(Q_{13}\) cover; the value
  \(r^*_\infty(7)\in\{4,5\}\); any general exclusion beyond S6d/S7 and the
  accepted finite/SCAL results.

## 7. What was not done / next steps

* No master was found infeasible for any finite witness set. Runs D--K all
  returned `OPTIMAL`; Run L returned `OPTIMAL`/`FEASIBLE` at the 30 s limit,
  with no infeasible master and no cover. There is a clear scale tradeoff:
  the 144-direction model reached \(W=1,005\) (120,521 variables, Run E), while the maximal 4,161-direction through-13 model reached
  \(W=96\) (641,885 variables, Run K). Pushing either much further is the
  immediate computational bottleneck. Column generation of directions
  (not adding all higher arities at once) or a stronger witness-set strategy
  (LP/dual-guided rather than adding one oracle hole per round) are the most
  concrete options.
* The finite union bounds of Sections 5.2--5.3 now exclude, for the fixed
  312-box pair family \(P\):
  - any completion using only the 66 triples through 13 (already at 10,000
    holes);
  - any completion using only directions of size at least three containing
    13, of **any** arity 3..13 (at 40,000 holes, \(U=30,750<40,000\));
  - any completion using only triples, including those avoiding 13 (at
    50,000 holes, \(U=48,027<50,000\); at 100,000, \(U=88,500<100,000\)).
  Equivalently, any completion of \(P\) must use a direction of size at least
  four and a high-arity direction avoiding 13.
* The same finite-hole method stops at the next level: at 100,000 holes, all
  triples+quads give \(U=120,751>100,000\), and all directions of size
  \(\ge3\) give \(U=180,069>100,000\). It does not exclude completion of
  \(P\) by all triples+quads or by all higher-arity directions. A larger
  hole set (or a structured inequality exploiting the pair family) would be
  needed to cross that boundary. Since the all-triples row at 40,000 samples
  was already at 40,063 vs 40,000, the margin is small and a larger sample
  may extend the all-triples+quads statement; this is a concrete next finite
  computation.
* The fixed-family results also suggest the next structural target: find a
  pair family \(P'\) whose holes are sparse/structured enough to be covered
  by the allowed higher-arity capacity, or prove a lower bound on the hole
  set valid for all pair families. Our statements are fixed-\(P\) only.
* **Most concrete next CEGIS:** the fixed-\(P\) triples+quads run (Run L)
  is now done (Section 4.7). It used all 1,001 high directions with initial
  \(W=300\), up to 20 bulk holes per round and 8 rounds; all masters were
  feasible (`OPTIMAL` or `FEASIBLE` at the 30 s limit), no cover, and the
  best sampled coverage was 32,609 of 100,000 pool holes; the larger-bulk
  variant Run M (final \(W=624\), all masters `OPTIMAL`) reached 33,267 of
  100,000. The total high volume is \(0.431053\ldots\), larger than the
  sampled hole density \(\approx0.148\), so this completion is not
  volume-excluded. The next step on this route is to push the same loop
  with a dual/LP-guided or conflict-selected witness set and longer
  per-round budgets, or to solve a structured column-generation LP on the
  100,000 holes; letting the pair layer vary as well is a parallel variant.
* No large MILP was launched. All CEGIS runs used at most two CP-SAT workers
  and a 20--30 s per-round limit. The larger-hole computations are exact
  integer/numpy scripts with memory-safe per-direction counting; the
  hundred-thousand-hole scans each took under a minute.

## 8. Files and reproduction

All paths are relative to the repository root. Dependencies: Python 3;
NumPy for `hole_capacity_numpy.py` and `cegis_fixedP.py`; OR-Tools (CP-SAT)
for `cegis_high.py`, `cegis_all13.py`, `cegis_through13.py` and
`cegis_fixedP.py`. The oracle, qbox, fibre-scan, hole-sampling, pure-Python
union-bound and product-bound scripts use only the standard library.

```sh
python3 .work/p7_n13_higharity/oracle.py
python3 .work/p7_n13_higharity/qbox.py

# single-T runs A--C
python3 .work/p7_n13_higharity/cegis_high.py --T 0,1,12 --rounds 10 \
  --seconds 20 --initial 100 --guidance 500 --add 30 --workers 2 \
  --out cegis_T012_long.json
python3 .work/p7_n13_higharity/cegis_high.py --T 0,1,12 --rounds 8 \
  --seconds 20 --initial 500 --guidance 500 --add 100 --workers 2 \
  --out cegis_T012_mid.json

# all-triples-through-13 runs D and E
python3 .work/p7_n13_higharity/cegis_all13.py --rounds 8 --seconds 20 \
  --initial 150 --guidance 300 --add 40 --workers 2 --out cegis_all13.json
python3 .work/p7_n13_higharity/cegis_all13.py --rounds 6 --seconds 20 \
  --initial 500 --guidance 400 --add 100 --workers 2 \
  --out cegis_all13_big.json

# through-13 arity runs F--K (K=4,5,6,7,13,13 with larger W)
python3 .work/p7_n13_higharity/cegis_through13.py --K 4 --rounds 6 \
  --seconds 25 --initial 120 --guidance 200 --add 30 --workers 2 \
  --out cegis_k4.json
python3 .work/p7_n13_higharity/cegis_through13.py --K 5 --rounds 6 \
  --seconds 25 --initial 100 --guidance 150 --add 20 --workers 2 \
  --out cegis_k5.json
python3 .work/p7_n13_higharity/cegis_through13.py --K 6 --rounds 6 \
  --seconds 30 --initial 80 --guidance 100 --add 10 --workers 2 \
  --out cegis_k6.json
python3 .work/p7_n13_higharity/cegis_through13.py --K 7 --rounds 6 \
  --seconds 30 --initial 60 --guidance 80 --add 8 --workers 2 \
  --out cegis_k7.json
python3 .work/p7_n13_higharity/cegis_through13.py --K 13 --rounds 5 \
  --seconds 30 --initial 30 --guidance 30 --add 5 --workers 2 \
  --out cegis_k13.json
python3 .work/p7_n13_higharity/cegis_through13.py --K 13 --rounds 5 \
  --seconds 30 --initial 60 --guidance 60 --add 8 --workers 2 \
  --out cegis_k13_big.json

# fixed-P triples+quads lazy-witness CEGIS (Run L)
python3 .work/p7_n13_higharity/cegis_fixedP.py --rounds 8 --seconds 30 \
  --initial 300 --guidance 150 --add 20 --workers 2 \
  --holes .work/p7_n13_higharity/holes_100k.json \
  --out cegis_fixedP_100k.json
python3 .work/p7_n13_higharity/verify_fixedP_rounds.py \
  .work/p7_n13_higharity/cegis_fixedP_100k.json
python3 .work/p7_n13_higharity/cegis_fixedP.py --rounds 4 --seconds 30 \
  --initial 300 --guidance 100 --add 80 --workers 2 \
  --holes .work/p7_n13_higharity/holes_100k.json \
  --out cegis_fixedP_100k_big.json
python3 .work/p7_n13_higharity/verify_fixedP_rounds.py \
  .work/p7_n13_higharity/cegis_fixedP_100k_big.json

# exact recheck of saved round families and holes
for f in cegis_T012_saved cegis_all13 cegis_all13_big cegis_k4 cegis_k5 \
         cegis_k6 cegis_k7 cegis_k13 cegis_k13_big; do
  python3 .work/p7_n13_higharity/verify_saved_rounds.py \
    .work/p7_n13_higharity/$f.json
done
python3 .work/p7_n13_higharity/verify_fibre_examples.py

# hole samples and exact union bounds
python3 .work/p7_n13_higharity/sample_holes.py --n 10000 --seed 20261229 \
  --out holes_10k.json
python3 .work/p7_n13_higharity/sample_holes.py --n 40000 --seed 20261230 \
  --out holes_40k.json
python3 .work/p7_n13_higharity/sample_holes.py --n 50000 --seed 20261231 \
  --out holes_50k.json
python3 .work/p7_n13_higharity/sample_holes.py --n 100000 --seed 20261232 \
  --out holes_100k.json
python3 .work/p7_n13_higharity/hole_capacity_bound.py \
  --holes-file .work/p7_n13_higharity/holes_10k.json --quads \
  --out hole_capacity_bound_10k.json
python3 .work/p7_n13_higharity/hole_capacity_numpy.py \
  --holes-file .work/p7_n13_higharity/holes_40k.json --max-arity 13 \
  --all-directions --out hole_capacity_numpy_40k.json
python3 .work/p7_n13_higharity/hole_capacity_numpy.py \
  --holes-file .work/p7_n13_higharity/holes_50k.json --max-arity 13 \
  --all-directions --out hole_capacity_numpy_50k.json
python3 .work/p7_n13_higharity/hole_capacity_numpy.py \
  --holes-file .work/p7_n13_higharity/holes_100k.json --max-arity 13 \
  --all-directions --out hole_capacity_numpy_100k.json
```

Files:

* `REPORT.md` — this report.
* `NOTES.md` — working notes/audit trail.
* `qbox.py` — exact q-vector, capacities, admissibility checker, JSON I/O.
* `oracle.py` — complete forward-checking hole oracle plus brute-force test.
* `cegis_high.py` — CP-SAT master with one prescribed high-arity direction.
* `cegis_all13.py` — CP-SAT master with all 78 pairs and all 66 triples through 13.
* `cegis_through13.py` — CP-SAT master with all pairs and all through-13
  directions of arity 3..K (runs F--K; K=13 is the maximal through-13 set).
* `fibre_scan.py` — fixed-family \(M(P,T)\) lower-bound/exact scanner.
* `verify_fibre_examples.py` — independently rechecks all stored hole
  examples and their \(T\)-projections.
* `cegis_T012_long.log/json`, `cegis_T012_mid.log/json` — single-\(T\) runs
  A and B.
* `cegis_T012_saved.log/json`, `cegis_all13.log/json`,
  `cegis_all13_big.log/json` — runs C, D and E (saved round families).
* `cegis_k4` through `cegis_k7`, `cegis_k13`, `cegis_k13_big`
  (`.log`/`.json`) — runs F--K with through-13 arities up to K.
* `cegis_fixedP.py`, `cegis_fixedP_100k.json/log` — Run L: fixed pair
  family P plus all 286 triples and 715 quads, lazy witness CEGIS from the
  100,000-hole pool.
* `cegis_fixedP_100k_big.json/log` — Run M: the larger-bulk variant of the
  same fixed-P triples+quads model.
* `verify_saved_rounds.py` — independent admissibility/hole checker for the
  saved round families (runs C--K).
* `verify_fixedP_rounds.py` — independent checker for Runs L and M:
  P included, admissibility, recorded holes, and all final witness holes are
  P-holes.
* `sample_holes.py`, `holes_10k.json/log`, `holes_40k.json/log`,
  `holes_50k.json/log`, `holes_100k.json/log` — verified hole samples.
* `hole_capacity_bound.py`, `hole_capacity_bound_10k.json` — exact finite
  union-bound obstruction for the direction sets of Section 5.2.
* `hole_capacity_bound_10k_more.json` — the arity-3-to-6 through-13 scan
  extending the boundary row of the 10,000-hole table.
* `hole_capacity_numpy.py` and `hole_capacity_numpy_40k.json`,
  `hole_capacity_numpy_50k.json`, `hole_capacity_numpy_100k.json` — exact
  union bounds for the larger hole sets of Section 5.3, including all
  through-13 arities and all directions.
* `hole_capacity_arity.py` — slower standard-library version of the arity
  scan, retained as an independent implementation aid.
* `pair_hole_product.py`, `pair_hole_product.json` — weaker product-subbox
  vertex-cover bound (does not obstruct).
* `probe_T012.json` — earlier two-round probe.
* `fibre_greedypair_T012.json/log` — fixed-family scan outputs
  (the log also records the exact all-pattern oracle scan).
* `fibre_greedypair_T012_exact.log` — the exact-scan log (same content as
  the log above after the save).
