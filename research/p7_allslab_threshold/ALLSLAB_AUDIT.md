# Second adversarial audit of the round-2 all-slab proof

*Archived working audit, 2026-12-30. Paths beginning with `.work/` refer to
the originating scratch workspace.*

*Scratch audit, 2026-12-29. Only new files are under
`.work/p0a_round2_allslab_second_audit/`. No tracked file was modified;
no `git add`/`commit`/`push`.*

**Scope.** Squarefree box-cover checkpoint \(p_1=7,r=4,n=12\). This is not
the official Erdős–Selfridge / Erdős #7 problem, and nothing here settles
it.

## 0. Verdict

**Verdict: VALID WITH CORRECTIONS.**

The conditional reduction in `.work/p0a_round2_allslab_theory/REPORT.md`
is mathematically sound. I found **no fatal logical gap** in any of the
five mechanisms the lead asked about:

1. Filling \(yz,xyz\) to four patterns is legitimate even when those
   directions are not subsets of \(T\), and the accepted S6d
   geometry/inequality does **not** require saturation of those
   directions.
2. The replacement of a single-point hole by a coverage deficit over the
   slab projection \(U_T\) gives exactly
   \[
   \operatorname{gap}(w,P)\le \frac{D}{p_T}\sum_{u\in U_T}w(u),
   \]
   with the coefficient \(D\) (not \(D-H\)), with no extra multiplicity
   and no conditioning factor. The S6b analogue carries \(5D\).
3. The auxiliary-\(q\) all-\(Q\) reduction is valid **provided** the
   input is the strict all-15 repaired census in the **robust**
   (q-independent-margin) policy. The per-\(q\) census alone does not
   suffice.
4. The refined stage-4 inequality and the 20 refined tables transfer to
   every \(T\) under padding. The per-\((b,c)\) coverage is the essential
   finite fact.
5. There is no hidden dependence on \(T\supseteq\{1,2,3\}\) or on the
   original \(P(12,4)\) target in the S6b/S6d certificates; \(T\) enters
   only through \(U_T\) and \(p_T\).

Therefore, if the lead accepts the repaired strict all-15 census and the
refined stage-4 input, the all-slab theorem follows for all 495
four-coordinate \(T\). Without those inputs, the theorem is **not**
proved from the original 1302-table any-allocation census; that
qualification in the target report is correct.

The corrections are:

- **Checker/verifier assertion gap (real, needs a one-line fix).**
  `research/rstar7_p12_exclusion_repair/verify_refined_tables.py`
  computes `uncovered` and prints `pairs 103950 uncovered 0`, but never
  asserts that `uncovered == 0`; its final `PASS refined S6d tables ...`
  line is unconditional with respect to coverage. The scratch checker
  `check_allslab_round2.py` asserts only that `PASS` string (and prints
  the `uncovered` line), so its `PASS` does **not** enforce the
  all-\((b,c)\) coverage claim. The actual data pass (`uncovered 0`,
  coverage minimum 2; see §4), and my independent check asserts it, but
  the shipped PASS should not be cited as a certification of coverage
  until the assertion is added.
- **Notation error.** \(S_{0,1,0}\) is **not** \(E_v\). It is the full
  accepted S6d score for the coefficient ray \((0,1,0)\), including the
  geometry max over the line/point configurations; \(E_v\) alone is
  strictly smaller in general. The target report's formulas and the 20 tables
  use the full score, so this is a correction of the explanatory
  parenthetical, not of the tables.
- **Theorem hypothesis and quantifier wording.** The theorem should
  explicitly require the **robust** strict all-15 repaired census, and
  should state the refined input as "for every \((b,c)\), some one of the
  20 tables has refined margin \(>\frac D9M\)" (not "every table has
  margin \(>\frac D9M\) for all \((b,c)\)"). The statement that "the
  table selected for \(Q\) does not depend on \(q\)" should be weakened
  to "the selected table's margin is \(q\)-independent"; the proof only
  needs existence for one auxiliary \(q\).
- Two minor numerical/wording corrections: the old allocation-specific
  bound takes a maximum over all \(7\cdot9=63\) \((y,z)\) pairs, not 16
  (16 is the maximum number of nonzero \(b_jc_k\) products); and the
  census loads 1554 records (1550 baseline + 4 supplements), with the 20
  refined tables used through the refined oracle rather than as 20
  additional records.

None of these corrections changes the conditional conclusion. The
all-slab theorem may be marked **[proved] conditional** on the accepted
S6b/S6d and the strict all-15 **robust** repaired census with the 20
refined tables; the finite arithmetic is **[verified]** after the
coverage assertion is fixed (and is already observed in the rerun).

---

## 1. Inputs read and rerun

I read the target report and checker, the accepted `artifacts/slice_n12`
proof/checker, the repaired census report and both verifiers, the joint
prefix and weighted prefix proofs, the round-17 transfer report, the
round-23 audit, and the round-2 verification outputs. The files read
include:

- `.work/p0a_round2_allslab_theory/REPORT.md`,
  `check_allslab_round2.py`, `check_allslab_round2.out`,
  `lead_rerun.out`;
- `artifacts/slice_n12/PROOF.md`, `check.py`;
- `research/rstar7_p12_exclusion_repair/REPORT.md`,
  `verify_census.py`, `verify_refined_tables.py`, `AUDIT.md`,
  `data/refined_tables.json`,
  `data/supplementary_robust_tables.json`;
- `artifacts/weighted_prefix/PROOF.md`,
  `artifacts/joint_prefix/PROOF.md`, `check.py`;
- `.work/round17_h2/REPORT.md`;
- `.work/round23_k2audit/REPORT.md`,
  `.work/round23_k2slab/REPORT.md`,
  `.work/round23_k2slab/check_all_slabs.py`, and
  `.work/round23_k2audit/strict_allocation_census.py`;
- `research/rstar7_p12_exclusion/verify_p12.py` and its data.

Rerun of the target checker:

```sh
python3 .work/p0a_round2_allslab_theory/check_allslab_round2.py
```

exited 0 and printed `ROUND-2 ALL-SLAB AUDIT CHECK: PASS`; the full
rerun is saved at
`.work/p0a_round2_allslab_second_audit/check_allslab_round2.rerun.out`.
It reproduces:

- 495 slabs and \(9s_T\le p_T\), equality only at
  \(T=\{1,2,3,4\}\);
- 1351 S6b nodes, minimum margin \(295{,}413{,}125\);
- 1302 S6d robust tables, minimum margin \(442{,}950{,}401{,}340\);
- 458 roots, minimum \(|R_E|=113\);
- four supplementary robust tables, minimum margin
  \(10{,}600{,}729{,}853{,}870\);
- 20 refined tables: 103,950 pairs, `uncovered 0`, coverage minimum 2,
  minimum self margin \(3{,}115{,}204{,}563{,}550\), all old
  allocation-\((1,3,0)\) margins negative (maximum
  \(-75{,}663{,}673{,}851{,}965\));
- strict all-15 repaired census: per-\(q\) missing 0, robust missing 0;
- strict all-15 1302-only: `missing_alloc` 109;
- 1302 + four supplements with refined disabled: 109 missing, all with
  the single bad allocation \((1,3,0)\).

The lead's rerun output in `lead_rerun.out` agrees. None of this proves
the mathematical steps by itself; the audit of those steps follows.

---

## 2. The coverage-deficit inequality (question 2)

### 2.1 S6d

Let \(w\) be a table weight on \(R_E\setminus P\) (not necessarily
vanishing on the remaining \(4-|P|\) points of a completion \(Q\supseteq
P\)), let \(M=\max_G w\), and let \(w_{\rm true}\) be its restriction to
the actual final residual \(R_E\setminus Q\). The accepted S6d margin is
\[
\operatorname{gap}(w,P)
 = (D-H)\bigl(W_w-(4-|P|)M\bigr)-U(w),
\]
where \(U(w)\) is the accepted upper bound (the sum of the geometry
scores and the peak/constant terms, with the first-stage allocation or
refined term as appropriate). The accepted S6d inequality for a full
cover is \(\operatorname{gap}(w,P)\le0\).

For a \(P_T\) witness, at a prefix point \(u\in G\) the tail points
\(y\notin Z_T\) must be covered, while points with \(u\in U_T\) and
\(y_{T_{\rm tail}}=a\) may be uncovered. For each such \(u\),
\[
\#\hbox{hits}(u,y)\ge
 1-\mathbf 1_{\{u\in U_T,\ Y_{T_{\rm tail}}=a\}} .
\]
Taking the expectation under the S6a/S6b comparison law and using the
same finite comparison that produced the accepted S6d inequality gives
\[
(D-H)W_{\rm true}
 \le U(w_{\rm true})
   +D\sum_{u\in U_T}w_{\rm true}(u)\,
      \Pr_u(Y_{T_{\rm tail}}=a).
\tag{A}
\]
The coefficient is \(D\), not \(D-H\): the deficit replaces the "\(1\)"
in the union bound, not the constant \(H\) extracted from the
\((m-t_j)_+\) terms. This is the same point as in the round-23 audit,
and the target report uses \(D\) correctly.

Now use:

1. \((D-H)\bigl(W_w-(4-|P|)M\bigr)\le (D-H)W_{\rm true}\), because the
   remaining \(4-|P|\) points each have weight at most \(M\);
2. \(U(w_{\rm true})\le U(w)\), because the accepted right-hand
   statistics are monotone in the point weights;
3. \(w_{\rm true}\le w\), so
   \(\sum_{u\in U_T}w_{\rm true}(u)\Pr_u(\cdots)\le
   \sum_{u\in U_T}w(u)\Pr_u(\cdots)\).

Then
\[
\operatorname{gap}(w,P)
 \le D\sum_{u\in U_T}w(u)\Pr_u(Y_{T_{\rm tail}}=a).
\tag{B}
\]
Finally, the round-23 product lemma gives, uniformly in \(u\),
\[
\Pr_u\bigl(Y_j=a_j\ \forall j\in T_{\rm tail}\bigr)
 \le \prod_{j\in T_{\rm tail}}\frac1{d_j}
 =\frac1{p_T}.
\tag{C}
\]
Thus
\[
\boxed{\ \operatorname{gap}(w,P)\le
 \frac{D}{p_T}\sum_{u\in U_T}w(u).\ }
\tag{D}
\]
There is no missing multiplicity: \(U_T\) has \(s_T\) points, but each
contributes \(w(u)\) with its own probability; bounding each probability
by \(1/p_T\) gives \(D/p_T\sum_{U_T}w\le (D/p_T)s_TM\le (D/9)M\). There
is no conditioning factor: (C) is a chain-rule bound on the *joint*
event in the same comparison law used to derive (A). No independence is
assumed.

The point \(u\in U_T\) is exactly the set of prefix points whose
fibre meets \(Z_T\); for \(u\notin U_T\) the slab event is empty and the
deficit is zero. This is the correct replacement for the false
single-point expression \(w(q)\) of the round-23 report when
\(k<3\).

### 2.2 S6b

The accepted S6b margin is
\[
\operatorname{gap}_5(w)
 =5(D-H)\bigl(W_w-r(w)\bigr)-U_5(w),
\]
where \(r(w)\) is the accepted lower-bound subtraction for the
remaining \(yz\) lines and the four \(xyz\) points (the `remaining`
argument of `joint_prefix/check.py:gap5`). The same coverage-deficit
argument replaces the union-bound "\(1\)" by
\(1-\Pr_u(Y_{T_{\rm tail}}=a)\), hence
\[
\boxed{\ \operatorname{gap}_5(w)\le
 \frac{5D}{p_T}\sum_{u\in U_T}w(u).\ }
\tag{E}
\]
The mass lower bound \(W_w-r(w)\le W_{\rm true}\), the monotonicity
\(U_5(w_{\rm true})\le U_5(w)\), and \(w_{\rm true}\le w\) are used in
the same safe direction as in §2.1. In particular there is no missing
\(5(D-H)\) versus \(5D\) factor: the deficit coefficient is \(5D\).

This confirms (2.1) and (2.9) of the target report, including their
constants.

---

## 3. Filling \(yz,xyz\) without saturation (question 1)

### 3.1 Filling is legitimate

Start with a hypothetical \(P_T\) witness \(A\).

1. Fill \(xy,xz\) to four distinct patterns each. This adds boxes,
   preserves coverage, preserves singleton-freeness (the added boxes
   have direction size 2), and preserves 4-admissibility (at most four
   boxes per direction). The S6b 326-shape reduction then excludes every
   filled pair shape except `11112222`; this uses the S6b robust
   cut-node tables and (E) and is independent of \(T\).
2. Fill \(yz\) to four distinct lines \(E\). If the original list has
   repeated patterns, remove duplicates first; adding distinct patterns
   only enlarges the union and keeps at most four boxes in the direction.
3. Delete \(xyz\) boxes already covered by the pair lists or by \(E\),
   and fill the remaining \(xyz\) list to four distinct points
   \(Q\subseteq R_E\), where \(R_E\) is the set of points of \(G\) not
   covered by the pair boxes or the four \(yz\) lines. The checker
   verifies \(\min_E |R_E|=113\); the accepted slice proof gives the
   same bound \(125-12=113\). Hence four points always exist.
4. Pad \(x4,y4,z4\) to length four (with repetitions or arbitrary
   additional patterns, as a proof device) and let \(a,b,c\) be the
   count vectors.

The filled family still covers \(Q_{12}\setminus Z_T(a)\). It may also
cover points of \(Z_T(a)\); that only decreases the actual coverage
deficit, so the upper bound (D)/(E) remains valid.

### 3.2 Why the S6d geometry/inequality does not need saturation

The accepted S6d proof (slice_n12, Sections 1–3) derives its upper
bound from:

- the six pair directions \(xy,xz,yz\) and the triple \(xyz\), as
  **prefix-only** boxes, which define the residual \(R\);
- the seven lists of **tail-containing** boxes of directions
  \(S\cup T\cup\{j\}\), \(S\subseteq\{x,y,z\}\) nonempty, each padded to
  four entries;
- the geometry bound for the random center/lines/point, and the weight
  \(w\) supported on \(R\).

Saturation of the prefix-only \(yz,xyz\) directions is not used. The
prefix-only \(yz\) and \(xyz\) boxes only define \(R\); the tail-containing
lists are controlled by the general 4-admissibility bound (at most four
boxes per direction for each \(S,T,j\)). The geometry score
\(S_{a,b,c}(v)\) and the upper bound (3) of slice_n12 are functions of
\(w\) and of the seven padded lists, not of any fact that \(yz\) or
\(xyz\) contain exactly four *actual* boxes. Padding the tail-containing
lists to four is explicitly an upper-bound device in the accepted proof
("padding can only increase the upper bound"). Filling the prefix-only
\(yz,xyz\) lists to four only makes \(R\) smaller; it does not create a
new saturation requirement.

Consequently the S6d inequality (D) applies to the filled family for
every \(T\), even when \(yz,xyz\) are not subsets of \(T\). The target
report's statement "the S6d geometry is a bound ... for any four \(yz\)
lines and any four \(xyz\) points" should be read in this precise
sense: prefix-only filled lines/points define \(R\); the tail-containing
lists are bounded separately and need only the 4-admissibility cap.

The added \(yz\) lines/\(xyz\) points may contain the slab pattern or
cover parts of \(Z_T(a)\); this is harmless. The tables' weights are
supported on \(R_E\setminus P\), and the coverage deficit is over
\(U_T\); covering more of the slab only makes the true deficit smaller
than the upper bound.

---

## 4. Auxiliary \(q\), all-\(Q\), all-15, and the refined tables (question 3)

### 4.1 The census's all-\(Q\) implication

Fix a root \(E\) and a point \(q\in R_E\). The robust strict census
returns `missing=0`, which means the following. For every four-point
set \(Q\subseteq R_E\setminus\{q\}\), the recursion either:

- finds a proper subset \(P\subset Q\) with an **allocation-free**
  robust table; or
- reaches \(Q\) and finds an allocation-free robust table at \(Q\); or
- reaches \(Q\) and finds **all fifteen** allocation-specific robust
  tables at \(Q\) (with the one refined exception at
  \(E_0,Q_0,(1,3,0)\)).

The recursion's `pos2`/`pos3` pruning and `leaf_ok` implement this:
if a proper subset is positive it is counted as closing \(Q\); if no
proper subset is positive, \(Q\) is reached and the all-15 test is
applied. Therefore, for any actual allocation \(a\) and any
\(Q\subseteq R_E\setminus\{q\}\), there is \(P\subseteq Q\) and a table
with margin \(>D/9M\). In the first two cases the table is
allocation-free and works for every \(a\); in the third case the
allocation-\(a\) table at \(Q\) works.

The auxiliary \(q\notin Q\) is a device to invoke this combinatorial
statement. It need not be the actual slab projection point, and it need
not lie in \(U_T\). We use the table's **robust** margin, not a per-\(q\)
margin:
\[
\operatorname{gap}(w,P)>\frac D9M
   \ge \frac{D}{p_T}\sum_{u\in U_T}w(u),
\]
so the actual slab deficit is dominated regardless of where \(q\) is.
The tables used by the robust census have this q-independent margin by
definition (`gap - (D/9)M > 0`, or the refined margin
`gap^ref - (D/9)M > 0`).

A small wording correction: the target report says "the table selected
for \(Q\) does not depend on \(q\)." What is proved and needed is that
the **margin** is \(q\)-independent; the particular subset \(P\) or
table returned by the recursion may depend on the excluded point \(q\).
For the robust policy the positivity of every subset is itself
\(q\)-independent, so one can in fact choose a \(q\)-independent table
if desired, but the proof only needs existence for the one auxiliary
\(q\) chosen outside \(Q\).

### 4.2 Strict all-15 is essential

The original 1302 robust tables under strict all-15 semantics leave
109 missing \((E,q)\) branches, all at
\[
E_0=\texttt{1111222244454647},\qquad
Q_0=\{040,041,042,043\},
\]
with the five bad allocations
\[
(0,0,4),\ (0,3,1),\ (0,4,0),\ (1,3,0),\ (2,2,0).
\]
The four supplementary robust tables close the first four; the only
remaining bad allocation is \((1,3,0)\). The original any-allocation
closure (which closes a branch if *some* allocation is robust) is not
the S6d quantifier: for a witness whose actual first-stage count is
\((1,3,0)\), a table for a different allocation is not a valid
necessary inequality. This is exactly the gap found in the round-23
audit, and the target report correctly says it is fatal for the
1302-only argument.

The 1550-record per-\(q\) baseline has 106 missing branches; the repair
report states that adding the four supplements leaves per-\(q\) missing
106, with the remaining allocation \((1,3,0)\) the only one. Enabling
the refined rule reduces missing to 0. The robust policy has 109
missing before the refined rule and 0 after (with the four supplements
present, the unique bad allocation before refinement is \((1,3,0)\)).
The target report's counts and the checker's rerun agree.

### 4.3 The 20 refined tables: coverage quantifier and checker gap

The 20 refined tables are for \(E_0,Q_0,a=(1,3,0)\). The verifier checks:

- each table's metadata and weights;
- its refined margin at its own \((B,C)\) and at all 109 holes
  \(q\in R(E_0)\setminus Q_0\);
- coverage of all \(210\cdot495=103{,}950\) pairs \((b,c)\):
  `uncovered 0`, coverage histogram minimum 2, maximum 20;
- independently recomputes the accepted score kernel in pure Python
  and cross-checks it against `slice_n12/check.py`.

However, the verifier **does not assert** `uncovered == 0`; it computes
and prints the value and then prints an unconditional
`PASS refined S6d tables ...`. The scratch checker
`check_allslab_round2.py` asserts only the `PASS` string (and prints
the `uncovered` line), so its `PASS` would not fail if a future edit
left uncovered pairs. This is a real verification-harness gap. The
actual data pass: my rerun and the saved output both show
`pairs 103950 uncovered 0 coverage min/max 2 20`, and my independent
scripts assert coverage.

Two quantitative clarifications that should be in the report:

- The 20 tables are **not** all positive for all \((b,c)\). Of the
  \(20\cdot103{,}950=2{,}079{,}000\) table/pair evaluations at
  \(q=(0,4,8)\), 2,049,069 are positive and 29,931 are non-positive
  (maximum non-positive margin
  \(-87{,}709{,}312{,}396{,}575/16\)). The proof uses, for each actual
  \((b,c)\), a table that is positive at that pair, not a single table
  positive for every pair.
- The report's minimum \(3{,}115{,}204{,}563{,}550\) is the minimum
  over the tables' own \((B,C)\) pairs. It is also the worst, over all
  103,950 pairs, of the **best** table's refined margin: I computed
  \[
  \min_{(b,c)}\max_{\text{table}}
  \bigl(\operatorname{gap}^{\rm ref}-\tfrac D9M\bigr)
  =3{,}115{,}204{,}563{,}550.
  \]
  This is the correct uniform coverage margin. The proof needs only
  positivity for each pair, so the coverage check is the essential
  hypothesis.

My extra checks:

- `.work/p0a_round2_allslab_second_audit/check_margin_quantifier.py`:
  counts positive/non-positive table-pair evaluations and the minimum
  self margin;
- `.work/p0a_round2_allslab_second_audit/check_best_pair_margin.py`:
  asserts every pair has a positive-margin table and computes the
  worst best-per-pair margin \(3{,}115{,}204{,}563{,}550\).

### 4.4 Does the all-15/all-\(Q\) census cover every \(T\) and every allocation?

Yes, in the robust policy. The census is a finite statement about the
458 roots, all \(q\), and all four-sets \(Q\); it does not depend on
\(T\). For any \(T\), after filling \(E,Q\), choose \(q\in R_E\setminus
Q\). The all-\(Q\) implication gives a table at some \(P\subseteq Q\)
with a \(q\)-independent robust margin. If \(P\) is a proper subset the
table is allocation-free; if \(P=Q\) the table is for the actual
allocation \(a\) (or, in the single refined case, one of the 20 tables
for the actual \(b,c\)). Thus every \(T\), every \(a\), and every
actual \((b,c)\) is covered.

The per-\(q\) census, although it also reports missing 0, would not be
enough: its tables may have margin \(>D/9\,w(q)\) only at the chosen
auxiliary \(q\), which does not dominate the full slab projection sum.
The target report uses the robust policy for the proof, and its
theorem statement should say so explicitly.

---

## 5. The refined stage-4 transfer under padding (question 4)

The accepted first-stage coefficient is \(4D/9\) on the ray
\((0,1,0)\). Let \(\nu\) be the law of the center \(v=(x,y,z)\) obtained
by drawing independently from the four padded \(x4,y4,z4\) patterns;
let \(a=(a_0,a_1,a_2)\), \(b=(b_0,\dots,b_6)\),
\(c=(c_0,\dots,c_8)\) be the counts. Then
\[
\frac{4D}{9}\,\mathbb E_\nu[S_{0,1,0}(v)]
 =\frac{4D}{9}\cdot\frac1{64}
   \sum_{i,j,k}a_i b_j c_k S_{0,1,0}(i,j,k)
 =\frac D9\cdot\frac1{16}
   \sum_{j,k}b_j c_k\sum_i a_i S_{0,1,0}(i,j,k).
\tag{F}
\]
This is the exact expectation for the padded lists. The old
allocation-specific bound is
\[
\frac D9\max_{y,z}\sum_i a_iS_{0,1,0}(i,y,z),
\tag{G}
\]
which is at least (F) because (F) is a weighted average of the terms
appearing in the maximum (with at most 16 nonzero \(b_jc_k\) products;
the maximum in (G) is over all \(7\cdot9=63\) pairs). The refined
tables use (F), and hence are valid whenever the actual center law is
the padded \(y4,z4\) law.

For a general \(T\), the lists \(x4,y4,z4\) are the boxes of directions
\(\{x,4\},\{y,4\},\{z,4\}\). They exist for every \(T\), have at most
four boxes by 4-admissibility, and can be padded to four. Padding is
the accepted proof device: the padded-list expectation is an upper
bound for the actual stage term, and the refined average (F) is the
exact expectation for the padded lists. Thus (F) transfers to every
\(T\). If \(x4\), \(y4\), or \(z4\) has fewer than four boxes, the
padding gives some composition \(a,b,c\); the strict census covers all
15 \(a\), and the 20 tables cover all \(210\cdot495\) \((b,c)\) pairs.
If \(a\ne(1,3,0)\), the old robust allocation-specific (or
allocation-free) tables apply and have bounds independent of
\(b,c\). If \(a=(1,3,0)\), the 20 refined tables cover every actual
\((b,c)\). The hole enters only through (D)/(E), not through the
stage-4 law, so the refined inequality holds with the same hole
penalty.

Transport from \(E_0,Q_0\) to an actual root in its symmetry orbit uses
the block-preserving permutations of the accepted census. These fix the
\(x\)-coordinate (the pair root `11112222` distinguishes \(x=0\) and
\(x=1\)), so they preserve the allocation \(a\), while permuting the
\(y,z\) values and hence \(b,c\). The 20-table coverage of all
\((b,c)\) absorbs this permutation. For all other roots the old robust
tables cover all allocations.

One correction to the target report's explanation: it says "the old
bound takes the maximum over the 16 \((y,z)\) pairs." There are 63
\((y,z)\) pairs in the grid; 16 is only the maximum number of nonzero
\(b_jc_k\) products. The inequality (F) \(\le\) (G) is unaffected.

---

## 6. Hidden \(T\)-dependence and edge cases (question 5)

No hidden dependence on \(T\supseteq\{1,2,3\}\) was found:

- The S6b shape reduction and its 1351 cut-node tables depend on the
  prefix pair lists and the tail schedule, not on \(T\). The slab enters
  only through the coverage deficit over \(U_T\) and the product
  \(p_T\).
- The S6d root enumeration, the 458 roots, the 53,626 \((E,q)\)
  candidates, and the `slice_n12` tables depend on the prefix lists and
  the tail schedule, not on \(T\). The coverage deficit is the only new
  term; its coefficient \(D\) is uniform in \(T\).
- The pair-root symmetry used for transport fixes \(x\), so the
  allocation \(a\) is preserved for every \(T\).
- The inequality \(9s_T\le p_T\) is verified exactly for all 495 \(T\);
  equality holds only at \(T=\{1,2,3,4\}\). At equality the S6b and
  S6d margins are strict, so the contradiction still holds. For \(k<3\)
  the inequality is strict.
- The edge cases \(k=0,1,2\) (prefix projection the full grid, a plane,
  or a line) are handled by the sum over \(U_T\) and the product bound.
  There is no need for \(U_T\) to be a single point.
- The edge case \(T_{\rm tail}\) with multiple coordinates is handled
  by the joint event \(Y_{T_{\rm tail}}=a\) and the chain-rule product
  \(1/p_T\); it is not a sum of one-coordinate events.
- The edge case where \(x4,y4,z4\) have fewer than four boxes is handled
  by padding and the all-15/all-\((b,c)\) coverage.
- The edge case where the filled \(yz\) lines or \(xyz\) points cover
  parts of \(Z_T(a)\) is harmless; it only reduces the deficit.

The only hypothesis that needed tightening is the **robust**
(\(q\)-independent-margin) census, as discussed in §§4–5. The per-\(q\)
census has missing 0 as well, but it cannot dominate the full slab
deficit.

---

## 7. Exact corrections to the report and checker

1. **Fix the coverage assertion.**
   In `verify_refined_tables.py`, after computing
   `uncovered = sum(1 for row in cov for v in row if v == 0)`, add
   `assert uncovered == 0` (and preferably
   `assert min(v for row in cov for v in row) > 0` and, if desired,
   assert the worst best-per-pair margin). The final `PASS` should be
   conditional on this assertion. In `check_allslab_round2.py`, do not
   rely only on the `PASS refined S6d tables` string; assert either the
   `uncovered 0` line or a parsed count, and assert the worst
   best-per-pair margin is positive.
   *Evidence:* the current rerun prints
   `pairs 103950 uncovered 0 coverage min/max 2 20`, but the script has
   no `assert` on `uncovered`; see lines 357–397 of
   `verify_refined_tables.py` and lines 128–138 of
   `check_allslab_round2.py`.

2. **Correct the \(S_{0,1,0}\) notation (target `REPORT.md` line 281).**
   Replace "Here \(S_{0,1,0}=E_v\)" by "Here \(S_{0,1,0}\) is the full
   accepted S6d score for the ray \((0,1,0)\); it includes the geometry
   maximum over the line/point configurations and is not just \(E_v\)."
   The same correction should be made in
   `research/rstar7_p12_exclusion_repair/REPORT.md` if it contains the
   same sentence. The formulas (F)–(G) and all 20 tables use the full
   score, so the numbers and margins are unaffected. A one-point weight
   check with \(w(0,0,0)=100{,}000\) gives \(S_{0,1,0}=900{,}000\) at
   the maximizing center versus \(E_v=200{,}000\).

3. **State the refined quantifier correctly (target `REPORT.md` lines
   84–88).** Replace "the refined
   tables satisfy \(\operatorname{gap}^{\rm ref}(w)>\frac D9M\) with
   minimum \(3{,}115{,}204{,}563{,}550\)" by: "for every
   \((b,c)\), at least one of the 20 tables has
   \(\operatorname{gap}^{\rm ref}>\frac D9M\) at that \((b,c)\); the
   minimum over \((b,c)\) of the best table's margin is
   \(3{,}115{,}204{,}563{,}550\)." Individual tables are not positive
   for all \((b,c)\) (29,931 of 2,079,000 table-pair evaluations are
   non-positive).

4. **Add the robust policy to the theorem hypothesis (target
   `REPORT.md` lines 417–421).** State:
   "Assume the accepted S6b/S6d theorems and the strict all-15 repaired
   \(S12/P(12,4)\) census in the robust (\(q\)-independent-margin)
   policy, including the refined stage-4 inequality and the 20
   refined tables' per-\((b,c)\) coverage." The per-\(q\) census
   (`missing=0`) alone is not sufficient for the all-slab sum.

5. **Fix the "selected table does not depend on \(q\)" sentence (target
   `REPORT.md` lines 252–255).**
   What is needed is that the selected table's margin is
   \(q\)-independent; the selected subset/table may depend on the
   excluded auxiliary \(q\). The proof only uses existence for one
   auxiliary \(q\).

6. **Fix the "16 \((y,z)\) pairs" sentence (target `REPORT.md` lines
   286–287).** The old bound is a maximum
   over all \(7\cdot9=63\) pairs; 16 is the maximum number of nonzero
   \(b_jc_k\) products in the average.

7. **Clarify the record count.** The strict census loads 1554 records
   (1550 baseline + 4 supplements); the 20 refined tables are used via
   the refined oracle, not as 20 additional records. If the report
   says the census "adds twenty refined tables", say what is meant:
   the refined rule at the single \((E_0,Q_0,(1,3,0))\) branch is
   backed by the separately verified 20-table package.

8. **Minor/optional.** In the S6b list, "every node" should be "every
   weight node"; branch nodes carry no weight. The strict
   1302-only diagnostic prints the distinct missing root
   \(E_0\) and the example \(Q_0\), but the scratch checker asserts only
   `missing_alloc` 109 and the bad-allocation set; the refined census's
   zero missing at the refined oracle location already implies the
   missing branches are all at \(E_0,Q_0\). An explicit assertion of the
   diagnostic's distinct root/Q would make the evidence self-contained.

---

## 8. What is safe to mark

**Conditional `[proved]` (given accepted S6b/S6d and the strict
all-15 repaired robust census with the 20 refined tables):**

- the coverage-deficit inequalities (D) and (E), for all 495 \(T\),
  without saturation of \(yz,xyz\);
- the filling reduction \(xy,xz,yz,xyz\) and the auxiliary-\(q\)
  all-\(Q\) reduction;
- the refined stage-4 transfer (F)–(G), with the corrected notation and
  per-\((b,c)\) coverage quantifier;
- the all-slab theorem: no \(P_T(12,4)\) witness for any of the 495
  four-coordinate \(T\);
- the corollary \(|C(H)|\le3\) for a hole set \(H\ne\varnothing\) under
  the same hypotheses (and the consequent exclusion of the
  \(h=2,c\ge4\) case (A)).

**`[verified]` (exact integer checks, reproduced):**

- \(9s_T\le p_T\) for all 495 \(T\), equality only at
  \(\{1,2,3,4\}\);
- 1351 S6b weight nodes, minimum margin \(295{,}413{,}125\);
- 1302 S6d robust tables, minimum margin \(442{,}950{,}401{,}340\);
- four supplementary robust tables, minimum margin
  \(10{,}600{,}729{,}853{,}870\);
- 20 refined tables: metadata, q-robustness at all 109 holes,
  `uncovered 0`, coverage minimum 2, minimum self margin and worst
  best-per-pair margin \(3{,}115{,}204{,}563{,}550\), old
  allocation-\((1,3,0)\) margins negative (maximum
  \(-75{,}663{,}673{,}851{,}965\));
- strict all-15 repaired census: missing 0 (per-\(q\) and robust);
- strict all-15 1302-only: missing 109;
- 1302 + four supplements with refined disabled: missing 109, all with
  the single bad allocation \((1,3,0)\);
- 458 roots and 53,626 \((E,q)\) candidates; minimum \(|R_E|=113\).

**Caveat on `[verified]`:** the coverage fact is true and is observed in
the rerun, but the current `verify_refined_tables.py` does not assert
it. Until correction 1 is made, the `PASS` line alone should not be
cited as a coverage certificate; cite the printed `uncovered 0` plus
the independent assertion, or fix the verifier first.

**`[numerical]`:** the LP discovery of the refined weights (historical);
the proof uses only the integer tables.

**Not `[proved]`:**

- the all-slab theorem from only the original 1302 robust tables under
  any-allocation semantics;
- the all-slab theorem from the per-\(q\) strict census alone;
- the round-23 theorem 3.1 as written (it invoked SAT-T for \(k<3\) and
  used the false single-point \(w(q)\));
- \(|C(H)|\le3\) or the \(h=2,c\ge4\) exclusion without the repaired
  robust census/refined input;
- any statement about the official Erdős–Selfridge / Erdős #7 problem.

**`[open]`:** \(h=2\) non-slab case (B), \(c\le3\); \(h\ge3\) non-slab
PATCH configurations; general \(Q_{13}\) 4-covers; the main bracket
\(4\le r_\infty^*(7)\le5\) with \(r_\infty^*(7)\) open.

---

## 9. Reproduction

All commands run from the repository root:

```sh
python3 .work/p0a_round2_allslab_theory/check_allslab_round2.py \
  > .work/p0a_round2_allslab_second_audit/check_allslab_round2.rerun.out
python3 .work/p0a_round2_allslab_second_audit/check_extra.py
python3 .work/p0a_round2_allslab_second_audit/check_margin_quantifier.py
python3 .work/p0a_round2_allslab_second_audit/check_best_pair_margin.py
python3 research/rstar7_p12_exclusion_repair/verify_refined_tables.py
python3 research/rstar7_p12_exclusion_repair/verify_census.py
```

The target checker's rerun output is saved at
`.work/p0a_round2_allslab_second_audit/check_allslab_round2.rerun.out`.
The extra scripts are scratch-only, read-only with respect to the
repository, and assert the coverage/worst-margin facts discussed above.
The only new files are under
`.work/p0a_round2_allslab_second_audit/`.

---

## 10. Bottom line

The target report's mathematical core is **valid conditional on the
strict all-15 repaired robust census and the refined stage-4 tables**.
The 1302-table any-allocation version is **not** a proof, as the target
report itself says. The remaining corrections are to the verification
harness (coverage assertion), the notation
\(S_{0,1,0}\ne E_v\), the per-\((b,c)\) quantifier for the refined
margins, and the explicit robust-policy hypothesis. With those fixed,
the all-slab theorem for all 495 \(T\) can be recorded as `[proved]`
conditional on the accepted S6b/S6d and the repaired census.
