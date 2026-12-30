# All-slab proof and first audit: filling, auxiliary \(q\), and the strict allocation census

*Archived working report, 2026-12-30. Paths beginning with `.work/` refer to
the originating scratch workspace; the reproducible incremental audit is in
this directory.*

*Scratch audit, 2026-12-29. Only writes under `.work/p0a_round2_allslab_theory/`.
No tracked file was modified; no `git add`/`commit`/`push`.*

**Scope.** The squarefree box-cover checkpoint \(p_1=7,r=4,n=12\). This is not
the official Erdős–Selfridge / Erdős #7 problem, and nothing here settles it.

## 0. Verdict

**Verdict: PROOF REPAIR VALID** — conditional on the strict all-15 repaired
\(S12/P(12,4)\) census and on the transfer of the refined stage-4 inequality.
The §2.4
mechanism is sound: filling \(yz,xyz\) to four patterns, choosing an auxiliary
\(q\) outside the four \(xyz\) points, and using the product hole bound gives
valid necessary inequalities for **all 495** four-coordinate \(T\), without
saturation of \(yz\) or \(xyz\). The S6b 326-shape reduction and the S6d
geometry do **not** require \(T\supseteq\{1,2,3\}\).

**Mandatory qualification.** The repair is **not valid** if it is based only on
the original 1302 robust-table **any-allocation** census. Under strict all-15
semantics those 1302 tables leave **109** missing \((E,q)\) branches, all at
\(E_0,Q_0\) and each with five non-robust allocations. The four supplementary
robust rows close four of those five allocations; only \((1,3,0)\) remains.
(The 1550-record per-\(q\) baseline, which also uses non-robust tables, has
106 missing branches.) The strict all-15 **repaired** census (four
supplementary robust tables plus twenty refined stage-4 tables, robust policy)
closes all 458 roots with **0 missing**. Without the refined first-stage
inequality the all-slab theorem remains unproved.

If the lead does not accept the refined stage-4 inequality and the strict
all-15 repaired census as inputs, the correct verdict is **CONDITIONAL**:
the §2.4 reduction is mathematically sound, but the finite closure it invokes
is not the 1302-table any-allocation closure. The audit's §2.4 proposal itself
conditioned on first solving the §5 allocation gap; the repaired strict census
is precisely that solution. Ignoring the proviso and using only the old
1302-table any-allocation census would make the repair invalid.

---

## 1. Notation and the two finite inputs

Let
\[
q=(3,7,9,13,15,19,25,27,33,37,39,43),\qquad
d=(9,11,15,13,15,21,25,11,15),\qquad
D=\prod_{j=4}^{12}d_j=25\,084\,434\,375.
\]
For \(T\subseteq[12]\), \(|T|=4\), put
\[
T_{\rm pre}=T\cap\{1,2,3\},\qquad T_{\rm tail}=T\cap\{4,\dots,12\},
\]
\[
s_T:=\prod_{i\in\{1,2,3\}\setminus T_{\rm pre}}q_i,\qquad
p_T:=\prod_{j\in T_{\rm tail}}d_j.
\]
Let \(G=[3]\times[7]\times[9]\) and let
\[
U_T:=\{u\in G:u_i=a_i\ \forall i\in T_{\rm pre}\},\qquad |U_T|=s_T
\]
be the projection of the slab \(Z_T(a)\) onto the prefix grid.

We use two finite inputs:

1. **S6b.** The 326 pair roots and the 1351 robust cut-node tables
   (`.work/p12_struct/cuts.json`, `new_certs.txt`, and
   `artifacts/joint_prefix/weights.txt`). Every node has
   \[
   \operatorname{gap}_5(w)>\frac{5D}{9}\max_G w.
   \]
   (Checked minimum \(295\,413\,125\).)

2. **S6d.** The 458 four-edge roots and the finite S6d tables
   (`artifacts/slice_n12/`, `research/rstar7_p12_exclusion/`), plus the
   repaired strict census (`research/rstar7_p12_exclusion_repair/`).
   The original robust set has 1302 tables with
   \[
   \operatorname{gap}_{\rm S6d}(w)> \frac D9\max_G w
   \]
   (checked minimum \(442\,950\,401\,340\)).
   The repair adds four supplementary robust tables for allocations
   \((0,0,4),(0,3,1),(0,4,0),(2,2,0)\), and twenty refined tables for the
   remaining allocation \((1,3,0)\). The refined tables satisfy
   \[
   \operatorname{gap}^{\rm ref}(w)>\frac D9\max_G w
   \]
   with minimum \(3\,115\,204\,563\,550\), and cover all
   \(\binom{10}{4}\binom{12}{4}=103\,950\) possible \(y4,z4\) count pairs.

The repaired strict all-15 census (robust policy) reports
\[
\{\text{empty}:50743,\ \text{singletons}:1965,\ \text{deeper}:918\},\qquad
\text{missing}=0.
\]
The old 1302-table any-allocation verifier is not used as the closure for the
all-slab proof; it is cited only as a historical/any-allocation fact.

---

## 2. What survives without \(T\supseteq\{1,2,3\}\)

### 2.1 The S6b pair-shape reduction survives

The 326-root enumeration (`artifacts/joint_prefix/PROOF.md` §3) fills
\(xy,xz\) to four patterns, excludes 325 shapes, and leaves only
`11112222`. It never uses \(T\supseteq\{1,2,3\}\) or saturation of
\(yz,xyz\). For a \(P_T\) witness, the same filling (adding boxes can only
enlarge the union) produces one of the 326 shapes; if it is not
`11112222`, the robust cut-node tables apply.

The correct hole estimate is
\[
\operatorname{gap}_5(w)
   \ \le\ \frac{5D}{p_T}\sum_{u\in U_T}w(u),
\tag{2.1}
\]
The round23 S6b formula (2.5) already had this sum form. The round23 S6d
formula (2.6), however, used the single-point expression \(w(q)\), which is
false for \(k<3\); and the union-bound direction is not
\(E\ge\Pr(Y\in Z_T)\). The direction used here is
\[
E_u[\text{stage hits}]\ \ge\ 1-\Pr_u(Y\in Z_T),\qquad u\in U_T,
\tag{2.2}
\]
and \(E_u\ge1\) for \(u\notin U_T\). The deficiency is the coverage deficit,
not a lower bound of the form \(E\ge\Pr(Z_T)\).

The product bound of round23 (`Lemma 2.1`, there) gives, uniformly in \(u\),
\[
\Pr_u\bigl(Y_j=a_j\ \forall j\in T_{\rm tail}\bigr)
   \ \le\ \prod_{j\in T_{\rm tail}}\frac1{d_j}\ =\ \frac1{p_T}.
\tag{2.3}
\]
Hence (2.1). With \(w\ge0\),
\[
\frac{5D}{p_T}\sum_{u\in U_T}w(u)
   \le \frac{5D}{p_T}\,s_T\,\max_G w
   \le \frac{5D}{9}\max_G w,
\tag{2.4}
\]
because \(9s_T\le p_T\) for all 495 \(T\) (checked exactly below). The
1351 robust S6b nodes therefore exclude every non-root pair shape for every
\(T\), with no saturation assumption.

### 2.2 Filling \(yz\) and \(xyz\) is legitimate for the inequality

Given a hypothetical \(P_T\) witness:

1. Fill \(xz,xy\) to four patterns as in S6b. (S6b excludes all but
   `11112222`.)
2. Fill the \(yz\) list to four distinct lines \(E\) by adding boxes; adding
   boxes preserves coverage and 4-admissibility (the direction had at most
   four boxes).
3. Delete \(xyz\) boxes already covered by the pair lists or \(E\), and fill
   the \(xyz\) list to four distinct points \(Q\subseteq R_E\), where
   \(R_E\) is the set of points of \(G\) not covered by the pair boxes or the
   four \(yz\) lines. This is possible because \(|R_E|\ge 113>4\).
4. Pad the \(x4,y4,z4\) lists to length four (repetitions allowed) and let
   \(a,b,c\) be their count vectors.

The filled family still covers \(Q_{12}\setminus Z_T(a)\). It may now cover
some points of the slab as well; that only *reduces* the coverage deficit,
so the bound (2.3) remains an upper bound. The filled lists \(E,Q\) may
contain the slab pattern. **That is harmless**: the S6d geometry is a bound
on the expected number of prefix-box hits for any four \(yz\) lines and any
four \(xyz\) points. It does not require those patterns to avoid a hole.
This is precisely where the original round23 argument incorrectly invoked
SAT-T.

### 2.3 The S6d inequality with a general hole

Let \(\operatorname{gap}(w,P)\) denote the accepted S6d full-cover margin
for a weight \(w\) supported on \(R_E\setminus P\), where \(P\subseteq Q\)
is the set of specified \(xyz\) points (so \(W\) is reduced by the
remaining \((4-|P|)\) points, as in `slice_n12`). The accepted S6d proof
derives, for a full cover of \(Q_{12}\),
\[
\operatorname{gap}(w,P)\le0.
\tag{2.5}
\]
For a \(P_T\) cover, the only change is that at prefix points
\(u\in U_T\) the tail event
\[
\{Y_{T_{\rm tail}}=a\}
\tag{2.6}
\]
may be uncovered. For every tail vector \(y\notin Z_T\) the number of stage
hits is at least one; for \(y\in Z_T\) it is at least zero. Therefore
\[
\#\text{hits}(u,y)\ \ge\ 1-\mathbf 1_{u\in U_T,\ y_{T_{\rm tail}}=a}.
\tag{2.7}
\]
Taking the S6a/S6b comparison expectation (the same law used for the upper
bound), the \(D W\) term on the left of the full-cover inequality loses at
most
\[
D\sum_{u\in U_T}w(u)\,\Pr_u(Y_{T_{\rm tail}}=a)
   \ \le\ \frac{D}{p_T}\sum_{u\in U_T}w(u).
\tag{2.8}
\]
The upper bound on the expected number of hits is independent of coverage;
it depends only on the prefix-box lists and the comparison law. Thus
\[
\boxed{\ \operatorname{gap}(w,P)
   \ \le\ \frac{D}{p_T}\sum_{u\in U_T}w(u).\ }
\tag{2.9}
\]
Equivalently, if a table satisfies
\(\operatorname{gap}(w,P)>\frac D9 M\), then
\[
\operatorname{gap}(w,P)>\frac D9M
   \ge \frac{D}{p_T}s_TM
   \ge \frac{D}{p_T}\sum_{u\in U_T}w(u),
\]
contradicting (2.9). This is the S6d analogue of (2.1). It uses no
saturation of \(yz\) or \(xyz\), and no fact that \(q\) is a hole; it uses
only the coverage deficit and the product bound. For a partial fixed set
\(P\subseteq Q\), the penalty is bounded using the full weight on
\(R_E\setminus P\), while \(\operatorname{gap}(w,P)\) already uses the
lower bound \(W-(4-|P|)M\) for the residual mass. Both are in the safe
direction, so the inequality remains valid for the actual residual
\(R_E\setminus Q\).

**Remark (the exact role of \(T_{\rm tail}\)).** The deficit is controlled by
the *joint* event (2.6), not by a sum of one-coordinate deficits. This is
why the product \(1/p_T\) is correct and why the round17 additive
\(\sum_j1/d_j\) is only a weaker diagnostic. The proof of (2.9) uses the
universal inequality (2.7); it does not restrict the comparison law at the
hole coordinates. Restricting the law (as in the P12 single-coordinate
presentation) gives the same bound but is not necessary.

### 2.4 The auxiliary-\(q\) closure is valid only with an all-\(Q\) census

For a root \(E\) and a four-point set \(Q\subseteq R_E\), choose
\[
q\in R_E\setminus Q.
\tag{2.10}
\]
This exists because \(|R_E|\ge113\). The strict all-15 repaired census says
that for **every** \(q\in R_E\) and every four-point set
\(Q'\subseteq R_E\setminus\{q\}\), and for **every** allocation
\(a\in\{(a_0,a_1,a_2):a_i\ge0,\ \sum a_i=4\}\), there is a table at some
\(P\subseteq Q'\) which is:
- allocation-free robust, or
- allocation-\(a\) robust in the old S6d inequality, or
- for \(E=E_0=\texttt{1111222244454647}\), \(Q'=Q_0=\{040,041,042,043\}\),
  \(a=(1,3,0)\), robust in the refined stage-4 inequality (using the
  actual \(b,c\)).

The tables used by the strict **robust** census are \(q\)-independent:
robust tables have \(\operatorname{gap}>\frac D9M\), and the refined tables
have \(\operatorname{gap}^{\rm ref}>\frac D9M\). Thus the auxiliary \(q\)
is only a device to invoke the combinatorial closure; the table selected for
\(Q\) does not depend on \(q\). The chosen table at \(P\subseteq Q\) has
\(\operatorname{gap}>\frac D9M\), hence by (2.9) it contradicts the
\(P_T\) witness. The fact that the auxiliary \(q\) may not be the actual
slab projection point, and may not even lie in \(U_T\), is irrelevant.

This is the step the round23 audit's §2.4 proposed and the step that can be
made rigorous—**provided** the closure is the strict all-15 repaired census,
not the original any-allocation census. The use of the census here is
independent of the P12 saturation lemma: the finite closure is a statement
about tables and \((E,Q)\); the all-slab proof supplies its own filling and
hole penalty and never invokes SAT-T.

### 2.5 The refined stage-4 inequality transfers to general \(T\)

The repair package introduces the following strengthening. For stage
\(j=4,T=\varnothing\) the coefficient ray is \((0,1,0)\) with scale
\(4D/9\). The S6d center \(v=(x,y,z)\) is drawn independently from the four
padded \(x4,y4,z4\) patterns. If their count vectors are \(a=(a_0,a_1,a_2)\),
\(b=(b_0,\dots,b_6)\), \(c=(c_0,\dots,c_8)\), each summing to four, then
\[
\frac{4D}{9}\,\mathbb E_\nu[S_{0,1,0}(v)]
 = \frac{4D}{9}\cdot\frac1{64}
   \sum_{i,j,k}a_i b_j c_k S_{0,1,0}(i,j,k)
 = \frac D9\cdot\frac1{16}
   \sum_{j,k}b_jc_k\sum_i a_i S_{0,1,0}(i,j,k).
\tag{2.11}
\]
Here \(S_{0,1,0}=E_v\) is the accepted S6d score for the ray
\((0,1,0)\). The right side is at most the old allocation-specific bound
\[
\frac D9\max_{y,z}\sum_i a_iS_{0,1,0}(i,y,z).\tag{2.12}
\]
Indeed the old bound takes the maximum over the 16 \((y,z)\) pairs, while
(2.11) is their \(b_jc_k/16\)-weighted average.

This argument is independent of \(T\):
- The lists \(x4,y4,z4\) are directions \(\{x,4\},\{y,4\},\{z,4\}\). They
  exist for every \(T\), have at most four boxes by 4-admissibility, and may
  be padded to length four (repetitions allowed). Padding only increases the
  upper bound.
- The count vectors \(a,b,c\) of the padded lists are therefore available
  for every \(T\). For \(x4\) possibly fewer than four boxes, choose any
  padding; \(a\) is one of the 15 compositions. For \(y4,z4\), \(b,c\) are
  arbitrary compositions of four; the 20 refined tables cover all
  \(210\cdot495\) pairs.
- The hole enters only through the deficit (2.7)–(2.9), not through the
  stage-4 law. Thus the refined inequality holds with the same hole penalty
  (2.9), using the refined gap on the left.

For \(a\ne(1,3,0)\) the old robust allocation-specific or allocation-free
tables are used; their bounds are valid for every \(b,c\). The refined
tables are needed only for the \(a=(1,3,0)\) branch at \(E_0,Q_0\). The
refined tables' minimum refined robust margin is \(3\,115\,204\,563\,550\);
their *old* allocation-\((1,3,0)\) margins are all negative (maximum
\(-75\,663\,673\,851\,965\)), confirming that the refinement is essential
and not cosmetic. In the refined case, transport from \(E_0\) to an actual
root in its symmetry orbit uses the same block-preserving permutations as
the accepted P12 census; these fix the \(x\)-coordinate, so the allocation
\(a\) is preserved, while the \(b,c\) counts are permuted, which the
20-table coverage absorbs. For all other roots the old robust tables
already cover all allocations.

**Lemma (transfer).** If the strict all-15 repaired census has zero missing
and the twenty refined tables satisfy the refined inequality (2.11), then
for every \(T\), every filled \(E,Q\), and every actual padded allocation
\(a\) there is a table \(P\subseteq Q\) with
\[
\operatorname{gap}^{\rm appropriate}(w,P)>\frac D9\max_G w.
\]
The "appropriate" gap is the old S6d gap for allocation-free / old
allocation rows, and the refined gap for the \((E_0,Q_0,(1,3,0))\) row.

---

## 3. The exact allocation gap in the literal 1302-table version

### 3.1 What the old verifier does

The original `research/rstar7_p12_exclusion/verify_p12.py` closes a
depth-four point set \(Q\) if **some** allocation \(a\) has a robust table:
\[
\text{code}(E,Q,a)\in\text{robust\_codes}
\quad\text{for at least one }a.
\tag{3.1}
\]
The accepted `artifacts/slice_n12/check.py` requires **all fifteen**
allocations at depth four. The S6d reduction fixes the four \(x4\) patterns
and therefore their count vector \(a=(a_0,a_1,a_2)\); the allocation is not
a free padding choice in P12. Hence (3.1) is not a valid closure of the
actual family.

The strict all-15 audit of the original 1302 robust tables gives
\[
\{\text{empty}:50743,\ \text{singletons}:1965,\ \text{closed}:809,\
  \text{missing\_alloc}:109\}.
\tag{3.2}
\]
The 109 missing \((E,q)\) are all at
\[
E_0=\texttt{1111222244454647},\qquad
Q_0=\{040,041,042,043\},
\tag{3.3}
\]
with a subset of the five bad allocations
\[
(0,0,4),\ (0,3,1),\ (0,4,0),\ (1,3,0),\ (2,2,0).
\tag{3.4}
\]
The four supplementary robust tables close four of the five bad
allocations; the unique remaining bad allocation is \((1,3,0)\). Running the
repaired census with the four supplements but with the refined oracle
disabled still gives 109 missing branches, all with the single bad
allocation \((1,3,0)\). The repair report's exact rational
dual certificate for the old first-stage bound says no nonnegative weight
in that old class can close \((1,3,0)\) at \(q=(0,4,8)\); the maximum
normalized margin is
\[
-\frac{12066890485461691854130775}{9223372036854813407}
=-1\,308\,294.887948\ldots<0.
\tag{3.5}
\]
This is a strong indication that another ordinary table in the old class
cannot close the branch. Our exact check of the 20 refined tables shows all
their old allocation-\((1,3,0)\) margins are negative; the old 1302+4 set
does not close \((1,3,0)\).

The repaired strict census adds 20 refined tables (allocation \((1,3,0)\),
all \(b,c\)) and returns zero missing in both the per-\(q\) and robust
policies. Only the robust run is used for the all-slab proof; the per-\(q\)
run is listed for comparison. The finite verification outputs:
\[
\begin{aligned}
&\text{baseline strict all-15 per-}q: &&\text{missing}=106,\\
&\text{refined strict all-15 per-}q: &&\text{missing}=0,\\
&\text{refined strict all-15 robust}: &&\text{missing}=0.
\end{aligned}
\tag{3.6}
\]

### 3.2 The counter-scenario to the 1302-table-only argument

Consider a hypothetical \(P_T\) witness whose filled lists are
\[
E=E_0,\qquad Q=Q_0,\qquad
a_{\text{actual}}=(1,3,0),
\tag{3.7}
\]
with any admissible \(b,c\). The any-allocation 1302-table census would
"close" \(Q_0\) using a table for a different allocation, say
\((4,0,0)\). That table is not valid for the actual first-stage counts
\((1,3,0)\). The strict all-15 audit finds no robust 1302-table for
\((1,3,0)\) at \(Q_0\). Thus the 1302-table-only repair does not exclude
this scenario. The refined tables do: for every \(b,c\), one of the 20
refined tables has refined gap \(>\frac D9M\), hence by (2.9) it excludes
the scenario.

This is the exact gap in the literal §2.4 statement. It is not a gap in the
filling/auxiliary-\(q\) mechanism; it is a gap in the finite closure input.

---

## 4. Complete proof sketch

**Theorem (all-slab, conditional).** Assume the accepted S6b/S6d theorems
and the strict all-15 repaired \(S12/P(12,4)\) census (including the
refined stage-4 inequality of §2.5). Then for every \(T\subseteq[12]\),
\(|T|=4\), and every \(a\), there is no singleton-free 4-admissible family
covering \(Q_{12}\setminus Z_T(a)\).

**Proof.** Suppose \(A\) is such a witness.

1. Apply the S6b pair-shape reduction. Fill \(xy,xz\) to four patterns. If
   the resulting pair shape is not `11112222`, one of the 1351 robust S6b
   cut-node tables \(w\) satisfies
   \[
   \operatorname{gap}_5(w)>\frac{5D}{9}\max_Gw,
   \]
   while (2.1) and (2.4) give
   \[
   \operatorname{gap}_5(w)
   \le\frac{5D}{p_T}\sum_{u\in U_T}w(u)
   \le\frac{5D}{9}\max_Gw,
   \]
   contradiction. Hence the pair shape is `11112222`.

2. Fill \(yz\) to four lines \(E\), delete redundant \(xyz\) points, and
   fill \(xyz\) to four points \(Q\subseteq R_E\). Pad \(x4,y4,z4\) to four
   entries; let \(a,b,c\) be the resulting count vectors. The filled family
   still covers \(Q_{12}\setminus Z_T(a)\).

3. Choose \(q\in R_E\setminus Q\) (possible since \(|R_E|\ge113\)). By the
   strict all-15 repaired census for \((E,q)\), and the all-\(Q\) implication
   of §2.4, there is \(P\subseteq Q\) and a table \(w\) supported on
   \(R_E\setminus P\) such that:
   - in the allocation-free or old allocation-\(a\) case,
     \(\operatorname{gap}(w,P)>\frac D9M\);
   - if \(E=E_0\), \(Q=Q_0\), \(a=(1,3,0)\), then for the actual \(b,c\) one
     of the 20 refined tables has
     \(\operatorname{gap}^{\rm ref}(w,P)>\frac D9M\).

4. By the S6d coverage-deficit inequality (2.9) with the appropriate gap,
   \[
   \frac D9M<\operatorname{gap}(w,P)
   \le\frac{D}{p_T}\sum_{u\in U_T}w(u)
   \le\frac{D}{p_T}s_TM
   \le\frac D9M,
   \]
   where the last inequality is \(9s_T\le p_T\). Contradiction.

Hence no \(P_T\) witness exists for any of the 495 \(T\). \(\square\)

The exact integer checks for \(9s_T\le p_T\) are:

| \(k=|T_{\rm pre}|\) | number | worst \(T\) | \(s_T\) | \(p_T\) | \(9s_T\le p_T\) |
|---:|---:|---|---:|---:|---|
| 0 | 126 | \(\{4,5,7,11\}\) | 189 | 14157 | strict |
| 1 | 252 | \(\{1,4,5,11\}\) | 63 | 1089 | strict |
| 2 | 108 | \(\{1,2,4,5\}\) | 9 | 99 | strict |
| 3 | 9 | \(\{1,2,3,4\}\) | 1 | 9 | equality |

Equality occurs only at \(T=\{1,2,3,4\}\), where the robust margins are
strict: S6b \(295\,413\,125>0\) and S6d \(442\,950\,401\,340>0\).
For \(k<3\), the inequality is strict. For the minimal \(k=2\) target
\(T=\{1,2,4,5\}\), the S6b product coefficient is
\(5D/99=1\,266\,890\,625\) and the round23 1351-node check has minimum
margin \(7\,752\,886\,775\); the S6d coefficient is \(D/99=253\,378\,125\)
per unit of weight. These are the same round23 target numbers, now
dominated by the uniform \(9s_T\le p_T\) inequality.

**Corollary (conditional).** If \(A\) is a 4-admissible family on \(Q_{12}\)
with hole set \(H\neq\varnothing\), then \(|C(H)|\le3\), where
\(C(H)\) is the set of coordinates on which all points of \(H\) agree
(provided the all-slab theorem is accepted). The round23 corollary 4.1 can
therefore be reinstated with the same condition. This audit does not
address \(h=2\) case (B), \(h\ge3\), general \(Q_{13}\), or
\(r_\infty^*(7)\).

---

## 5. Exact gaps, and what is and is not open

### 5.1 Gaps if one uses only the original 1302 robust tables

1. **Allocation closure (fatal for the literal 1302-only version).** The
   old any-allocation closure (3.1) is not the S6d quantifier. Strict
   all-15 on the 1302 robust tables leaves 109 branches, all at \(E_0,Q_0\),
   each with five non-robust allocations. The four supplementary rows close
   four of the five; allocation \((1,3,0)\) remains open. The 1550-record
   per-\(q\) baseline has 106 missing branches. The missing lemma is:

   > At \(E_0,Q_0\), allocation \((1,3,0)\), every admissible \(y4,z4\)
   > count pair \((b,c)\), and every hole position in \(R(E_0)\), there is
   > a q-robust S6d table under the refined stage-4 inequality.

   The 20 refined tables supply exactly this lemma. The old first-stage
   bound cannot supply it in the old weight class at least at
   \(q=(0,4,8)\), by the repair-report dual certificate (3.5); our exact
   check also shows all 20 refined tables have negative old
   allocation-\((1,3,0)\) margins.

2. **Single-\(q\) penalty (presentation gap in round23).** The round23
   formula (2.6), \(\operatorname{gap}\le(D/p_T)w(q)\), is false for
   \(k<3\) as stated; the correct necessary inequality is the sum (2.9).
   With (2.9), the numerical domination is valid. This is repairable and
   does not need new tables.

3. **SAT-T inference (invalid in the original argument).** The original
   round23 argument inferred four saturated \(yz,xyz\) patterns avoiding
   the hole from SAT-T. SAT-T only applies to \(R\subseteq T\), so for
   \(k<3\) this is unjustified. The repair replaces it by filling and the
   coverage-deficit inequality; no SAT-T is needed.

### 5.2 Gaps if the refined stage-4 inequality is not accepted

The transfer lemma of §2.5 is a proof, not a new finite search. It uses
only the stage-4 comparison law of the accepted S6d proof and the fact
that the \(x4,y4,z4\) lists can be padded to four for any \(T\). If the
lead declines to add this lemma to the S6d statement, then the
\((1,3,0)\) branch is not closed for general \(T\) and the all-slab
theorem remains conditional. No other gap was found.

### 5.3 What remains open after the all-slab theorem

Even with the all-slab theorem, the following remain open in the
checkpoint programme:

- \(h=2\) non-slab case (B), \(c\le3\) (299 possible common-coordinate
  sets);
- \(h\ge3\) non-slab tight PATCH configurations;
- general \(Q_{13}\) 4-covers;
- the main bracket \(4\le r_\infty^*(7)\le5\), \(r_\infty^*(7)\) `[open]`.

The all-slab theorem would restore the round23 corollary \(|C(H)|\le3\)
and the exclusion of \(h=2,c\ge4\), conditional on the repaired census.
It does not prove \(r_\infty^*(7)=5\) and does not address the official
Erdős–Selfridge / Erdős #7 problem.

---

## 6. Evidence labels justified by this round

- **`[proved]` (conditional on the accepted S6b/S6d and the strict
  repaired \(S12\) census):**
  - the coverage-deficit inequalities (2.1) and (2.9) for all
    \(T\), without saturation of \(yz,xyz\);
  - the auxiliary-\(q\) all-\(Q\) reduction (given the strict all-15
    census);
  - the refined stage-4 transfer lemma (2.11)–(2.12);
  - the all-slab theorem for all 495 \(T\), and the corollary
    \(|C(H)|\le3\) if the lead wishes to reinstate it.

- **`[verified]` (exact integer checks, reproducible):**
  - \(9s_T\le p_T\) for all 495 \(T\), equality only at
    \(T=\{1,2,3,4\}\);
  - 1351 S6b nodes: minimum \(\operatorname{gap}_5-(5D/9)M=295\,413\,125\);
  - 1302 S6d robust tables: minimum \(\operatorname{gap}-(D/9)M=442\,950\,401\,340\);
  - four supplementary robust tables: minimum
    \(\operatorname{gap}-(D/9)M=10\,600\,729\,853\,870\);
  - 20 refined tables: minimum refined margin \(3\,115\,204\,563\,550\);
    coverage of all 103,950 \((b,c)\) pairs; all 20 have negative old
    allocation-\((1,3,0)\) margins (maximum \(-75\,663\,673\,851\,965\));
  - strict all-15 repaired census: missing \(=0\) (per-\(q\) and robust);
  - strict all-15 1302-robust-only diagnostic: missing \(=109\);
  - robust 1302+4 with the refined oracle disabled: 109 missing branches,
    all with the single bad allocation \((1,3,0)\).

- **`[open]`:** \(h=2\) case (B), \(h\ge3\) non-slab, general \(Q_{13}\),
  \(r_\infty^*(7)\); official Erdős–Selfridge / Erdős #7 is unrelated.

- **`[computer-assisted]`:** no new solver infeasibility is used. The
  finite strict census is a finite enumeration with exact integer
  margins, labeled `[verified]`; the refined weights were discovered by LP
  (`[numerical]`) but only the integer tables are used in the proof.

**Labels that should not be used without the repaired census:**
- "all 495 \(P_T(12,4)\) impossible" based only on the 1302 robust
  any-allocation census: not justified.
- "the round23 theorem 3.1 as written is proved": not justified; the
  repaired version needs the strict all-15 census and the refined stage-4
  inequality.
- "\(h=2,c\ge4\) excluded" and "\(|C(H)|\le3\)" without the same condition:
  not justified.

---

## 7. Reproduction

All commands run from the repository root.

```sh
python3 .work/p0a_round2_allslab_theory/check_allslab_round2.py
python3 research/rstar7_p12_exclusion_repair/verify_refined_tables.py
python3 research/rstar7_p12_exclusion_repair/verify_census.py
python3 .work/round23_k2audit/strict_allocation_census.py   # diagnostic
```

The first command (one to two minutes) verifies the 495 inequality, the S6b/S6d
robust margins, the four supplementary tables, the 20 refined tables
(including the negative old margins), the strict repaired census (zero
missing), and the strict 1302-only diagnostic (109 missing). Its saved
output is [`check_allslab_round2.out`](check_allslab_round2.out).

Dependencies: Python 3.11+, NumPy (via `artifacts/slice_n12/check.py`),
the tracked P12 data, the scratch `.work/p12_struct/` S6b package, and the
repaired `research/rstar7_p12_exclusion_repair/` package.

---

## 8. Summary of the answer to the lead's three questions

1. **Valid without \(T\supseteq\{1,2,3\}\):** the product slab bound, the
   S6b 326-shape reduction with robust tables, the coverage-deficit
   inequalities (2.1)/(2.9), the filling of \(yz,xyz\), and the
   auxiliary-\(q\) step **provided** one has a strict all-\(Q\) census.
   **Fail without \(T\supseteq\{1,2,3\}\):** SAT-T, the single-point
   penalty \(w(q)\), and the claim that the 1302-table any-allocation
   closure can be used unchanged.

2. **The repair does yield valid necessary inequalities for \(k<3\)**
   once the hole is treated as the coverage deficit over the full
   projection \(U_T\) (sum (2.1)/(2.9)), the \(yz,xyz\) lists are filled,
   and the S6d geometry is applied without saturation. The S6d inequality
   does not need the omitted directions to be saturated; only the filled
   lists and the coverage deficit are used. Tables positive at an
   auxiliary \(q\notin Q\) are \(q\)-independent (robust or refined-robust)
   and dominate the full penalty by \(9s_T\le p_T\).

3. **Remaining gap:** only the allocation closure. The original 1302
   robust-table census is any-allocation; strict all-15 leaves 109
   branches, all at \(E_0,Q_0\), with five non-robust allocations. The four
   supplementary rows close four of the five; allocation \((1,3,0)\) remains
   open. (The 1550-record per-\(q\) baseline has 106 missing branches.) The
   strict all-15 repaired census (four supplementary robust tables + twenty
   refined stage-4 tables) closes it to 0 missing. If that repaired census and the refined
   stage-4 inequality are accepted, the repair is a proof for all 495
   \(T\); if not, the all-slab theorem remains conditional on that exact
   missing lemma and is not proved by the 1302-table census alone.

## 9. Next steps

1. **Lead decision.** Decide whether the strict all-15 repaired
   \(S12/P(12,4)\) census (four supplementary robust rows + twenty refined
   stage-4 tables) and the refined stage-4 transfer lemma are accepted as
   the new S12 input. If yes, the all-slab theorem can be recorded as
   `[proved]` conditional on the accepted S6b/S6d and the repaired census;
   the original 1302-table-only argument remains withdrawn.

2. **Documentation.** Add the coverage-deficit inequality (2.9), the
   auxiliary-\(q\) all-\(Q\) reduction, and the refined stage-4 transfer
   (2.11)–(2.12) to the S6b/S6d interface document. Replace the round23
   single-point formula (2.6) and the SAT-T inference for \(k<3\) by the
   sum formula and the filling argument. Keep the strict all-15 allocation
   quantifier explicit.

3. **Labels.** If the decision is positive, restore the all-slab
   exclusion for all 495 \(T\) and the corollary \(|C(H)|\le3\) /
   \(h=2,c\ge4\) exclusion under the same conditional label. Do not
   restore the old 1302-table-only proof or claim the main
   \(r_\infty^*(7)\) value.

4. **Remaining programme.** Continue with \(h=2\) case (B) (\(c\le3\)),
   \(h\ge3\) non-slab configurations, and general \(Q_{13}\) 4-covers.
   Run `python3 scripts/verify_core.py` before and after any tracked-file
   change.
