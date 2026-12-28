# p7-obstruction-slice: high-arity directions, last-coordinate roofs, and fiber averages

> **Archive correction note (2026-12-28).** Any passage in this working report
> that treats \(G_1\) (“no general 4-admissible cover of \(Q_{12}\) with
> singleton directions allowed”) as open or uses it as a nonvacuous
> hypothesis is superseded. \(G_1\) is false because \(q_1=3\le4\): the three
> boxes of direction \(\{1\}\) cover \(Q_{12}\). The unconditional roof and
> fibre-average statements remain valid; see `../REPORT.md` §2 and the
> correction appended to `p7_roof_audit_REPORT.md`.

*Independent scratch subagent `p7-obstruction-slice`, 2026-12-28. All new files
are in `.work/p7_obstruction_slice/`. No Git-tracked file was modified, staged,
committed, or pushed. This is the squarefree box-cover checkpoint, not the
official Erdős–Selfridge / Erdős #7 problem.*

## 0. Bottom line

**No all-\(n\) exclusion of general 4-admissible covers and no 4-admissible cover
were proved.** The accepted status is unchanged:
\[
 r_7^*(n)=5\ (5\le n\le12),\qquad 4\le r^*_\infty(7)\le5,\qquad
 r^*_\infty(7)\ \text{[open]} .
\]

This note isolates a rigorous **last-coordinate roof reduction** for a minimal
counterexample. It is new relative to the reports read here and is stronger
than the previously recorded "at least one overloaded slice" at coordinate 13.
The main statements are:

1. **Last-coordinate roof theorem (`[proved]`, using S6d only as the 12-coordinate
   base and \(p_n>4n\)).** Let \(n\ge13\) be the least dimension admitting a
   4-admissible free-box cover of \(Q_n=\prod_{i=1}^n[q_i]\), \(q_i=p_i-4\).
   Let \(A\) be the boxes avoiding coordinate \(n\), with hole set \(H\neq\varnothing\).
   For every \(x\in H\), the projection of the boxes containing \(n\) whose
   direction has size at least three covers \(x\) with multiplicity at least
   \[
     d_n:=q_n-4(n-1)=p_n-4n\ge1.
   \]
   In particular, at least one used direction of size at least three contains
   \(n\). In a compressed minimal cover every nonempty proper subset of that
   direction has exactly four boxes; hence its pairs are saturated and a used
   triple containing \(n\) exists, though that triple need not itself have
   four boxes. At \(n=13\), \(d_{13}=1\): every hole of \(A_{13}\) is met by the
   projection of a high-arity box containing coordinate 13.
2. **Sufficient quantitative form (`[proved]`).** With \(G_n\) the projected
   high-arity family (a 4-admissible family on \(Q_{n-1}\) with directions of
   size at least two), every hole is covered at least \(d_n\) times, so
   \[
      d_n|H|\le \sum_{C\in G_n}|H\cap C|
        \le 4|Q_{n-1}|\left(\prod_{i=1}^{n-1}\left(1+\frac1{q_i}\right)-1
          -\sum_{i=1}^{n-1}\frac1{q_i}\right). \tag{R1}
   \]
   Thus the hole density is forced to zero at a rate \(\le
   \mathrm{Cap}_{n-1}/d_n\). At \(n=13\) the bound is the trivial
   \(\approx1.941|Q_{12}|\); at \(n=14\) it is already \(\approx0.6865|Q_{13}|\).
3. **Fiber-average atom inequality (`[proved]` conditional on the accepted SCAL
   input and its audit-repaired atom form).** For a singleton-free 4-admissible
   cover of \(Q_n\), any coordinate \(i\) and any admissible schedule \(c\) on the
   other coordinates,
   \[
     q_i\bigl(1-U^{(-i)}(c)\bigr)\ \le\
       4\left(\prod_{j\ne i}\left(1+\frac{c_j}{q_j}\right)-1\right), \tag{F}
   \]
   where \(U^{(-i)}(c)\) is the free-box SCAL expression on the
   \(n-1\) coordinates \(j\ne i\), with \(r=4\).
   This is the exact "full-field/half-field" charging statement for slicing at
   one coordinate: boxes avoiding \(i\) pay \(U\), boxes containing \(i\) pay
   linearly at rate \(4\), and the full-field value is \(q_i\).
   It is a constraint for one-coordinate slices only; it does not retain the
   positions used by S6d. It must not be confused with the withdrawn budget-only
   tests or with the separate averaged inequality (AVG) of
   `.work/s6d_sliceavg/`.
4. **Quantitative failure of (F) for the main target (`[verified]` exact at
   \(c=1\); `[numerical]` for the scalar infimum).** At \(n=13\), \(i=13\),
   \(c=1\), the right side gives the necessary lower bound
   \[
     U^{(-13)}(1)\ \ge\ 1-\frac4{49}\left(\prod_{i=1}^{12}(1+1/q_i)-1\right)
     =\frac{17583507509}{19948070961}=0.881464\ldots .
   \]
   The exact value at \(c=1\) is \(U^{(-13)}(1)=1.941113\ldots\), and the
   previously recorded numerical schedule minimum on \(q_{12}\) is
   \(m(q_{12})\approx1.105421\). Thus even the best known schedule leaves a
   margin of about \(0.224\) above the threshold; SCAL alone cannot yield the
   required contradiction. At \(c=1\) the thresholds for the other coordinates
   of \(Q_{13}\) are all smaller (they increase with \(q_i\)); schedules were
   not separately optimized per coordinate. This is a numerical statement, not
   a proof about all schedules.
5. **Calibration on the known \(p=5,r=3,n=8\) cover (`[verified]`).** The
   exact witness satisfies the roof theorem with \(d_8=26-3\cdot7=5\): its
   \(A_8\)-hole set has \(2112\) points, and the roof multiplicity at holes is
   at least \(15\) (at least \(6\) distinct roof directions). Two natural
   strengthenings **fail** on this genuine cover:
   * the roof alone does not cover \(Q_7\);
   * \(A_8\) together with the projections of all pair boxes at coordinate 8
     already covers \(Q_7\) (zero holes);
   * multiplicity at holes is not always as large as \(q_8=26\) (minimum is
     15).
   Therefore any proof must use both the pair-box deficit and genuine
   \(p=7,r=4\) arithmetic; pure "roof covers \(H\)" wording cannot be upgraded
   to a full cover.
6. **Follow-up roof-aware finite audit (Section 5A, conditional on the
   \(n=12\) prefix ansatz).** The structural roof-pair conditions are exactly
   equivalent to an 8-admissible singleton-free cover of \(Q_{12}\) after
   splitting directions. The fractional 8-cover with weight
   \(8/\prod_{i\in S}q_i\) is feasible, so marginal LP/Farkas obstructions
   cannot exclude the roof relaxation. The valid S6d tail-measure relaxation
   compared with the conservative roof-capacity bound
   \(4\Pi(S(w)+W)\) has **no violation on any of the 325 pure-\(yz\) S6d
   tables** (largest ratio \(0.0014004\)); even the stronger 49-layer form has
   largest ratio \(0.06862<1\). These are exact finite facts; the global
   weight LP (C7) was not optimized.

The precise all-\(n\) gap is a **two-family roof exclusion**: exclude pairs
\((A,G)\) of 4-admissible families on \(Q_{n-1}\) where \(G\) has directions of
size at least two and covers every hole of \(A\) at least \(d_n\) times (with
the compressed-cover pattern-avoidance when \(A\) is from a minimal cover).
Neither the hole-size lower bounds nor the SCAL/fiber comparison currently
contradict this configuration. This is the missing uniformly quantified lemma.

## 1. Setup and accepted inputs

The primes start \(p_1=7<p_2=11<\cdots\), and
\[
 q_i=p_i-4,\qquad Q_n=\prod_{i=1}^n[q_i].
\]
A direction is a nonempty subset \(S\subseteq[n]\); in the free box the family
is **singleton-free** (all directions have size at least two) and has at most
four boxes per direction. The free-box equivalence and S6d (no singleton-free
4-cover of \(Q_{12}\)) are accepted. We assume \(n\ge13\) is the **least**
dimension with a cover; S6d gives \(n\ge13\), and minimality gives that for
every coordinate \(i\), the subfamily avoiding \(i\) cannot cover its
residual box (after sorting that box dominates \(Q_{n-1}\)); for \(i=n\) at
\(n=13\) this is S6d, and for \(n\ge14\) it follows from minimality.

The accepted SCAL input is used in the audit-repaired form of
`.work/alln_slice_audit/` §4.2, which applies to an arbitrary singleton-free
4-admissible family \(A\) (not necessarily a cover). For any admissible
schedule \(c\), it produces a measure \(\mu_c\) on the tail and stage unions
\(E_j\) with conditional atom bounds \(c_j/q_j\) and
\[
 \mu_c(E_j)\le c_j\,\mathbb E\!\left[
   \left(\frac{4(2^{K_{j-1}}-1)}{q_j}-\left(1-\frac1{c_j}\right)\right)_+\right],
 \qquad
 U(c):=\sum_j c_j\,\mathbb E\!\left[
   \left(\frac{4(2^{K_{j-1}}-1)}{q_j}-\left(1-\frac1{c_j}\right)\right)_+\right],
\tag{1}
\]
with \(B_i\sim\mathrm{Bernoulli}(c_i/q_i)\) independent. Hence
\(\mu_c(\bigcup_jE_j)\le U(c)\). If \(A\) covers the tail box, the \(E_j\)
cover it and \(1\le U(c)\). We do **not** assert
\(\mathbb E_{\mu_c}[\sum_j\mathbf 1_{E_j}]\ge\) coverage or
\(\mathbb E_{\mu_c}[c_A]\le U(c)\) for a non-covering \(A\); that assertion was
the original gap in `.work/alln_atom/` and is not used below. The finite
evaluation in this report at \(c=1\) is exact; the minimum over schedules
quoted below is `[numerical]` and is not a theorem.

The prime inequality \(p_n>4n\) for all \(n\ge13\) is the verified input from
`.work/alln_struct/REPORT.md`. Consequently
\[
 d_n=p_n-4n\ge1\qquad(n\ge13). \tag{2}
\]

## 2. The last-coordinate roof theorem

**Theorem A (`[proved]`).** Let \(n\ge13\) be least with a 4-admissible
singleton-free cover \(\mathcal F\) of \(Q_n\). Let
\[
 A=\mathcal B\in\mathcal F:\ n\notin\operatorname{dir}B,\qquad
 H=Q_{n-1}\setminus\bigcup_{B\in A}B,
\]
so \(H\ne\varnothing\). Let
\[
 G=\{\,B\setminus\{n\}: B\in\mathcal F,\ n\in\operatorname{dir}B,\
       |\operatorname{dir}B|\ge3\,\}
\]
be the projected high-arity roof, with multiplicity counted as a multiset of
boxes on the \(n-1\) coordinates. Then:

1. \(G\) is 4-admissible and every direction of \(G\) has size at least two.
2. For every \(x\in H\),
   \[
     \#\{C\in G: x\in C\}\ \ge\ d_n=p_n-4n\ge1. \tag{3}
   \]
3. \(A\cup G\) is an 8-admissible cover of \(Q_{n-1}\).
4. In a compressed cover (minimum boxes, then minimum total direction size),
   for every direction \(R\) of \(G\), \(A\) has exactly four boxes of
   direction \(R\), and no \(G\)-pattern of direction \(R\) equals any of those
   four \(A\)-patterns (containment avoidance).
5. In particular, some box of \(\mathcal F\) containing \(n\) has direction
   size at least three. In a compressed cover, every nonempty proper subset
   of that direction has exactly four boxes; in particular its pairs are
   saturated and a used triple containing \(n\) exists.

*Proof.* Fix \(x\in H\). For each \(t\in[q_n]\), the point \((x,t)\) must be
covered by a box containing \(n\), because no box of \(A\) covers \(x\).
A box containing \(n\) fixes exactly one \(t\)-value.

The boxes containing \(n\) of direction size exactly two are the pair boxes
\(\{j,n\}\), \(j<n\). There are at most four per \(j\), hence at most
\(4(n-1)\) such boxes in total. Each can cover at most one value of \(t\) for
the fixed \(x\). Therefore at most \(4(n-1)\) values of \(t\) are covered by
pair boxes.

The remaining at least
\[
 q_n-4(n-1)=p_n-4-4n+4=p_n-4n
\]
values of \(t\) must be covered by boxes containing \(n\) of direction size at
least three. For each such box, the projection \(C=B\setminus\{n\}\) has
direction size at least two, contains \(x\), and fixes exactly one \(t\). Thus
at least \(d_n\) boxes of \(G\) contain \(x\). This proves (3). Part (1) is
immediate since directions \(S\ni n\) with \(|S|\ge3\) project to
\(S\setminus\{n\}\) of size at least two, and at most four boxes have a given
\(S\). Part (3) follows because \(A\) covers \(Q_{n-1}\setminus H\) and \(G\)
covers \(H\). Part (4) is the compression normal form and containment
avoidance from `.work/alln_struct/` and `.work/alln_compression/`. Part (5)
follows from (3) and the fact that a used direction of size at least three
contains all its three-element subsets as used saturated directions in the
compressed cover. \(\square\)

**Remarks.**
* At \(n=13\), \(q_{13}=49\) and \(4(n-1)=48\), so \(d_{13}=1\). The theorem
  says much more than S6e's "at least one of the 49 slices is overloaded": it
  locates a required rooftop at **every** hole of \(A_{13}\).
* The pair-box count is deliberately crude. Using the actual number of pair
  boxes matching \(x\) would give a sharper pointwise bound
  \(g(x)\ge q_n-r(x)\), where \(r(x)\) is the number of matching pair boxes;
  but \(r(x)\) is not known uniformly. The calibration below shows that the
  bound \(r(x)\le4(n-1)\) and the resulting \(d_n\) are not sharp in practice
  (minimum roof multiplicity \(15\) versus \(d_8=5\) in the verified \(p=5\)
  cover).
* The roof \(G\) is not an arbitrary fourth-budget family: its directions are
  used and saturated in \(A\). A pure capacity argument for \(G\), however,
  only sees 4-admissibility.

### 2.1 The hole-density consequence

Write \(M_{n-1}:=\max_{x\in Q_{n-1}}\#\{C\in G:x\in C\}\), and for
\(x\in H\) the bound (3) gives
\[
 d_n|H|\le\sum_{C\in G}|H\cap C|\le\sum_{C\in G}|C|
 =|Q_{n-1}|\,4\sum_{\substack{R\subseteq[n-1]\\|R|\ge2}}
   \prod_{i\in R}\frac1{q_i}.
\tag{4}
\]
The sum is
\(4\left(\prod_{i=1}^{n-1}(1+1/q_i)-1-\sum_{i=1}^{n-1}1/q_i\right)=:C_{n-1}^{\ge2}\).
Thus
\[
 \frac{|H|}{|Q_{n-1}|}\ \le\ \frac{C_{n-1}^{\ge2}}{d_n}. \tag{5}
\]
At \(n=13\), \(C_{12}^{\ge2}=28902818172092/14889810110175\approx1.941114\)
and \(d_{13}=1\), so (5) is trivial. At \(n=14\), \(C_{13}^{\ge2}=2.059649\ldots\)
and \(d_{14}=3\), so (5) says \(|H|/|Q_{13}|\le0.68655\ldots\). For large \(n\),
\(d_n\sim n\log n\) while \(C_{n-1}^{\ge2}=O((\log n)^4)\), so (5) forces the
hole density to zero. Since the only available all-\(n\) lower bounds are
nonemptiness (and exponentially tiny pair-hole density bounds), this does not
contradict a cover.

## 3. One-coordinate fiber average

The roof theorem is a pointwise reduction at holes. A different exact
consequence of SCAL is obtained by averaging coverage over an entire
coordinate slice. It matches the "full-field" accounting requested in the
task: boxes that become whole fibres (directions contained in the sliced set)
and half-field projections receive different weights.

**Theorem B (`[proved]` conditional on the accepted SCAL input and its
audit-repaired atom/sequential form).** Let \(\mathcal F\) be a singleton-free
4-admissible cover of \(Q_n\) (not necessarily minimal). Fix a coordinate
\(i\). For any schedule \(c=(c_j)_{j\ne i}\) with \(1\le c_j\le q_j\), let
\(U^{(-i)}(c)\) be the scalar expression (1) on the \(n-1\) tail coordinates
in increasing order, with \(r=4\). Then
\[
 q_i\bigl(1-U^{(-i)}(c)\bigr)
   \le\ 4\left(\prod_{j\ne i}\left(1+\frac{c_j}{q_j}\right)-1\right). \tag{6}
\]

*Proof.* Let \(A\) be the boxes avoiding \(i\), and let \(V\) be the multiset of
projections of boxes containing \(i\). For \(y\in Q_{\widehat i}\), let
\(\alpha(y)\) be the number of \(A\)-boxes containing \(y\), and \(\nu(y)\) the
number of \(V\)-boxes containing \(y\). Since every point \((y,t)\),
\(t\in[q_i]\), must be covered, if \(\alpha(y)=0\) then \(\nu(y)\ge q_i\);
hence
\[
 q_i\,\mathbf 1_{\alpha=0}(y)\le\nu(y). \tag{7}
\]
Apply the accepted SCAL construction to the family \(A\), obtaining
\(\mu_c\) and the stage unions \(E_j\). If \(\alpha(y)\ge1\), then \(y\) lies
in some \(A\)-box and hence in its stage union \(E_j\); thus
\(\{\alpha\ge1\}\subseteq\bigcup_jE_j\), and by (1)
\[
 \mu_c(\alpha\ge1)\le\mu_c\!\left(\bigcup_jE_j\right)\le U^{(-i)}(c),
\]
so \(\mu_c(\alpha=0)\ge1-U^{(-i)}(c)\). From (7),
\[
 q_i(1-U^{(-i)}(c))\le q_i\mu_c(\alpha=0)
   \le\mathbb E_{\mu_c}[\nu].
\]
Finally \(V\) is 4-admissible on the \(n-1\) tail coordinates (a direction \(R\)
there comes from the single original direction \(R\cup\{i\}\), so it has at most
four boxes), and the SCAL sequential law has one-coordinate conditional atom
bounds \(c_j/q_j\). The linear cylinder comparison (the same one used in
`.work/alln_atom/` §2 after its repair) gives
\[
 \mathbb E_{\mu_c}[\nu]
 \le 4\sum_{\varnothing\ne R\subseteq[n]\setminus\{i\}}
      \prod_{j\in R}\frac{c_j}{q_j}
 =4\left(\prod_{j\ne i}\left(1+\frac{c_j}{q_j}\right)-1\right).
\]
This proves (6). \(\square\)

**Scope: what (6) is and is not.** The left side is a *lower* requirement on
the scalar distortion of the avoiding subfamily; the right side charges each
box containing \(i\) only by its projected tail cylinder, at the fixed
coefficient \(4\). No position of the shared patterns is retained. In
particular (6) does **not** recover S6d's retained line/plane geometry, and the
factor \(q_i\) is not the \(49\)-slice factor of the S6d averaged certificate.
The exact averaged inequality \(W\le U_A+L_{\mathrm{tot}}/49\) of
`.work/s6d_sliceavg/` is a different statement (there \(1/49\) multiplies the
private charge on the weighted residual prefix). Both are valid; neither
subsumes the other.

### 3.1 Exact evaluation at \(n=13\)

For \(i=13\), the tail is \(q_1,\ldots,q_{12}\), and
\[
 \prod_{j=1}^{12}\left(1+\frac1{q_j}\right)-1
 =\frac{591140863}{407103489}=1.452065332\ldots .
\]
At \(c_j=1\) all \(j\), the exact SCAL value is
\[
 U^{(-13)}(1)=\frac{28902818172092}{14889810110175}
 =1.941113953\ldots,
\]
and (6) reads \(49(1-1.9411\ldots)\le5.808261\ldots\), which is true
(trivially, as the left side is negative). Rearranging (6) for a hypothetical
cover gives the necessary condition
\[
 U^{(-13)}(c)\ \ge\
 1-\frac4{49}\left(\prod_{j=1}^{12}\left(1+\frac{c_j}{q_j}\right)-1\right)
 \tag{8}
\]
for every schedule \(c\). For \(c=1\) the right side is
\[
 \frac{17583507509}{19948070961}=0.8814640545\ldots .
\]
The minimum over schedules on \(q_{12}\) is `[numerical]` about \(1.105421\),
so the best lower requirement (8) is comfortably satisfied by the scalar
relaxation. Indeed the numerical margin is about \(0.224\). Thus the
one-coordinate fiber inequality alone cannot exclude \(n=13\). Evaluating the
right side of (8) at \(c=1\) for all coordinates of \(Q_{13}\) gives the
increasing thresholds
\[
 -0.1688,\ 0.3204,\ 0.4436,\ 0.5928,\ 0.6411,\ 0.7101,\ 0.7751,\ 0.7907,\
 0.8268,\ 0.8447,\ 0.8524,\ 0.8656,\ 0.8815,
\]
so at \(c=1\) the largest coordinate gives the strongest of these
one-coordinate bounds. The schedules were not separately optimized for each
coordinate. At \(q_{12}\), \(q_{13}\) the recorded numerical minima
\(m(q_{12})\approx1.1054\), \(m(q_{13})\approx1.1536\) also lie above the
thresholds. These optimizer values are `[numerical]`, not lower bounds over
schedules.

## 4. Calibration on the known \(p=5,r=3,n=8\) cover

To make sure the roof reduction is not accidentally excluding a genuine cover,
we tested it exactly on `artifacts/lns8/best_family8.json`. It is a
3-admissible cover of the full \(B_8(5)\); on the free box
\(Q_8=\prod[p_i-3]\) with
\[
 q=(2,4,8,10,14,16,20,26),
\]
the 741 non-singleton boxes cover all \(74{,}547{,}200\) points. The scripts
decode the JSON directly and use NumPy for the \(7\)-dimensional box.

Results:

| quantity | value |
|---|---:|
| \(A_8\)-boxes avoiding coordinate 8 | 360 |
| high-arity boxes containing coordinate 8 | 360 |
| \(A_8\)-holes on \(Q_7\) | 2,112 of 2,867,200 |
| required roof multiplicity \(d_8=q_8-3\cdot7\) | 5 |
| minimum roof-box multiplicity over the holes | **15** |
| minimum number of distinct roof directions over the holes | 6 |
| roof alone covers all of \(Q_7\)? | **no** |
| \(A_8\) plus all pair-box projections covers \(Q_7\)? | **yes** (0 holes) |
| maximum of \(A_8\) coverage on \(Q_7\) | 6 |

(The detailed numbers are in the script output; the scripts print the minimum
over holes and the two cover tests.)

**What the calibration establishes.**

* The roof theorem's multiplicity inequality (3) holds with a margin
  (\(15\ge5\)); the theorem is not too strong for a genuine full-simplex cover.
* **Natural strengthening S1 fails:** \(G_8\) alone does not cover \(Q_7\).
  Hence the roof cannot be promoted to a "projected high-arity family covers
  the whole box" statement.
* **Natural strengthening S2 fails:** \(A_8\) together with the pair
  projections already covers \(Q_7\). Thus the existence of a hole of
  \(A_8\) is not automatic after adding pair projections; in the \(p=7,n=13\)
  case this exact statement is the open bridge question G1
  (`.work/alln_compression/`, `.work/s6e_n13/`). Any argument asserting a hole
  there without using \(r=4,p=7\) arithmetic would contradict this known
  smaller cover.
* **Natural strengthening S3 fails:** at some holes the roof multiplicity is
  \(15<q_8=26\), so one cannot replace \(d_n\) by \(q_n\) and ignore the pair
  boxes.
* The finite case check is `[verified]`; it is *not* a counterexample to the
  main conjecture, because \(r=3\ne4\), \(p=5\ne7\), and \(n=8<13\).

## 5. What the roof reduction does not settle, and next steps

### 5.1 The all-\(n\) gap

Theorem A reduces a minimal counterexample at \(n\) to a pair \((A,G)\) on
\(Q_{n-1}\) with:

* \(A\) 4-admissible singleton-free, with holes \(H\ne\varnothing\);
* \(G\) 4-admissible with all directions of size at least two;
* every \(x\in H\) lies in at least \(d_n\) boxes of \(G\);
* if \(A\) came from a compressed minimal cover, every \(G\)-direction is
  saturated in \(A\) and its patterns avoid the four \(A\)-patterns.

The main theorem would follow from a uniform exclusion of such pairs. The
following observations quantify why the obvious bounds do not exclude them.

1. **Pure capacity (R1) is too weak at the first dimensions and only forces
   density zero later.** At \(n=13\) it is vacuous (\(C_{12}^{\ge2}>1\)); at
   \(n=14\) it gives the nontrivial density bound \(0.6865\), but a single
   hole (density \(\approx1/|Q_{13}|\)) is consistent. Any proof using (R1)
   must supply a positive lower bound on \(|H|/|Q_{n-1}|\) at least of order
   \(\mathrm{Cap}_{n-1}/d_n\). The existing S6d quantitative bound
   (\(|H_{13}|\ge663{,}803{,}636\) as recorded in `.work/b13_bridge/`) is
   far too small: \(663{,}803{,}636/|Q_{12}|\approx6.86\times10^{-7}\), many
   orders below \(0.6865\). No such lower bound for \(n-1>12\) is known.
2. **One-coordinate fiber average (F) is satisfied comfortably at the numerical
   optimum.** As recorded in §3, the threshold is \(0.881464\), while the
   numerical minimum is \(1.105421\). Since the threshold is \(<1\) and the
   scalar infimum is above 1 at the first relevant sizes, a SCAL-only proof
   with this one-coordinate average cannot close the question.
3. **The retained-position averaged certificate is a different, finite
   object.** `.work/s6d_sliceavg/` proves (AVG) and shows all 994 old tables
   fail; its remaining target is a new weight table. The roof theorem is
   compatible with that target: a future certificate can weight the holes
   \(H\) using Theorem A's multiplicity \(d_n\), but doing so must retain the
   positions of the roof patterns and the saturation of the \(G\)-directions
   in \(A\). A capacity-only use of \(d_n\) is exactly what (R1) shows is
   insufficient.

### 5.2 A conditional stronger statement at \(n=13\)

Let G1 denote the open finite statement:

> **(G1)** No general 4-admissible family on \(Q_{12}\) (singleton directions
> allowed) covers \(Q_{12}\).

This is precisely the missing bridge hypothesis identified in
`.work/alln_compression/` and `.work/s6e_n13/`. If G1 holds, then for any
hypothetical cover at \(n=13\), the family \(A_{13}\) together with the
projections of all pair boxes \(\{j,13\}\) is a general 4-admissible family on
\(Q_{12}\); hence it has a hole \(x\). At this \(x\), no pair box at coordinate
13 matches, so all \(49\) values of coordinate \(13\) must be covered by
high-arity boxes, and the roof multiplicity at \(x\) is at least
\[
 q_{13}=49,\qquad\text{indeed at least }49\text{ distinct high boxes.}
\]
This is much stronger than Theorem A's \(d_{13}=1\). The \(p=5,r=3,n=8\)
calibration shows the analogous assertion for \(p=5\) is false (there
\(A_8\) plus pair projections covers \(Q_7\)). Thus G1 is genuinely a
quantitative \(p=7,r=4\) input, not a formal consequence of the setup. If a
future proof establishes G1, it should be combined with the \(49\)-fold roof
multiplicity at some hole, not merely with nonemptiness of \(H\).

### 5.3 Concrete executable next targets

1. **Roof-aware finite certificate at \(n=13\) (highest priority).**
   Add to the S6d weighted-prefix LP a second family \(G\) on \(Q_{12}\)
   satisfying Theorem A's conditions. For each prefix direction \(R\) used by
   \(G\), \(G\) has at most four boxes; in a compressed cover its patterns are
   disjoint from the four \(A_R\)-patterns. On the residual weighted geometry,
   require \(G\) to cover every hole of \(A\) at least once (\(d_{13}=1\)), and
   test whether the S6d weight tables can be extended to rule this out. The
   finite rational LP for this two-family problem is a strict strengthening of
   the old 994-table test; its infeasibility would prove \(n=13\) under the
   S6b reduction. Conversely, a feasible rational point would give a rigorous
   lower-bound obstruction to the roof route.
2. **Carry the roof multiplicity \(d_n\) through the averaged S6d inequality.**
   In `.work/s6d_sliceavg/`, (AVG) charges the private families at \(1/49\)
   times a linear bound and uses no hole multiplicity. Replacing the linear
   private charge by the sharper pointwise hypothesis
   "\(G\) covers \(H\) at least \(d_n\) times" may add a term
   \(d_n\sum_{x\in H}w(x)\) to the left side. The remaining task is to bound
   \(\sum_{x\in H}w(x)\) below by an S6d weight expression (the S6d tables
   provide exactly a positive lower bound on hole weight for every prefix
   shape). This is the natural way to make the "full-field paid at its exact
   location" idea rigorous.
3. **All-\(n\) scalar/threshold comparison.** For each coordinate \(i\), the
   threshold in (F) is
   \(1-4(P_i(c)-1)/q_i\). At the last coordinate it tends to \(1\) as
   \(n\to\infty\). A proof using (F) must therefore establish either
   (a) a schedule with \(U^{(-i)}(c)\) below that threshold (numerically false
   at the first sizes if the recorded minima are correct), or
   (b) an additional term from the roof/hole geometry that beats the
   \(1-U\) slack. The numerical evidence points to (b), not to a better scalar
   schedule.
4. **Do not redo the withdrawn routes.** The averaged-slice factor \(1/49\)
   with the naive \(0.052/49\) estimate is not an upper bound (AUDIT_NOTICES
   §5; `.work/s6d_sliceavg/`); the projected-budget-only tests of S6e are
   vacuous; PairReplacement is false (`.work/alln_pairreplace/`); projected
   singletons double the budget (`.work/alln_struct/` §5). The roof theorem is
   consistent with all those limitations.

## 5A. Roof-aware finite relaxation: what is necessary and what fails

This section is the follow-up requested after the first report. It works
**inside the S6d/S6b prefix ansatz at dimension 12** (the 345 residual prefix
classes and the 994 weight tables). That ansatz is not known for a general
\(n=13\) cover (see `.work/s6e_n13/`); every statement below is therefore
conditional on the ansatz. No result here is a general \(n=13\) exclusion.

### 5A.1 The structural roof conditions are exactly 8-admissibility

**Proposition C (`[proved]`).** On \(Q_{12}\) (free sizes \(q_1,\ldots,q_{12}\)),
the following are equivalent:

1. there are 4-admissible families \(A,G\), both singleton-free, \(G\) with
   all directions of size at least two, such that \(G\) covers every point of
   \(Q_{12}\) missed by \(A\);
2. there is an 8-admissible singleton-free family covering \(Q_{12}\).

Moreover, starting from a family \(C\) in (2) with at most eight **distinct**
boxes per direction and splitting each direction into \(4\) boxes for \(A\)
and the remaining boxes for \(G\), one obtains the stronger compressed
conditions of Theorem A: \(A\) has exactly four boxes in every direction used
by \(G\), and the patterns are disjoint. Also \(A\) then has a hole, because
otherwise \(A\) would be a 4-admissible singleton-free cover of \(Q_{12}\),
contradicting S6d.

*Proof.* From (1), every point is covered by \(A\) or \(G\), and each family has
at most four boxes per direction, so \(C=A\cup G\) is 8-admissible and
singleton-free. Conversely, given (2), order the boxes of each direction
arbitrarily and put the first four in \(A\), the rest in \(G\). Both are
4-admissible and \(A\cup G=C\) covers. If a point is not covered by \(A\), the
covering box belongs to \(G\); hence \(G\) covers the holes of \(A\). If a
direction has at most four boxes all go to \(A\), so every direction used by
\(G\) has exactly four boxes in \(A\). Deleting duplicate boxes from \(C\)
preserves coverage and makes all patterns in a direction distinct, giving the
stated pattern avoidance. Finally \(A\) cannot cover \(Q_{12}\) by S6d. \(\square\)

**Consequence.** Theorem A's structural hypotheses (other than the
last-coordinate origin and the pair-box overlay) are not stronger than merely
asking for an 8-admissible singleton-free cover of \(Q_{12}\). In particular,
saturation and pattern avoidance add nothing at the existence level once an
8-cover is allowed: every 8-cover compresses to a roof pair with those
properties.

**Fractional LP relaxation is feasible (`[proved]`, constants `[verified]`
via the exact value below).** Put
\[
 y_{S,p}:=\frac{8}{\prod_{i\in S}q_i}
 \qquad(\varnothing\ne S\subseteq[12],\ |S|\ge2,\ p\in\prod_{i\in S}[q_i]).
\]
Then every direction receives total fractional weight \(8\), there are no
singleton directions, and every point receives fractional coverage
\[
 8\sum_{\substack{S\subseteq[12]\\|S|\ge2}}\frac1{\prod_{i\in S}q_i}
 =8\left(\prod_{i=1}^{12}\left(1+\frac1{q_i}\right)-1-\sum_{i=1}^{12}\frac1{q_i}\right)
 =3.882227907\ldots>1.
\]
Thus the plain linear relaxation of the 8-cover problem has no Farkas
certificate based on direction-marginal (or fractional-cover) constraints.
An **integral** 8-admissible singleton-free cover was not constructed here;
its existence is different from that of a 5-admissible general cover of
\(B_{12}\) (the latter is known, but its free-box normalization at \(r=5\)
lives on the smaller boxes \(p_i-5\)). Two documented attempts to obtain one
from the verified \(p=7,n=5\) 5-cover by extending its non-singleton boxes to
the \(r=4\) free box (`lift5_attempt.py`) each leave 11,443 holes out of the
36,855 points of \(Q_5\); they are exact negative diagnostics, not evidence
for the main question.

### 5A.2 A valid weighted relaxation and its exact evaluation

There is a subtlety in combining S6d weights with the roof condition. A
positive S6d margin does **not** say that the number of holes is large: the
S6d union bound only says that the weighted mass of **fully covered
fibres** is small. The valid quantitative object is a tail-measure hole mass,
as follows.

Fix a pure-\(yz\) S6d weight table \(w\) (no specified \(xyz\) point), with
\(W=\sum w\). For a 4-admissible \(A\) having this prefix placement, let
\(S_A(u)\in[0,1]\) be the tail union-bound cost at prefix point \(u\) (the
construction of the S6d comparison). The accepted finite comparison gives
\[
 \sum_u w(u)S_A(u)\ \le\ \frac{HW+\mathrm{Geo}_A(w)}{D}
 \quad\text{and hence}\quad
 \sum_u w(u)(1-S_A(u))_+\ \ge\ \frac{\operatorname{margin}(w)}{D},
\tag{C1}
\]
where \(\operatorname{margin}(w)=(D-H)W-\mathrm{Geo}_A(w)\) is exactly
`check.gap(w,0,None)`. Let \(\mu_w\) be the S6d sequential tail law times the
unnormalised prefix weight \(w\). Since the tail law is a conditional law
with atom bounds \(1/d_j\) at tail coordinate \(j\) (the \(d_j\) are the S6d
denominators), the actual hole set \(H_A\) satisfies
\[
 \mu_w(H_A)\ \ge\ \frac{\operatorname{margin}(w)}{D}. \tag{C2}
\]
Now let \(G\) be a 4-admissible roof (directions of size at least two) that
covers \(H_A\). For each fixed tail subset, the seven nonempty-prefix lists
give, by the same center/line/point geometry as `.work/s6d_sliceavg/`,
an expected charge at most
\[
 S(w):=\max_{v\in G}P_v(w)+\sum_{i=x,y,z}\max_{L\text{ varying }i}w(L)
       +\max_u w(u), \tag{C3}
\]
where \(P_v\) is the sum of the three weighted planes through \(v\). The
tail subsets sum to
\[
 \Pi:=\prod_{j=4}^{12}\left(1+\frac1{d_j}\right)
 =\frac{1048576}{556875}=1.882964758\ldots .
\]
Roof boxes whose prefix part is empty are not among the seven lists; they
are charged by the extra conservative term \(4W(\Pi-1)\). Therefore every
4-admissible \(G\) of direction size at least two satisfies
\[
 \mu_w\bigl(\text{\(G\)-coverage}\bigr)
 \ \le\ 4\Pi\,(S(w)+W). \tag{C4}
\]
(The `+W` is a conservative repair of the seven-list bound; it is not present
in the displayed \(4\Pi S(w)\) bound of `.work/s6d_sliceavg/`, so (C4) is the
version used here for a self-contained roof audit.)

Combining (C2) and (C4), a necessary condition for a roof pair is
\[
 \operatorname{margin}(w)\ \le\ 4D\Pi\,(S(w)+W). \tag{C5}
\]
A violation of (C5) would be an exact Farkas-style obstruction for this
relaxation (conditional on the prefix ansatz). The exact check in
`roof_lp_audit.py` evaluates (C5) on all **325 pure-\(yz\) tables** (the
\(d=0\) tables of `tables.txt`, for which \(W_L=W\)):

* **0 of 325** violate (C5);
* the ratio
  \(\operatorname{margin}/(4D\Pi(S+W))\) ranges from
  \(4.35\times10^{-6}\) to \(0.0014004\);
* the minimum integer margin is \(13{,}135{,}614{,}271{,}755\).

So the old S6d weights are nowhere near a roof-aware Farkas certificate for
this relaxation. The 669 tables with specified \(xyz\) points were not
included in this exact check because their fixed-point accounting needs the
\(w_{\text{true}}\le w\), \(W_L\) version separately.

**The 49-layer overlay.** For an actual cover at coordinate 13, the full
family \(V\) of all projections of boxes containing 13 (high-arity and pair
boxes together) covers \(H_A\) with multiplicity \(q_{13}=49\), not once.
The same tail-law calculation therefore gives the stronger necessary
condition
\[
 49\,\frac{\operatorname{margin}(w)}{D}
 \ \le\ 4\Pi\,(S(w)+W). \tag{C6}
\]
The exact old-table ratio in (C6) is 49 times the ratio in (C5), so its
maximum is still only \(0.06862<1\); none of the 325 old tables satisfies
this stronger form either. This is consistent with the conclusion of
`.work/s6d_sliceavg/` that the old tables fail the averaged comparison. A
new weight table, optimized for (C5) or (C6), is the remaining finite LP
target; no global optimum was computed here.

### 5A.3 The exact finite LP and its status

For each prefix shape class, maximize over \(w\in\mathbb Q_{\ge0}^{189}\) with
\(W=1\)
\[
 \Phi(w)=\operatorname{margin}(w)-4D\Pi\,(S(w)+W). \tag{C7}
\]
Because \(\operatorname{margin}\) is a minimum of finitely many affine
functions (one for each maximum/center/line/allocation branch) and \(S\) is
a maximum of finitely many linear forms, introducing epigraph variables for
all maxima makes (C7) a finite rational linear program. A positive optimal
value rounded to rational \(w\) gives an exact certificate of (C5); an
infeasibility/Farkas dual certificate for \(\Phi\le0\) would show that **no**
weight in this relaxation can produce a roof obstruction. The old 325 tables
are far from positive (at most \(0.0014\cdot\) the required scale), so they
supply neither a certificate nor a dual proof. No optimization result for
(C7) is claimed in this note.

**What is necessary versus numerical.**

* `[proved]` (conditional on the S6d prefix ansatz): Proposition C, the
  fractional 8-cover (C-values), the tail-measure lower bound (C2), the
  capacity bound (C4) with its conservative \(+W\) term, and the necessary
  inequalities (C5), (C6).
* `[verified]` (exact integer arithmetic, 325 tables): the counts and ratios
  in Section 5A.2.
* `[numerical]`/`[open]`: the optimum of the finite LP (C7); whether an
  integral 8-admissible singleton-free cover of \(Q_{12}\) exists; any
  unconditional use of the S6d prefix ansatz at \(n=13\).

The warnings of the earlier audit still apply: the naive use of
\(\operatorname{margin}/D\) as a lower bound on the *uniform* number of
holes is invalid; the factor \(49\) cannot be divided by \(49\) again; and no
budget-only or PairReplacement conclusion is drawn.

## 6. Files and reproduction

All files are new in `.work/p7_obstruction_slice/` and use only the Python
standard library except the two calibration scripts and `roof_lp_audit.py`,
which import NumPy (the latter also imports the accepted
`artifacts/slice_n12/check.py`); the calibration scripts read
`artifacts/lns8/best_family8.json`.

```sh
python3 .work/p7_obstruction_slice/thresholds.py
python3 .work/p7_obstruction_slice/check_p5_struct.py
python3 .work/p7_obstruction_slice/p5_calibration.py
python3 .work/p7_obstruction_slice/roof_lp_audit.py
python3 .work/p7_obstruction_slice/lift5_attempt.py
```

* `thresholds.py` — exact `Fraction` checks of \(d_n\) for \(13\le n\le20\),
  of \(P-1\), and of \(U^{(-13)}(1)\); prints the exact threshold
  \(17583507509/19948070961\). The quoted schedule minimum \(1.105421\) in the
  report is `[numerical]` output of `.work/alln_struct/scalar_lib.py`, not
  produced by this script.
* `check_p5_struct.py` — exact decoding of the \(p=5\) witness and the roof
  multiplicity/cover test. It uses NumPy to store the \(7\)-box coverage of
  \(A_8\) and the multiplicity of \(G_8\). It prints the hole count, the
  minimum roof multiplicity \(15\), and asserts the necessary condition
  \(15\ge d_8=5\).
* `p5_calibration.py` — additional exact decoding: whether \(G_8\) covers
  \(Q_7\), the minimum number of distinct roof directions through a hole, and
  whether \(A_8\) plus all pair projections covers \(Q_7\). It also prints this
  last hole count (0).
* `roof_lp_audit.py` — exact evaluation of the roof-aware necessary
  condition (C5), and of its stronger 49-layer form (C6), on all 325
  pure-\(yz\) S6d tables. It prints "PASS: no pure-yz S6d table yields a
  Farkas obstruction for this relaxation". It imports `check.py` only to reuse
  the accepted weight expansion and `gap`; it does not modify it.
* `lift5_attempt.py` — exact hole count (11,443 of 36,855) for the two
  documented extensions of the \(p=7,r=5,n=5\) non-singleton boxes to the
  \(r=4\) free box. No solver and no numerical optimization are involved.

## 7. Evidence labels

* **`[proved]`** Theorem A (assuming accepted S6d at the \(12\)-coordinate base
  and \(p_n>4n\)); its parts (1)–(5); the density inequality (R1).
* **`[proved]`, conditional on the accepted SCAL input and its audit-repaired
  atom/sequential form** Theorem B and its rearrangement (8). The sole extra
  input is the standing SCAL comparison; no new real-budget or state-dependent
  SCAL statement is used.
* **`[verified]`** All exact rational evaluations in `thresholds.py`; the
  \(p=5,r=3,n=8\) roof calibration, hole count \(2112\), minimum multiplicity
  \(15\), minimum direction count \(6\), the negative test "roof alone covers
  \(Q_7\)", and the positive test "\(A_8\) plus pair projections covers
  \(Q_7\)".
* **`[numerical]`** The schedule minima \(m(q_{12})\approx1.105421\) and
  \(m(q_{13})\approx1.1536\), the resulting margin \(\approx0.224\), and the
  decimal values of (R1) for \(n\ge14\). These are diagnostics, not lower
  bounds over schedules and not input to any proof.
* **`[proved]` (conditional on the S6d/S6b prefix ansatz at dimension 12)**
  Proposition C, the fractional 8-cover and its coverage value, the
  tail-measure bound (C2), the conservative capacity bound (C4), and the
  necessary inequalities (C5), (C6). The prefix ansatz is not known at
  \(n=13\).
* **`[verified]` (exact integer arithmetic, 325 pure-\(yz\) tables)** The
  0 violations and ratio range \(4.35\times10^{-6}\) to \(0.0014004\) for
  (C5), and the consequent maximum \(0.06862<1\) for (C6); the minimum integer
  margin \(13{,}135{,}614{,}271{,}755\).
* **`[verified]`** The exact 11,443-hole counts for the two documented
  `lift5_attempt.py` extensions of the \(n=5\) witness.
* **`[numerical]`/`[open]`** The optimization of (C7), the existence of an
  integral 8-admissible singleton-free cover of \(Q_{12}\), and any
  unconditional extension of the S6d prefix ansatz to \(n=13\).
* **`[open]`** The main existence/nonexistence at \(n\ge13\); G1; the two-family
  roof exclusion; the all-\(n\) lower bound on hole density; and
  \(r^*_\infty(7)\in\{4,5\}\).

The official Erdős–Selfridge / Erdős #7 problem is unrelated and remains open.
