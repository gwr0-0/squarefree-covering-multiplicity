# Isolated-hole bounds and roof-selection boundaries at \(p=7,\ r=4\)

**Date:** 2026-12-29. **Scope:** squarefree box-cover checkpoint, \(p_1=7,r=4\). This is not the official Erdős–Selfridge / Erdős #7 problem.

\[
r_7^*(n)=5\ (5\le n\le12),\qquad
\boxed{4\le r^*_\infty(7)\le5},\qquad
r^*_\infty(7)\ \texttt{[open]}.
\]

This package collects quantitative hole bounds for singleton-free \(Q_{12}\)
four-admissible families and a complete-R6 toy roof pair that limits what
purely structural arguments can prove about the roof selection lemma
\(M1^{\mathrm{ext}}\). The repaired \(P(12,4)\) exclusion is archived
separately in [`research/rstar7_p12_exclusion_repair/`](../rstar7_p12_exclusion_repair/REPORT.md).

## 1. Isolated-hole lower bound

### 1.1 Tail-point loss

S6a/S6d compare a weight \(w\) on the prefix
\[
G=[3]\times[7]\times[9],\qquad |G|=189,
\]
against a random tail vector \(Y\) with
\[
\Pr(Y=y)\le \frac1D,\qquad
D=25{,}084{,}434{,}375.
\]
For a singleton-free 4-admissible family \(A\) on \(Q_{12}\) with hole set
\(H\), every hole at a fixed tail point \((u,y)\) reduces the S6d weighted
sum by at most
\[
D w(u)\Pr(Y=y)\le w(u)\le M,\qquad M=\max w.
\]
Consequently, for every table,
\[
\operatorname{gap}(w)\le |H|M,\qquad
\operatorname{gap}_5(w)\le 5|H|M.
\tag{1.1}
\]
The factor \(D/9\) used for \(P(12,4)\) is the probability of the whole
coordinate-4 cylinder, not the cost of a single isolated point.

### 1.2 S6b non-root shapes

For the filled S6b pair shapes other than `11112222`, the 1,243 tracked
integer `gap5` tables were re-optimized under \(w\ge0\), \(\max w\le1\).
Every table has an exact integer certificate; all 1,243 were re-expanded
with the tracked S6b checker. The minimum of
\(\operatorname{gap}_5/(5M)\) over the 1,380-node adaptive union accounting
is
\[
\frac{\operatorname{gap}_5}{5M}
=\frac{4{,}368{,}656{,}020}{9}
=485{,}406{,}224.444\ldots
\quad\text{at root }\texttt{11112244}.
\]
Hence, on every non-root pair shape, (1.1) implies
\[
|H|>485{,}406{,}224,\qquad\text{so}\qquad |H|\ge485{,}406{,}225.
\tag{1.2}
\]
The optimized integer weights and node aggregation are replayed by
`verify_isoholes.py`.

### 1.3 Root shape `11112222`

For the root shape, the repaired P12 S6d closure is available from the
companion repair package. For each of the fifteen \(x4\)-allocations it
supplies a q-robust table with
\(\operatorname{gap}/M>D/9=2{,}787{,}159{,}375\): the fourteen old
allocations use their original robust rows, and allocation \((1,3,0)\)
uses one of the refined tables whose refined margin is positive. Since
\(D/9>485{,}406{,}225\), (1.1) gives the same lower bound at the root:
\[
|H|\ge485{,}406{,}225.
\tag{1.3}
\]

Combining (1.2) and (1.3):

\[
\boxed{\ |H|\ge485{,}406{,}225\ }
\tag{1.4}
\]
for every **singleton-free** four-admissible family on \(Q_{12}\).

**Scope warning.** The statement allowing singleton directions is false:
\(q_1=3\), and the three singleton boxes \(x_1=0,1,2\) cover all of
\(Q_{12}\), giving \(H=\varnothing\). The bound (1.4) is for
singleton-free families (or \(B_{12}(7)\) families after deleting the
standard singleton residues and free-box normalisation).

**Method limit.** For a single point-hole weight test,
\[
\operatorname{gap}(w)\le (D-H)W\le (D-H)|G|M
\]
with \(H=599{,}983{,}000\). Thus the point-hole union-bound class has
absolute cap
\[
(D-H)|G|=4{,}627{,}561{,}309{,}875=0.3109\,h^*,
\]
where
\[
h^*=0.015377636\,|Q_{12}|=14{,}883{,}055{,}198{,}920.4\ldots
\]
is the compressed reload threshold. Our lower bound is still below
\(h^*\). Label moments, second moments and same-fibre unions were checked:
the 49-label first and second moments give only *upper* bounds
(\(h\le1.1472\times10^{14}\) and \(h\le4.4429\times10^{13}\)); they do not
improve (1.4), and label/support structure alone does not close the gap to
\(h^*\).

## 2. Full-R6 toy roof pair with M1 failure

The following counterexample lives on the toy alphabet
\[
Q_5=(5,5,5,5,5),\qquad
x=(0,0,0,0,0),\quad y=(1,1,1,0,0),\quad c=|C(\{x,y\})|=2.
\]
It is not an actual-\(q\) roof; it shows that the abstract roof conditions
do not suffice for M1.

- `fullR6A_q5_c2.json` is a 4-admissible family \(A\) on \(Q_5\) with 26
  directions, four boxes per direction (104 boxes). Its hole set is
  exactly \(\{x,y\}\) (verified by enumerating all 3,125 points), and all
  104 \(A\)-boxes have an \(A\)-private point.
- `toy_roof_final_c2.json` supplies a top-box/label roof (86 top boxes,
  49 labels). It satisfies the label rigidity, TLD, support closure,
  per-direction capacity, and (TI) with equality \(98=98\).
- Every one of the 190 boxes (104 A-boxes + 86 top boxes) has an
  F-private point, so the full R6 condition holds.
- Nonetheless M1 is impossible. For a projection direction \(T\), let
  \(E_T(S)\) be the set of A-boxes in direction \(T\) whose entire
  A-private region lies in \(U(S)=\bigcup_{g\in S}g\). Any M1 selection
  that keeps A and adds top boxes \(S\) would have to delete at least
  \(|S_T|\) A-boxes in direction \(T\), and every deleted box must belong
  to \(E_T(S)\). The verifier enumerates all \(2^{18}\) top-direction
  subsets (260,993 cover \(H\)) and confirms
  \((\mathrm{PG}_0)\): for every subset \(S\) of top projection directions
  that covers \(H\), some selected direction \(T\) has
  \(E_T(S)=\varnothing\). This contradicts the deletion requirement and
  implies that no M1 replacement exists. (`pg_fullr6.py`; exact subset
  enumeration.)
- In this toy, 13 of the 104 A-box private regions are contained in a
  single high-arity G-box, and 21 private regions have size one. Thus
  "private points escape G" is not a valid general argument.

The consequence is a boundary, not a counterexample on actual \(Q_{12}\):
full R6 + label rigidity + TLD + support closure + all-direction
saturation + (TI) do not imply M1. A proof of actual \(M1^{\mathrm{ext}}\)
must use the actual \(q=(3,7,9,13,\ldots)\) arithmetic. The actual
\(M1^{\mathrm{ext}}\), E1/E2 and \(r^*_\infty(7)\) remain `[open]`.

## 3. Status of the \(h=2\) cases and four-coordinate prefixes

The bound (1.4) immediately excludes all \(h\le485{,}406{,}224\), in
particular all \(h=2\) roof configurations discussed in earlier scratch
work. Those \(h=2\) cases are now empty, regardless of \(c\le3\) or
\(c\ge4\).

As a separate exploratory boundary, moving the first tail coordinate
(coord4) into an explicit four-coordinate prefix was tried. Natural
translation gives only \(D_4= D/9\), cap \(0.4574h^*\); systematic search
over residual shapes and tail schedules found a best fixed-shape integer
certificate
\[
\frac{\operatorname{gap}}{cM}=0.683894519\,h^*
\]
(still \(<h^*\)). These are search/numerical boundaries only and are not
part of the theorem above; the natural four-coordinate variant cannot
reach \(h^*\), and the full shape search remains open.

## 4. Reproduction

From the repository root:

```sh
python3 research/p7_structural_round3/verify_isoholes.py
python3 research/p7_structural_round3/verify_fullr6_toy.py
python3 research/p7_structural_round3/pg_fullr6.py
python3 research/rstar7_p12_exclusion_repair/verify_refined_tables.py
python3 research/rstar7_p12_exclusion_repair/verify_census.py
```

Expected final lines include:

```text
PASS S6b integer certificates; new lower bound 485406225
PASS full-R6 toy structure, TLD, F-private and TI checks
PASS full-R6 toy PG0 certificate: no H-covering S is patchable
```

`verify_isoholes.py` checks the 1,243 optimized S6b integer certificates and
the 1,380-node union accounting. The S6d root contribution uses the
companion repair package; the four supplementary and 20 refined tables are
verified there.

## 5. Files and evidence labels

- `verify_isoholes.py`, `s6b_rows.json`: exact optimized S6b certificates and
  node aggregation; `[verified]`. The assignment/optimization discovery was
  `[numerical]`; only the integer certificates are used here.
- `verify_fullr6_toy.py`, `fullR6A_q5_c2.json`, `toy_roof_final_c2.json`:
  exact enumeration of the toy structure, R6, TLD and TI; `[verified]`.
- `pg_fullr6.py`: exhaustive 260,993-subset PG check; `[verified]`.
- Bound (1.4): `[proved]` conditional on accepted S6b/S6a, the repaired P12
  robust census, and the tail-point loss bound (1.1). The scope is
  singleton-free \(Q_{12}\) only. The main value remains `[open]`.
