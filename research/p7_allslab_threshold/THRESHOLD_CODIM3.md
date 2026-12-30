# P0-B round 2: slab-threshold extension, 106 excluded codimension-three targets, and exact remaining margin gaps

*Archived working report, 2026-12-30. Paths beginning with `.work/` refer to
the originating scratch workspace.*

*Scratch theory/finite-audit round, 2026-12-29. Only files under
`.work/p0b_round2_lc/` were written. No tracked file was modified; no
`git add`/`commit`/`push` was performed.*

**Scope.** This is the squarefree box-cover checkpoint \((p_1=7,r=4)\) and its
\(Q_{12}/Q_{13}\) roof, not the official Erdős–Selfridge / Erdős #7 problem.
Nothing here decides \(r_\infty^*(7)\); the accepted bracket
\(4\le r_\infty^*(7)\le5\) is unchanged.

## 0. Verdict

**No full \(P_C(12,c)\) target for \(c=1,2,3\) was proved or refuted, no (LC)
case was closed, and no \(Q_{13}\) readoff follows.** The new content is a
strict extension of the all-slab exclusion to 106 of the 220
codimension-three slab targets, together with an exact audit of what is still
missing.

Conditional on the same accepted S6b/S6d, strict all-15 repaired S12 and
refined-stage-4 inputs as the all-slab theorem:

1. **`[proved]` Slab-threshold extension.** For every nonempty
   \(T\subseteq[12]\), with
   \[
   s_T:=\prod_{i\in\{1,2,3\}\setminus T}q_i,\qquad
   p_T:=\prod_{j\in T\setminus\{1,2,3\}}d_j,
   \]
   there is no singleton-free \(4\)-admissible family covering
   \(Q_{12}\setminus Z_T(a)\) whenever
   \[
   9s_T\le p_T. \tag{0.1}
   \]
   The accepted all-slab proof was stated for \(|T|=4\), but its only
   size-dependent input is (0.1); it never uses \(|T|=4\) separately.

2. **`[verified]` Exact census.** (0.1) holds for all \(495\) four-sets, for
   **106 of the 220** three-sets, and for **none** of the sets of size at most
   two. Thus
   \[
   P_T(12,3)\text{ is impossible for 106 of the 220 }T.
   \tag{0.2}
   \]
   All 106 excluded three-sets avoid coordinate \(1\), and none has two
   coordinates in \(\{1,2,3\}\). The remaining 114 three-sets are listed in
   `slab_threshold_extension.json`; 55 of them contain coordinate \(1\).

3. **Roof consequence.** If \(|C(H)|=3\), then \(C:=C(H)\) must be one of the
   114 sets with \(9s_C>p_C\). Equivalently, every roof case with
   \(|C(H)|=3\) and \(9s_C\le p_C\) is eliminated. This removes 106 of the 220
   possible three-coordinate choices, but leaves all cases with
   \(|C(H)|\le2\) and the 114 bad three-sets.

4. **`[open]` The hard thresholds are much larger than the current finite
   margins.** To exclude all 114 bad three-sets by the same uniform-margin
   mechanism one would need a margin ratio \(>1\), because
   \[
   s_T/p_T=1\quad\text{for }T=\{1,2,3\},\ \{1,2,4\}.
   \tag{0.3}
   \]
   The current S6b/S6d certificates have uniform ratios about \(0.111\), so
   the factor is about \(9\). For codimension two and one the uniform
   thresholds are \(9\) and \(63\), respectively. The finite margin route is
   therefore not a near-complete proof of the remaining \(c=3\) targets.

5. **`[verified]` Exact-sum exploration at the hardest case.** For
   \(T=\{1,2,3\}\) the penalty is \(D\,w(a)\) for a single prefix point \(a\).
   Testing all \(189\) allowed \(a\) with the available S6b tables, no \(a\)
   admits a complete S6b cut satisfying
   \(\operatorname{gap}_5(w)>5D\,w(a)\); the number of failing roots ranges
   from \(1\) to \(33\). Exact prefix sums alone therefore do not close this
   target either.

6. **`[proved]` Extension/shell principle.** The shell conditions are the
   \(m=1\) instance of a general box-addition lemma (§4.1). They are formally
   satisfiable by setting the relevant \(A\)-direction counts to \(4\); the
   missing input is geometric, not a count contradiction.

No solver status is used as a theorem. All finite work is exact integer
arithmetic.

---

## 1. Inputs and notation

Let
\[
q=(3,7,9,13,15,19,25,27,33,37,39,43),\qquad
B:=|Q_{12}|=\prod_{i=1}^{12}q_i,
\]
and let \(F\) be a compressed minimum-cardinality singleton-free
\(4\)-admissible cover of \(Q_{13}\), with
\[
A=\{B\in F:13\notin\operatorname{dir}B\},\qquad
H=Q_{12}\setminus\bigcup A,\qquad h=|H|.
\]
Let \(q_{13}=49\), and let \(F_t\) be the label-\(t\) layer for
\(t\in[49]\). The accepted structural inputs are those of the two round-1
reports:

- common-coordinate saturation: for \(R\subseteq C(H)\) with \(|R|\ge2\),
  \(|A_R|=4\) and \(a_R\notin\{\text{\(A_R\)-patterns}\}\) (round 1,
  Lemma 2.1);
- one-box labels are exactly the top boxes whose projected direction lies
  in \(C(H)\), and \(m_1\le4(2^{|C|}-1)\le28\) (round 1, Lemma 2.2);
- direction dichotomy and the small-layer bounds \(167,83,41\) for
  \(c=1,2,3\) when all top directions avoid \(C(H)\) (round 1, Lemma 2.4);
- \(|C(H)|\le3\), from the all-slab theorem;
- \(h\ge H_0=485{,}406{,}225\) from S14;
- the strict all-15 repaired S12/all-slab census, including the refined
  stage-4 inequality, is the finite input for the all-slab theorem.

Set
\[
d=(d_4,\ldots,d_{12})=(9,11,15,13,15,21,25,11,15),\qquad
D=\prod_{j=4}^{12}d_j=25{,}084{,}434{,}375.
\]
For \(T\subseteq[12]\) write
\[
T_{\rm pre}=T\cap\{1,2,3\},\qquad T_{\rm tail}=T\cap\{4,\ldots,12\},
\]
\[
s_T=\prod_{i\in\{1,2,3\}\setminus T_{\rm pre}}q_i=|\{u\in G:u_i=a_i\ \forall i\in T_{\rm pre}\}|,
\qquad
p_T=\prod_{j\in T_{\rm tail}}d_j.
\]
The all-slab proof uses the two inequalities
\[
\operatorname{gap}_5(w)\le \frac{5D}{p_T}\sum_{u\in U_T}w(u)
\quad\text{(S6b)},\qquad
\operatorname{gap}(w,P)\le \frac{D}{p_T}\sum_{u\in U_T}w(u)
\quad\text{(S6d)}, \tag{1.1}
\]
where \(U_T\) is the prefix grid point set above and \(M=\max_G w\),
together with the finite certificate lower bounds
\[
\operatorname{gap}_5(w)>\frac{5D}{9}M,\qquad
\operatorname{gap}(w,P)>\frac{D}{9}M. \tag{1.2}
\]
Combining (1.1) and (1.2) only needs
\[
\frac{5D}{p_T}s_TM\le \frac{5D}{9}M
\quad\text{and}\quad
\frac{D}{p_T}s_TM\le \frac{D}{9}M,
\]
i.e. \(9s_T\le p_T\); see §2.

## 2. The slab-threshold extension (`[proved]`, conditional)

### 2.1 Theorem

**Theorem 2.1.** Assume the accepted S6b/S6d theorems and the strict
all-15 repaired S12/all-slab census with the refined stage-4 inequality. Let
\(\varnothing\ne T\subseteq[12]\) and let \(a\) be any pattern on \(T\). If
\[
9s_T\le p_T, \tag{2.1}
\]
then no singleton-free \(4\)-admissible family covers
\(Q_{12}\setminus Z_T(a)\).

### 2.2 Proof

Run the four steps of the all-slab proof in
`../p0a_round2_allslab_theory/REPORT.md` §4:

1. Apply the S6b pair-shape reduction. If the filled pair shape is not
   `11112222`, one of the 1351 robust S6b cut-node tables satisfies
   \(\operatorname{gap}_5(w)>\frac{5D}{9}M\), while (1.1) with \(w\ge0\)
   gives
   \[
   \operatorname{gap}_5(w)\le\frac{5D}{p_T}\sum_{u\in U_T}w(u)
   \le\frac{5D}{p_T}s_TM
   \le\frac{5D}{9}M,
   \]
   a contradiction.

2. Fill \(yz,xyz\), pad \(x4,y4,z4\) and pass to one of the strict all-15
   census tables. The filling and the census are independent of \(T\); adding
   boxes can only enlarge the union.

3. Choose the auxiliary prefix point \(q\) outside the four \(xyz\) points.
   The existence of \(q\) uses only \(|G|=189\) and the filling, not \(|T|\).
   The strict all-15 repaired census closes every \((E,Q)\) branch.

4. The coverage-deficit inequality for the \(P_T\) target is (1.1) with the
   same \(U_T\). The census gives
   \(\operatorname{gap}(w,P)>\frac{D}{9}M\); again
   \[
   \frac{D}{9}M<\operatorname{gap}(w,P)
   \le\frac{D}{p_T}\sum_{u\in U_T}w(u)
   \le\frac{D}{p_T}s_TM
   \le\frac{D}{9}M,
   \]
   a contradiction.

The only place where the size \(|T|=4\) entered the published all-slab proof
was the final numerical inequality \(9s_T\le p_T\), which was checked for all
495 four-sets. The proof is verbatim valid for any \(T\) satisfying (2.1).∎

**Remark 2.2.** For \(|T|\ge4\) the condition (2.1) holds automatically:
adding coordinates can only decrease \(s_T\) and increase \(p_T\), and all
495 four-sets satisfy it. Those cases were already excluded by the all-slab
theorem (monotonicity). The new content of Theorem 2.1 is therefore exactly
the three-sets satisfying (2.1); it gives nothing new for \(|T|\le2\).

## 3. Exact census of the new codimension-three exclusions (`[verified]`)

### 3.1 Counts

`slab_threshold_extension.py` enumerates every subset of \([12]\) and checks
(2.1) exactly.

| \(c=|T|\) | total | satisfying \(9s_T\le p_T\) | not satisfying |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 |
| 1 | 12 | 0 | 12 |
| 2 | 66 | 0 | 66 |
| 3 | 220 | **106** | **114** |
| 4 | 495 | 495 | 0 |
| 5–12 | — | all | 0 |

For \(c=3\) the split by prefix type is:

| \(k=|T\cap\{1,2,3\}|\) | total | excluded (good) | remaining (bad) |
|---:|---:|---:|---:|
| 0 | 84 | 74 | 10 |
| 1 | 108 | 32 | 76 |
| 2 | 27 | 0 | 27 |
| 3 | 1 | 0 | 1 |

Further exact facts:

- Every good three-set avoids coordinate \(1\). (Indeed, if \(1\in T\),
  then \(s_T\ge63\) whenever \(T_{\rm pre}=\{1\}\), while the largest
  possible \(p_T\) for two tail coordinates is \(25\cdot21=525<9\cdot63\);
  the other prefix cases are smaller.)
- No good three-set contains two coordinates of \(\{1,2,3\}\).
- The maximum of \(s_T/p_T\) over good three-sets is \(1/9\), attained
  uniquely at \(T=\{3,4,9\}\) (\(s=21,p=189\)). (For comparison,
  \(T=\{4,5,6\}\) has \(s=189,p=1485\), ratio \(7/55\), and is bad.)
- The minimum of \(s_T/p_T\) over bad three-sets is
  \[
  \frac{9}{77},
  \]
  attained at \(T=\{2,5,9\}\) and \(T=\{2,9,11\}\).
- The maximum over bad three-sets is \(1\), attained at
  \(T=\{1,2,3\}\) and \(T=\{1,2,4\}\).

The first few bad ratios, with multiplicities, are
\[
\frac{9}{77}\ (2),\quad \frac{3}{25}\ (6),\quad \frac{189}{1573}\ (1),\quad
\frac{7}{55}\ (12),\quad \frac{9}{65}\ (3),\quad \frac17\ (2),\ldots,1\ (2).
\]

### 3.2 Roof consequence

**Corollary 3.1 (`[proved]`, conditional).** For the actual roof, if
\(C(H)\) has size \(3\), then
\[
9s_{C(H)}>p_{C(H)}. \tag{3.1}
\]
In particular, \(C(H)\) cannot be any of the 106 good three-sets. Equivalently,
the roof cases (LC-1) and (LC-2) with \(|C(H)|=3\) and a good
\(C(H)\) are eliminated.

This is a strict reduction: 106 of 220 possible three-coordinate common sets
are removed. It does not touch \(|C(H)|\le2\). As a concrete check, the
round-1 reload-worst slab \(T=\{10,11,12\}\) (coordinates 37,39,43) has
\(s_T=189\) and \(p_T=25\cdot11\cdot15=4125\), so \(9s_T=1701\le4125\);
it is now excluded by Theorem 2.1, whereas round 1 only observed that its
reload threshold was the full slab volume.

**Caution.** This does not say the 114 bad three-sets are realizable or that
they can host a roof. It says only that the current all-slab/threshold
argument does not eliminate them.

## 4. Why the remaining codimension targets are hard

### 4.1 General extension/shell lemma (`[proved]`, conditional)

**Lemma 4.1.** Let \(C\ne\varnothing\) and let \(A\) be a singleton-free
\(4\)-admissible family on \(Q_{12}\) whose hole set \(H\) is nonempty and
satisfies \(H\subseteq Z_C(a_C)\). Let \(T\supseteq C\) be good in the sense
\(9s_T\le p_T\), and fix an ordering \(j_1,\dots,j_m\) of \(T\setminus C\).
Put
\[
D_r:=C\cup\{j_1,\dots,j_r\},\qquad s_j:=|\pi_j(H)|.
\]
If
\[
|A_{D_r}|+s_{j_r}-1\le4\qquad (r=1,\dots,m), \tag{4.1}
\]
then \(A\) is a \(P_T(12,|T|)\) witness for the slab pattern
\(a_T=(a_C,a_{j_1},\dots,a_{j_m})\).

**Proof.** For each \(r\) and each
\(v\in\pi_{j_r}(H)\setminus\{a_{j_r}\}\), add one box of direction \(D_r\)
with pattern \(a_C\) on \(C\), \(a_{j_t}\) on \(j_t\) for \(t<r\), and \(v\)
on \(j_r\). The number of added boxes in direction \(D_r\) is \(s_{j_r}-1\);
by (4.1) the resulting family is still \(4\)-admissible. It is singleton-free
because \(|D_r|\ge|C|+1\ge2\). It covers every point of
\(H\setminus Z_T(a_T)\): for \(x\in H\setminus Z_T\), let \(r\) be the first
index with \(x_{j_r}\ne a_{j_r}\); the box of direction \(D_r\) with pattern
\(x\) on \(j_r\) covers \(x\). Since \(A\) covers \(Q_{12}\setminus H\), the
new family covers \(Q_{12}\setminus Z_T(a_T)\), contradicting Theorem 2.1.∎

For \(m=1\) this is exactly the shell condition
\[
|A_{C\cup\{j\}}|+s_j\ge6 \tag{4.2}
\]
for every good extension \(T=C\cup\{j\}\). For \(c=3\) every extension
\(T=C\cup\{j\}\) has size \(4\) and is automatically good, recovering round
1's Proposition 6.1. For \(c=2\), it gives (4.2) for the good extensions
listed in the JSON; for \(c=1\), it gives the two-step conditions for good
three- and four-sets.

**Why this does not close the targets.** The conclusion is only that every
ordering of every good \(T\) has at least one blocked level. These conditions
are formally satisfied by taking \(|A_R|=4\) in all relevant directions
\(R\); a \(4\)-admissible family can saturate those directions. All the
constraints are therefore count-compatible. The missing input is geometric:
one must prove that the actual hole geometry realizes the saturation pattern,
not merely that it is allowed by the counts. The full-R6 toy of round 31
realizes one-box labels inside a two-coordinate common set and saturates the
corresponding one-box counts, so no qualitative roof axiom alone rules out
LC-1.

### 4.2 The threshold table

The smallest uniform margin ratio \(s_T/p_T\) needed to exclude every set of
a given codimension is:

| codimension \(c\) | \(\max_{|T|=c}s_T/p_T\) | uniform margin ratio needed |
|---:|---:|---:|
| 0 | 189 | 189 |
| 1 | 63 | 63 |
| 2 | 9 | 9 |
| 3 | 1 | 1 |
| 4 | \(1/9\) | \(1/9\) |
| \(\ge4\) | \(\le1/9\) | \(1/9\) (already available) |

Here \(c=1\) is \(\max\) at \(T=\{1\}\) (\(s=63,p=1\)), \(c=2\) at
\(T=\{1,2\}\) (\(s=9,p=1\)), \(c=3\) at \(T=\{1,2,3\}\) and
\(T=\{1,2,4\}\) (\(s/p=1\)), and \(c=4\) at the boundary four-sets such as
\(T=\{1,2,3,4\}\) (\(s=1,p=9\)). Thus the jump from codimension \(4\) to
codimension \(3\) is by a factor of \(9\), and lower codimensions are much
worse.

### 4.3 What the current finite margins actually are

The accepted S6b/S6d certificates guarantee only ratio \(>1/9\). The exact
best ratios of the available tables are slightly larger but nowhere near the
thresholds in §4.2.

**S6b.** On the 1351-node robust cut certificate, the minimum of
\(\operatorname{gap}_5/(5D\max w)\) is
\[
0.111896\,227\,810\,930\,4
\]
(at node `11110223004051`, gap \(42102803750\), peak \(3\)). Eleven of the
1351 nodes are at most \(9/77\). At the level of a whole S6b cut at threshold
\(9/77\):

- using only the baseline/new S6b tables, 4 roots fail:
  `01134444`, `11110223`, `11110226`, `11112224`;
- using also the 1,243 S14 re-optimized S6b integer tables from
  `research/p7_structural_round3/s6b_rows.json` as alternative tables, only
  `11112224` still fails. The S14 weights and their `gap5` values were
  re-verified exactly by `verify_s14_s6b_weights.py` (1243 rows, 0
  mismatches).

For the hardest \(T\) with \(s_T/p_T=1\), the needed S6b margin is
\(\operatorname{gap}_5/(5\max w)>D=25{,}084{,}434{,}375\), about \(8.94\)
times the current minimum.

**S6d.** There are 1306 robust S6d codes. The minimum over codes of the best
available table ratio \(\operatorname{gap}/(D\max w)\) is
\[
0.111287\,694\,882\,033\,79
\]
(at code `1111222204142444:145`). Sixteen codes have best ratio at most
\(9/77\); the list is in `list_s6d_obstructions.out`. One of them,
`1111222204404142`, already has the stronger round34 integer table
(gap/M \(=4{,}928{,}989{,}219.58\)), leaving 15 codes below \(9/77\)
(`s6d_obstructions_with_round34.py`). For \(s_T/p_T=1\) one needs
\(\operatorname{gap}/\max w>D\), about \(5.09\) times the best known round34
optimized value and about \(9\) times the current minimum.

**Refined rule.** At threshold \(9/77\) the 20 refined S6d tables cover only
\(103{,}950-6{,}950=97{,}000\) of the \(210\cdot495\) \((b,c)\)-pairs; the
remaining 6,950 pairs would need additional refined tables. At threshold
\(1\) the deficiency is larger.

These are `[verified]` finite facts about the listed tables, not claims that
better tables cannot exist. They show precisely what a finite strengthening
would have to overcome.

### 4.4 Exact-sum refinement and the hardest target `T={1,2,3}`

The uniform penalty bound replaces \(\sum_{u\in U_T}w(u)\) by \(s_TM\). For
\(T=\{1,2,3\}\) one has \(U_T=\{a\}\), so the S6b inequality is
\[
\operatorname{gap}_5(w)\le5D\,w(a). \tag{4.3}
\]
Since \(w(a)\le M\), this can be much weaker than the worst-case bound. We
tested, for all 189 prefix points \(a\in G\), whether the S6b tree has a cut
using the available baseline/new/S14 tables with
\(\operatorname{gap}_5(w)>5D\,w(a)\) at every node. It has none: for every
\(a\), at least one root fails; the number of failing roots ranges from 1 to
33. For example, at \(a=(0,0,8)\) twelve roots fail and at \(a=(2,6,8)\)
twenty roots fail. This is `[verified]` for the finite test on the listed
tables; it shows that replacing the worst-case penalty by the exact single
point does not by itself close the hardest codimension-three target.

## 5. Exact remaining open lemmas

After this round the roof possibilities are:

- **(LC-0)** \(C(H)=\varnothing\): some label has at most 334 boxes.
- **(LC-1)** \(C(H)\ne\varnothing\) and a top direction meets \(C(H)\): a
  one-box label exists.
- **(LC-2)** \(C(H)\ne\varnothing\) and all top directions avoid \(C(H)\):
  some label has at most \(167,83,41\) boxes for \(c=1,2,3\).

What this round removes from these is exactly:

- all cases with \(|C(H)|=3\) and \(9s_{C(H)}\le p_{C(H)}\) (106 of the 220
  three-sets), in both LC-1 and LC-2;
- no cases with \(|C(H)|\le2\), and none of the 114 bad three-sets.

The concrete open targets are therefore:

1. **(L3-bad)** \(P_C(12,3)\) for the 114 three-sets with \(9s_C>p_C\).
   The two extremes are \(C=\{2,5,9\}\) and \(C=\{2,9,11\}\) at \(s/p=9/77\),
   and \(C=\{1,2,3\}\), \(C=\{1,2,4\}\) at \(s/p=1\).
2. **(L2)** \(P_C(12,2)\) for all 66 two-sets. The uniform all-slab margin
   needed would be \(9\).
3. **(L1)** \(P_C(12,1)\) for all 12 one-sets. The uniform margin needed
   would be \(63\).
4. **(L-exact)** Or a target-specific exact-sum argument replacing the
   worst-case \(s_TM\) bound for the 114 sets. The first test at
   \(T=\{1,2,3\}\) shows that the available S6b tables do not close this by
   exact sums alone.

No counting argument using only the round-1 directional capacities can close
these: the shell conditions (4.2) and the saturation counts are all
satisfiable. A new geometric input about the \(A\)-private regions/hole
distribution, or a substantially stronger finite certificate, is required.

## 6. Evidence labels and reproduction

### 6.1 Labels

- **`[proved]` (conditional on the accepted S6b/S6d, strict all-15 repaired
  S12, refined stage-4, and all-slab inputs):** Theorem 2.1, Lemma 4.1, the
  roof consequence Corollary 3.1, and the threshold table in §4.2.
- **`[verified]`:** the exact 106/114 census and the ratio distribution
  (`slab_threshold_extension.py/.json`); the S6b and S6d margin audits
  (`audit_s6b_ratio.py`, `audit_robust_ratio.py`, `list_s6d_obstructions.py`,
  `s6d_obstructions_with_round34.py`); the S14 S6b weight re-check
  (`verify_s14_s6b_weights.py`); the strong-cut tests
  (`s6b_strong_cut_test.py`, `s6b_strong_cut_test2.py`,
  `s6b_failing_leaves.py`); the refined coverage count
  (`refined_coverage_K.py`); and the finite exact-sum S6b test for all 189
  \(a\) (`s6b_exactsum_T123.py`).
- **`[open]`:** all \(P_C(12,c)\) not covered by Theorem 2.1, all remaining
  (LC) cases, the actual roof, \(Q_{13}\), and \(r_\infty^*(7)\). The official
  Erdős–Selfridge / Erdős #7 problem is unrelated.

### 6.2 Reproduction

Run from the repository root:

```sh
python3 .work/p0b_round2_lc/slab_threshold_extension.py   # 106/114 census, PASS
python3 .work/p0b_round2_lc/audit_s6b_ratio.py             # S6b 1351-node margins
python3 .work/p0b_round2_lc/audit_robust_ratio.py          # S6d robust-code margins
python3 .work/p0b_round2_lc/list_s6d_obstructions.py      # 16 failing S6d codes
python3 .work/p0b_round2_lc/s6d_obstructions_with_round34.py  # 15 after round34 table
python3 .work/p0b_round2_lc/s6b_strong_cut_test.py         # 4 failing roots at 9/77
python3 .work/p0b_round2_lc/s6b_strong_cut_test2.py        # 1 after S14 tables
python3 .work/p0b_round2_lc/verify_s14_s6b_weights.py      # 1243 rows, 0 mismatches
python3 .work/p0b_round2_lc/refined_coverage_K.py          # 6950 uncovered pairs
python3 .work/p0b_round2_lc/s6b_exactsum_T123.py           # 189 a, all fail
```

The two heavy stats (`audit_robust_ratio.py`, `list_s6d_obstructions.py`,
`s6d_obstructions_with_round34.py`) load the 1554-record S6d census through
`census.py`; they call the accepted `gap` checker. Everything reads only
repository files and writes only standard output. No tracked file was
modified.

### 6.3 File list

| file | content | label |
|---|---|---|
| `REPORT.md` | this report | — |
| `slab_threshold_extension.py` | enumerate all \(T\subseteq[12]\), test \(9s_T\le p_T\), write the 106/114 lists | `[verified]` |
| `slab_threshold_extension.json/.out` | exact list of good and bad sets with \(s_T,p_T\), ratios, prefix-type counts | `[verified]` |
| `audit_s6b_ratio.py/.out` | exact margins of the 1351-node S6b cut | `[verified]` |
| `audit_robust_ratio.py/.out` | robust S6d code margin distribution | `[verified]` |
| `list_s6d_obstructions.py/.out` | 16 S6d codes with best ratio \(\le9/77\) | `[verified]` |
| `s6d_obstructions_with_round34.py/.out` | same after adding the round34 optimized table | `[verified]` |
| `s6b_strong_cut_test.py/.out` | stronger S6b cut at \(K=9/77\) using baseline/new tables | `[verified]` |
| `s6b_strong_cut_test2.py/.out` | same using S14 re-optimized tables | `[verified]` |
| `verify_s14_s6b_weights.py` | recompute all 1243 S14 S6b gaps | `[verified]` |
| `s6b_failing_leaves.py/.out` | 144 failing depth-4 leaves under root `11112224` | `[verified]` |
| `refined_coverage_K.py/.out` | refined coverage at \(K=9/77\): 6950 uncovered pairs | `[verified]` |
| `s6b_exactsum_T123.py/.out` | exact-sum S6b test for \(T=\{1,2,3\}\), all 189 \(a\) | `[verified]` |

## 7. One-page conclusion

The all-slab proof is stronger than its published statement. Its finite
certificates only need \(9s_T\le p_T\), so it excludes
\[
106\ \text{of the}\ 220\ \text{codimension-three slab targets},
\]
in addition to all codimension-\(\ge4\) targets. All 106 excluded sets avoid
coordinate \(1\) and contain at most one prefix coordinate. Consequently, if
the roof has \(|C(H)|=3\), then \(C(H)\) must be one of the 114 bad
three-sets; in particular every roof case with a good three-coordinate common
set is gone.

This is a real reduction but not a proof of the remaining cases. The bad
three-sets range from \(s/p=9/77\) to \(s/p=1\); a uniform all-slab proof of
all of them would need margin ratio \(>1\), about nine times the current
\(0.111\). The worst two sets are \(T=\{1,2,3\}\) and \(T=\{1,2,4\}\). An
exact-sum check for \(T=\{1,2,3\}\) shows that the available S6b tables do
not close that target even after replacing the worst-case penalty by the
actual single-point sum. Codimension two and one would need ratios \(9\) and
\(63\). Thus the remaining gap is not a small missing count; it is a genuine
finite/geometric strengthening. The concrete open targets (L3-bad), (L2),
and (L1) are recorded in §5.

No main statement about \(r_\infty^*(7)\) or the official
Erdős–Selfridge / Erdős #7 problem is changed.
