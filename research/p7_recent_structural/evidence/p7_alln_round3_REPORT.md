# p7-alln-round3: second-moment reload bounds, pair-avoiding holes, and high-arity counts

> ## CORRECTION (2026-12-28, after `p7-highh-r4b`)
>
> The earlier version of this report treated G1 (“no general 4-admissible
> cover of \(Q_{12}\), singleton directions allowed”) as an **open** statement
> and used it to derive alleged necessary conditions at \(n=13\), notably
> \(h\ge13\) and “some hole is covered by at least \(49\) high-arity boxes”.
> **G1 is trivially false, not open.** For the target \(r=4\),
> \(q_1=p_1-4=3\le4\), so the three singleton boxes of direction \(\{1\}\)
> with \(x_1=0,1,2\) cover the whole of \(Q_{12}\) (indeed of \(Q_{n-1}\) for
> every \(n\ge2\)). Consequently:
>
> * Theorem D is a valid implication, but its contrapositive hypothesis
>   “no general cover of \(Q_{n-1}\)” is false for every \(n\ge2\) in this
>   problem. It yields **no** necessary condition on \(h\), on the high-arity
>   directions through 13, or on the roof multiplicity of a hole.
> * The earlier claims \(h\ge13\), “at least \(49\) high-arity boxes at a
>   hole”, and the “\(\neg G1\) or \(h\ge13\)” branch are withdrawn as
>   target obstructions. They are vacuous conditional statements.
> * The conclusions \(h=1\) confinement (as a conditional hypothesis), the
>   reload lemma, and Theorem M (M1/M2) do not use G1 and remain valid.
>   Adding singleton boxes to obtain a general cover of \(Q_{12}\) is itself
>   trivial and is not a contradiction.
>
> The previous version was SHA-256
> `7adc694caba9a448d6d86f943033e98e9e4900d06e48ec2cdd6ae922f508512b`
> (492 lines). This corrected version changes no numerical value and no
> Theorem M statement.

*Independent scratch subagent `p7-alln-round3`, 2026-12-28. All new files are
in `.work/p7_alln_round3/`. No Git-tracked file was modified, staged, committed
or pushed. This concerns the squarefree repeated-modulus box-cover checkpoint,
not the official Erdős–Selfridge / Erdős #7 problem.*

## 0. Bottom line

**No all-\(n\) exclusion of general 4-admissible covers was proved, and no
4-admissible cover was constructed.** The accepted status is unchanged:
\[
r_7^*(n)=5\ (5\le n\le12),\qquad 4\le r^*_\infty(7)\le5,\qquad
r^*_\infty(7)\ \texttt{[open]}.
\]

The new rigorous content is a genuinely nonlinear last-coordinate reload
inequality. The G1-dependent structural consequences previously advertised
here are withdrawn as vacuous; see the correction above.

1. **Second-factorial-moment reload theorem (`[proved]`, unconditional for
   every singleton-free \(r\)-admissible cover).** Let \(A\) be the boxes
   avoiding coordinate \(n\) and \(H\) its hole set in \(Q_{n-1}\). Let
   \(V\) be the multiset of projections of boxes containing \(n\). Every
   \(x\in H\) lies in at least \(q_n\) members of \(V\). Put
   \[
     P_1=\prod_{i<n}\Bigl(1+\frac1{q_i}\Bigr),\qquad
     P_3=\prod_{i<n}\Bigl(1+\frac3{q_i}\Bigr).
   \]
   Then
   \[
     \frac{|H|}{|Q_{n-1}|}\ \le\
       \frac{r(P_1-1)}{q_n} \tag{M1}
   \]
   and
   \[
     \frac{|H|}{|Q_{n-1}|}\ \le\
       \frac{r^2(P_3-2P_1+1)-r(P_1-1)}{q_n(q_n-1)}. \tag{M2}
   \]
   At \(n=13,r=4\) the second bound is
   \[
     \frac{|H|}{|Q_{12}|}\ \le\
     \frac{301578556667}{6569564703156}
     =0.0459054093069701\ldots, \tag{M2-13}
   \]
   i.e. \(|H|\le44{,}428{,}983{,}794{,}691\). This is strictly stronger than the
   first-moment bound \(0.118535945\ldots\) and than the previous truncated
   coordinate slice-hole threshold \(0.0934879724\ldots\) (Section 2). It is a
   consequence of the **49-fold reload** at the last coordinate plus the
   **second moment of the projected family**, not of a direction-marginal LP,
   entropy, SCAL, or a pair-only reduction.

2. **Pair-avoiding-hole implication (valid, but vacuous in the target)
   (`[proved]`).** Let \(h\) be the number of
   distinct used high-arity directions containing coordinate \(n\) and
   \(G_{n-1}\) denote "no general \(r\)-admissible cover of \(Q_{n-1}\)
   (singleton directions allowed)". Then
   \[
     h<\Bigl\lceil\frac{q_n}{r}\Bigr\rceil
     \quad\Longrightarrow\quad
     A\ \text{together with all projections of pair boxes }\{j,n\}
     \text{ is a general \(r\)-admissible cover of }Q_{n-1}. \tag{D}
   \]
   If no general \(r\)-admissible cover of \(Q_{n-1}\) existed, this would
   force \(h\ge\lceil q_n/r\rceil\). **In the target problem the antecedent is
   false for every \(n\ge2\):** \(q_1=3\le4=r\), so the three singleton boxes
   of direction \(\{1\}\) give a general 4-admissible cover of \(Q_{n-1}\).
   Hence (D) and its contrapositive give no restriction on \(h\). In
   particular the earlier assertions \(h\ge13\) and “at least \(49\)
   high-arity boxes at a hole” are withdrawn; they are not necessary
   conditions for a cover of \(Q_{13}\). The correct non-vacuous replacement
   uses the pair-free hole set
   \(H_0=\{x\in H:x\text{ matches no pair box }\{j,13\}\}\): if
   \(H_0\ne\varnothing\), then every \(x\in H_0\) has all \(49\) last-coordinate
   values covered by high-arity boxes, so \(h\ge13\) and \(x\) lies in at
   least \(49\) high-arity boxes; equivalently \(h\le12\Rightarrow H_0=\varnothing\).
   Unlike G1, \(H_0\ne\varnothing\) is a statement about the specific
   pair-projection family, and \(H_0\) may be empty (both known calibrations
   have \(H_0=\varnothing\)). See `.work/p7_highh_round4/REPORT.md`.

3. **Conditional confinement when \(h=1\) at \(n=13\).** If a cover of
   \(Q_{13}\) has exactly
   one high-arity direction through 13, then every hole \(x\) matches pair boxes
   in all twelve coordinates, so \(H\subseteq\prod_{j=1}^{12}P_j\) with
   \(|P_j|\le4\). Adding at most four singleton boxes at coordinate \(1\) then
   gives a general 4-admissible cover of \(Q_{12}\). This is a trivial fact
   (\(q_1=3\le4\)) and is **not** a contradiction: in the conditional extreme
   case
   \(|P_j|=1\) for all \(j\), \(H\) is a single point, so \(A\) covers \(Q_{12}\)
   except one point; after relabelling this is a witness for the open target
   \(P(12,4)\) (so the extreme branch implies \(P(12,4)\), not conversely).
   Nothing here asserts that \(h=1\), or that some \(|P_j|=1\), is necessary
   for a cover. The whole item is conditional on the unproved hypothesis
   \(h=1\).

4. **Calibration.** (M1)–(M2) hold on the verified \(p=5,r=3,n=8\) cover
   (bound \(0.108414550\ldots\) vs. actual hole density
   \(33/44800=0.000736607\ldots\)) and on the verified \(p=7,r=5,n=5\) cover
   (bound \(0.405649038\ldots\) vs. \(0.048611\ldots\)). They do not falsely
   reject known covers. On the \(p=7,r=5,n=5\) row the first-moment bound
   \(0.404575893\ldots\) is slightly smaller than the second-moment bound;
   (M2) is not universally stronger than (M1), only stronger in the target
   range \(13\le n\le20\) checked below.

5. **Remaining gap.** Both (M1)–(M2) and the slice-hole threshold are **upper**
   bounds on the hole density. Their ordered comparison
   \(0.045905\ldots<0.093487\ldots\) is therefore **not** a contradiction. To
   turn (M2) into an exclusion at \(n=13\) one needs a quantitative dimension-12
   gap theorem: every singleton-free 4-admissible family on \(Q_{12}\) has hole
   density \(>0.045905\ldots\). This is far stronger than S6d (which only gives
   nonemptiness) and would in particular rule out \(P(12,4)\), whose witness
   would have holes confined to a slab of density \(1/2457=0.000407\ldots\).
   No such lower bound is available.

## 1. Setup and accepted inputs

Let \(p_1=7<p_2=11<\cdots\) be the consecutive primes. For the target
\(r=4\) put \(q_i=p_i-4\); for a general budget \(r\) the corresponding free
sizes are \(q_i=p_i-r\). Theorem M is stated for arbitrary free sizes.
\[
q_i=p_i-4,\qquad
(q_1,\ldots,q_{13})=(3,7,9,13,15,19,25,27,33,37,39,43,49),
\]
and \(Q_n=\prod_{i=1}^n[q_i]\). A direction is a nonempty subset of \([n]\). In
the free box a family is **singleton-free** (directions of size at least two);
an \(r\)-admissible family has at most \(r\) boxes in every direction. We use:

* the accepted free-box normalization: \(B_n(7)\) has an \(r\)-admissible cover
  iff \(Q_n\) has a singleton-free \(r\)-admissible cover;
* S6d: no singleton-free 4-admissible family covers \(Q_{12}\); hence a
  hypothetical cover in the target has \(n\ge13\);
* the compression normal form: in a minimum-box cover every used direction
  \(S\) has exactly four boxes in every nonempty proper subset of \(S\);
* the elementary prime bound \(q_n=p_n-4>4(n-1)\) for \(n\ge13\)
  (from \(p_n>4n\)).

No SCAL input and no solver status is used in Sections 2 and 3.

For a cover \(\mathcal F\) of \(Q_n\), set
\[
A=\{B\in\mathcal F:n\notin\operatorname{dir}B\},\qquad
H=Q_{n-1}\setminus\bigcup_{B\in A}B,
\]
and let \(V\) be the multiset of projections \(B|_{[n-1]}\) of boxes
\(B\in\mathcal F\) with \(n\in\operatorname{dir}B\). For \(R\ne\varnothing\),
\(R\subseteq[n-1]\), the boxes of \(V\) of direction \(R\) come from the single
original direction \(R\cup\{n\}\), so \(V\) has at most \(r\) boxes in each
direction \(R\): it is \(r\)-admissible but may have singleton directions.
Write \(\nu(x)\) for the number of members of \(V\) containing \(x\in Q_{n-1}\).

**Reload lemma (`[proved]`, elementary).** If \(x\in H\), then
\[
\nu(x)\ge q_n. \tag{1}
\]
Indeed \(x\notin\bigcup A\), so for every \(t\in[q_n]\) the point \((x,t)\)
must be covered by a box containing \(n\). Such a box fixes exactly one value
of coordinate \(n\), and its projection to \(Q_{n-1}\) belongs to \(V\) and
contains \(x\). Distinct \(t\) give distinct original boxes, hence
\((1)\). (The projections may coincide as subsets; \(\nu\) counts the multiset
elements, as required.)

## 2. The second-moment reload theorem

**Theorem M (`[proved]`).** Let \(n\ge2\), \(r\ge1\), let
\(q_1,\ldots,q_n\) be positive integers with \(q_n\ge2\), and let
\(\mathcal F\) be any singleton-free \(r\)-admissible cover of
\(Q_n=\prod_{i=1}^n[q_i]\). (In the target application and calibrations,
\(q_i=p_i-r\).) With \(H,V\) as above and
\(P_k=\prod_{i<n}(1+k/q_i)\),
\[
\frac{|H|}{|Q_{n-1}|}\le \frac{r(P_1-1)}{q_n} \tag{M1}
\]
and
\[
\frac{|H|}{|Q_{n-1}|}\le
 \frac{r^2(P_3-2P_1+1)-r(P_1-1)}{q_n(q_n-1)}. \tag{M2}
\]
In particular (M1) is the first-moment reload bound, and (M2) is the second
factorial-moment reload bound. Both hold without any minimality assumption.

*Proof of (M1).* For every nonempty \(R\subseteq[n-1]\),
\(|V_R|\le r\); a box of direction \(R\) has \(|Q_{n-1}|/\prod_{i\in R}q_i\)
points. Thus
\[
q_n|H|\le\sum_{x\in H}\nu(x)\le\sum_{C\in V}|C|
 \le r|Q_{n-1}|\sum_{\varnothing\ne R\subseteq[n-1]}
   \prod_{i\in R}\frac1{q_i}
 = r(P_1-1)|Q_{n-1}|.
\qquad\square
\]

*Proof of (M2).* Count ordered pairs of distinct members of the multiset \(V\).
For two such members \(C,C'\) with directions \(R,R'\),
\[
|C\cap C'|\le \frac{|Q_{n-1}|}{\prod_{i\in R\cup R'}q_i}. \tag{2}
\]
For a fixed ordered pair of distinct nonempty directions \(R\ne R'\), there are
at most \(r^2\) ordered pairs of boxes. For \(R=R'\), there are at most
\(r(r-1)\) ordered pairs of distinct boxes, and their intersection is either
empty or the common box, of size \(|Q_{n-1}|/\prod_{i\in R}q_i\).

Now
\[
\sum_{\substack{\varnothing\ne R,R'\subseteq[n-1]\\R\ne R'}}
 \prod_{i\in R\cup R'}\frac1{q_i}
 = P_3-3P_1+2,
\]
because
\[
\sum_{\varnothing\ne R,R'} \frac1{\prod_{i\in R\cup R'}q_i}
 =P_3-2P_1+1
\]
(per coordinate: neither, \(R\) only, \(R'\) only, or both, with weights
\(1,\ 1/q_i,\ 1/q_i,\ 1/q_i\)), and the diagonal sum is
\(\sum_{\varnothing\ne R}1/\prod_{R}q_i=P_1-1\). Hence
\[
\begin{aligned}
\sum_{x\in Q_{n-1}}\nu(x)(\nu(x)-1)
 &=\sum_{\text{ordered distinct }C,C'\in V}|C\cap C'| \\
 &\le |Q_{n-1}|\bigl[r^2(P_3-3P_1+2)+r(r-1)(P_1-1)\bigr] \\
 &=|Q_{n-1}|\bigl[r^2(P_3-2P_1+1)-r(P_1-1)\bigr].
\end{aligned}
\]
Since \(\nu(x)\ge q_n\) on \(H\),
\[
q_n(q_n-1)|H|\le\sum_{x\in H}\nu(x)(\nu(x)-1)
 \le\sum_{x\in Q_{n-1}}\nu(x)(\nu(x)-1),
\]
which is (M2). \(\square\)

### 2.1 Exact values at the target dimensions

For \(n=13\) the tail is \(q_1,\ldots,q_{12}\), and
\[
P_1=\frac{998244352}{407103489},\qquad
P_3=\frac{168820736}{15326103},\qquad |Q_{12}|=967837657161375.
\]
The two reload bounds are
\[
\frac{r(P_1-1)}{49}
 =\frac{2364563452}{19948070961}
 =0.118535945486804\ldots,
\]
\[
\frac{r^2(P_3-2P_1+1)-r(P_1-1)}{49\cdot48}
 =\frac{301578556667}{6569564703156}
 =0.045905409306970\ldots .
\]
Thus (M2) allows at most \(44{,}428{,}983{,}794{,}691\) holes, versus
\(114{,}723{,}551{,}769{,}357\) from (M1). The exact rational calculations
are in `moment_bounds.py` / `moment_bounds.json`.

The next dimensions (all values exact rational for the reload bounds; the
last column is the previous uniform slice-hole threshold, computed in
floating point and therefore `[numerical]` except at \(n=13\), where it is the
known \(0.0934879724\ldots\)):

| \(n\) | \(q_n\) | \((M1)\) | \((M2)\) | slice threshold |
|---:|---:|---:|---:|---:|
| 13 | 49 | 0.118535945 | **0.045905409** | 0.093487972 |
| 14 | 55 | 0.109244180 | **0.039379948** | 0.085098223 |
| 15 | 57 | 0.108603533 | **0.039324115** | 0.085359890 |
| 16 | 63 | 0.101098101 | **0.034381571** | 0.078823020 |
| 17 | 67 | 0.097518963 | **0.032270382** | 0.076017095 |
| 18 | 69 | 0.096970884 | **0.032187471** | 0.076114949 |
| 19 | 75 | 0.091279105 | **0.028740405** | 0.071000580 |
| 20 | 79 | 0.088487915 | **0.027213995** | 0.068788042 |

So numerically (M2) is strictly stronger than the truncated slice-hole
inequality for \(13\le n\le20\). The slice threshold is an upper bound on the
*uniform* hole density as well; it is not a lower bound. Consequently the
table contains **no contradiction**.

The theorem is not special to the last coordinate: applying it to the
subfamily avoiding any coordinate \(i\), with the tail \(\{q_j:j\ne i\}\),
gives the same bound with \(q_i\) in place of \(q_n\) and
\(P_k^{(-i)}=\prod_{j\ne i}(1+k/q_j)\). At \(n=13\) the resulting exact
upper bounds for coordinates \(1,\ldots,13\) are
\(7.660043,\ 1.716848,\ 1.100104,\ 0.566176,\ 0.435313,\ 0.280578,
0.167306,\ 0.144547,\ 0.098505,\ 0.079055,\ 0.071424,\ 0.059140,\ 0.045905\),
so the last coordinate is the strongest. (These are exact rational bounds
displayed in floating point; the first three are \(>1\).) The all-coordinate
version is a new family of necessary inequalities; the last coordinate gives
the strongest of these moment bounds at \(n=13\).

**Why the second moment is a new mechanism.** The earlier barriers for the
all-\(n\) problem were: (i) direction-marginal LP/measure/entropy arguments
are fractionally feasible from \(n\ge6\); (ii) pair-only replacement is false;
(iii) roof/first-moment bounds are upper bounds only and old S6d weights are
far from a Farkas certificate. Theorem M uses none of these linear
direction-marginal constraints. It uses the **joint intersection of pairs of
projected boxes** (a second factorial moment), which is nonlinear and
position-sensitive, together with the exact last-coordinate multiplicity
\(\nu(x)\ge q_n\) forced by the reload. It does apply to all general
(singleton-free) covers and all arities. It nevertheless remains an **upper**
bound on \(|H|\), so it cannot by itself exclude a cover.

### 2.2 Calibration on the two verified covers

The theorem holds for every \(r\) and every sized box, not just \(p=7,r=4\).
We checked it exactly on the two mandatory known covers:

| witness | free tail | \(r\) | \((M2)\) bound | actual hole density | holds? |
|---|---|---:|---:|---:|---|
| \(p=5,r=3,n=8\) | \(q_1,\ldots,q_7=(2,4,8,10,14,16,20)\) | 3 | \(222033/2048000=0.108414551\) | \(2112/2867200=33/44800=0.000736607\) | yes |
| \(p=7,r=5,n=5\) | \(q_1,\ldots,q_4=(2,6,8,12)\) | 5 | \(675/1664=0.405649038\) | \(0.048611\ldots\) (from `p7_obstruction_weight`) | yes |

For the \(p=7,r=5,n=5\) row, (M1) gives \(0.404575893\ldots\), slightly
smaller than the displayed (M2) value \(0.405649038\ldots\); the second
moment is not universally stronger than the first. Both still exceed the
actual hole density.

For the \(p=5\) row the actual number is the \(A_8\)-hole set of size \(2112\)
inside \(Q_7\) of size \(2{,}867{,}200\) (data from the accepted calibration
`.work/p7_obstruction_slice/REPORT.md`). The bounds are loose but contain the
truth, so no known cover is falsely rejected.

## 3. Pointwise pair matching and the high-arity dichotomy

Fix a cover and a hole \(x\in H\) as above. Let

* \(m(x)\) be the number of pair boxes \(\{j,n\}\) matching \(x\) (value
  \(x_j\) at coordinate \(j\));
* \(g(x)\) be the number of high-arity boxes (direction size at least three)
  containing \(n\) that match \(x\).

**Lemma P (`[proved]`, elementary).** For every \(x\in H\),
\[
m(x)+g(x)\ge q_n. \tag{3}
\]
Indeed every one of the \(q_n\) values of the last coordinate at \(x\) must be
covered by a box containing \(n\); pair boxes are counted by \(m(x)\) and
high-arity boxes by \(g(x)\), and a box fixes one last value. \(\square\)

In particular \(g(x)\ge q_n-m(x)\ge q_n-4(n-1)=d_n\), recovering the accepted
last-coordinate roof theorem; (3) is strictly sharper pointwise because it
keeps the actual pair matching count.

Let \(h\) be the number of distinct used high-arity directions containing \(n\),
and let \(\Omega\subseteq[q_n]\) be the set of last-coordinate values attained by
those boxes. Then \(|\Omega|\le r h\) (at most \(r\) boxes per direction). For
\(x\in H\), every \(t\in[q_n]\setminus\Omega\) must be covered by a matching
pair box, so
\[
m(x)\ge q_n-|\Omega|\ge q_n-rh. \tag{4}
\]

**Theorem D (`[proved]`).** If \(h<\lceil q_n/r\rceil\), then \(A\) together
with the projections of all pair boxes \(\{j,n\}\) is a general
\(r\)-admissible cover of \(Q_{n-1}\). Equivalently, if no general
\(r\)-admissible cover of \(Q_{n-1}\) exists, then
\[
h\ge\Bigl\lceil\frac{q_n}{r}\Bigr\rceil. \tag{5}
\]
*Proof.* If \(h<\lceil q_n/r\rceil\), then \(rh<q_n\), hence
\(q_n-rh>0\). By (4) (with \(4\) replaced by \(r\)), every \(x\in H\) matches at least one pair box
\(\{j,n\}\). The projection of such a pair box is a singleton box of
direction \(\{j\}\) on \(Q_{n-1}\). Adding all these projected pair boxes to
\(A\) covers \(H\) as well as \(Q_{n-1}\setminus H\), and the resulting family
is a general \(r\)-admissible family (singleton directions are allowed, at most
\(r\) per \(\{j\}\), and \(A\) has at most \(r\) per non-singleton direction).
\(\square\)

**Vacuousness in the target (important correction).** For \(r=4\), every
\(Q_{n-1}\) with \(n\ge2\) has a general 4-admissible cover: \(q_1=3\le4\),
and the three singleton boxes of direction \(\{1\}\) cover all of \(Q_{n-1}\).
Hence \(G_{n-1}\) is false for every \(n\), and (5) yields no necessary
condition. In particular, the earlier statements “\(h\ge13\)” and “if G1 held,
a hole would be covered by at least \(49\) high-arity boxes” are withdrawn as
target obstructions. Statement (D) itself remains true as a general
implication, but it is vacuous for this problem. The previously displayed
\(13\cdot3\) count analyzed a hypothetical case that cannot be invoked as a
necessary alternative and is withdrawn with it.

**Non-vacuous replacement (from `.work/p7_highh_round4/REPORT.md`).** Put
\[
H_0=\{x\in H:x\text{ matches no pair box }\{j,n\}\}
   =H\setminus\bigcup_{j}\{\text{projections of }\{j,n\}\text{-boxes}\}.
\]
If \(H_0\ne\varnothing\), then for every \(x\in H_0\) all \(q_n\)
last-coordinate values must be covered by high-arity boxes, so
\(g(x)\ge q_n\) and \(h\ge\lceil q_n/r\rceil\); equivalently
\(h<\lceil q_n/r\rceil\Rightarrow H_0=\varnothing\). At \(n=13,r=4\),
\(H_0\ne\varnothing\Rightarrow h\ge13\) and \(g(x)\ge49\). This is the correct
conditional statement. It does not assert that \(H_0\ne\varnothing\) must hold,
and it does not rely on G1.

### 3.1 What happens when \(h=1\)

Suppose a hypothetical cover of \(Q_{13}\) has exactly one high-arity direction
through 13. Then \(|\Omega|\le4\), so by (4) every \(x\in H\) has
\(m(x)\ge45\). At most four matching pair boxes can be supported on a given
coordinate \(j\), so \(x_j\) must belong to the set \(P_j\) of \(j\)-values
appearing among the pair boxes \(\{j,13\}\) for all twelve \(j\)'s:
\[
H\subseteq\prod_{j=1}^{12}P_j,\qquad |P_j|\le4. \tag{6}
\]
Since \(A\) uses no singleton directions, adding the \(|P_1|\le4\) singleton
boxes \(\{1\}\) with values in \(P_1\) covers all points of \(H\) (every hole
has \(x_1\in P_1\)). The result is a general 4-admissible cover of \(Q_{12}\).
Since \(q_1=3\le4\), general 4-admissible covers of \(Q_{12}\) exist trivially;
this step is not a contradiction. The content of (6) is only the conditional
confinement of holes under the extra hypothesis \(h=1\).

In the extreme subcase \(|P_j|=1\) for every \(j\), (6) says \(H\) is contained
in a single point. Here \(H\ne\varnothing\), because otherwise \(A\) would be a
singleton-free 4-admissible cover of \(Q_{12}\), contradicting S6d. Thus
\(H\) is a single point. Then \(A\) is a singleton-free 4-admissible family on
\(Q_{12}\) covering
all points except one. After a coordinatewise relabelling, this is a witness
for the open target \(P(12,4)\) (a 4-admissible family on \(B_{12}\) covering
 \(\{x:(x_1,x_2,x_3,x_4)\ne(0,0,0,0)\}\)). Thus the extreme branch implies
\(P(12,4)\) (one direction only). Moreover, \(P(12,4)\) implies a
cover of \(B_{13}(7)\) by adding coordinate 13 and using
\(q_{13}=49\le15\cdot4=60\) slab boxes (`.work/p8_struct/REPORT.md`), hence
would give \(r^*_\infty(7)=4\). Therefore this extreme branch is not a
contradiction to the target; it is one of the open routes to the opposite
value.

## 4. Why this is not yet an all-\(n\) obstruction

The missing input is now explicit. (M2) says that, in any cover at \(n\), the
avoiding family \(A\) has hole density at most
\[
\delta_2(n):=
\frac{r^2(P_3-2P_1+1)-r(P_1-1)}{q_n(q_n-1)}. \tag{7}
\]
Hence a cover at \(n\) is impossible as soon as every singleton-free
4-admissible family on \(Q_{n-1}\) has hole density \(>\delta_2(n)\). At
\(n=13\) that lower bound would have to exceed \(0.0459054\ldots\). S6d only
proves the hole density is positive; the quantitative S6d extraction under
its finite ansatz (`.work/p12_quant/REPORT.md`) gives only
\(663{,}803{,}636/967{,}837{,}657{,}161{,}375\approx6.86\times10^{-7}\), and
even that is restricted to the 994 terminal certificates, not all families.
So the required gap theorem is not remotely available.

A quantitative gap \(>0.0459054\) at dimension 12 would be very strong. In
particular it would rule out \(P(12,4)\), because a \(P(12,4)\) witness leaves
only the slab \(x_1=x_2=x_3=x_4=0\), whose density is
\[
\frac{1}{q_1q_2q_3q_4}=\frac1{2457}=0.000406999\ldots .
\]
Thus any such gap theorem is stronger than eliminating the \(P(12,4)\) route to
\(r^*_\infty(7)=4\). It is not implied by the first-moment/SCAL methods, and
it is not known.

**What the new results avoid.** (M2) is not a direction-marginal/entropy
inequality, does not assume pair-only replacement, is not a SCAL statement,
does not use the old 994-table weights, and is not a finite solver status. It
does genuinely charge the last-coordinate projection reload through the
multiplicity \(q_n\) and through pair intersections. What it cannot do is
produce a lower bound on the hole set. This is the same fundamental asymmetry
as in the earlier roof and slice-hole bounds.

## 5. Failure modes and corrections recorded here

1. **Do not read \(0.045905<0.093488\) as a contradiction.** Both are upper
   bounds on the same density. A smaller upper bound only says a hypothetical
   cover must have even fewer holes; it does not rule it out.
2. **Do not infer \(\delta\ge0.093488\) from the slice-hole inequality.** (SH)
   is still an upper bound; the report `.work/p7_obstruction_weight/` is
   explicit that the missing input is a lower bound.
3. **The roof theorem alone is vacuous at \(n=13\).** Its first-moment bound
   using only high-arity boxes has coefficient \(4P^{\ge2}\approx1.941\),
   divided by \(d_{13}=1\), so it gives nothing. The strength of (M2) comes from
   the full projection multiset \(V\) (including pair projections) and from the
   second moment, not from the high-arity-only roof capacity.
4. **The first-moment full projection bound is older than it looks.** (M1) is
   the un-truncated crude form of the coordinate slice-hole inequality, with
   value \(0.118536\ldots\); the truncated slice bound \(0.093488\ldots\) is
   slightly stronger. The genuinely new inequality is (M2).
5. **Calibration is mandatory.** Both known covers satisfy (M1)–(M2) with
   large margin, but (M2) is loose there. No claim is made that (M2) is sharp
   at \(n=13\).
6. **G1 is false, not open.** A general 4-admissible cover of \(Q_{n-1}\) is
   provided by the singleton direction \(\{1\}\) alone, because
   \(q_1=3\le4\). Thus the contrapositive of Theorem D has a false hypothesis
   for every target dimension, and neither \(h\ge13\) nor a \(49\)-fold
   high-arity multiplicity at a hole may be asserted as a necessary condition.
   The only G1-independent structural statement here is the conditional
   \(h=1\) confinement.

## 6. Files and reproduction

All files are new in `.work/p7_alln_round3/` and use only the Python standard
library and exact `fractions.Fraction` arithmetic; no solver, no NumPy, and no
network access are needed.

The original scratch command used
`python3 .work/p7_alln_round3/moment_bounds.py`. In this archive, from the
repository root run `python3 research/p7_recent_structural/evidence/moment_bounds.py`;
the script writes `moment_bounds.json` next to itself.

* `moment_bounds.py` — computes (M1), (M2), the high-arity second-moment
  variant, the slice thresholds (numerically for \(n\ge14\)), and the two
  calibration checks. It writes `moment_bounds.json` and prints a summary.
* `moment_bounds.json`, `moment_bounds.out` — saved exact rational certificates
  and output.
* `REPORT.md` — this report.
* `CORRECTION_20261228_G1.md` — standalone notice of the G1 correction.
* `REPORT.sha256` — SHA-256 of this report.

The slice-hole thresholds in the table were computed in IEEE double precision
by the same script (labelled `[numerical]`); the \(n=13\) value
\(0.0934879724\ldots\) agrees with the previously recorded exact-threshold
value.

## 7. Evidence labels

* `[proved]` Theorem M, (M1), (M2); Lemma P; Theorem D (valid, but vacuous in
  the target); the conditional confinement (6); the extreme \(P(12,4)\)
  implication (the last uses the accepted spare-coordinate extension of
  `.work/p8_struct/REPORT.md` as an input).
* `[proved]` G1 is false: \(q_1=3\le4\), and the three singleton boxes of
  direction \(\{1\}\) cover \(Q_{n-1}\) for every \(n\ge2\). Therefore (D)/(5)
  yield no necessary condition in the target.
* `[verified]` The exact rational values at \(n=13\), the exact (M1)/(M2)
  bounds for \(13\le n\le20\), the exact calibrations on the \(p=5,r=3,n=8\)
  and \(p=7,r=5,n=5\) witnesses.
* `[numerical]` The slice-hole thresholds at \(n=14,\ldots,20\); the statement
  that (M2) is numerically stronger than the slice threshold on this range.
* `[open]` A lower bound on the hole density of a singleton-free 4-admissible
  family on \(Q_{12}\) exceeding \(0.0459054\ldots\); \(P(12,4)\); any
  all-\(n\) obstruction; \(r^*_\infty(7)\in\{4,5\}\).

The official Erdős–Selfridge / Erdős #7 problem is unrelated and remains open.
