# p7-obstruction-weight: two arity-cost inequalities, their calibration, and the remaining gap

*Independent scratch subagent `p7-obstruction-weight`, 2026-12-28. All new
files are in `.work/p7_obstruction_weight/`. No Git-tracked file was modified,
staged, committed or pushed. This is the squarefree box-cover checkpoint, not
the official Erdős–Selfridge / Erdős #7 problem.*

## 0. Bottom line

**No all-\(n\) exclusion of general 4-admissible covers, no new finite-dimension
exclusion, and no 4-admissible cover were proved.** The accepted status is
unchanged:
\[
r_7^*(n)=5\ (5\le n\le12),\qquad 4\le r_\infty^*(7)\le5,\qquad
r_\infty^*(7)\ \texttt{[open]}.
\]

The task was to find a new invariant that genuinely charges directions of size
at least three, in the presence of the false PairReplacement lemma. Two exact
candidates were formulated and tested.

1. **A selection-entropy / arity inequality `[proved]` (new).**
   For any singleton-free \(r\)-admissible cover of \(Q_n=\prod_{i=1}^n[q_i]\),
   if \(S_B\) is the direction of a chosen covering box for a uniform point,
   and \(\mu_S=\Pr(S_B=S)\), then
   \[
     \mu_S\le \frac{r}{\prod_{i\in S}q_i},\qquad
     \sum_{S}\mu_S\sum_{i\in S}\log q_i
       \le H(\mu)+\log r. \tag{AE}
   \]
   The left side is the arity cost: a \(k\)-box forces \(k\) coordinates into
   the direction and is charged \(\sum_{i\in S}\log q_i\), while at most \(r\)
   patterns can be used per direction. This inequality is not a direction-marginal
   union bound. Nevertheless it is **too weak**: the relaxation
   \(\mu_S\le r/\prod_{i\in S}q_i,\ \sum\mu_S=1\) is strictly feasible for
   \(p=7,r=4\) at \(n=13,14,15\) (max margin \(0.2335,0.2360,0.2401\)) and
   for the known covers. In fact a \(\mu\) supported only on pair directions
   already satisfies (AE) with positive margin for every tested \(n\ge8\)
   (margin increasing from \(0.109\) at \(n=8\) to \(0.286\) at \(n=30\)).
   Hence no all-\(n\) obstruction can come from (AE) alone.

2. **A general coordinate slice-hole inequality `[proved]` (generalises the
   49-slice lemma).** For any cover, any coordinate \(i\), let \(A_i\) be the
   boxes avoiding \(i\), \(H_i\subseteq Q_{n-1}\) its hole set, and
   \(\delta_i=|H_i|/|Q_{n-1}|\). For every distribution \(\alpha\) on \(H_i\),
   \[
     \frac{q_i}{r}\le \sum_{\emptyset\ne T\subseteq[n]\setminus\{i\}} M_T(\alpha),
     \qquad M_T(\alpha)=\max_v\alpha(\{y:y_T=v\}). \tag{SH}
   \]
   With \(\alpha\) uniform this gives the explicit all-\(n\) necessary condition
   \(\delta_i\le\delta_i^*\), where \(\delta_i^*\) is the unique solution of
   \[
     \frac{q_i}{r}
       =\sum_{\emptyset\ne T\subseteq[n]\setminus\{i\}}
          \min\!\left(1,\frac{1}{\delta\prod_{j\in T}q_j}\right). \tag{SHT}
   \]
   At \(n=13,i=13\) this reproduces the earlier bound
   \(\delta_{13}^*=0.0934879724\ldots\). It is a genuine high-arity cost
   (directions \(T\) containing more coordinates contribute less), but at the
   frontier it is weaker than the already published \(i=13\) form and cannot be
   converted into an exclusion: the missing input is a lower bound on the hole
   density of \(A_i\).

3. **Calibration against the known covers `[verified]`.** Exact enumeration on
   the \(p=7,r=5,n=5\) witness gives
   \[
   (\delta_i)_{i=1}^5=(0.687748,0.293527,0.319444,0.081101,0.048611),
   \]
   all far below the corresponding thresholds \((>1,0.798921,0.644531,
   0.435268,0.351562)\). For the \(p=5,r=3,n=8\) witness, exact enumeration at
   coordinates \(1\) and \(8\) gives \(\delta_1=0.496946\) and
   \(\delta_8=0.118541\), below \(1\) and \(0.153525\). Thus the tests do not
   falsely reject the known covers. The high-arity census further shows why
   any uniform-in-\(r\) “high-arity is expensive” statement must fail: the
   \(p=7,r=5\) cover has \(39/84\) boxes of arity \(\ge3\); the \(p=5,r=3\)
   cover has \(657/741\).

The gap is explicit: neither (AE) nor (SH) has any integrality mechanism that
distinguishes \(p=7,r=4\) from the fractionally feasible / known-cover cases.
For (AE), pair directions alone satisfy it; for (SH), a lower bound on the
uniform hole density of a general 4-admissible family on \(Q_{n-1}\) is
missing and is at least as hard as the original problem.

## 1. Setup and accepted inputs

Work in the free box
\[
Q_n=\prod_{i=1}^n[q_i],\qquad q_i=p_i-4
 =(3,7,9,13,15,19,25,27,33,37,39,43,49,55,\ldots),
\]
with primes \(p_i=7,11,13,17,\ldots\). A family is \(r\)-admissible if every
nonempty direction \(S\) carries at most \(r\) boxes. In the free box all
directions have \(|S|\ge2\), and \(r=4\) for the target. Accepted inputs used:
the free-box equivalence, S6d, the pair-only all-\(n\) theorem, and the
retraction of the general PairReplacement lemma.

High-arity boxes are not rare in known covers. Counting the stored witnesses:

\[
\begin{array}{c|ccc|c}
\text{witness} & \#(\text{pair boxes}) & \#(\text{arity }3) &
\#(\text{arity }\ge4) & \text{total}\\ \hline
p=7,r=5,n=5 & 45 & 34 & 5 & 84\\
p=5,r=3,n=8 & 84 & 168 & 489 & 741
\end{array}
\]
(The \(p=5,r=3\) cover uses all \(247\) non-singleton directions, \(3\) boxes
each; the \(p=7,r=5\) cover uses \(17\) directions, one with \(4\) boxes and
sixteen with \(5\).) Any arity-cost theorem that does not use the specific
\(r=4,p=7\) arithmetic will therefore be contradicted by these covers.

## 2. Selection entropy and the arity cost

### 2.1 The inequality

Let \(\mathcal F\) be a singleton-free \(r\)-admissible cover of \(Q_n\). For
each \(x\in Q_n\) choose one box \(B(x)\in\mathcal F\) with \(x\in B(x)\).
Let \(S(x)=\operatorname{dir}B(x)\). Write \(X\sim\mathrm{Unif}(Q_n)\) and
\(B=B(X)\), \(S=S(X)\).

**Theorem AE `[proved]`.** With \(\mu_S=\Pr(S=S)\),
\[
\mu_S\le \frac{r}{\prod_{i\in S}q_i},
\qquad
\sum_S\mu_S\sum_{i\in S}\log q_i
 \le H(\mu)+\log r.
\]
Equivalently,
\[
\sum_{i=1}^n \log q_i\;\Pr(i\in S)\le H(\mu)+\log r. \tag{1}
\]

*Proof.* For a fixed direction \(S\), the event \(\{S(X)=S\}\) is contained in
the union of the at most \(r\) boxes of direction \(S\), each of measure
\(1/\prod_{i\in S}q_i\). This gives the first bound. For the second, because
\(B\) is a function of \(X\),
\[
H(X)=H(B)+H(X\mid B)
   \le H(B)+\mathbb E[\log|B|]
   \le H(S)+\log r+\sum_{i=1}^n \log q_i\,\Pr(i\notin S).
\]
Use \(H(X)=\sum_i\log q_i\) and rearrange. \(\square\)

The direction entropy \(H(\mu)\) is the only gain over the elementary volume
bound; the left side of (1) charges a high-arity box by \(\sum_{i\in S}\log
q_i\), i.e. by the logarithm of its codimension volume. This is a genuine
arity cost, and (1) is a new necessary condition for every \(n\) and every
\(r\)-admissible cover.

### 2.2 Why it cannot give the obstruction

The first inequality of (AE) is a direction capacity \(r/\prod_{i\in S}q_i\);
a cover also has \(\sum_S\mu_S=1\). The entropy inequality (1) is therefore
*necessary*, but to exclude a cover one would need it to be infeasible. Compute
\[
\Phi_{r,n}:=\max\Bigl\{H(\mu)-\sum_S\mu_S\sum_{i\in S}\log q_i+\log r:
0\le\mu_S\le r/\prod_{i\in S}q_i,\ \sum_S\mu_S=1\Bigr\}.
\]
The cover condition implies \(\Phi_{r,n}\ge0\). The maximum is a strictly concave
entropy maximisation; its maximiser is
\[
\mu_S=\min\!\left(\frac{r}{\prod_{i\in S}q_i},
                  \exp\Bigl(\sum_{i\in S}\log q_i-\lambda\Bigr)\right)
\]
with \(\lambda\) chosen so that \(\sum_S\mu_S=1\). This is a one-dimensional
convex problem and is solved by bisection in `entropy_probe.py`.

The results (`entropy_probe.out`, `[numerical]` for the bisection values,
the implication itself `[proved]`) are:

\[
\begin{array}{c|ccc}
(q,r,n) & \Phi_{r,n} & \sum\mu_S & \#\text{directions at cap}\\ \hline
p7r4,\ n=13 & 0.233486 & 1 & 8152/8178\\
p7r4,\ n=14 & 0.235980 & 1 & 16335/16369\\
p7r4,\ n=15 & 0.240089 & 1 & 32710/32752\\
p5r3,\ n=8 & 0.341652 & 1 & 231/247\\
p7r5,\ n=5 & 0.204773 & 1 & 24/26
\end{array}
\]
All margins are strictly positive. At \(n=13\) for \(p=7,r=4\), the relaxed
condition is satisfied with a margin \(\approx0.2335\); raising \(n\) increases
the margin. Thus (AE) does not exclude \(n=13,14,15\) and is not a candidate
for an all-\(n\) proof.

Even the subset of directions of size two suffices to satisfy (AE): maximize
the same functional over \(\mu\) supported on pair directions only, with
capacities \(r/(q_iq_j)\). Since \(\sum_{i<j}r/(q_iq_j)\to\infty\) for \(r=4\)
(the pair capacity already exceeds \(1\) at \(n=7\)), this remains feasible.
The resulting margins (same script `entropy_pairs.py`, `[numerical]`) are
\[
\begin{array}{c|cccccccc}
n&8&10&12&13&14&16&20&30\\ \hline
\Phi^{\text{pairs}}&0.1091&0.1639&0.1934&0.2017&0.2133&0.2400&0.2609&0.2862 .
\end{array}
\]
At \(n=6\) pair capacities sum to \(0.9138<1\), so the pair-only relaxation is
infeasible; from \(n=8\) on it is feasible and the margin grows. The pair-only
integral obstruction (no pair-only 4-cover for any \(n\ge13\)) is therefore
invisible to this entropy relaxation: it is an integrality phenomenon.

**Interpretation.** (AE) is an honest arity-dependent necessary condition, but
it is dominated by pair directions fractionally. It cannot be strengthened to
an obstruction without adding integrality or positional information about the
boxes themselves. This is consistent with the general measure/LP barrier of
`.work/alln_independence/`.

## 3. Coordinate slice-hole inequality and the 49-slice bound

### 3.1 The general inequality

Let \(\mathcal F\) be a singleton-free \(r\)-admissible cover of \(Q_n\). Fix a
coordinate \(i\), let \(A_i\subseteq\mathcal F\) be the boxes whose direction
avoids \(i\), and let
\[
H_i=\{y\in Q_{n-1}:y\text{ is in no box of }A_i\},\qquad
\delta_i=\frac{|H_i|}{|Q_{n-1}|}.
\]
For a box \(B\in\mathcal F\) with \(i\in S_B\) and pattern \(p_B\), let
\(T_B=S_B\setminus\{i\}\ne\emptyset\). For \(a\in[q_i]\) let
\(P_{a}\) be the projections to \([n]\setminus\{i\}\) of boxes whose direction
contains \(i\) and fixes \(x_i=a\). Then \(A_i\cup P_a\) covers \(Q_{n-1}\)
for every \(a\).

**Theorem SH `[proved]`.** For every probability distribution \(\alpha\) on
\(H_i\),
\[
\frac{q_i}{r}
 \le \sum_{\emptyset\ne T\subseteq[n]\setminus\{i\}} M_T(\alpha),
\qquad
M_T(\alpha)=\max_v\alpha(\{y\in H_i:y_T=v\}). \tag{SH}
\]

*Proof.* Fix \(a\). Since \(A_i\) misses every point of \(H_i\) and
\(A_i\cup P_a\) covers \(Q_{n-1}\), \(P_a\) covers \(H_i\). A box of \(P_a\) of
projected direction \(T\) covers at most \(M_T(\alpha)\) of the
\(\alpha\)-mass. Hence
\[
1\le \sum_{T\ne\emptyset} p_{a,T}M_T(\alpha),
\]
where \(p_{a,T}\) is the number of boxes of \(P_a\) of projected direction \(T\).
Summing over \(a\in[q_i]\) and using
\(\sum_a p_{a,T}\le r\) (all these boxes have the single original direction
\(T\cup\{i\}\)) gives \(q_i\le r\sum_T M_T(\alpha)\). \(\square\)

Taking \(\alpha\) uniform on \(H_i\),
\[
M_T(\alpha)\le \min\!\left(1,\frac{1}{\delta_i\prod_{j\in T}q_j}\right),
\]
since a \(T\)-fibre has size \(|Q_{n-1}|/\prod_{j\in T}q_j\). Therefore
(SHT) holds. This uniformly bounds the hole density of every \(A_i\).

**Corollary (`[proved]`, direction count).** Let \(d_i\) be the number of
used directions of \(\mathcal F\) that contain \(i\). Then
\[
d_i\ge \left\lceil\frac{q_i}{r}\right\rceil. \tag{2}
\]
Indeed, for a hole \(y\in H_i\) the \(q_i\) points \((a,y)\) with \(a\in[q_i]\)
require \(q_i\) distinct boxes containing \(i\) (a box fixes \(x_i\) to one
value), while \(\mathcal F\) has at most \(r\) boxes in each of the \(d_i\)
directions containing \(i\). For \(p=7,r=4\) this forces at least
\(\lceil q_{13}/4\rceil=13\) used directions containing coordinate \(13\)
at \(n=13\). The bound is weak because a downward-closed 4-admissible family
may use up to \(2^{n-1}-1\) directions containing \(i\); it is recorded because
it is the simplest integral pointwise consequence of the hole argument.

At \(n=13,i=13\) (where \(q_{13}=49\)), the right side of (SHT) is exactly
\[
\sum_{\emptyset\ne T\subseteq[12]}\min\!\left(1,\frac{1}{\delta\prod_{j\in T}q_j}\right),
\]
and (SHT) is the inequality solved in `.work/p7_obstruct6/REPORT.md` §1.1,
giving \(\delta_{13}^*=0.0934879724\ldots\). Thus this report's general
statement reduces to the earlier \(i=13\) bound at the only previously used
coordinate. For all coordinates at \(n=13\) the thresholds are:

\[
\begin{array}{c|ccccccccccccc}
i&1&2&3&4&5&6&7&8&9&10&11&12&13\\ \hline
q_i&3&7&9&13&15&19&25&27&33&37&39&43&49\\
\delta_i^*&>1&0.679625&0.556399&0.407196&0.358860&0.278312&0.204293&
0.187724&0.151060&0.132424&0.124305&0.110702&0.093488
\end{array}
\]
(`slice_thresholds.out`; for \(i=1\) the threshold exceeds \(1\), so the
condition is vacuous). The largest coordinate is always the strongest.

### 3.2 Calibration on the known covers

For the \(p=7,r=5,n=5\) witness (`best_p7r5_n5_84.init`, exact enumeration of
all \(16\,128\) free points and of each shared hole set), the hole densities
\(\delta_i\) of \(A_i\) and the thresholds from (SHT) are:

\[
\begin{array}{c|ccccc}
i&1&2&3&4&5\\ \hline
q_i&2&6&8&12&14\\
\delta_i&0.687748&0.293527&0.319444&0.081101&0.048611\\
\delta_i^*&>1&0.798921&0.644531&0.435268&0.351562
\end{array}
\]
all with \(\delta_i\le\delta_i^*\). For the \(p=5,r=3,n=8\) witness
(`artifacts/lns8/best_family8.json`) exact enumeration at the two endpoints
\(i=1\) and \(i=8\) gives
\[
\delta_1=0.496946\le1,\qquad
\delta_8=0.118541\le0.153525.
\]
(The checks use the accepted free residue labels \(r-3\) for the \(p=5\)
witness and the free labels in the \(p=7\) init file.)
Thus the inequality is consistent with both known covers; as it is proved from
the cover property, this is a sanity check on the enumeration and on the
direction bookkeeping.

### 3.3 Why it still does not close the problem

(SHT) is an *upper* bound on the hole density of \(A_i\): for a hypothetical
cover at \(n=13\), the shared family \(A_{13}\) would have to cover all but
\(9.35\%\) of \(Q_{12}\). To contradict this one needs a *lower* bound on the
hole density of an arbitrary 4-admissible family on \(Q_{12}\) (or on \(Q_{n-1}\))
exceeding \(0.0935\). No such bound is available.

The accepted S6d theorem only gives nonemptiness (\(\delta_{13}>0\)); the
quantitative bound extracted in `.work/p12_quant/REPORT.md` for the families
covered by the 994 terminal tables is \(663\,803\,636\) holes out of
\(967\,837\,657\,161\,375\) points, i.e. a density \(6.86\times10^{-7}\), far
below \(0.0935\). Consequently the slice-hole invariant does not improve the
finite frontier. At large \(n\), the threshold (SHT) decays roughly like the
ratio of the tail capacity to \(q_i\); proving a matching hole-density lower
bound for general 4-admissible families would be a stronger statement than
the original no-cover problem and is not at hand.

The only route to an all-\(n\) contradiction visible from (SH) is a structural
one: show that for every \(n\) and every cover, some coordinate \(i\) violates
(SH) by using the special \(q_i=p_i-4\) and the saturation/compression normal
form. No such argument was found. At present (SH) is a rigorous necessary
condition with genuine arity cost, but its \(i=13\) instance is exactly the
old 49-slice bound and its uniform form discards the positional information.

## 4. Failed candidates and counterexamples

1. **Pair replacement.** The general local lemma
   “every 4-admissible cover of a set \(C\) can be replaced by a pair-only
   4-admissible cover of \(C\)” is false (explicit \(q=14,16,20,40\) examples,
   `.work/alln_pairreplace/REPORT.md`, `[proved]`/`[verified]` there). Hence
   none of the present arguments may reduce to pair-only. The entropy
   relaxation (AE) is in fact satisfiable by pair directions alone; this is
   exactly why it cannot replace the false lemma.

2. **Direction-marginal / product-measure bounds.** Any union-bound argument
   using only the top four atoms of the direction marginals of a product
   measure has cost at least
   \(C_n=4\sum_{|S|\ge2}1/\prod_{i\in S}q_i\), which is \(>1\) for every
   \(n\ge6\) and diverges as \(n\to\infty\). This is the measure/LP barrier of
   `.work/alln_independence/`; our entropy inequality (AE) is a different
   (nonlinear) test but still passes to a fractionally feasible direction
   distribution.

3. **The real-budget SCAL relaxation is false.** The candidate real-budget
   scalar inequality is refuted by an explicit fractional cover at \(p=11\)
   (`.work/alln_real2/REPORT.md`), so (AE) and (SH) were not derived from, and
   do not assume, that statement.

4. **A tempting stronger form of (AE): drop the direction cap and use only
   \(\sum_S\mu_S=1\).** Then the entropy inequality becomes
   \(\sum_i\log q_i\ \Pr(i\in S)\le H(\mu)+\log r\), which is satisfiable by
   concentrating on any single large direction and is vacuous. The cap
   \(r/\prod_{i\in S}q_i\) is essential.

5. **A tempting stronger form of (SH): replace (SHT) by the crude
   \(\delta_i\le(r/q_i)\sum_{T\ne\emptyset}1/\prod_{j\in T}q_j\).** At
   \(n=13,i=13\) this gives \(0.118536\), weaker than the uniform
   \(0.093488\) obtained from (SH). The truncation \(\min(1,\cdot)\) in (SH)
   is the only quantitative gain, and it is already present in
   `.work/p7_obstruct6/`.

## 5. What would be needed next

1. **A hole-density lower bound.** Prove that every 4-admissible family on
   \(Q_m\) has hole density at least \(h_m\), with
   \(h_{n-1}>\delta_{n-1}^*\) (or a coordinatewise version). S6d supplies only
   \(h_m>0\). This is the exact missing input for (SH) and is at least as hard
   as the original problem; the known covers show that any such bound must use
   \(r=4,p=7\) numbers, not just the structural normal form.

2. **Positional rigidity of a near-covering \(A_i\).** A hypothetical cover at
   \(n\) forces \(A_i\) to cover all but \(\delta_i^*\) of \(Q_{n-1}\). A proof
   that a near-covering 4-admissible family must leave its holes in very
   structured cylinders, and then charging those cylinders by the private
   boxes (as in (SH)), could convert the density bound into a contradiction.
   This is the same joint position/shared-box gap isolated in
   `.work/s6d_sliceavg/` and `.work/s6e_n13/`.

3. **Non-uniform \(\alpha\) in (SH).** The inequality holds for every
   distribution on \(H_i\). Uniform \(\alpha\) is what gives (SHT). A
   distribution chosen after seeing the geometry of \(H_i\) might give a
   smaller \(\sum_T M_T(\alpha)\) and a stronger upper bound on \(\delta_i\);
   this is a genuine finite minimax/LP problem, but no construction of a
   universally better \(\alpha\) was found here.

4. **Integrality beyond fractional feasibility.** Since the pair-only theorem
   is invisible to (AE) and the direction capacity \(C_n\) diverges, any
   successful all-\(n\) argument must use an integrality property of boxes, not
   just a fractional direction distribution. The compression normal form
   (all proper subsets of a used direction saturated, comparable boxes
   disjoint) is the strongest known such property, and it is satisfied by
   both known covers; it must be combined with quantitative \(p=7,r=4\)
   arithmetic.

## 6. Files and reproduction

All files are under `.work/p7_obstruction_weight/`; all scripts are
path-relative to the repository root and use only Python 3.11+ (standard
library; the \(p=5\) calibration additionally uses NumPy).

* `entropy_probe.py` — bisection maximisation of (AE) for selected \((q,r,n)\).
* `entropy_pairs.py` — same maximisation restricted to pair directions.
* `local_hole_check_p7r5.py` — exact enumeration and hole densities for the
  \(p=7,r=5,n=5\) witness.
* `local_hole_check_p5r3.py` — exact enumeration at coordinates \(1\) and \(8\)
  for the \(p=5,r=3,n=8\) witness (NumPy coverage array).
* `slice_thresholds.py` — numerical solution of (SHT) for the displayed tables.
* `*.out` — saved outputs of the above.

Run, from the repository root:
```sh
python3 .work/p7_obstruction_weight/entropy_probe.py
python3 .work/p7_obstruction_weight/entropy_pairs.py
python3 .work/p7_obstruction_weight/local_hole_check_p7r5.py
python3 .work/p7_obstruction_weight/local_hole_check_p5r3.py 0 7
python3 .work/p7_obstruction_weight/slice_thresholds.py
```

## 7. Evidence labels

* `[proved]` Theorem AE (selection-entropy/arity inequality), Theorem SH
  (coordinate slice-hole inequality with arbitrary \(\alpha\)), and the
  derivation of (SHT) from it. These are elementary consequences of the cover
  property; no SCAL input is used.
* `[verified]` Exact arithmetic reproduced at \(n=13,i=13\) (the threshold
  \(0.09348797\ldots\) equals the known 49-slice value), exact hole
  enumerations on the \(p=7,r=5,n=5\) cover and on coordinates \(1,8\) of the
  \(p=5,r=3,n=8\) cover.
* `[numerical]` The bisection values \(\Phi_{r,n}\), \(\Phi^{\text{pairs}}\),
  and the \(\delta_i^*\) table. They locate feasibility margins and the
  thresholds, but the underlying inequalities are proved.
* `[proved]` (relayed) The pair-only no-4 theorem for all \(n\ge13\) and the
  falsity of PairReplacement, both cited from the existing scratch reports.
* `[open]` An all-\(n\) obstruction, any new finite exclusion, a lower bound on
  hole densities sufficient to use (SH), and the main question
  \(r_\infty^*(7)\in\{4,5\}\).

The official Erdős–Selfridge problem is unrelated and remains open.
