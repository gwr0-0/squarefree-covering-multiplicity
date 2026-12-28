# Recent \(p=7\) structural bounds, corrections, and tested boundaries

**Date:** 2026-12-28. **Status:** intermediate research record; it does not
change the accepted value of \(r^*_\infty(7)\).

The accepted main conclusions remain

\[
r_7^*(n)=5\quad(5\le n\le12),\qquad
\boxed{4\le r^*_\infty(7)\le5},\qquad
r^*_\infty(7)\ \texttt{[open]}.
\]

No 4-admissible cover was constructed at any \(n\ge13\), and no general
all-\(n\) obstruction was proved. This package collects the valid
intermediate statements and the corrected or failed routes from the session.
The great majority of the underlying working files are in deterministic
scratch directories; the reports and small key checkers are copied into
`evidence/`. These are archived working reports; where a later correction
supersedes a sentence, a correction banner is placed at the top of the
archived copy and the authoritative statement is in this report.

## 1. Last-coordinate structure of a 4-cover

Let \(Q_n=\prod_{i=1}^n[q_i]\), \(q_i=p_i-4\).

**[proved] Forced last-coordinate high-arity direction.** At \(n=13\),
where \(q_{13}=49>48\), every singleton-free 4-admissible cover of \(Q_{13}\)
uses a direction \(T\cup\{13\}\) with \(|T|\ge2\). More generally, the same
argument applies at the least dimension \(n\ge13\) admitting a cover, with
\(q_n>4(n-1)\). It does **not** apply at a nonminimal \(n\): a cover at
\(n-1\) lifts to \(n\) without using coordinate \(n\). The argument combines
the accepted dimension-12 obstruction (or, at minimal \(n\), the absence of a
cover at \(n-1\)) with the singleton-overload count. It does not determine
which triple or how many such directions are used. See
`evidence/p7_n13_higharity_REPORT.md`.

**[proved] Last-coordinate roof theorem.** Let \(\mathcal F\) be a
singleton-free 4-admissible cover of \(Q_n\) at the minimal dimension \(n\ge13\)
for which one exists. Let \(A\) be the subfamily whose directions avoid \(n\),
let \(H\subseteq Q_{n-1}\) be the holes of \(A\), and let \(G\) be the
projections to \(Q_{n-1}\) of boxes containing \(n\) whose original direction
has size at least three. Then \(G\) is 4-admissible, every \(x\in H\) is
covered by at least
\[
d_n=p_n-4n\ge1
\]
members of \(G\), and \(A\cup G\) is an 8-admissible cover of \(Q_{n-1}\).
The independent audit checked the definitions, multiplicities, saturation and
containment-avoidance conclusions. See
`evidence/p7_obstruction_slice_REPORT.md` and
`evidence/p7_roof_audit_REPORT.md`.

**[proved, conditional on SCAL] Fiber-average inequality.** For any
coordinate \(i\) and any schedule \(c\) in the accepted comparison range,
\[
q_i\bigl(1-U^{(-i)}(c)\bigr)
\le 4\left(\prod_{j\ne i}\left(1+\frac{c_j}{q_j}\right)-1\right).
\]
The finite-stage case uses the audited stage-union form, not the withdrawn
slice-budget or free-box averaging arguments. Numerically the threshold is
still far from the known upper values, so it does not close dimension 13.

## 2. Unconditional reload upper bounds on holes

**[proved] Moment-reload inequalities.** Let a singleton-free
\(r\)-admissible family cover \(Q_n\); let \(A\) be the boxes avoiding
coordinate \(n\), and let \(H\) be the holes of \(A\) in \(Q_{n-1}\). For a
point \(x\in H\), all \(q_n\) values at coordinate \(n\) must be supplied by
boxes containing \(n\). With
\[
P_k=\prod_{i<n}\left(1+\frac{k}{q_i}\right),
\]
counting the projected boxes through a hole with multiplicity (as a multiset)
gives
\[
\frac{|H|}{|Q_{n-1}|}
\le \frac{r(P_1-1)}{q_n},
\]
and the second factorial moment gives the bound
\[
\frac{|H|}{|Q_{n-1}|}
\le
\frac{r^2(P_3-2P_1+1)-r(P_1-1)}{q_n(q_n-1)}.
\]
At \(n=13,r=4\) these are
\[
0.118535945486804\ldots,\qquad
\frac{301578556667}{6569564703156}
=0.045905409306970\ldots .
\]
Both are **upper** bounds on hole density. They are unconditional and do not
use the trivial-cover error discussed next. See
`evidence/p7_alln_round3_REPORT.md`.

**High-arity-only refinement.** Put
\[
H_0=\{x\in Q_{12}:x\text{ is covered by neither }A\text{ nor any projection
of a pair box }\{j,13\}\}.
\]
If \(H_0\ne\varnothing\), only high-arity projected boxes can cover its
reload points. Counting those boxes gives
\[
\frac{|H_0|}{|Q_{12}|}\le0.0396145705\ldots,\qquad
\frac{|H_0|}{|Q_{12}|}\le
\frac{6702762978479}{401049008041500}
=0.0167130771\ldots .
\]
In particular, \(H_0\ne\varnothing\) forces at least
\(\lceil49/4\rceil=13\) high-arity directions through coordinate 13.
The bound is still only an upper bound; both calibrated witnesses have
\(H_0=\varnothing\). See `evidence/p7_highh_round4_REPORT.md` and the appended
audit in `evidence/p7_roof_audit_REPORT.md`.

**Correction: the general-cover alternative is trivial.** The statement
“\(Q_{12}\) has no general 4-admissible cover when singleton directions are
allowed” is false: \(q_1=3\le4\), so the three boxes of direction \(\{1\}\)
with \(x_1=0,1,2\) already cover \(Q_{12}\). Consequently earlier conditional
claims of the form “if no general cover exists, then \(h\ge13\) and some hole
has multiplicity at least 49” were vacuous and are withdrawn. The valid
unconditional replacement is the \(H_0\ne\varnothing\) statement above.

## 3. A block-lift obstruction

**[proved] Block-lift obstruction.** Partition each coordinate
\([q_i]\) into blocks of size one or two, and let \(m_i\) be the number of
size-two blocks. If \(m_i\ge i\) for every \(i\), no singleton-free
4-admissible block-lifted family covers \(Q_n\) for any \(n\). Indeed, a
greedy choice inside size-two blocks makes every high-arity block pattern
have weight at least \(2^3=8>4\), while each earlier pair direction can
forbid at most one size-two block of the next coordinate. For the standard
partition into pairs plus one leftover, \(m_i=(q_i-1)/2\ge i\); hence every
fully paired block lift is impossible. This is a restricted-class theorem,
not a general obstruction: an actual family uses singleton blocks, where
\(m_i=0\) and the hypothesis fails. See
`evidence/p7_asymptotic_r3_REPORT.md`.

## 4. Finite conditional and search boundaries

These are recorded so that later work does not revive them as positive
claims.

- **[proved, conditional on SCAL] Cap-3 route excluded through \(n=37\).**
  A singleton-free 3-admissible cover of \(Q_n\) would give a 4-admissible
  cover of \(B_n(7)\) after adding four singleton boxes per coordinate.
  The accepted \(r=3\) SCAL inequality applied to the side lengths \(q_i=p_i-4\)
  gives an exact rational schedule with \(U_{37}<1\)
  (\(0.999627083622075\ldots\)), hence excludes this route for \(n\le37\).
  Numerical search finds \(U_{38}>1\); the first untested target is
  therefore \(n=38\). This proves no such cap-3 cover through 37, not the
  absence of general 4-covers. Exact certificate:
  `evidence/certificate_n37.json`, `verify_certificate.py`.
- **[verified] Exact fibre-union obstruction for fixed relaxed-\(P(12,4)\)
  candidates.** For an avoiding-13 family \(A\) and a finite set \(F\) of
  \(A\)-holes in \(Q_{12}\), any containing-13 family \(B\) with the four-box
  direction cap can cover all of \(F\times[49]\) only if
  \[
  U(F):=\sum_{\varnothing\ne T\subseteq[12]}
  4\max_p\#\{x\in F:x_T=p\}\ge49|F|.
  \]
  Each of the eleven round-4 candidates fails on 2000 verified holes
  (ratio \(0.4238\)–\(0.4438\)); all 22,000 holes and all \(U\)-values were
  rechecked. The best candidate still has about \(7.18\%\) holes on fresh
  points, while a viable product-hole target would require \(A\) to cover at
  least \(99.8372\%\) of \(Q_{12}\). Thus this relaxed route did not bypass
  \(P(12,4)\). This is a fixed-family and search boundary, not an all-cover
  exclusion. See `evidence/p7_relaxed_p12_REPORT.md` and
  `evidence/p7_relaxed_p12_round6_REPORT.md`.
- **[searched]/[verified] CEGIS and fixed-target boundaries.** At \(n=13\),
  real-box CEGIS for all pairs plus all through-13 directions of arity up to
  13 produced exact holes every round and no cover. For the fixed 312-box
  pair family, exact union bounds and lazy-witness CEGIS with triples plus
  quads found holes every round; neither that prescribed through-13 family
  nor the fixed pair family plus triples and quads was excluded.
  For \(P(12,4)\), all sampled candidates were disproved by an exact SAT hole
  oracle. An earlier optimizer log reporting 0 holes on a 100,000-point
  training pool was invalid because of a bug that cleared selected boxes;
  corrected saved candidates that genuinely reached 0 on their finite
  training pools still had about 9% holes on fresh points. A training-pool
  zero is not coverage.

## 5. Corrections and retractions

The following previously recorded or intermediate claims must not be cited:

1. **\(G_1\) is false, not open**, for the trivial reason in Section 2.
2. **The old `.work/s6d_sliceavg` private-charge bound is incomplete.** The
   bound \(L_{\mathrm{tot}}\le4\Pi S(w)\) omits private directions whose
   prefix is empty; the valid replacement is
   \[
   L_{\mathrm{tot}}\le 4\Pi S(w)+4W(\Pi-1)\le4\Pi(S(w)+W).
   \]
   The negative conclusion that all 994 old tables fail is unchanged, but
   the old sufficient condition cannot be cited in its uncorrected form.
3. The “product-box density” \(0.0145213\ldots\) is not a lower bound for
   \(|H_0|\); no nontrivial lower bound of that product-box size is
   available, only the upper bounds in Section 2.
4. CEGIS/training-pool zero holes and solver `INFEASIBLE` statuses are not
   coverage or exclusion certificates unless an exact argument is supplied.

## 6. What is unchanged

The accepted finite dimension-12 obstruction and the bracket
\[
4\le r^*_\infty(7)\le5
\]
are unchanged. No new 4-admissible cover at any \(n\ge13\) was constructed,
and no all-\(n\) obstruction for general covers was proved. The official
Erdős–Selfridge / Erdős #7 problem remains a different open problem.
