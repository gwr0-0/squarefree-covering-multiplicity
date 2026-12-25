# A limitation of fixed tests on the first three coordinates

**[proved]** Take \(n\ge23\), starting prime 7 and direction budget 4.
Keep the free prefix \(G=[3]\times[7]\times[9]\). For any nonempty
residual set \(R\subseteq G\), the class of tests below cannot certify
noncoverage by a strict upper bound uniform over tail placements.
The proof uses an average over explicit admissible placements and a
finite rational inequality [verified] by [barrier.py](barrier.py).

## 1. Which tests are covered

Fix the prefix boxes. Before choosing any boxes meeting the tail, fix
nonnegative weights \(w(u)\) on \(R\), with \(W=\sum_{u\in R}w(u)>0\).
Allow a separate real schedule for each \(u\). In increasing prime order,
write \(q_j=p_j-4\) and choose
\[
 0\le\theta_j(u)\le q_j-1,\qquad d_j(u)=q_j-\theta_j(u).
\]
On each fibre use independent bits \(B_i\) of means \(1/d_i(u)\).
For a placement \(\mathcal F\) of tail boxes let \(Z_j(u,B;\mathcal F)\)
count boxes whose largest coordinate is \(j\), whose prefix values agree
with \(u\), and whose earlier tail coordinates all have bit one.
Count every such box, even if many prescribe the same value at \(j\).
Define the **uncapped** cost
\[
 C_u(\mathcal F)=
 \sum_{j=4}^n
 \frac{\mathbb E_B (Z_j(u,B;\mathcal F)-\theta_j(u))_+}{d_j(u)} .
\]

This is the expression after the convex comparison in
[the dimension-11 proof, Section 2](../weighted_prefix/PROOF.md) and
before bounding the pattern lists. Real \(d_j\) are also valid. Give
each allowed value probability up to \(1/d_j\) until either the unit
mass or the allowed values are exhausted, then place any remaining
mass on forbidden values subject to the same cap. With \(f\) forbidden
values the hit probability is \((f-\theta_j)_+/d_j\). Replacing \(f\)
by a box count and applying the convex comparison gives the displayed
cost. Under a cover, \(C_u\ge1\) for each \(u\).

The limitation concerns proving \(\sum_u w(u)C_u(\mathcal F)<W\) for
**all** admissible tail placements with the given prefix. We show that
for each such fixed test some placement has cost greater than \(W\).
The same conclusion holds for a finite nonnegative linear combination
of fixed tests with positive total weight.

## 2. A common family of placements

For each \(v\in G\) define \(\mathcal F_v\) on the free grid. In every
direction of size at least two meeting the tail, take four boxes.
Prescribe the corresponding entries of \(v\) at every prefix coordinate
in the direction, value 0 at earlier tail coordinates in the direction,
and four distinct values \(0,1,2,3\) at its largest coordinate \(j\).
All tail alphabets have at least four values, and these are admissible
placements. They are used solely to test the upper bound.

For fixed \(u\), let \(i\) be its number of matches with \(v\) and
\(r=\sum_{4\le\ell<j} B_\ell\). The exact count after bit comparison is
\[
 Z_{r,i}=4(2^{r+i}-1).
\]
Indeed every subset of the \(r+i\) usable earlier coordinates gives
four boxes, except the empty subset which would give a singleton.
For uniform \(v\) the counts for \(i=0,1,2,3\) are the coefficients
\(N_i\) of \((2+s)(6+s)(8+s)\), namely \(96,76,16,1\).
The bit distribution on this fibre is independent of \(v\), since the
schedule was fixed first. Although the same center is used throughout,
linearity of expectation permits averaging the individual costs over it.

## 3. A lower bound valid for every fixed schedule

Keep only coordinates 4 through 23, from prime 17 to prime 101. All
later costs are nonnegative. Put \(V_{24}(r)=0\) for \(0\le r\le20\)
and, going backwards for \(0\le r\le j-4\), define
\[
 V_j(r)=\min_{0\le t\le q_j-1}
 \left[
 V_{j+1}(r)+
 \frac{V_{j+1}(r+1)-V_{j+1}(r)+
       \frac1{189}\sum_{i=0}^3N_i(Z_{r,i}-t)_+}{q_j-t}
 \right].
\]
For every fixed schedule the average remaining cost conditional on
\(r\) earlier successes is at least \(V_j(r)\) on every reachable
history. To see this, use the induction bound for the two continuations
with probabilities \(1-1/(q_j-t)\) and \(1/(q_j-t)\), add the average
current cost with the actual fixed \(t=\theta_j(u)\), then lower bound
this expression by its minimum. The same argument applies if a
continuation has probability zero, since its coefficient vanishes.
This relaxation only **lowers** the cost of a fixed test. It never
applies convex comparison with history-dependent parameters or infers
noncoverage from such a minimum.

Between successive breakpoints the expression is a ratio of affine
functions with positive denominator, so the minimum is attained at an
endpoint. It suffices to check \(0,q_j-1\) and all \(Z_{r,i}\) in the
interval. Exact rational evaluation gives
\[
 V_4(0)=
 \frac{1823208032222651581470379545179217963235549343588}
      {1822662365149260067455691230970759606715225390625}
 > 1.000299.
\]
Consequently
\[
 \frac1{189}\sum_{v\in G}\sum_{u\in R}w(u)C_u(\mathcal F_v)
 \ge V_4(0) W>W .
\]
At least one center defeats the proposed strict bound. The same
distribution on placements works for every test, so the averaged
inequality also sums over any fixed nonnegative combination.

## 4. Scope

This does not produce a cover or establish that 23 is the first
dimension with this limitation. It leaves open choosing a test after
inspecting the placement, exploiting additional necessary conditions
on a putative cover, keeping more coordinates explicit, or changing
the order. In particular the example uses just four actual forbidden
values per stage despite potentially large compared counts. Any
improved analysis of distinct forbidden values needs its own comparison
argument. Truncating a convex cost from above need not preserve convexity.

Run `python3 artifacts/joint_prefix/barrier.py` with Python 3.11+
and the standard library.
