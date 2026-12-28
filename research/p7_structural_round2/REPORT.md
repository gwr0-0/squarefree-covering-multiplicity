# Recent all-\(n\) structural bounds at \(p=7,\ r=4\)

**Date:** 2026-12-28. **Scope:** the squarefree box-cover checkpoint.
These are intermediate structural results; they do not determine
\(r^*_\infty(7)\).

\[
r_7^*(n)=5\ (5\le n\le12),\qquad
\boxed{4\le r^*_\infty(7)\le5},\qquad
r^*_\infty(7)\ \texttt{[open]}.
\]

This package collects the new structural statements proved after the
\(P(12,4)\) session. The accepted \(P(12,4)\) finite exclusion is recorded
separately in [`research/rstar7_p12_exclusion/`](../rstar7_p12_exclusion/REPORT.md).
No result here excludes a general 4-admissible cover at \(n\ge13\).

## 1. Univariate projection / Hall-load theorem

Let \(\mathcal F\) be a singleton-free \(k\)-admissible cover of
\(Q_n=\prod_i[q_i]\). For every map assigning to each used direction
\(T\in\Delta\) one coordinate \(i(T)\in T\), put
\[
m_i=\#\{T\in\Delta:i(T)=i\}.
\]
Then
\[
\boxed{\exists i\in[n]:\quad k\,m_i\ge q_i.}
\]
The stronger weighted form replaces \(k\,m_i\) by
\(\sum_{T:i(T)=i}r_T(i(T))\), where \(r_T(i)\) is the number of distinct
coordinate-\(i\) values hit by the boxes of direction \(T\). The proof
projects each direction to the chosen coordinate, interpolates a nonzero
univariate polynomial of degree at most \(k\) through its at most \(k\)
values, multiplies, and applies the individual-degree Grid Nullstellensatz.

For \(k=4\) this is equivalent to the Hall statement
\[
\text{cover}\quad\Longrightarrow\quad
\exists X\subseteq\Delta:\quad
|X|>\sum_{i\in N(X)}\left\lfloor\frac{q_i-1}{4}\right\rfloor,
\]
where \(N(X)=\bigcup_{T\in X}T\). The quantifier is
\(\forall i(\cdot)\,\exists i\), and the floors are essential.

### 1.1 Non-capacity-implied integer boundary

At \(n=13\) put \(c_i=\lfloor(q_i-1)/4\rfloor\) and \(C=\sum_i c_i=73\).
The exact integer optimum — a transversal-matroid greedy/max-flow
calculation — is
\[
W_I(13)=\max_{\substack{T\in\Delta\\ \text{matchable to }c_i}}
\sum_T\frac1{Q_T}
 =\frac{232349258055163}{585482039517375}
 =0.396851213824925\ldots,
\]
so \(4W_I=1.587404855299700\ldots>1\). Thus the negation of the theorem is
compatible with first-moment capacity \(>1\): it is genuinely stronger than
the union-bound bound at \(n=13\). The continuous relaxation with capacities
\(q_i/4\) gives
\[
W_R(13)=\frac{975063299389447}{2341928158069500}
=0.416350645099725\ldots,
\]
strictly larger than \(W_I\) (the difference is \(0.01949943127\ldots\)).
At \(n=14,20,50\) the same strictness occurs.

The archived exact script [`univariate_exact_optima.py`](univariate_exact_optima.py)
reproduces \(W_I,W_R\); it uses exact rational arithmetic and a matroid
greedy, not floating-point optimization. The script is run with `--ns 13` and
the output is checked in [`verify_structural.py`](verify_structural.py).

### 1.2 Joint boundary: a 292-box non-cover satisfying everything local

A 292-box family (73 directions, four boxes per direction) on \(Q_{13}\) was
constructed and exactly checked to satisfy simultaneously:

- all-used values;
- downward-closed saturated support and containment avoidance;
- first-moment capacity \(\sum_T b_T/Q_T=1.583514\ldots>1\);
- the residual-slack bound \(L_{13}\ge1\);
- negation of the univariate Hall theorem (loads exactly \(c_i\));
- the polynomial 2-orientation condition (no low-load 2-orientation).

It is nevertheless not a cover; an explicit hole is
\[
(2,3,0,0,10,0,4,0,12,7,14,31,20).
\]
It also fails the roof conclusion at
\(y=(1,3,2,3,3,1,2,3,2,9,9,5)\), where \(A\), \(G\), and \(A\cup G\) all have
multiplicity zero. Hence these local structural conditions cannot by
themselves prove an all-\(n\) obstruction; roof/global cover information is
genuinely additional.

## 2. Residual-slack theorem and high-arity propagation

Let \(n\ge13\) be the least dimension admitting a singleton-free
4-admissible cover of \(Q_n\). Define
\[
U_i(n)=4(i-1)+\tau_i(n),\qquad
\tau_i(n)=\#\{j:i\le j<n,\ q_{j+1}-q_j=2\}.
\]
Let \(H_i\) be the number of coordinate-\(i\) values hit by high-arity
directions (size at least 3), and \(O_i=(q_i-U_i(n))_+\). Then
\[
\boxed{H_i\ge O_i\quad\text{for every }i,}
\]
and, if \(P=\{i:O_i>0\}\), \(p=|P|\),
\[
\boxed{\sum_i H_i\ge\sum_i O_i+\delta(p),\qquad
\delta(1)=2,\ \delta(2)=1,\ \delta(0\text{ or }\ge3)=0.}
\]
The first inequality is the residual-slack theorem; the second is the
support-propagation refinement. The audit explicitly warns that the
“overloaded slice count = high-arity hit count” equality is valid only in a
compressed normal form; for an arbitrary minimal cover one only has
high-arity hits \(\ge\) overloaded slices, which is sufficient for the
displayed lower bound.

Numerical values:
\[
\begin{array}{c|rrrrrrrr}
n&13&14&15&16&17&18&19&20\\\hline
\sum_i O_i&1&4&3&6&9&6&9&12\\
\delta(p)&2&1&1&0&0&0&0&0\\
\sum_i H_i\ge&3&5&4&6&9&6&9&12
\end{array}
\]
The summed residual-slack lower bounds give only
\(\sum H_i\ge\sum O_i\) (1 at \(n=13\)); support propagation gives 3.
At \(n=13\) that total also follows from the previously known
last-coordinate high-arity box, which hits at least three coordinates, so it
is not a new numerical improvement there. The new content is the general
\(p=1,2\) propagation statement. It still does not exclude a cover (the
vector \(H=(1,1,0,\ldots,0,1)\) is compatible with all per-coordinate bounds).

For \(n\ge16\), at least three coordinates have \(O_i>0\). The high-arity box
count lower bound is only \(\max O_i\), still 1 at \(n=13\), so this is a
coordinate-incidence bound, not yet a box-count exclusion.

### 2.1 Pair-matrix coupling and residual union capacity

For a compressed minimal cover, pair directions are bipartite graphs of at
most four edges. Combining the two endpoints does **not** improve the
residual count: the maximum numbers
of strong row/column pieces satisfy \(r_3\le1\), \(s\le4\), and
\(r_3+s\le5\), and the vector \((\min(q_i,U_i))_i\) is simultaneously
attainable in the pair-slot relaxation. Theorem C gives
\[
\mu\!\left(\bigcup_{a\ {\rm nonover}}R_{i,a}\right)\le C_i
=4\sum_{\substack{T\subseteq[n]\setminus\{i\}\\|T|\ge2}}
\frac1{\prod_{j\in T}\tilde q^{(i)}_j}.
\]
At \(n=13,14\) only \(i=1\) has \(C_1<1\); explicit local pair
configurations have union volumes below \(C_1\), so this capacity test does
not exclude a cover. These are necessary-condition boundaries, not
construction or exclusion results.

## 3. Polynomial 2-orientation load theorem

For every choice of a two-element subset \(R(T)\subset T\) for each used
direction \(T\), with \(\ell_i=\#\{T:i\in R(T)\}\), every 4-admissible cover
satisfies
\[
\boxed{\forall R\ \exists i:\quad 2\ell_i(R)\ge q_i.}
\]
Equivalently, no 2-orientation can have \(2\ell_i<q_i\) for all \(i\). The
proof uses a nonzero bivariate quadratic through the at most four projected
patterns of each direction, multiplies over directions, and applies the
individual-degree Grid Nullstellensatz. The cap-\(k\) version has
\(d(k)=\min\{d:\binom{d+2}{2}>k\}\).

The avoiding-coordinate corollary is
\[
\exists j\ge2:\quad q_j\le2^{\deg_G(j)+1},
\]
with \(G\) the 2-shadow of the support. The main load theorem is a new
necessary condition in general, but at \(n=13,14\) the LP relaxation shows
that its negation is already impossible under first-moment capacity, so it
adds no exclusion there. At \(n=13\) the load LP bound is approximately
\(0.1582125810<1/4\) (plus exact tails); this is `[numerical]` discovery, not
a proof of an integer optimum.

## 4. Evidence levels and audit

- `[proved]`: the theorems of §§1–3 under their stated hypotheses. The
  univariate Hall theorem, residual-slack theorem, support propagation, and
  polynomial 2-orientation theorem each have a written proof and were
  checked by independent adversarial audits.
- `[verified]`: the exact arithmetic tables, witness counts, n=13/14/20/50
  univariate optima, the 292-box family properties and hole, and the explicit
  pair-slot certificates.
- `[numerical]`: the LP values for the polynomial orientation/load barriers
  and other MILP diagnostics; these are not used as proof.
- `[open]`: every claim of a general all-\(n\) exclusion, in particular
  \(r^*_\infty(7)=5\), and the relation between a general \(Q_{13}\) cover
  and the excluded finite slabs.

Independent audit reports are in [`evidence/audit_first_REPORT.md`](evidence/audit_first_REPORT.md)
and [`evidence/audit_second_REPORT.md`](evidence/audit_second_REPORT.md).
The first audit records the quantifier correction for the residual-slack
theorem and validates the polynomial 2-orientation theorem and the
prefix-antichain check. The second validates the univariate Hall theorem,
the exact integer/continuous optima, the 292-box family, and the pair-matrix
coupling boundary.

The files in [`evidence/`](evidence/) are archived copies of the detailed
working reports and selected scripts. Some retain original `.work/` paths in
their headers; the maintained self-contained arithmetic check for this
package is [`verify_structural.py`](verify_structural.py). The exact
univariate optimizer is [`univariate_exact_optima.py`](univariate_exact_optima.py).
Some archived reports predate the final P(12,4) exclusion and still describe
P(12,4) as open; those are historical working records. The current statement
is [STATUS S12](../../STATUS.md#s12) and the finite exclusion certificate is
[research/rstar7_p12_exclusion/](../rstar7_p12_exclusion/REPORT.md).

## 5. What remains open

No all-\(n\) obstruction follows from these bounds. The main question remains
whether a general 4-admissible cover of \(Q_n\) exists for some \(n\ge13\).
The \(P(12,4)\) finite route is now excluded; future work should target
general \(Q_{13}\) structure/roof relations, other four-coordinate slab
targets, or a genuinely new all-\(n\) lower bound. See the finite exclusion record in
[`research/rstar7_p12_exclusion/REPORT.md`](../rstar7_p12_exclusion/REPORT.md)
and the current route list in [`OPEN_PROBLEMS.md`](../../OPEN_PROBLEMS.md).

The official Erdős–Selfridge / Erdős #7 problem is unrelated and remains
open.
