> **Archive note (2026-12-28).** This is a historical working report.
> Statements below that P(12,4) is open or untouched describe its state when
> the report was written. The final robust-only exclusion is recorded in
> [`STATUS.md`](../../../STATUS.md#s12) and
> [`research/rstar7_p12_exclusion/REPORT.md`](../../rstar7_p12_exclusion/REPORT.md).

# Algebraic / polynomial routes on the \(p=7,r=4\) all-\(n\) problem

*Scratch subagent `theory-algebra`, 2026-12-28. All new files are in
`.work/theory_algebra/`. No Git-tracked file was modified, staged, committed
or pushed. This is the squarefree box-cover checkpoint, not the official
Erdos--Selfridge / Erdos #7 odd-covering problem.*

## 0. Bottom line

**No all-\(n\) exclusion of general 4-admissible covers and no 4-admissible
cover at \(p=7,n\ge13\) was proved.** The accepted bracket is unchanged:
\[
r_7^*(n)=5\ (5\le n\le12),\qquad
4\le r^*(7)\le5,\qquad r^*(7)\ \texttt{[open]}.
\]

The main new statements are a polynomial **load theorem** (a necessary
condition, not an exclusion), its **coordinate-avoidance corollary**, and two
counterexamples showing why the natural arity-reduction route is unavailable:

1. **Polynomial 2-orientation load theorem.** Let \(\mathcal F\) be a family of
   boxes on \(Q_n=\prod_{i=1}^n[q_i]\), at most four boxes of each direction,
   whose union covers \(Q_n\). For **every** choice of a two-element set
   \(R(T)\subset T\) for each used direction \(T\), there is a coordinate
   \(i\in[n]\) such that
   \[
   2\,\ell_i\ge q_i,\qquad
   \ell_i=\#\{T:i\in R(T)\}. \tag{PL}
   \]
   Equivalently, no 2-orientation can satisfy \(\ell_i\le\lfloor(q_i-1)/2\rfloor\)
   for all \(i\). A cap-\(k\) version replaces \(2\) by
   \(d(k)=\min\{d:\binom{d+2}{2}>k\}\).
2. **Avoid-one-coordinate corollary.** With \(G\) the 2-shadow of the support
   (defined precisely in §1), a 4-admissible cover of \(Q_n\) must satisfy
   \[
   \exists j\in\{2,\dots,n\}:\qquad q_j\le 2^{\deg_G(j)+1}. \tag{PA}
   \]
   In particular, if \(q_j>2^{\deg_G(j)+1}\) for all \(j\ge2\), no cover exists.
   This is an existential statement about one coordinate, not a lower bound
   on every coordinate.
3. **The local-projection reduction is false at \(r=4\).** For
   \(q=(3,3,5)\), \(r=4\) there is an explicit 16-box 4-admissible cover
   (all 45 points enumerated), but no pair-only 4-cover because
   \(4(\frac19+\frac1{15}+\frac1{15})=\frac{44}{45}<1\). Thus the local
   projection question isolated in `.work/alln_independence/REPORT.md` §6 has
   a negative answer.
4. **The accepted \(p=5,r=3\) cover has the same obstruction even under the
   greedy-growth condition.** Its \(q=(2,4,8,10,14,16,20,26)\) satisfies
   \(q_k>3(k-1)\) for \(2\le k\le8\), so pair-only 3-covers are excluded by the
   greedy extension, yet the general 3-admissible cover exists (using all 247
   non-singleton directions).
5. **The polynomial condition does not close \(n=13,14\).** At \(n=13\), the
   maximum of \(\sum_T1/Q_T\) over supports admitting a 2-orientation under
   \(\ell_i\le\lfloor(q_i-1)/2\rfloor\) is numerically
   \(0.15672443020471152\ldots\); adding the exact total weight of all
   directions of size at least 5,
   \(\frac{7785342679}{5231554903575}=0.00148815081223364\ldots\), gives
   \(0.158212581016945\ldots<1/4\). Since capacity requires
   \(\sum_T b_T/Q_T\ge1\) with \(b_T\le4\), this shows that at \(n=13\) the
   polynomial claim is **weaker** than the first-moment capacity bound. The
   same computation at \(n=14\) gives \(0.162277474853083\ldots<1/4\).
6. **No fractional-cover lower bound is claimed.** The explicit fractional
   4-cover of `.work/alln_independence/REPORT.md` §2 is accepted. The
   polynomial theorem uses actual boxes with at most four patterns per
   direction and only yields necessary support-load inequalities.

## 1. Definitions and quantifiers

Let
\[
Q_n=\prod_{i=1}^n[q_i],\qquad [q_i]=\{0,1,\dots,q_i-1\}.
\]
A direction is a set \(T\subseteq[n]\) with \(|T|\ge2\). A box of direction
\(T\) is \(B(T,a)=\{x\in Q_n:x_i=a_i\text{ for all }i\in T\}\) for a pattern
\(a\in\prod_{i\in T}[q_i]\). A 4-admissible family \(\mathcal F\) has at most
four boxes of each direction; it covers if \(\bigcup_{B\in\mathcal F}B=Q_n\).
Write
\[
A_T=\{a\in\prod_{i\in T}[q_i]:B(T,a)\in\mathcal F\},\qquad
\Delta=\{T:A_T\ne\emptyset\},\qquad b_T=|A_T|\le4.
\]
The same notation applies to \(p=7\) with \(q_i=p_i-4\) (equivalently, to
singleton-free covers of \(Q_n\)).

**2-shadow.** Let \(G=([n],E)\) be the graph with
\[
\{i,j\}\in E \iff \exists T\in\Delta \text{ with }\{i,j\}\subseteq T.
\]
Thus \(G\) records pairs that **co-occur in some used direction**, not only
used pair directions. \(\deg_G(j)=|\{i\ne j:\{i,j\}\in E\}|\).

**2-orientation.** For each \(T\in\Delta\), choose a two-element subset
\(R(T)\subset T\). Put
\[
\ell_i(R)=\#\{T\in\Delta:i\in R(T)\}.
\]
The theorem quantifies over **all** choices of \(R\). The index \(i\) in
(PL) may depend on \(R\); it is not a fixed coordinate in advance.

## 2. Polynomial load theorem

### 2.1 Bivariate interpolation lemma

For any \(k\ge1\) let
\[
d(k)=\min\{d\in\mathbb Z_{\ge0}:\binom{d+2}{2}>k\}.
\]
(For \(k=1,2\): \(d=1\); for \(k=3,4,5\): \(d=2\); for \(k=6,7,8,9\): \(d=3\).)
For any two coordinates and any at most \(k\) points in their product, there is
a nonzero bivariate polynomial of total degree at most \(d(k)\) vanishing at
those points. Indeed, the space of bivariate polynomials of degree at most
\(d\) has \(\binom{d+2}{2}\) monomials, and at most \(k\) point evaluations
impose at most \(k\) homogeneous linear conditions on the coefficients. Since
\(\binom{d+2}{2}>k\), a nonzero kernel vector exists. In particular, for
\(k=4\), \(d=2\) and the space has dimension \(6>4\).

### 2.2 Grid Nullstellensatz (individual-degree form)

**Lemma.** Let \(P\in\mathbb R[x_1,\dots,x_n]\) be nonzero and vanish at every
point of \(Q_n\). Then
\[
\exists i\in[n]:\quad \deg_{x_i}P\ge q_i. \tag{GN}
\]

*Proof.* If \(\deg_{x_i}P<q_i\) for every \(i\), proceed by induction on \(n\).
For each fixed \(x_1,\dots,x_{n-1}\), the univariate polynomial
\(x_n\mapsto P(x_1,\dots,x_n)\) has degree \(<q_n\) and \(q_n\) roots, hence
is identically zero. Thus every coefficient (a polynomial in the other
variables, still of individual degrees below \(q_i\)) vanishes on the smaller
grid. By induction all coefficients vanish, so \(P=0\), contradiction. ∎

The analogous **total-degree** statement with bound \(\sum_i(q_i-1)\) is false
in this vanishing-everywhere form: for \(q=(3,7)\), the polynomial
\(\prod_{a=0}^2(x_1-a)\) has degree \(3<8\) and vanishes on all of \(Q_2\).
The proofs below must and do use the individual-degree form.

### 2.3 Cap-4 theorem

**Theorem (polynomial 2-orientation load).** Let \(\mathcal F\) be a
4-admissible family on \(Q_n\). For every 2-orientation \(R\) of \(\Delta\),
\[
\exists i\in[n]:\quad 2\ell_i(R)\ge q_i. \tag{PL}
\]
Equivalently, if there exists a 2-orientation with
\(2\ell_i(R)<q_i\) for all \(i\), then \(\mathcal F\) does not cover \(Q_n\).

*Proof.* For each \(T\in\Delta\), project the at most four patterns \(A_T\) to
the two coordinates \(R(T)\). By Lemma 2.1, choose a nonzero bivariate
polynomial \(g_T\) of total degree at most two vanishing at all projected
patterns. Define
\[
P(x)=\prod_{T\in\Delta}g_T(x_{R(T)}).
\]
If \(x\) is in a box of direction \(T\), then \(x_{R(T)}\) is the corresponding
projected pattern, so \(g_T(x_{R(T)})=0\); hence \(P\) vanishes at every
covered point. If \(\mathcal F\) covers \(Q_n\), then \(P\) vanishes on all of
\(Q_n\). The ring \(\mathbb R[x_1,\dots,x_n]\) is an integral domain and each
factor \(g_T\) is nonzero, so \(P\ne0\). By Lemma 2.2, some coordinate
satisfies \(\deg_{x_i}P\ge q_i\). On the other hand
\[
\deg_{x_i}P\le2\#\{T\in\Delta:i\in R(T)\}=2\ell_i(R),
\]
because a bivariate polynomial of total degree at most two has degree at most
two in each of its two variables. This gives (PL). ∎

**Cap-\(k\) form.** If \(b_T\le k\) for every \(T\in\Delta\), choose
\(g_T\) of total degree at most \(d(k)\) by Lemma 2.1. The same proof gives
\[
\forall R\ \exists i:\quad d(k)\,\ell_i(R)\ge q_i. \tag{PL}_k
\]
The cap-4 statement is (PL) with \(d(4)=2\). Note \(d(3)=d(5)=2\) as well, so
the same degree-two theorem directly applies to cap-3 and cap-5 covers.

## 3. Consistency with all accepted witnesses

The script `check_witness_conditions.py` reads the accepted witness files,
counts their used non-singleton directions, chooses \(d(k)\) from the actual
cap \(k\), and checks the load condition. For every accepted witness the check
is already forced by the elementary count
\[
2|\Delta|>\sum_i\left\lfloor\frac{q_i-1}{d(k)}\right\rfloor:
\]
if all \(\ell_i\le\lfloor(q_i-1)/d(k)\rfloor\), summing over directions
would give \(2|\Delta|=\sum_i\ell_i\le\sum_i\lfloor(q_i-1)/d(k)\rfloor\).
The values are:

| accepted witness | \(q\) | cap \(k\) | \(d(k)\) | \(|\Delta|\) | \(2|\Delta|\) | \(\sum_i\lfloor(q_i-1)/d(k)\rfloor\) |
|---|---|---:|---:|---:|---:|---:|
| \(p=5,r=3,n=8\) | \((2,4,8,10,14,16,20,26)\) | 3 | 2 | 247 | 494 | 42 |
| \(p=7,r=5,n=5\) | \((2,6,8,12,14)\) | 5 | 2 | 17 | 34 | 16 |
| \(p=11,r=7,n=9\) | \((4,6,10,12,16,22,24,30,34)\) | 7 | 3 | 340 | 680 | 47 |
| \(p=11,r=8,n=4\) | \((3,5,9,11)\) | 8 | 3 | 11 | 22 | 6 |

Thus every accepted cover satisfies the necessary condition, and the check does
not contradict any known witness. For the \(p=5,r=3\) cover, which is itself
4-admissible, the main cap-4 theorem applies directly with \(d=2\).

**Small-grid exhaustive orientation check.** For the support
\(\{12,13,23,123\}\) on \(q=(3,3,5)\) used by the local-projection
counterexample, the script enumerates all \(2\)-orientations (pairs are forced
to themselves; the triple has three choices) and verifies that every
orientation has some \(i\) with \(2\ell_i\ge q_i\). This is a direct finite
check of (PL), not a coverage test.

## 4. What the theorem does and does not say

The following quantifier and definition issues are the main ways (PL)/(PA)
can be misread.

1. **\(\forall R\,\exists i\), not \(\exists R\,\exists i\).** The theorem holds
   for every 2-orientation. It is not enough to find one orientation that
   overflows somewhere. Conversely, to apply the contrapositive one must
   actually exhibit one feasible orientation with all \(2\ell_i<q_i\).
2. **The index \(i\) depends on \(R\).** The theorem does not say that there is
   one fixed coordinate that is heavy in every orientation, and it does not
   give a load lower bound for every coordinate. It only says an overflowing
   coordinate exists for each orientation.
3. **It is necessary, not sufficient.** A family can satisfy (PL) and still
   fail to cover. The theorem gives no upper bound on \(|\Delta|\) or on
   \(b_T\). It is not an all-\(n\) cover criterion.
4. **\(G\) is the 2-shadow, not the graph of used pair directions.** An edge
   \(\{i,j\}\in E(G)\) means only that some used direction \(T\supset\{i,j\}\)
   exists. In a compressed minimal cover the support is downward closed and
   every pair in a used direction is itself used with four boxes, but the
   definition of \(G\) must be kept general.
5. **(PA) is existential in \(j\), and is particular to avoiding coordinate
   \(1\).** \(j\) may be any coordinate \(\ge2\). It is not a per-coordinate
   lower bound \(\deg_G(j)\ge\lceil\log_2q_j\rceil-1\) for all \(j\), and it
   does not say that a fixed large-\(q\) coordinate is heavy. The proof uses
   that directions \(\{1,j\}\) are univariate of degree at most four.
6. **Cap \(4\) is essential to the literal degree-two statement.** A cap-5
   family permits five boxes in one direction, so the cap-4 theorem does not
   apply verbatim. The generalized cap-\(k\) theorem uses \(d(k)\);
   fortunately \(d(3)=d(4)=d(5)=2\), so both cap-3 and cap-5 witnesses are
   checked by degree-two curves. A cap-3 family is also a cap-4 family, so
   the cap-4 theorem applies to it directly.
7. **Individual degrees, not total degree.** The grid Nullstellensatz gives
   \(\exists i:\deg_{x_i}P\ge q_i\). Replacing this by
   "\(\deg P\ge\sum_i(q_i-1)\)" is false for a polynomial vanishing
   everywhere; see the \(q=(3,7)\) example in §2.2.
8. **No fractional statement.** The theorem does not rule out the fractional
   families of `.work/alln_independence/REPORT.md` §2; those have no actual
   set \(A_T\) of four specific patterns.

**Why it is still a non-trivial necessary condition.** It is not implied by
capacity in general. Take \(n=100\), \(q_i=10\) for all \(i\), and let
\(\Delta\) be the 200 edges of a 4-regular graph, with four boxes of each pair
direction. First-moment capacity passes with room to spare:
\[
\sum_{T\in\Delta}\frac{b_T}{Q_T}
=4\cdot\frac{200}{10^2}=8>1.
\]
But every pair direction must be oriented to both its endpoints, so
\(\ell_i=4\) for every \(i\), while \(q_i=10\):
\[
2\ell_i=8<10\quad\text{for all }i.
\]
By (PL) this family cannot cover \(Q_n\), even though capacity does not exclude
it. Thus (PL) is a genuine extra necessary condition in some parameter
regimes. It happens to be capacity-implied at the specific target dimensions
\(n=13,14\), as shown next.

## 5. Capacity redundancy at \(n=13,14\)

At \(n=13\), the load budgets are
\[
u_i=\left\lfloor\frac{q_i-1}{2}\right\rfloor
=(1,3,4,6,7,9,12,13,16,18,19,21,24),\qquad \sum_i u_i=153.
\]
For every direction \(T\) of size at least \(2\), we must select it at most once
and assign it to a two-element subset \(R\subseteq T\), consuming one unit of
load at each member of \(R\). The LP
\[
\max\sum_{T\in\Delta}\frac1{Q_T}
\quad\text{s.t.}\quad
\ell_i\le u_i\ (i=1,\dots,n),\quad
0\le \text{usage of each direction}\le1
\]
over all directions of size \(2,3,4\) gives
\[
0.15672443020471152\ldots
\]
(HiGHS). The exact total of \(1/Q_T\) over **all** directions of size at least
five is
\[
\sum_{k=5}^{13}\sum_{\substack{T\subseteq[13]\\|T|=k}}\frac1{Q_T}
=\frac{7785342679}{5231554903575}
=0.0014881508122336364\ldots.
\]
Therefore any support admitting a 2-orientation under the load budgets has
\[
\sum_{T\in\Delta}\frac1{Q_T}<0.158212581016945\ldots<\frac14.
\]
Since \(b_T\le4\), any 4-admissible family on such a support has
\[
\sum_{T\in\Delta}\frac{b_T}{Q_T}
\le4\sum_{T\in\Delta}\frac1{Q_T}<1,
\]
so it cannot cover by the first-moment bound. Hence at \(n=13\) the polynomial
condition (PL) is not an additional restriction beyond capacity. The analogous
LP at \(n=14\) gives
\[
0.16051048960627046\ldots+0.0017669852468128169\ldots
=0.16227747485308328\ldots<\frac14.
\]
Both values are in `load_lp_bound.py`/`load_lp_bound.out`; the LP optima are
`[numerical]`, the tail fractions are exact.

This is the main negative conclusion about the algebraic route: it yields
lower bounds on support loads, while the allowed support can be exponentially
large, and at the first open dimensions the new lower bound is already weaker
than capacity.

## 6. The avoiding-coordinate corollary

**Corollary (PA).** Let \(\mathcal F\) be a 4-admissible cover of \(Q_n\).
Then
\[
\exists j\in\{2,\dots,n\}:\qquad q_j\le 2^{\deg_G(j)+1}. \tag{PA}
\]
Consequently, if \(q_j>2^{\deg_G(j)+1}\) for every \(j\ge2\), no 4-admissible
cover exists.

*Proof.* For every used direction \(T\):
- if \(T\ni1\) and \(|T|\ge3\), choose two coordinates in \(T\setminus\{1\}\) and a
  bivariate quadratic through the projected patterns;
- if \(1\notin T\), choose any two coordinates in \(T\) and a bivariate
  quadratic;
- if \(T=\{1,j\}\), use a nonzero univariate polynomial in \(x_j\) vanishing at
  all distinct \(j\)-projections of the at most four patterns. Its degree is at
  most four.

Multiply all these polynomials to get \(P\). Then \(P\ne0\), \(P\) vanishes on
every covered point, and \(\deg_{x_1}P=0<q_1\). For \(j\ge2\), the direction
\(\{1,j\}\) contributes at most \(4\) to \(\deg_{x_j}P\); every other used
direction through \(j\) contributes at most \(2\), and there are at most
\(2^{\deg_G(j)}-2\) of those (all are subsets of \(\{j\}\cup N_G(j)\),
containing \(j\) and not equal to \(\{1,j\}\)). Hence
\[
\deg_{x_j}P\le4+2(2^{\deg_G(j)}-2)=2^{\deg_G(j)+1}.
\]
If no \(j\ge2\) had \(\deg_{x_j}P\ge q_j\), then all individual degrees of the
nonzero \(P\) would be below the grid sizes, contradicting Lemma 2.2. ∎

For the target sequence at \(n=13\), in the compressed minimal-cover normal
form one has \(\deg_G(2)\ge2\), so \(q_2=7\le2^3=8\): the conclusion already
holds at \(j=2\) and gives no contradiction. The theorem is existential, not a
degree bound for every coordinate.

## 7. Local projection and arity-reduction counterexamples

### 7.1 The \(r=4\) counterexample

For \(q=(3,3,5)\), \(r=4\), `local_proj_counterexample.json` contains an
explicit 16-box cover whose directions are
\(\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}\), four boxes each. The exact verifier
`verify_counterexample.py` enumerates all \(3\cdot3\cdot5=45\) points and
confirms coverage and the four-box cap. It is not pair-only. On the other
hand, any pair-only 4-admissible family would satisfy the union bound
\[
4\sum_{i<j}\frac1{q_iq_j}
=4\Bigl(\frac19+\frac1{15}+\frac1{15}\Bigr)
=\frac{44}{45}<1,
\]
so no pair-only 4-cover exists. This refutes the local projection question of
`.work/alln_independence/REPORT.md` §6 at \(r=4\).

The counterexample has \(q_2=3<r\). It does not by itself refute a restricted
projection hypothesis such as \(q_i>4(i-1)\), but no such hypothesis is known
to be sufficient.

### 7.2 The accepted \(p=5,r=3\) cover

For \(q=(2,4,8,10,14,16,20,26)\) with cap three, the accepted witness covers
and uses every non-singleton direction (247 directions, three boxes each). If
only pair boxes were used, at step \(k\) the pairs \(\{j,k\}\), \(j<k\),
forbid at most \(3(k-1)\) values of \(x_k\). Since
\[
q=(2,4,8,10,14,16,20,26),\qquad q_k>3(k-1)\quad(2\le k\le8),
\]
a greedy extension avoids all pair boxes, so no pair-only 3-cover exists. This
shows that high-arity directions are essential even under the greedy-growth
condition and even when the pair-only capacity exceeds one. Any prospective
pair-reduction theorem must use a genuinely \(r=4\)-specific argument, not just
\(q\)-growth.

## 8. Other algebraic attempts and limits

- **One linear factor per box.** Choosing for each box a coordinate where its
  pattern differs from a fixed point gives a product vanishing on the covered
  set; the grid Nullstellensatz yields only a lower bound on the number or
  support of boxes. With exponentially many allowed directions, this is far
  from an exclusion.
- **Sum of squares / quadratic per direction in all variables.** This is the
  first version of the load theorem; choosing only two coordinates and the
  bivariate interpolation lemma sharpens the load constant from
  \(2|A_T|\) in all of \(T\) to \(2\) in two coordinates. The general
  orientation form (PL) is the sharpened result stated here.
- **Higher moments, Fourier, and rank methods.** The simple second-moment
  bounds with cap four are weaker than first-moment capacity in the relevant
  range. Diagonal-rank/fooling-set arguments give \(M\ge|S|\) for a pairwise
  unco-covered set \(S\), far below the exponentially many allowed boxes. No
  rank argument excluding large covers was found.
- **No contradiction with the accepted \(p=5,r=3\) and \(p=11,r=8\) covers.**
  The conditions are necessary and all accepted witnesses satisfy them, as
  checked in §3.

## 9. Next steps

1. **Abandon local projection/pair reduction** as a general route; keep the
   two counterexamples as regression tests for any proposed replacement
   lemma.
2. **Use the polynomial load theorem only as a finite/sparse support cut**,
   not as an all-\(n\) capacity argument. At \(n=13,14\) it is capacity-implied;
   for larger \(n\) one would need a new upper bound on the support complex or
   a proof that a minimal cover has small direction weight.
3. **Classify when triples can be forced**; the \(q=(3,3,5)\) example is a
   minimal witness. But any classification must reconcile with the accepted
   all-direction \(p=5,r=3\) cover.
4. **Main problem remains open.** A successful all-\(n\) proof must address the
   large-support regime; lower bounds on support loads alone cannot do it.

## 10. Files and reproduction

All paths are relative to the repository root.

- `REPORT.md` — this report.
- `local_proj_counterexample.json` — explicit 16-box cover of \(Q=(3,3,5)\).
- `verify_counterexample.py` — exact 45-point verification and pair-capacity
  proof.
- `make_counterexample.py` — CP-SAT construction (provenance only; the
  independent verifier is the proof).
- `check_witness_conditions.py` — checks the load condition against all
  accepted witnesses, enumerates the small \((3,3,5)\) orientations, and
  records the \(q=(10,\dots,10)\) (100 coordinates) strictness example.
- `calibrate_orientation.py` — max-flow check that the accepted witnesses and
  the counterexample admit no 2-orientation under the load budgets.
- `load_lp_bound.py`, `load_lp_bound.out` — LP capacity-under-load-budget
  computations at \(n=13,14\), plus exact tail weights.
- Scratch probes `probe_small.py`, `probe_uniform.py`, `probe_uniform2.py`,
  `probe_paironly.py`, `probe_local_proj.py` and their `.out` files document
  the search for small counterexamples.

Evidence labels:

- `[proved]` Lemma 2.1, Lemma 2.2, Theorem (PL), its cap-\(k\) form, Corollary
  (PA), the local-projection counterexample (via the exact verifier), and the
  pair-only impossibility on \(q=(3,3,5)\).
- `[verified]` Exact coverage enumeration in `verify_counterexample.py`, exact
  pair capacity \(44/45\), exact tail sums in `load_lp_bound.py`, and the
  witness load-count checks.
- `[numerical]` LP optima in `load_lp_bound.py` (HiGHS) and the CP-SAT
  provenance of the counterexample.
- `[open]` The main question \(r^*(7)\in\{4,5\}\), whether a cover exists at
  any \(n\ge13\), and whether any all-\(n\) argument can avoid the
  fractional/capacity barrier.
