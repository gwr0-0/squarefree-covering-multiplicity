# Report: finite upper bounds at \(p=13\) and \(p=17\)

**Date:** 2026-12-30. **Scope:** squarefree box-cover checkpoint. This is
not the official Erdős–Selfridge / Erdős #7 problem. The main question
\(r^*_\infty(7)\in\{4,5\}\) is unchanged.

## 1. Summary

We record the following claims, all independent of any solver-status
claim:

* `[verified]` \(r^*_\infty(13)\le10\), from a 42-box, 4-dimensional cover
  of the free box \(q=(3,7,9,13)\) with \(r=10\).
* `[proved]` \(r_{13}^*(3)=11\). The upper side is a 19-box cover with
  \(r=11\) on \(q=(2,6,8)\); the lower side is an elementary counting
  obstruction at \(r=10\).
* `[verified]` \(r^*_\infty(17)\le13\), from a 52-box, 3-dimensional cover
  of the free box \(q=(4,6,10)\) with \(r=13\).
* `[proved]` \(r_{17}^*(3)=13\). The upper side is the same witness; the
  lower side is the exact capacity inequality \(288/385<1\) at \(r=12\).

The accepted lower bounds \(r^*_\infty(13)\ge6\) and
\(r^*_\infty(17)\ge7\) come from the staircase records
\((r=5,p_0=13)\) and \((r=6,p_0=17)\) in [STATUS S8](../../STATUS.md#s8).
Hence
\[
6\le r^*_\infty(13)\le10,\qquad
7\le r^*_\infty(17)\le13.
\]

The covers were found by CP-SAT searches in scratch, but the witness files
are independently checked by [verify.py](verify.py) using exact enumeration
of every point. Solver `INFEASIBLE` and `UNKNOWN` statuses are recorded in
Section 5 as search boundaries only.

## 2. \(p=13\)

### 2.1 The \(n=4,r=10\) cover

The free axes are
\[
q=(13-10,17-10,19-10,23-10)=(3,7,9,13),
\]
with \(2{,}457\) points.  The witness
[data/p13_n4_r10.json](data/p13_n4_r10.json) has 42 boxes in five
directions; with coordinates numbered from 1, its direction counts are
\[
\{1,2\}:10,\quad \{1,3\}:10,\quad \{1,4\}:10,\quad
\{2,4\}:9,\quad \{1,2,4\}:3.
\]
Exact enumeration gives
\[
\text{free box: }N=2457,\ \text{holes}=0,\ \max=3.
\]
Adding the ten singleton boxes per coordinate outside the free box gives a
full \(B_4(13)\) family of 82 boxes; all \(96{,}577\) points are covered,
with maximum multiplicity 4 and at most 10 boxes per direction.  In
particular \(r_{13}^*(4)\le10\) and therefore
\(r^*_\infty(13)\le10\).

### 2.2 The exact value \(r_{13}^*(3)=11\)

For \(n=3,r=11\), the free box is \(q=(2,6,8)\), with 96 points.  The
witness [data/p13_n3_r11.json](data/p13_n3_r11.json) has 19 boxes: 11 in
direction \(\{1,2\}\) and 8 in direction \(\{1,3\}\).  It reports
\[
\text{free box: }N=96,\ \text{holes}=0,\ \max=2,
\]
and extends, after adding the singleton boxes, to all 4,199 points of
\(B_3(13)\) with no hole.  Thus \(r_{13}^*(3)\le11\).

For \(r=10\), write \(a_x\) for the number of distinct \(\{1,2\}\)-patterns
with first coordinate \(x\), and \(b_x\) for the number of distinct
\(\{1,3\}\)-patterns with first coordinate \(x\).  Then
\[
0\le a_x\le7,\quad 0\le b_x\le9,\quad
\sum_x a_x\le10,\quad \sum_x b_x\le10.
\]
After the \(\{1,2\}\)- and \(\{1,3\}\)-boxes, layer \(x\) has
\((7-a_x)(9-b_x)\) uncovered cells.  A \(\{2,3\}\)-box meets each layer in
at most one cell, so at most ten such boxes remove at most ten cells from
each layer.  The \(\{1,2,3\}\)-boxes cover at most ten cells in total.
Consequently the number of uncovered points is at least
\[
\sum_{x=0}^{2}\max\bigl(0,(7-a_x)(9-b_x)-10\bigr).
\]
The exhaustive integer check in [verify.py](verify.py) gives minimum 11
(attained, for example, by \(a=(0,4,6)\), \(b=(8,2,0)\)).  Eleven points
cannot be covered by at most ten \(\{1,2,3\}\)-boxes.  Thus no
10-admissible (or smaller) cover exists at \(n=3\), so
\(r_{13}^*(3)=11\).

## 3. \(p=17\)

### 3.1 The \(n=3,r=13\) cover

The free axes are
\[
q=(17-13,19-13,23-13)=(4,6,10),
\]
with 240 points.  The witness [data/p17_n3_r13.json](data/p17_n3_r13.json)
has 52 boxes, with 13 boxes in each of the four non-singleton directions
\(\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}\).  Exact enumeration gives
\[
\text{free box: }N=240,\ \text{holes}=0,\ \max=2.
\]
After adding the singleton boxes outside the free box, it covers all
\(7{,}429\) points of \(B_3(17)\) with no hole and maximum multiplicity 3.
Hence \(r_{17}^*(3)\le13\) and \(r^*_\infty(17)\le13\).

### 3.2 The exact value \(r_{17}^*(3)=13\)

At \(n=3,r=12\), \(q=(5,7,11)\) and the union-bound capacity is
\[
12\left(\frac1{5\cdot7}+\frac1{5\cdot11}
+\frac1{7\cdot11}+\frac1{5\cdot7\cdot11}\right)
=\frac{288}{385}<1.
\]
For smaller \(r\), \(r\) decreases and every \(q_i\) increases, so this
capacity only decreases.  Therefore no \(r\le12\) cover exists at \(n=3\).
Together with the witness, \(r_{17}^*(3)=13\).

## 4. Reproduction and files

From the repository root:

```sh
python3 -B research/rstar13_rstar17_finite/verify.py
```

The verifier uses only the standard library and checks:

* both free-box and full-box enumerations for the three witnesses;
* the \(r=10,n=3\) integer obstruction;
* the exact capacity \(288/385<1\) at \(r=12,n=3\).

Witness SHA-256 values:

* `data/p13_n3_r11.json`: `76ea4ef50834e272959b60547698da9c5add970259fb53a4e672f7d2c7f11a4d`
* `data/p13_n4_r10.json`: `5ba9aa161aad02c2f0d0aeb689df1e3ac2195d5e2f37e0cdc30edc1f81cac4b6`
* `data/p17_n3_r13.json`: `70389f1a43ad5414beb13832ff25fe2302749105f670a27af2c4cf4d05ce81da`

## 5. Search boundaries (not used in the claimed bounds)

These are scratch exploration results, not certificates for the claims
above:

* CP-SAT with all non-singleton directions found
  \(p=13,n=4,r=10\) rapidly and returned `INFEASIBLE` for
  \(p=13,n=4,r=9\) (about 0.7 s).  The latter would imply
  \(r_{13}^*(4)=10\), but it is solver-status evidence only and is not
  recorded as a proved claim here.
* For \(p=13,n=5,r=9\), the full CP-SAT model was `UNKNOWN` after 150 s.
* For \(p=17,n=4\), CP-SAT returned `INFEASIBLE` for \(r=11\) (2.3 s);
  \(r=12\) was `UNKNOWN` after 120 s and after 600 s.  Pair-only and
  pair/triple-only restriction runs at \(r=12\) were also `UNKNOWN` after
  60 s.  Hence no numerical upper bound below 13 follows from these runs.
* An \(H\)-grid probe of the staircase family for
  \((r=6,p_0=13)\) found no total below 1 (best tested total about 2.523
  at \(H=17.5\), N=3000, Kmax=60); a similar probe for
  \((r=7,p_0=17)\) found best total about 2.252 at \(H=22\).  These probes
  neither improve the lower bounds nor prove that other schedules fail.

The scratch logs and search scripts remain under `.work/p13_probe/` and
`.work/p17_probe/` and are not part of this package.

## 6. Evidence labels

* Witnesses and finite enumerations: `[verified]`.
* The capacity inequalities and the integer obstruction: exact finite
  checks, `[verified]`; the resulting exact values use the elementary
  arguments above and are labelled `[proved]` for the finite statements.
* Solver `INFEASIBLE`/`UNKNOWN` and staircase probes: search boundaries,
  not `[proved]` claims.
