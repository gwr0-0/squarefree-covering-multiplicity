# Independent clean-room audit of the P0-B codimension-three exclusions

*Archived audit, 2026-12-30. The original clean-room audit was performed in
scratch; this copy is archived with its reproducible scripts in
`research/p7_allslab_threshold/`. The substantive verdict is unchanged.*

**Scope.** Squarefree box-cover checkpoint \(p_1=7,r=4,n=12\), specifically the
incremental codimension-three exclusions of P0-B round 2 and round 3. This is not
the official Erdős–Selfridge / Erdős #7 problem, and nothing here settles it.

## Verdict

**PASS WITH CORRECTIONS.**

All claims 1–4 of the audit request are mathematically valid conditional on the
accepted S6b/S6d inputs, the strict all-15 repaired S12 census (robust policy,
including the 20 refined tables), and — for five specific \(k=1\) triples — the
1,243 S14 re-optimized S6b tables in `research/p7_structural_round3/s6b_rows.json`.
I independently recomputed the census, the S6b exact-sum closures, the S6d
support bound, and the S6d plane thresholds. The results are:

- \(9s_T\le p_T\): all 495 four-sets, exactly 106/220 three-sets, none of sizes
  0–2, all sets of size at least 4. The 106 three-sets avoid coordinate 1 and
  have \(k\le1\).
- All 10 tail-only bad three-sets are excluded. The exact-sum S6b closure
  at \(p_T=1089\) closes all 325 non-`11112222` pair roots (in fact base+new
  tables suffice; S14 is not needed). The S6d branch closes from the independent
  support bound \(|R(E,P)|\le121\) and \(9\cdot121=1089\le p_T\).
- Exactly the reported 33 of the 76 \(k=1\) bad three-sets close. The remaining
  43 are open under this test. The independent S6b closure reproduces the exact
  33-list. The S6d plane thresholds reproduce
  \(330.936880\ldots,131.186908\ldots,101.538450\ldots\), i.e. integer thresholds
  \(331,132,102\). 38 of the 76 pass S6d; the five S6b-fail/S6d-pass triples are
  exactly \((2,4,6),(2,4,8),(2,4,12),(2,5,7),(2,7,11)\).
- Combined: \(106+10+33=149\) of 220 excluded; 71 remain, namely 43 with \(k=1\),
  all 27 with \(k=2\), and \(\{1,2,3\}\) with \(k=3\). Every remaining triple
  meets \(\{1,2,3\}\).
- The arguments do **not** use the retracted all-220 fill choice, do not freely
  replace a saturated \(yz\) or \(xyz\) list, and do not use SAT-T. They use only
  additive filling (plus removal of duplicates and of \(xyz\) boxes already
  covered by the pair/\(yz\) lists, which does not change the union), the all-\(Q\)
  strict census, and a \(q\)-independent table margin.

The corrections are wording/quantifier corrections and dependency disclosures;
none changes the 149/71 conclusion.

### Corrections and precision fixes

1. **Equality case for \(9s_T\le p_T\).** Among the 495 four-sets, equality
   holds only at \(T=\{1,2,3,4\}\), as stated in the all-slab report. Among all
   subsets satisfying the extension statement, equality also holds at
   \[
   T=\{3,4,9\},\qquad s_T=21,\quad p_T=189,\quad 9s_T=189=p_T.
   \]
   Thus a sentence claiming “for \(k<3\), the inequality is strict” is correct
   only when restricted to four-sets; it is false for the three-set
   \(\{3,4,9\}\). The proof is unaffected: the final comparison still uses
   \(\le\), and the S6b/S6d certificate margins used in the contradiction are
   strict (\(>\)).

2. **Quantifier in the S6d refined-table threshold check.** The report's
   threshold computation evaluated each refined table's stored gap at that
   table's **own** \((B,C)\)-pair and then took the maximum over tables. The
   refined gap depends on the actual \((b,c)\). The correct branch statement is:
   *for every actual \((b,c)\), some \(q\)-robust refined table satisfies the
   required plane inequality*. I recomputed the full per-\((b,c)\) minimax over
   all \(103{,}950\) pairs using the exact refined gap
   \[
   \operatorname{gap}^{\rm ref}_t(b,c)=\mathrm{base}_t-\frac{D}{9}\frac{X_t(b,c)}{16}.
   \]
   The refined-only thresholds are
   \[
   301.241626095\ldots,\qquad 114.154585618\ldots,\qquad 84.776019486\ldots
   \]
   for coordinates \(1,2,3\), all below the old-robust-table maxima
   \[
   330.936880255\ldots,\qquad 131.186907908\ldots,\qquad 101.538449619\ldots.
   \]
   Hence the combined thresholds \(331,132,102\) and the 33/38 conclusions stand.
   The sentence “every robust/refined S6d table satisfies” should be replaced by
   the per-\((b,c)\) existence statement above.

3. **S14 dependency of five \(k=1\) triples.** The 33-list is conditional on the
   1,243 S14 re-optimized S6b tables. Using only the base `weights.txt` and
   `data/new_certs.txt` closes 28 triples; adding the S14 rows closes
   the full 33. The five triples that require S14 are
   \[
   (1,6,10),\ (1,8,10),\ (1,10,12),\ (3,4,7),\ (3,5,11).
   \]
   The report already lists S14 among its accepted inputs, and I verified all
   1,243 rows against the accepted S6b score/gap implementation; the dependency
   is recorded here so that the claim is exact if S14 is ever withdrawn.

4. **Minor counting wording.** The 20 refined tables are not 20 additional
   S6d table codes; they are additional rows used by the refined oracle at
   `E0:Q0`, allocation \((1,3,0)\). The support bound and the threshold
   computations still cover them. The baseline is 1,554 records over 1,364
   codes (1,550 tracked records plus four supplementary rows).

## 1. Census and transfer argument

Independent script: `audit_census.py` (output `audit_census.out`). It enumerates
all \(2^{12}=4096\) subsets and computes \(s_T,p_T\) from
\[
q=(3,7,9,13,15,19,25,27,33,37,39,43),\qquad
d=(9,11,15,13,15,21,25,11,15).
\]

Verified counts:

| size \(c\) | total | \(9s_T\le p_T\) | not satisfying |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 |
| 1 | 12 | 0 | 12 |
| 2 | 66 | 0 | 66 |
| 3 | 220 | **106** | **114** |
| 4 | 495 | **495** | 0 |
| 5–12 | 2048 | all | 0 |

For \(c=3\), the \(k=|T\cap\{1,2,3\}|\) split is
\[
\begin{array}{c|cccc}
k&0&1&2&3\\ \hline
\text{total}&84&108&27&1\\
\text{good}&74&32&0&0\\
\text{bad}&10&76&27&1.
\end{array}
\]
The script also verifies that the 106 good three-sets avoid coordinate 1, have
at most one prefix coordinate, match the saved round-2 good/bad lists exactly,
and satisfy the reported ratio facts (max good ratio \(1/9\) uniquely at
\(\{3,4,9\}\); min bad ratio \(9/77\) at \(\{2,5,9\}\) and \(\{2,9,11\}\);
max bad ratio \(1\) at \(\{1,2,3\}\) and \(\{1,2,4\}\); 55 of the 114 bad
three-sets contain coordinate 1).

**Transfer argument.** The all-slab proof's T-dependent ingredients are exactly
\(U_T\) (size \(s_T\)), the tail event \(Y_{T_{\rm tail}}=a\) with product bound
\(1/p_T\), and the final inequality \(9s_T\le p_T\). The S6b 326-shape reduction,
the additive filling, the S6d score/geometry, the strict census, and the refined
stage-4 transfer are independent of \(T\). Thus the four-set proof transfers
verbatim to every nonempty \(T\) satisfying \(9s_T\le p_T\).

For \(|T|\ge4\), the exclusion also follows from the accepted four-set
all-slab theorem by monotonicity: pick any four-subset \(T_0\subseteq T\), and
note that a family covering \(Q_{12}\setminus Z_T(a)\) would cover the larger
complement \(Q_{12}\setminus Z_{T_0}(a|_{T_0})\). Thus the new content of the
threshold extension is exactly the 106 three-sets. This monotonicity argument
also avoids needing the product-bound lemma beyond \(|T_{\rm tail}|\le3\),
which is already within the accepted all-slab range.

## 2. The ten \(k=0\) tail-only bad three-sets

Independent scripts: `audit_s6b_k0.py`, `audit_k0_s6d.py`,
`audit_s6b_crosscheck.py`, `audit_s6b_source_modes.py`.

The ten bad tail-only triples (all \(k=0\), hence \(U_T=G\), \(s_T=189\),
\(p_T\ge1089\)) are
\[
\{4,5,6\},\{4,5,7\},\{4,5,8\},\{4,5,11\},\{4,5,12\},
\{4,6,11\},\{4,7,11\},\{4,8,11\},\{4,11,12\},\{5,7,11\}.
\]
The minimum is \(p_T=1089\) at \(T=\{4,5,11\}\); the others are 1287, 1485, or
1573.

**S6b closure at \(p_T=1089\).** Using the 326-shape enumeration, all 325 roots
other than `11112222` close by the exact-sum recursion
\[
\operatorname{gap}_5(w)\,p_T>5D\sum_{u\in G}w(u).
\]
The independent check reports 325/325 roots closed. The S6b tree/gap code was
cross-checked against the accepted `artifacts/joint_prefix/check.py` on all
1,243 base tables, 354 new-certificate tables, and 1,243 S14 tables
(2,840 tables, 0 mismatches; the 1,380-node base tree also matches exactly).
Source dependence: base+new tables alone close all 325 roots; base alone leaves
37 root failures, and S14 is not needed for \(k=0\). Monotonicity in \(p_T\)
then gives closure for the other nine triples.

**S6d closure via the support bound.** Over all 458 S6d roots,
\[
\max_E |\mathrm{free}(E)|=121
\]
(independent check of `audit_k0_s6d.py`; all four \(yz\) lines contribute at
least one free point, and \(189-64-4=121\)). Every table's actual weight support
is contained in \(R(E,P)\subseteq\mathrm{free}(E)\), so
\[
\sum_{u\in U_T}w(u)\le |R(E,P)|\max_Gw\le121\max_Gw.
\]
For each of the ten triples \(p_T\ge1089=9\cdot121\). The strict census in the
robust policy supplies a table with gap \(>\frac D9\max w\) (or a refined table
with the corresponding refined gap) at every branch. Therefore
\[
\operatorname{gap}(w,P)\le\frac D{p_T}\sum_{u\in U_T}w(u)
\le\frac D{p_T}121\max w\le\frac D9\max w,
\]
contradicting the strict margin. The equality \(9\cdot121=1089\) at
\(T=\{4,5,11\}\) is harmless because the table gap is strict.

## 3. The 33 \(k=1\) bad three-sets

Independent scripts: `audit_s6b_k1.py`, `audit_s6d_thresholds.py` (and the
cross-check/source-mode scripts above).

**S6b exact-sum closure.** For a \(k=1\) triple with prefix coordinate \(i\),
the plane is \(U_T=\{u\in G:u_i=a_i\}\). The exact-sum condition at a node is
\[
\operatorname{gap}_5(w)\,p_T>5D\sum_{u\in U_T}w(u).
\]
The independent recursion over all 325 non-`11112222` roots and all plane values
closes exactly 33 of the 76 bad \(k=1\) triples. The closed list is the reported
list:
\[
\begin{aligned}
&(1,6,10),(1,8,10),(1,9,10),(1,10,12),\\
&(2,4,9),(2,4,10),(2,5,6),(2,5,8),(2,5,9),(2,5,12),\\
&(2,6,7),(2,6,8),(2,6,11),(2,6,12),(2,7,8),(2,7,12),\\
&(2,8,11),(2,8,12),(2,9,11),(2,11,12),\\
&(3,4,6),(3,4,7),(3,4,8),(3,4,12),(3,5,6),(3,5,7),(3,5,8),\\
&(3,5,11),(3,5,12),(3,6,11),(3,7,11),(3,8,11),(3,11,12).
\end{aligned}
\]
The remaining 43 are the reported complement:
\[
\begin{gathered}
(1,4,5),(1,4,6),(1,4,7),(1,4,8),(1,4,9),(1,4,10),(1,4,11),(1,4,12),\\
(1,5,6),(1,5,7),(1,5,8),(1,5,9),(1,5,10),(1,5,11),(1,5,12),\\
(1,6,7),(1,6,8),(1,6,9),(1,6,11),(1,6,12),\\
(1,7,8),(1,7,9),(1,7,10),(1,7,11),(1,7,12),\\
(1,8,9),(1,8,11),(1,8,12),(1,9,11),(1,9,12),(1,10,11),(1,11,12),\\
(2,4,5),(2,4,6),(2,4,7),(2,4,8),(2,4,11),(2,4,12),(2,5,7),(2,5,11),(2,7,11),\\
(3,4,5),(3,4,11).
\end{gathered}
\]

Source dependence: base+new alone closes 28 triples; adding the S14 rows closes
the full 33. The five triples needing S14 are listed in the corrections above.
The S6b source-mode check also confirms that the S14 rows change no \(k=0\)
closure.

**S6d plane thresholds.** For old robust tables, independently recomputed
\[
\tau_1=\max_{w,v}\frac{D\sum_{U_{1,v}}w}{\operatorname{gap}(w)},
\quad
\tau_2=\max_{w,v}\frac{D\sum_{U_{2,v}}w}{\operatorname{gap}(w)},
\quad
\tau_3=\max_{w,v}\frac{D\sum_{U_{3,v}}w}{\operatorname{gap}(w)}.
\]
The exact values are
\[
\frac{426108394837125}{1287582074591}\approx330.936880,\quad
\frac{409010621394375}{3117770118361}\approx131.186908,\quad
\frac{104982817314375}{1033921807042}\approx101.538450,
\]
so the integer \(p_T\) thresholds are \(331,132,102\). The refined-only
per-\((b,c)\) thresholds computed with the correct quantifier are
\(301.241626,114.154586,84.776019\), below the old-table thresholds; the
combined thresholds remain \(331,132,102\).

Applying these thresholds to the 76 bad \(k=1\) triples gives 38 S6d-passing
triples. The 33 S6b-closed triples all pass. The five additional S6d-passing
triples, which fail the S6b exact-sum test, are exactly
\[
(2,4,6),\ (2,4,8),\ (2,4,12),\ (2,5,7),\ (2,7,11).
\]
This reproduces the report's statement about the five S6b-branch-only
obstructions.

## 4. Combined result

The full partition of the 220 three-sets is:

| \(k=|T\cap\{1,2,3\}|\) | total | round-2 good | new excluded | remaining |
|---:|---:|---:|---:|---:|
| 0 | 84 | 74 | 10 | 0 |
| 1 | 108 | 32 | 33 | **43** |
| 2 | 27 | 0 | 0 | **27** |
| 3 | 1 | 0 | 0 | **1** |
| total | 220 | 106 | 43 | **71** |

Thus 149/220 are excluded and 71 remain. Every remaining triple meets
\(\{1,2,3\}\); the \(k=2\) remaining set is all 27 triples with two prefix
coordinates and one tail coordinate, and the \(k=3\) remaining set is
\(\{1,2,3\}\). This was checked against `bad_triple_status.json` and against a
direct enumeration.

## 5. Fill legality and non-reliance on the retracted argument

The retraction recorded in `RETRACTIONS.md` §25 correctly
identifies that the earlier all-220 argument treated \(E\) and \(Q\) as
optimizable fills. The arguments audited here do not.

- **\(xy,xz\) filling.** Add patterns until four distinct patterns exist;
  duplicates are removed because they do not change the union. If a direction is
  already full, it is not replaced. The S6b 326-shape tree branches over all
  additive fills and all resulting pair shapes.
- **\(yz\) filling.** Fill additively to four distinct lines \(E\). If the actual
  list already has four lines, \(E\) is fixed and the tree/support argument
  handles that fixed \(E\). The S6b closure checks every branch of the additive
  fill, including depth-four nodes.
- **\(xyz\) filling.** Only \(xyz\) boxes whose pattern is already covered by the
  pair lists or the \(yz\) lines are removed; such a box's covered set is
  contained in the union of the already-present boxes, so removing it does not
  uncover any point. Duplicates are removed for the same reason. Then distinct
  points of \(R_E\) are added until four remain. If the actual list already has
  four non-redundant points, \(Q\) is fixed and the strict census quantifies
  over **every** four-point \(Q\subseteq R_E\).
- **\(x4,y4,z4\) padding.** Padding to four entries is an upper-bound device; it
  does not replace a list. The strict census covers all 15 allocations \(a\)
  and the 20 refined tables cover all \(210\cdot495=103{,}950\) pairs \((b,c)\);
  the minimum coverage is 2 and the refined q-robust margins are positive
  (minimum \(3{,}115{,}204{,}563{,}550\)).
- **Auxiliary \(q\).** One chooses \(q\in R_E\setminus Q\), possible because
  \(|R_E|\ge113\). The auxiliary \(q\) is not required to be the hole, the slab
  projection point, or in \(U_T\). The table used has a \(q\)-independent robust
  or refined-robust margin, so the slab penalty is dominated regardless of
  \(q\). This is only an invocation of the all-\(Q\) census, not a fill choice.
- **No SAT-T.** The arguments use the additive filling and the coverage-deficit
  sum inequalities, not SAT-T or any assertion that \(yz,xyz\) contain four
  patterns avoiding the slab.

The S6d support bound \(|R|\le121\) and the S6b/S6d plane sums are independent
of the chosen fills; they depend only on the fixed \(E,Q\) and the target
plane/grid. Therefore no step reintroduces the retracted choice of \(E,Q\).

## 6. Exact dependencies

| Claim | Pure finite/logical component | Accepted input(s) needed |
|---|---|---|
| \(9s_T\le p_T\) census | enumeration of 4096 subsets | none |
| 106 three-set threshold exclusions | transfer of the all-slab proof and monotonicity | accepted S6b/S6d theorems; coverage-deficit inequalities; strict all-15 repaired census (robust policy) including 20 refined tables |
| 10 \(k=0\) S6b closures | S6b tree/gap + exact-sum recursion at \(p_T=1089\) | S6b table data (`weights.txt`, `new_certs.txt`); S14 not needed |
| 10 \(k=0\) S6d closures | \(|R|\le121\), \(9\cdot121\le p_T\) | strict repaired census (robust policy) and refined tables for the exceptional \(E_0,Q_0,(1,3,0)\) branch; accepted S6d inequality |
| 33 \(k=1\) S6b closures | exact-sum recursion over planes | S6b tables including S14 for the five listed triples |
| 33 \(k=1\) S6d branch | exact plane thresholds \(331,132,102\); refined-only thresholds \(301.24,114.15,84.78\) | accepted S6d tables; strict repaired census and refined tables for the exceptional branch |
| 149/71 partition | set arithmetic from the above | follows from the above |

The S6d threshold arithmetic uses the accepted S6d score/gap functional from
`artifacts/slice_n12/check.py` (the accepted S6d theorem), but the table
loading, robust filtering, support counting, refined coverage, and threshold
quantifier are implemented independently here. The S6b tree, expansion, and
`gap5` were implemented independently and cross-checked against
`artifacts/joint_prefix/check.py`; all 2,840 tables agreed.

The \(k=0\) and \(k=1\) exclusions do not use the all-slab threshold conclusion
for other \(T\); they use the same coverage-deficit inequalities and exact-sum
form of the S6b/S6d bounds. The 106 round-2 exclusions additionally use the
general-\(T\) all-slab transfer and its final \(9s_T\le p_T\) inequality.

## 7. Reproduction and file inventory

From the repository root:

```sh
bash research/p7_allslab_threshold/run_audit.sh
```

Files in this archived audit (scripts and data are at the package root):

| file | content |
|---|---|
| `AUDIT.md` | this report |
| `audit_census.py`, `evidence/audit_census.out` | all-subset \(9s_T\le p_T\) census, lists, equality, ratio facts |
| `audit_s6b_crosscheck.py`, `evidence/audit_s6b_crosscheck.out` | independent S6b tree/gap cross-check (1,380 nodes, 2,840 tables) |
| `audit_s6b_k0.py`, `evidence/audit_s6b_k0.out` | exact-sum S6b closure at \(p_T=1089\), 325/325 roots |
| `audit_k0_s6d.py`, `evidence/audit_k0_s6d.out` | S6d root/support bound, max \(121\), \(k=0\) list |
| `audit_s6d_thresholds.py`, `evidence/audit_s6d_thresholds.out`, `evidence/s6d_threshold_results.json` | old and refined S6d plane thresholds, coverage, 38 S6d-passing \(k=1\) triples |
| `audit_s6b_k1.py`, `evidence/audit_s6b_k1.out`, `evidence/s6b_k1_results.json` | 33/76 S6b closure, 43 open, five S6d-pass/S6b-fail triples |
| `audit_s6b_source_modes.py`, `evidence/audit_s6b_source_modes.out` | dependence on base, new, and S14 tables |
| `s6b_lib.py` | independent S6b shapes/tree/gap implementation |
| `run_audit.sh` | consolidated reproduction (logs written to `.work/p7_allslab_threshold_audit/`) |

**Repository hygiene.** The original audit wrote only scratch files; during
archival, the proof, audit, scripts, and small data inputs were copied into
this package. The audit does not modify the accepted S6b/S6d checkers or
the repaired S12 census.

## Appendix: lists

**106 good three-sets** (excluded by the round-2 threshold):
\[
\begin{gathered}
(2,5,10),(2,6,9),(2,6,10),(2,7,9),(2,7,10),(2,8,9),(2,8,10),(2,9,10),\\
(2,9,12),(2,10,11),(2,10,12),(3,4,9),(3,4,10),(3,5,9),(3,5,10),\\
(3,6,7),(3,6,8),(3,6,9),(3,6,10),(3,6,12),(3,7,8),(3,7,9),(3,7,10),\\
(3,7,12),(3,8,9),(3,8,10),(3,8,12),(3,9,10),(3,9,11),(3,9,12),\\
(3,10,11),(3,10,12),(4,5,9),(4,5,10),(4,6,7),(4,6,8),(4,6,9),\\
(4,6,10),(4,6,12),(4,7,8),(4,7,9),(4,7,10),(4,7,12),(4,8,9),\\
(4,8,10),(4,8,12),(4,9,10),(4,9,11),(4,9,12),(4,10,11),(4,10,12),\\
(5,6,7),(5,6,8),(5,6,9),(5,6,10),(5,6,11),(5,6,12),(5,7,8),\\
(5,7,9),(5,7,10),(5,7,12),(5,8,9),(5,8,10),(5,8,11),(5,8,12),\\
(5,9,10),(5,9,11),(5,9,12),(5,10,11),(5,10,12),(5,11,12),\\
(6,7,8),(6,7,9),(6,7,10),(6,7,11),(6,7,12),(6,8,9),(6,8,10),\\
(6,8,11),(6,8,12),(6,9,10),(6,9,11),(6,9,12),(6,10,11),(6,10,12),\\
(6,11,12),(7,8,9),(7,8,10),(7,8,11),(7,8,12),(7,9,10),(7,9,11),\\
(7,9,12),(7,10,11),(7,10,12),(7,11,12),(8,9,10),(8,9,11),(8,9,12),\\
(8,10,11),(8,10,12),(8,11,12),(9,10,11),(9,10,12),(9,11,12),\\
(10,11,12).
\end{gathered}
\]

**10 \(k=0\) bad three-sets:** listed in §2.

**33 \(k=1\) excluded three-sets:** listed in §3.

**43 \(k=1\) remaining three-sets:** listed in §3.

**27 \(k=2\) remaining three-sets:** all \(\{i,j,k\}\) with
\(\{i,j\}\subset\{1,2,3\}\) and \(k\in\{4,\ldots,12\}\).

**1 \(k=3\) remaining three-set:** \(\{1,2,3\}\).
