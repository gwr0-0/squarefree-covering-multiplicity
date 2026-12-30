# P0-B round 3: tail-only bad triples eliminated, 33 further \(k=1\) exclusions, and an inflated actual-prefix-\(q\) roof with \(C(H)\ne\varnothing\)

*Archived working report, 2026-12-30. Paths beginning with `.work/` refer to
the originating scratch workspace.*

*Scratch theory/finite-audit round, 2026-12-30. Only files under
`.work/p0b_round3_badtriples/` were written. No tracked file was modified;
no `git add`/`commit`/`push` was performed.*

**Scope.** This is the squarefree box-cover checkpoint \((p_1=7,r=4)\), not
the official Erdos--Selfridge / Erdos #7 problem. Nothing here decides
\(r_\infty^*(7)\); the accepted bracket \(4\le r_\infty^*(7)\le5\) is
unchanged.

---

## 0. Verdict

Conditional on the accepted S6b/S6d, strict all-15 repaired S12, refined
stage-4 and S14 inputs, this round gives:

1. **`[proved]` (conditional) All ten tail-only bad triples are excluded.**
   If \(|C(H)|=3\), then
   \[
   C(H)\cap\{1,2,3\}\ne\varnothing. \tag{0.1}
   \]
   Equivalently, \(C(H)\) cannot be any of the ten bad three-sets contained
   in \(\{4,\ldots,12\}\).

2. **`[proved]` (conditional) 33 of the 76 bad triples with
   \(|C(H)\cap\{1,2,3\}|=1\) are excluded.** Hence, of the 220
   codimension-three slab targets, **149 are now excluded and 71 remain**:

   | \(k=|T\cap\{1,2,3\}|\) | total | good (round 2) | newly excluded | remaining |
   |---:|---:|---:|---:|---:|
   | 0 | 84 | 74 | 10 | **0** |
   | 1 | 108 | 32 | 33 | **43** |
   | 2 | 27 | 0 | 0 | **27** |
   | 3 | 1 | 0 | 0 | **1** |
   | total | 220 | 106 | 43 | **71** |

   Every remaining bad triple meets \(\{1,2,3\}\). The strongest new
   arithmetic statement is (0.1).

3. **No impossibility for all \(c=1\) or all \(c=2\) roof cases was proved.**
   The lower-codimension slab margins are far from the available finite
   thresholds (uniform ratios \(9\) and \(63\), versus about \(0.112\)).

4. **`[verified]` An explicit full-R6 roof with \(C(H)\ne\varnothing\),
   actual \(q_1=3,q_2=7,q_3=9\), and \(h\ge H_0\).** On
   \[
   Q=(3,7,9,5,5),\qquad q_{13}=49,
   \]
   a compressed minimal singleton-free 4-admissible cover of \(Q\times[49]\)
   with 190 boxes and holes \(\{x,y\}\) was constructed and checked exactly.
   After adding seven free coordinates of sizes
   \((19,25,27,33,37,39,43)\), the base has 12 coordinates
   \[
   (3,7,9,5,5,19,25,27,33,37,39,43),
   \]
   and the hole set has
   \[
   h=2\cdot19\cdot25\cdot27\cdot33\cdot37\cdot39\cdot43
    =52{,}521{,}376{,}050>H_0=485{,}406{,}225.
   \]
   Its common set is \(C(H)=\{4,5\}\) (1-based), so \(c=2\); the roof has 12
   one-box labels. Consequently the small-layer dichotomy, the roof axioms,
   the actual prefix values \(q_1,q_2,q_3\), and \(h\ge H_0\) **do not force
   \(C(H)=\varnothing\)**. The only mismatch with actual \(Q_{12}\) is
   \(q_4=q_5=5\) instead of \(13,15\). Any proof of \(C(H)=\varnothing\) for
   the actual \(Q_{12}\) must use the true tail values \(q_4=13,q_5=15\) (or
   the full tail), not only the prefix arithmetic and the hole-size bound.
   On the actual first five coordinates \((3,7,9,13,15)\), an exact capacity
   bound gives at least 5,303 holes for every singleton-free 4-admissible
   family, so this two-hole construction cannot be moved to \(q_4=13,q_5=15\)
   merely by relabelling values.

5. **No actual-\(Q_{12}\) counterexample, no positive \(P_C(12,1)\) or
   \(P_C(12,2)\) witness for actual \(q\), and no \(Q_{13}\) cover was
   found.** The actual-\(Q_{12}\) questions remain `[open]`.

All `[proved]` statements below are conditional on the same accepted inputs
as the all-slab theorem. All finite work is exact integer arithmetic unless
explicitly labelled `[computer-assisted]`.

---

## 1. Inputs and notation

Write
\[
q=(3,7,9,13,15,19,25,27,33,37,39,43),\qquad
d=(9,11,15,13,15,21,25,11,15),\qquad
D=\prod_{j=4}^{12}d_j=25{,}084{,}434{,}375.
\]
For \(T\subseteq[12]\) put \(T_{\rm pre}=T\cap\{1,2,3\}\),
\[
s_T=\prod_{i\in\{1,2,3\}\setminus T}q_i,\qquad
p_T=\prod_{j\in T\setminus\{1,2,3\}}d_j,\qquad |U_T|=s_T,
\]
where \(U_T=\{u\in G:u_i=a_i\ \forall i\in T_{\rm pre}\}\) is the
projection of a \(T\)-slab onto \(G=[3]\times[7]\times[9]\).

The accepted inputs are:

- **S6b.** The 326 pair roots and the 1351 robust cut-node tables, all with
  \(\operatorname{gap}_5(w)>\frac{5D}{9}\max_G w\) on the listed nodes. We also
  use the 1,243 S14 re-optimized S6b tables from
  `research/p7_structural_round3/s6b_rows.json`, re-verified in round 2.
- **S6d.** The robust S6d tables with
  \(\operatorname{gap}(w,P)>\frac D9\max w\), plus the 20 refined stage-4
  tables at \(E_0,Q_0,a=(1,3,0)\) with
  \(\operatorname{gap}^{\rm ref}>\frac D9\max w\).
- **Strict all-15 repaired S12 census.** All 458 roots and all
  \(53{,}626\) \((E,q)\) candidates are covered; robust counts are
  \(\{\text{empty}:50743,\ \text{singletons}:1965,\ \text{deeper}:918\}\),
  missing \(=0\).
- **All-slab theorem and S14.** No singleton-free 4-admissible family on
  \(Q_{12}\) has nonempty holes in a four-coordinate slab; every such family
  has at least \(H_0=485{,}406{,}225\) holes.

For a \(Q_{12}\) roof let \(A\) be the boxes avoiding coordinate \(13\),
\(H=Q_{12}\setminus\bigcup A\), and \(C=C(H)\). The all-slab theorem gives
\(|C|\le3\). The round-2 census says that if \(|C|=3\), then \(C\) is one of
the 114 triples with \(9s_C>p_C\).

---

## 2. A residual-size refinement of the S6b/S6d inequalities

Let \(T\) have projection \(U_T\), and let \(w\ge0\) be supported on a set
\(R\subseteq G\). Then
\[
\sum_{u\in U_T}w(u)\le |R\cap U_T|\max_G w. \tag{2.1}
\]
The accepted S6b/S6d hole inequalities are
\[
\operatorname{gap}_5(w)\le\frac{5D}{p_T}\sum_{u\in U_T}w(u),
\qquad
\operatorname{gap}(w,P)\le\frac{D}{p_T}\sum_{u\in U_T}w(u). \tag{2.2}
\]
In the S6b certificate for a node \((t,u,E)\), \(w\) vanishes off the
residual prefix set
\[
R(t,u,E)=\{(i,j,k)\in G:((t_j|u_k)\gg i)\mathbin{\&}1=0,\ (j,k)\notin E\}.
\]
In an S6d table, \(w\) is supported on
\[
R(E,P)=\operatorname{free}(E)\setminus P.
\]
Therefore, using the accepted margins, an S6b node (respectively S6d table)
is closed for \(T\) whenever
\[
9\,|R\cap U_T|\le p_T \tag{2.3}
\]
(respectively the same inequality for \(R(E,P)\)). This is a
shape-dependent replacement for the uniform condition \(9s_T\le p_T\) used
in round 2. It is formal and uses no new geometric hypothesis.

**Verified residual maxima (`[verified]`).**

- S6d: over all 458 roots and all 1,364 unique table codes (including the
  1,306 robust codes and the 20 refined tables), the largest residual has
  \[
  \max|R|=121\quad(\text{root }\texttt{1111222200010203}). \tag{2.4}
  \]
  The maxima of \(|R\cap U|\) over coordinate planes are
  \[
  x\text{-planes}:59,\qquad y\text{-planes}:23,\qquad z\text{-planes}:17. \tag{2.5}
  \]
- S6b at root shapes has \(|R|\le141\) and can be much smaller at certificate
  nodes. A direct use of (2.3) already closes 9 of the 10 \(k=0\) three-sets
  and 12 of the 76 \(k=1\) three-sets at the S6b level; the exact-sum
  refinement below closes more.

Scripts: `s6d_table_residuals.py`, `analyze_s6b_residual.py`.

---

## 3. Exact-sum S6b and the ten tail-only bad triples

### 3.1 The exact-sum test

At an S6b node with available test table \(w\), the exact form of (2.2) is
\[
\operatorname{gap}_5(w)\le\frac{5D}{p_T}\sum_{u\in U_T}w(u). \tag{3.1}
\]
The node is closed whenever one of the accepted tables satisfies the
integer inequality
\[
\operatorname{gap}_5(w)\,p_T>5D\sum_{u\in U_T}w(u). \tag{3.2}
\]
We used the base tables, the new-certificate tables, and the 1,243 S14
re-optimized tables. If every branch of every non-root S6b shape reaches a
node satisfying (3.2), then the non-`11112222` S6b branch is closed. The
remaining shaped branch is the S6d/census branch.

### 3.2 Theorem (conditional): all \(k=0\) bad triples are impossible

**Theorem 3.1.** Assume the accepted inputs. There is no singleton-free
4-admissible family \(A\) on \(Q_{12}\) with
\[
H(Q_{12}\setminus\bigcup A)\subseteq Z_C(a_C),\qquad
C\subseteq\{4,\ldots,12\},\quad |C|=3.
\]
In particular, no roof has a tail-only common set of size \(3\).

**Proof.**

1. For a tail-only triple \(C\), \(U_C=G\) and \(p_C\ge1089\), with equality
   only at \(C=\{4,5,11\}\); the other nine bad tail triples have
   \(p_C\ge1287\). (All ten are listed in `bad_triple_status.json`.)

2. We tested \(T=\{4,5,11\}\) with \(p_T=1089\) by exact-sum S6b recursion
   on all 325 roots different from `11112222`, using the three accepted
   table sets. Every root closes (`check_T4511.py/.out`: 325 roots, all
   `True`). Since \(U_T=G\) for every tail-only triple and (3.2) is monotone
   in \(p_T\), the same cuts close all ten \(k=0\) triples on every
   non-`11112222` pair shape.

3. On the remaining `11112222` pair shape, the accepted strict S6d census
   supplies, for every \((E,q)\), a robust or refined table whose gap is
   \(>\frac D9M\) and whose support \(R\) satisfies \(|R|\le121\) by (2.4).
   Hence for every \(k=0\) bad triple, \(9|R|\le9\cdot121=1089\le p_C\), and
   by (2.2)--(2.3) the table closes the S6d branch. ∎

**Roof consequence.** If \(|C(H)|=3\), then \(C(H)\) meets \(\{1,2,3\}\).
This is the reduction requested in item 1 of the task for the \(k=0\) part.

**Evidence labels.** `[proved]` conditional, using `[verified]` exact
arithmetic in `check_T4511.py`, `s6d_table_residuals.py` and the accepted
strict census.

---

## 4. Exact-sum S6b: 33 further \(k=1\) exclusions

### 4.1 The S6b result

For the 76 bad triples with \(|T\cap\{1,2,3\}|=1\), we ran the exact-sum
test (3.2) for all three coordinates and all plane patterns. The optimized
script precomputes, for each node, pair, coordinate and plane value, the
best ratio among the accepted tables. It returns **33 closed triples and 43
open triples**. The closed list is in
`analyze_s6b_exactsum_k1.out`:

\[
\begin{gathered}
(1,6,10),(1,8,10),(1,9,10),(1,10,12),\\
(2,4,9),(2,4,10),(2,5,6),(2,5,8),(2,5,9),(2,5,12),\\
(2,6,7),(2,6,8),(2,6,11),(2,6,12),(2,7,8),(2,7,12),\\
(2,8,11),(2,8,12),(2,9,11),(2,11,12),\\
(3,4,6),(3,4,7),(3,4,8),(3,4,12),(3,5,6),(3,5,7),(3,5,8),\\
(3,5,11),(3,5,12),(3,6,11),(3,7,11),(3,8,11),(3,11,12).
\end{gathered}
\]
These are exactly the triples in `bad_triple_status.json` labelled
`k1`-excluded.

All 33 also pass the S6d threshold below, so the `11112222`/S6d branch is
also closed for them. Hence each is impossible as a \(P_T(12,3)\) target
(conditional).

**Caution.** The 43 open \(k=1\) triples are open only with respect to the
listed tables and the exact-sum S6b test. Failure of this test is not a
proof of realizability.

### 4.2 The S6d threshold

For every prefix plane \(U\) of a coordinate \(i\), compute
\[
\rho(U)=\min_{w}\frac{\operatorname{gap}(w,P)}{D\sum_{u\in U}w(u)}
\]
over all accepted robust S6d tables and all 20 refined tables (where the
gap is the old or refined gap as appropriate). The exact minima over all
plane values for coordinates \(1,2,3\) lead to the integer thresholds

\[
\begin{array}{c|ccc}
\text{prefix coordinate }i & 1 & 2 & 3\\ \hline
\tau_i & \dfrac{426108394837125}{1287582074591} &
\dfrac{409010621394375}{3117770118361} &
\dfrac{104982817314375}{1033921807042}\\[2mm]
\tau_i\ \text{(decimal)} & 330.9369 & 131.1869 & 101.5384\\
\text{integer }p_T\text{ needed} & p_T\ge331 & p_T\ge132 & p_T\ge102
\end{array}
\]
If \(p_T>\tau_i\), then every robust/refined S6d table satisfies the
exact-sum condition \(g\,p_T>D\sum_{U}w\) for every pattern of coordinate
\(i\); hence the strict robust census closes the `11112222` branch for
\(T\). All 33 S6b-closed triples in §4.1 satisfy this condition.

**Combined Theorem 4.1 (conditional).** The 10 \(k=0\) triples and the 33
\(k=1\) triples of §4.1 are impossible as \(P_T(12,3)\) targets. Together
with the round-2 good triples, 149 of the 220 codimension-three targets are
excluded; 71 remain, all meeting \(\{1,2,3\}\).

Scripts: `analyze_s6b_exactsum_k1.py`, `s6d_exact_plane_ratios.py`,
`bad_triple_status.json`.

---

## 5. Lower codimension \(c\le2\) and the small-layer dichotomy

### 5.1 What the finite thresholds say

For \(c=2\) the maximum possible \(s_T/p_T\) is \(9\) (at \(T=\{1,2\}\)); for
\(c=1\) it is \(63\) (at \(T=\{1\}\)). The accepted S6b/S6d tables guarantee
only uniform margin \(>1/9\) and their best observed ratios are about
\(0.1119\) and \(0.1113\) (round 2). Thus the all-slab margin mechanism does
not come close to \(c=2\) or \(c=1\), and none of the 66 two-sets or 12
one-sets is excluded.

The roof case split is as in round 1:
\[
\begin{array}{ll}
\text{(LC-0)}&C(H)=\varnothing,\quad \min_t n_t\le334,\\
\text{(LC-1)}&C(H)\ne\varnothing,\ K\text{ meets }C(H),\quad
\text{a one-box label exists},\\
\text{(LC-2)}&C(H)\ne\varnothing,\ K\text{ avoids }C(H),\quad
\min_t n_t\le167,83,41\ (c=1,2,3).
\end{array}
\]
None of these cases is closed by the present finite arithmetic.

As a small side check (`[computer-assisted]`, not a theorem), CP-SAT on the
actual prefix box \(Q_4=(3,7,9,13)\) returned `INFEASIBLE` in 0.12 s for the
existence of a singleton-free 4-admissible family covering \(Q_4\) minus
\(\{x_1=0\}\) (`search_p4c1.py`, summary in `search_p4c1_summary.txt`). This
is evidence about a four-coordinate partial box only; it neither proves the
\(Q_{12}\) statement nor supplies an actual-\(Q_{12}\) counterexample.

### 5.2 An explicit full-R6 roof with \(C(H)\ne\varnothing\), actual prefix \(q\), and \(h\ge H_0\)

**Construction (`[computer-assisted]` search, `[verified]` certificate).**
A CP-SAT search on the 5-dimensional box
\[
Q=(3,7,9,5,5)
\]
found a singleton-free 4-admissible family \(A\) with 26 non-singleton
directions, four boxes in every direction, 104 boxes, and exactly two holes
\[
x=(0,0,0,0,0),\qquad y=(1,1,1,0,0). \tag{5.1}
\]
Exact enumeration of all \(3\cdot7\cdot9\cdot5\cdot5=4725\) points confirms:
\(H(A)=\{x,y\}\); every direction has \(\le4\) boxes; and every one of the
104 boxes has a private point. The search output is `A_q37955.json`; it was
found with status `OPTIMAL` in a feasibility model in 6.5 seconds
(`search_A_37955.py`), but the solver status is not used as a theorem: the
existence and all properties are verified independently.

Now take the round31 top-box roof (`toy_roof_final_c2.json`, 86 projected
top boxes in 49 labels). It has:
- 12 one-box labels, 37 two-box labels;
- every label covers \(x,y\);
- all top-box patterns on coordinate 1 are in \(\{0,1,2\}\), so no box is
  lost when the alphabet changes from \(5\) to \(q_1=3\);
- the same patterns remain valid for \(q_2=7,q_3=9\) (they only use values
  \(<5\)).

Combine this top-box family with the new \(A\). The resulting family \(F\)
on \(Q\times[49]\) has 190 boxes. Exact enumeration of all
\(4725\cdot49=231{,}525\) points confirms (`verify_roof_37955.py/.out`):
- \(F\) covers \(Q\times[49]\);
- every box has an \(F\)-private point (190/190);
- the 49 top directions (including the label coordinate) have multiplicities
  \(\le4\); 47 directions have four boxes and two have one;
- support closure holds, and every label covers \(H(A)=\{x,y\}\);
- hence \(F\) is a compressed minimal singleton-free 4-admissible cover of
  \(Q\times[49]\), with \(q_{13}=49\).
- The common set is \(C(H)=\{4,5\}\) (1-based; 0-based \(\{3,4\}\)), so
  \(c=2\). Directions \(\{4\},\{5\},\{4,5\}\) are in \(K\) with four labels
  each, giving the 12 one-box labels.

Thus this is an explicit full-R6 roof (in the same sense as the round31 toy)
with **actual** \(q_1=3,q_2=7,q_3=9\), \(c=2\), and \(C(H)\ne\varnothing\).

**Inflation to satisfy \(h\ge H_0\).** Add seven coordinates which no box
sees, of sizes \(19,25,27,33,37,39,43\). This lifts \(A\) and every top box
unchanged (they are free in the new coordinates). The base now has 12
coordinates
\[
(3,7,9,5,5,19,25,27,33,37,39,43),
\]
and the hole set is
\[
H=\{x,y\}\times[19]\times[25]\times[27]\times[33]\times[37]\times[39]\times[43],
\]
so
\[
h=2\cdot19\cdot25\cdot27\cdot33\cdot37\cdot39\cdot43
 =52{,}521{,}376{,}050>H_0. \tag{5.2}
\]
Every label still covers all of \(H\) (its boxes are free in the seven
added coordinates), all 190 boxes remain private after lifting, support
closure and direction counts are unchanged, and
\[
C(H)=\{4,5\},\qquad c=2. \tag{5.3}
\]
This uses the actual values \(q_1=3,q_2=7,q_3=9\) and the actual values
\(q_6,\ldots,q_{12}=19,25,27,33,37,39,43\). Its only mismatch with the
actual \(Q_{12}\) is \(q_4=q_5=5\) instead of \(13,15\).

### 5.3 What this proves and what it does not

**Proved (counterexample to a candidate structural implication).** The
qualitative roof axioms, the small-layer dichotomy, the actual prefix
arithmetic \(q_1=3,q_2=7,q_3=9\), and the hole lower bound \(h\ge H_0\) do
**not** imply \(C(H)=\varnothing\). Any proof of \(C(H)=\varnothing\) for the
actual \(Q_{12}\) must use the exact tail values, in particular \(q_4=13\)
and \(q_5=15\) (or more global \(S6b/S6d/S12\) arithmetic).

**Not claimed.** This is not an actual-\(Q_{12}\) roof, because
\(q_4,q_5\) are \(5,5\) rather than \(13,15\). It does not refute the
actual-\(Q_{12}\) statement \(C(H)=\varnothing\), nor does it give an
actual-\(Q_{12}\) cover of \(Q_{13}\). It does rule out any purely
qualitative/prefix-\(q\)/\(H_0\) derivation of \(C(H)=\varnothing\).

**Why the two-hole construction cannot simply be moved to
\((3,7,9,13,15)\).** There is an exact capacity obstruction. On the actual
five-coordinate box \(Q_5=(3,7,9,13,15)\) of size \(36855\), every
singleton-free 4-admissible family satisfies
\[
\left|\bigcup A\right|
 \le \sum_{|D|\ge2}4\cdot\frac{36855}{\prod_{i\in D}q_i}
 =36855\cdot\frac{31552}{36855}=31552. \tag{5.4}
\]
Thus it has at least \(36855-31552=5303\) holes. In particular no family on
the actual \(Q_5\) can have only the two holes \(x,y\), and the
\((3,7,9,5,5)\) construction cannot be transported to the actual fourth and
fifth coordinates merely by renaming values. The bound is exact integer
arithmetic (`check_capacity_q5.py/.out`).

Consistent with (5.4), a direct CP-SAT search for the analogous 104-box,
four-boxes-per-direction family on the actual prefix box
\((3,7,9,13,15)\) with holes \(x,y\) returned `UNKNOWN` after 300 seconds
(`search_A_actualQ5.py`; summary in `search_A_actualQ5_summary.txt`, full
log in `search_A_actualQ5.out.gz`); a relaxed cover-only search is recorded
in `search_cover_actualQ5.py` (summary in `search_cover_actualQ5_summary.txt`;
it timed out after 340 seconds, exit 124, without a result). The two-hole
goal is in fact impossible by (5.4), so these searches are only probes of a
route already closed by the capacity inequality; they are not used as
proofs. If a family on the actual
\((3,7,9,13,15)\) with holes small enough for the top boxes existed, adding
the round31 top boxes and seven padded coordinates would produce an actual
\(Q_{13}\) cover; (5.4) shows that this particular two-hole version cannot
work, but a roof with at least 5303 holes in the actual five-coordinate
prefix is not excluded by this capacity count.

---

## 6. Remaining concrete targets

After this round the open codimension-three targets are the 71 triples in
`bad_triple_status.json`:

- 43 with \(k=1\) (all not closed by the exact-sum S6b test);
- all 27 with \(k=2\);
- \(T=\{1,2,3\}\) with \(k=3\).

They satisfy \(9s_T>p_T\). The two sources of difficulty are now explicit:

1. **S6b exact-sum failures.** For 38 of the remaining \(k=1\) triples and
   for all \(k=2,3\) triples, even the exact-sum S6b test with all listed
   tables fails at some node. A stronger S6b table/dual certificate is
   needed. (Five additional \(k=1\) triples fail only on the S6b branch but
   already pass the S6d threshold; these are
   \((2,4,6),(2,4,8),(2,4,12),(2,5,7),(2,7,11)\).)
2. **Lower-codimension roof cases.** The \(c=1,2\) slab targets require
   uniform margins \(63\) and \(9\), far beyond the present \(0.112\).

The explicit roof of §5.2 shows that any argument using only \(q_1,q_2,q_3\)
and \(h\ge H_0\) (without \(q_4=13,q_5=15\) or more) cannot close \(c=2\).
The actual-\(Q_{12}\) obstruction, if it exists, must therefore use the
specific tail sizes/arithmetic.

---

## 7. Evidence labels and reproduction

### 7.1 Labels

- **`[proved]` (conditional on accepted S6b/S6d, strict all-15 repaired
  S12, refined stage-4 and S14):** Theorem 3.1 (all \(k=0\) bad triples);
  Theorem 4.1 (33 further \(k=1\) triples); the roof consequence
  \(C(H)\cap\{1,2,3\}\ne\varnothing\) when \(|C(H)|=3\); the threshold table
  in §4.2.
- **`[verified]`:** S6d residual maxima \(|R|\le121\) and plane maxima
  \(59,23,17\) (`s6d_table_residuals.py`); S6b residual checks
  (`analyze_s6b_residual.py`); exact-sum S6b closure of
  \(T=\{4,5,11\}\) (`check_T4511.py`); S6b exact-sum census of 33/76
  \(k=1\) triples (`analyze_s6b_exactsum_k1.py`); S6d plane-ratio
  thresholds (`s6d_exact_plane_ratios.py`); exact verification of the
  constructed 5D A and the 190-box roof (`verify_A_q37955.py`,
  `verify_roof_37955.py`); the inflated hole count (5.2).
- **`[computer-assisted]`:** the CP-SAT discovery of the 104-box family on
  \((3,7,9,5,5)\) (`search_A_37955.py`, status `OPTIMAL` in 6.5 s); the
  actual-\((3,7,9,13,15)\) searches (`search_A_actualQ5.py`,
  `search_cover_actualQ5.py`). The solver status is never used as a proof;
  every positive object used in the theorems is independently checked by
  exact enumeration.
- **`[open]`:** all \(c\le2\) actual-\(Q_{12}\) slab targets; the 71
  remaining codimension-three triples; the actual-\(Q_{12}\) roof;
  \(Q_{13}\) covers; \(r_\infty^*(7)\). The official
  Erdos--Selfridge / Erdos #7 problem is unrelated.

### 7.2 Reproduction

Run from the repository root:

```sh
python3 .work/p0b_round3_badtriples/s6d_table_residuals.py    # |R|<=121, planes 59,23,17
python3 .work/p0b_round3_badtriples/analyze_s6b_residual.py   # S6b residual cut counts
python3 .work/p0b_round3_badtriples/check_T4511.py            # 325 roots, all closed at p=1089
python3 .work/p0b_round3_badtriples/analyze_s6b_exactsum_k1.py# 33/76 k=1 closed
python3 .work/p0b_round3_badtriples/s6d_exact_plane_ratios.py # thresholds 331,132,102
python3 .work/p0b_round3_badtriples/verify_A_q37955.py        # 104-box A, holes x,y
python3 .work/p0b_round3_badtriples/verify_roof_37955.py      # 190-box roof, h=52,521,376,050
python3 .work/p0b_round3_badtriples/check_capacity_q5.py      # actual Q5 forces >=5303 holes
```

`analyze_s6b_exactsum.py/.out` is an earlier, slower version of the \(k=1\)
census. Its saved output is incomplete because the run hit a timeout; use
`analyze_s6b_exactsum_k1.py` for the complete result. The CP-SAT search
scripts use `ortools` (CP-SAT). The S6b and exact enumeration scripts use
the Python standard library; the S6d scripts import the accepted checkers
from `artifacts/`, which use NumPy.

### 7.3 File list

| file | content | label |
|---|---|---|
| `REPORT.md` | this report | — |
| `s6d_table_residuals.py/.out` | maximum residual cardinalities and plane intersections for all S6d table codes | `[verified]` |
| `analyze_s6b_residual.py/.out` | S6b residual-bound closure counts for all bad triples | `[verified]` |
| `check_T4511.py/.out` | exact-sum S6b test for the minimal-\(p\) \(k=0\) triple | `[verified]` |
| `analyze_s6b_exactsum_k1.py/.out` | exact-sum S6b test for all 76 \(k=1\) bad triples | `[verified]` |
| `s6d_exact_plane_ratios.py/.out` | S6d exact-sum plane ratios and thresholds | `[verified]` |
| `bad_triple_status.json` | the 43 newly excluded and 71 remaining triples with reasons | `[verified]` |
| `search_A_37955.py/.out.gz`, `search_A_37955_summary.txt`, `A_q37955.json` | CP-SAT discovery of the 104-box family | `[computer-assisted]` |
| `verify_A_q37955.py` | exact verification of the 104-box family | `[verified]` |
| `verify_roof_37955.py/.out` | exact verification of the 190-box 5D roof and its inflated hole count | `[verified]` |
| `check_capacity_q5.py/.out` | exact union-capacity bound: actual \(Q_5\) forces at least \(5303\) holes | `[verified]` |
| `check_roof_restrict.py` | checks the round31 top boxes survive the alphabet restriction | `[verified]` |
| `search_p4c1.py`, `search_p4c1_summary.txt` | CP-SAT probe: \(P_C(4,1)\) on \(Q_4=(3,7,9,13)\) infeasible | `[computer-assisted]` |
| `search_A_actualQ5.py`, `search_A_actualQ5_summary.txt`, `search_cover_actualQ5.py`, `search_cover_actualQ5_summary.txt` | CP-SAT probes on the actual prefix \((3,7,9,13,15)\) | `[computer-assisted]` |

---

## 8. One-page conclusion

The all-slab bound is stronger once the S6b/S6d weight support is kept
instead of replacing it by the full slab projection \(U_T\). For a tail-only
triple \(C\), \(U_C=G\); the exact-sum S6b cut at the worst case
\(C=\{4,5,11\}\) closes every non-`11112222` pair shape, and the S6d
residual bound \(|R|\le121\) closes the remaining shape because
\(9\cdot121\le p_C\). This proves that **\(C(H)\) cannot be a tail-only
triple**. In addition, exact-sum S6b plus the S6d thresholds close 33 of the
76 \(k=1\) triples. Altogether 149 of the 220 codimension-three targets are
now excluded; 71 remain.

For \(c\le2\), no impossibility is proved. The hard margins are \(9\) and
\(63\), two orders of magnitude above the available certificates. More
importantly, a fully verified full-R6 roof on
\((3,7,9,5,5)\) with 190 boxes, c=2 and actual prefix \(q_1,q_2,q_3\) was
inflated by free coordinates to hole size \(52{,}521{,}376{,}050\ge H_0\).
This shows that the small-layer dichotomy plus \(q_1=3,q_2=7,q_3=9\) plus
\(h\ge H_0\) does **not** force \(C(H)=\varnothing\). A proof for actual
\(Q_{12}\) must use \(q_4=13,q_5=15\) (or the full tail algebra). The actual
five-coordinate capacity bound (\(31552<36855\), hence at least \(5303\)
holes) shows why the two-hole roof cannot be transported to the actual
fourth and fifth coordinates. The actual
\(Q_{12}\) roof, lower-codimension targets, and \(Q_{13}\) remain open.

No statement about \(r_\infty^*(7)\) or the official Erdos--Selfridge /
Erdos #7 problem is changed.
