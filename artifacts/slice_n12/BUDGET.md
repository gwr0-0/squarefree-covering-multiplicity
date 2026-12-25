# What the integer budgets miss

**[proved]** After slicing at \(x\), there are feasible integer direction
counts at \(n=11\) passing a natural fixed scalar test on all three
slices, even though S6a excludes a cover. Moreover, at every \(n\ge20\)
one allocation passes **every** test of the following type on each slice,
even if the fixed parameters are chosen after seeing the counts.
The exact rational checks are in [budget.py](budget.py) [verified].

The full [slice formulation](../joint_prefix/PROOF.md#4-the-remaining-covering-problem)
is an equivalence. The limitation here concerns a relaxation which loses
the positions of the shared boxes within and across slices.

## 1. The relaxation

Choose the \(xy,xz\) lists of S6b as a candidate in any dimension under
consideration. We make no assumption that these lists are forced there.
After their removal the \(y,z\) rectangles on slices \(0,1,2\) have sizes
\(3\times9,\ 7\times5,\ 7\times9\). Each later coordinate has \(q_j=p_j-4\)
values. Use four shared boxes in each projected direction of size at
least two, and none for a singleton. The private budgets for \(y,z\)
alone are already spent. For every other nonempty projected direction
\(S\), assign four private boxes according to the following triples in
slice order.

| \(S\cap\{y,z\}\) | Private counts |
|---|---|
| empty | \((0,0,4)\) |
| \(y\) only | \((3,1,0)\) |
| \(z\) only | \((0,4,0)\) |
| \(y,z\) | \((1,3,0)\) |

The second example changes just the first row for directions with largest
index 9 to \((0,3,1)\). These are legal counts. Even the shared patterns
can all be chosen to survive the three rectangle restrictions. For shared
directions containing \(y,z\), use the common \(3\times5\) rectangle.
For directions meeting the tail, one tail coordinate alone has at least
13 choices, enough for distinct patterns. These observations give no
coverage guarantee.

For each slice, let \(m(S)\) be the resulting shared plus private count.
Process \(y,z,4,5,\ldots,n\) in order. Write \(q\) for the current
alphabet size on the slice. Choose fixed real \(t\in[0,q-1]\) separately
at each coordinate. If \(U\) is the set of earlier successful independent
bits of means \(1/(q_i-t_i)\), the scalar test charges
\[
 \mathbb E\frac{(Z-t)_+}{q-t},\qquad
 Z=\sum_{T\subseteq U}m(T\cup\{j\}).
\]
The sum of the charges must be at least one under coverage, by the
[S6a comparison](../weighted_prefix/PROOF.md) applied on this slice.
The formula uses only counts. In particular it does not retain which
patterns can be active simultaneously on a given prefix.

## 2. Failure of one fixed test at dimension 11

Use the table as written and set \(t=4(2^k-1)\) with
\(k=(0,0,1,1,1,2,2,2,2,3)\) in the stated order. Enumerating earlier
bit sets exactly, the three sums rounded **down** to six decimals are
\(1.053545,\ 1.012080,\ 1.019563\). All three necessary inequalities
hold, although there can be no such cover by S6a.

## 3. Failure for all fixed parameters from dimension 20

Use the modification at coordinate 9. Consider just the stages through
coordinate 20. Later charges are nonnegative. Given earlier bits
\(Y,Z'\) at \(y,z\) and \(r\) earlier tail successes, let
\(J\subseteq\{y,z\}\) be the successful prefix indices. At a tail stage
the compared count on the current slice is
\[
 Z=\left(4\cdot 2^{|J|}+\sum_{S\subseteq J}a_{j,S}\right)2^r-4,
\]
where \(a_{j,S}\) is the slice entry for the stated intersection at
largest coordinate \(j\). The shared singleton is absent, giving the
subtraction of four. At \(z\) the count is \(Y(4+a_{3,\{y,z\}})\)
and at \(y\) it is zero.

Compute a lower bound backwards from zero after coordinate 20. Given
bounds \(V_0,V_1\) on the two continuations, use
\[
 \min_{0\le t\le q-1}\left[V_0+
       \frac{V_1-V_0+(Z-t)_+}{q-t}\right].
\]
For the actual fixed \(t\) the bracket is a lower bound by induction
on remaining stages, using the bit probability \(1/(q-t)\). Minimizing
only decreases the bound. Each piece is linear fractional with positive
denominator, so the endpoints and the clipped breakpoint suffice.
The computation gives lower bounds rounded down of
\[
 1.001295,\qquad 1.007151,\qquad 1.005968 .
\]
In particular no choice of the permitted fixed parameters can reject
this integer allocation on any slice. This also defeats a test requiring
all these scalar inequalities simultaneously. As in S6c, the backwards
minimization lower bounds the cost of fixed tests. It is never used as
a state-dependent proof of noncoverage.

These examples do not decide whether a cover exists at any \(n\ge13\).
Tests retaining actual incidences, other orders or further constraints
on which allocations can extend to a cover remain possible.

## 4. A separate issue at dimension 13

**[proved]** None of the 994 certified margins in the
[dimension-12 proof](PROOF.md) tolerates simply adding a separately
bounded thirteenth stage to the old inequalities. Here we keep the
old schedule through dimension 12, the table, the deduction for
unspecified points and the old upper charges unchanged. The added
stage is to be bounded uniformly over all placements of its boxes
using the uncapped comparison. This is a statement about this precise
extension of the certificates.

Indeed, let \(W_L=W_0-(4-d)M_0\) be the mass lower bound for a table
with \(d\) specified points, and let \(\Delta\) be its integer margin.
The best of the 994 relative margins is
\[
 \max\frac{\Delta}{D W_L} =
 \frac{18604230933359}{887625152238825}<0.021 .
\]
At prime 53 the free size is 49. For every direction of size at least
two with largest coordinate 13, take four boxes with prefix requirements
from a common uniform center of \(G\), all earlier tail requirements zero
and four different final values. These legal placements put no conditions
on the earlier lists. For a fixed prefix point the compared count is
\(4(2^J-1)\), where \(J\) sums the nine earlier tail bits of means
\(1/d_i\) and three independent center matches of means \(1/3,1/7,1/9\).
As in [S6c](../joint_prefix/LIMIT.md), averaging gives a lower bound
on the worst placement. For any added threshold fixed before seeing
that placement, even one depending on the prefix point, the mean added
charge per unit mass is at least
\[
 \min_{0\le t\le48}
 \frac{\mathbb E(4(2^J-1)-t)_+}{49-t}
 =\frac{49322514848}{948191619375}>0.052 .
\]
The minimum is checked at \(0,4,12,28,48\) by the linear fractional
argument above. Thus a separate uniform charge consumes more than the
certified margin even at mass \(W_L\). [check.py](check.py) verifies
both fractions [verified]. This does not rule out a new schedule, new
weights or new joint bounds. The 345 starting cases themselves are a
dimension-12 reduction and need fresh justification in higher dimensions.
