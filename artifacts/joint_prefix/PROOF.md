# A necessary prefix for general 4-covers in dimension 12

**[proved]** Suppose a 4-admissible family covers \(B_{12}(7)\). Restrict
each coordinate to any \(p_i-4\) values missed by its singleton boxes.
Delete empty boxes and duplicates. Label the first three coordinates
\(x,y,z\), with 3, 7 and 9 values. Up to independent relabelling of the
values of each coordinate, the **entire** lists for the two directions
\(xy\) and \(xz\) must be
\[
       (x=0,\ y=j)\quad(0\le j<4),\qquad
       (x=1,\ z=k)\quad(0\le k<4).                          \tag{1}
\]
In particular the two lists each concentrate on one \(x\) value and
these values differ. Section 5 gives additional necessary conditions on
\(yz,xyz\). The result allows arbitrary overlaps. Existence with this
prefix remains [open].

**[verified]** [check.py](check.py) checks [weights.txt](weights.txt)
using Python 3.11+ and integer arithmetic. It excludes 325 of the 326
shapes of two filled lists. Section 3 justifies the enumeration and
the passage to unfilled lists.

## 1. A joint bound

Use the notation and the convex comparison in
[the dimension-11 proof, Sections 1–3](../weighted_prefix/PROOF.md). Here the
tail runs from \(j=4\) through \(12\). We give the changes in detail.
For now fill each of \(xy,xz,yz,xyz\) to four distinct patterns.
This can only enlarge the union. Let \(R\) be the points of
\(G=[3]\times[7]\times[9]\) left by these boxes, with
\([a]=\{0,\ldots,a-1\}\).

For any nonnegative \(w\) on \(G\) vanishing off \(R\), let \(W\) be
its sum and \(M\) its maximum. Let \(L_i\) be the maximum weight of a
line varying only coordinate \(i\), and \(L=\sum_i L_i\). For each
center \(v\in G\), including centers outside \(R\), put
\[
 s_v(u)=\sum_{i=x,y,z}{\bf1}_{u_i=v_i},\quad
 P_v=\sum_u w(u)s_v(u),\qquad
 E_v=\sum_u w(u)(s_v(u)-1)_+ .
\]
Write
\[
 P=\max_v P_v,\qquad E=\max_v E_v,\qquad J=\max_v(P_v+5E_v).
\]
Thus \(P\) is the sum of the three maximum plane weights, since we
can choose the three coordinates of \(v\) independently. The three
lines through \(v\) have total weight \(E_v+w(v)\).

Our necessary inequality is
\[
 \boxed{5(D-H)W\le (5A-D)P+5(B-D)E+DJ+5(A+B)(L+M)+20CM.} \tag{2}
\]
The constants \((D,H,A,B,C)\) are
\[
 (25084434375,599983000,10768117160,42200018620,26594870400).
\]
The improvement over five times the separate bound is \(D(P+5E-J)\).
This uses the fact that a given list of boxes is shared across
different outcomes of the comparison bits.

## 2. Derivation

Fix the same parameters on every fibre and history,
\[
 \begin{split}
 q&=(13,15,19,25,27,33,37,39,43),\\
 k&=(1,1,1,2,2,2,2,3,3),\qquad t_j=2^{k_j},\\
 d_j&=q_j-4(t_j-1),\qquad D=\prod_{j=4}^{12}d_j.
 \end{split}
\]
At stage \(j\) write \(U\subseteq\{4,\ldots,j-1\}\) for the successful
independent bits of means \(1/d_i\), and \(m=2^{|U|}\). The union bound
and convex comparison of the linked proof give, for each \(u\in R\),
\[
 1\le\sum_j\mathbb E_U\frac4{d_j}\big(m-t_j+mF(u)\big)_+ .
\]
Here \(4mF(u)\) counts boxes with a nonempty prefix part matching
\(u\), largest coordinate \(j\) and other tail indices contained in \(U\).
The empty prefix contributes at most \(4(m-1)\) boxes before subtracting
the threshold \(4(t_j-1)\), since there is no singleton \(\{j\}\).
As in the linked proof, we use the number of matching boxes as an upper
bound on the number of distinct forbidden values.

Set \(g_{j,U}=4D\Pr(U)/d_j\). These are integers, explicitly
\[
 g_{j,U}=4\prod_{\ell>j}d_\ell
          \prod_{4\le i<j,\ i\notin U}(d_i-1).
\]
Sum over \(j,U\) to define
\[
 (H,A,B,C)=\sum_{j,U}g_{j,U}
 \big((m-t_j)_+,m{\bf1}_{m\ge t_j},
          m{\bf1}_{2m=t_j},m{\bf1}_{4m=t_j}\big).
\]
In the weighted sum times \(D\), the constant part costs at most \(HW\).
When \(m\ge t_j\) or \(2m=t_j\), charge the pair and triple prefix
parts linearly, for a total at most \((A+B)(L+M)\). For \(2m=t_j\)
this uses \((a+b-1)_+\le(a-1)_++b\) for \(b\ge0\).
For \(4m=t_j\) charge **all** prefix parts together by \(4CM\), by
the uniform-grid convex bound in Section 3 of the linked proof.
For \(8m\le t_j\) there is no charge since \(F\le7\).

It remains to bound the three singleton prefix parts in the first two
regimes. For each \(j,T\) with \(T\subseteq\{4,\ldots,j-1\}\), and for
each \(i=x,y,z\), take the list of values prescribed on \(i\) by boxes
of direction \(\{i,j\}\cup T\). Pad to length four arbitrarily, keeping
repetitions. Padding only increases the bound. Draw one entry uniformly
from each of these three lists independently to form a center with law
\(\nu_{j,T}\). The law is fixed for all \(U\) containing \(T\).

The singleton part of \(F(u)\), after padding, is
\(m^{-1}\sum_{T\subseteq U}\mathbb E_{\nu_{j,T}}s_v(u)\).
For \(m\ge t_j\) the corresponding weighted contribution inside the
expectation, before the factor \(g_{j,U}\), is therefore at most
\(\sum_{T\subseteq U}\mathbb E_{\nu_{j,T}}P_v\).
For \(2m=t_j\) apply Jensen's inequality to \((s-1)_+\), first viewing
the average as drawing \(T\) uniformly and then \(v\) from \(\nu_{j,T}\).
The bound is \(\sum_{T\subseteq U}\mathbb E_{\nu_{j,T}}E_v\).
In both cases \(m\) cancels the denominator of the average over \(T\).

For each \(j,T\) let \(\alpha_{j,T}\) and \(\beta_{j,T}\) be the sums
of \(g_{j,U}\) over \(U\supseteq T\) in the two respective regimes.
Their totals are \(A,B\). The checker finds
\[
 \sum_{j,T}\min(5\alpha_{j,T},\beta_{j,T})=26242974100\ge D .
\]
Choose numbers \(0\le\lambda_{j,T}\le\min(5\alpha_{j,T},\beta_{j,T})\)
summing to \(D\), for instance by taking up to the remaining amount
in any order. For the **same** law \(\nu_{j,T}\) we have
\[
 \mathbb E_\nu(\alpha P_v+\beta E_v)
 \le(\alpha-\lambda/5)P+(\beta-\lambda)E+\lambda J/5 .
\]
All coefficients on the right are nonnegative. Summing, collecting
the earlier charges and multiplying by five gives (2). This argument
uses only the finite convex comparison proved in the linked proof.

## 3. Exhaustion of shapes and certificate format

**Roots.** Encode the four \(xy\) patterns by a three-bit mask at each
\(y\) value, with bit \(i\) marking \(x=i\). At most four masks are
nonzero. Sort the four largest masks in increasing order, keeping zeros
as needed, and append three zeros. Encode \(xz\) the same way with five
appended zeros. Within each four-digit block the total bit count must
be four. Independent permutations of \(y,z\) justify sorting. Minimize
the pair of blocks lexicographically over all six **common** permutations
of the \(x\) bits, sorting again after each permutation. This gives 326
roots. The root `11112222` is precisely (1). The checker visits every
other root.

**Partial \(yz\) choices.** An edge \((y,z)\) removes a line varying
\(x\). Within each side its endpoint has a color given by the mask at
that value. A node records an unordered set of \(b\le4\) distinct edges.
Its key is the eight root digits followed by the digits of each edge in
sorted order. A dash in the second field of a row requests a branch.
To add one edge, keep each already used endpoint separate and use one
representative of each color among unused endpoints on each side.
These exhaust all choices up to permutations fixing previous edges.
Omit edges already present.

To normalize a new set of edges, try all orders of its edges. On each
side assign each new endpoint the least unused label of its color on
first occurrence. Sort the resulting edges and take the lexicographically
least list over the orders. All these renamings extend to permutations
preserving the masks. Thus any identification is legitimate, including
for arbitrary later \(xyz\) choices. Induction on the number of edges
shows that every completion reaches a checked leaf up to relabelling.

**Leaf.** The second field is a comma-separated list of nonnegative
integers. To decode \(w_0\), give weight zero to points deleted by
\(xy,xz\) or the selected edges. Visit the other points in lexicographic
order of \((x,y,z)\). Take one successive integer on the first occurrence
of each triple consisting of \(x\), the group of \(y\), and the group
of \(z\), and reuse that integer thereafter. Groups use the same rule
as branching, with used endpoints separate. Equal weights within a group
are just a choice of test.

Restrict \(w_0\) to \(R\). The other \(4-b\) lines and the four
\(xyz\) points give
\[
 W\ge W_0-(4-b)L_{0,x}-4M_0.
\]
All right-hand statistics in (2) can only decrease, since each is a
maximum or sum of nonnegative linear forms. The checker uses this
lower bound on the left and the preliminary statistics on the right.
The difference must be strictly positive to contradict coverage.

| Selected \(yz\) lines | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Leaves | 309 | 62 | 213 | 500 | 159 |

There are 1,380 distinct nodes, including 137 branches and 1,243 leaves.
The smallest certified difference in (2) is \(9{,}376{,}375\).
Linear programming was used to propose weights [numerical]. The proof
uses only the integer tables and the checks above [verified].

**Removing the filling assumption.** If either list originally had fewer
than four distinct patterns on the free grid, fill it so that at least
two \(x\) values occur. This is possible even from an empty list.
Fill the other lists arbitrarily. The resulting cover would contradict
the exclusion of all roots except (1). Thus (1) holds before filling.

The first three singleton directions in the full grid must also have
four distinct values each. Indeed the two full pair lists have at most
four boxes each, and all four must survive **every** choice of free
sets. If one of the three coordinates had more than \(p_i-4\) values
missed by singletons, one could omit a value used by a surviving pair,
contradicting this requirement.

## 4. The remaining covering problem

For any dimension \(n\ge3\) after singleton removal, project away \(x\).
For every nonempty direction \(S\) in the other coordinates there are
two budgets.

* Boxes of direction \(S\) are shared across all three slices. There
  are at most four, and none for \(|S|=1\).
* Boxes of direction \(S\cup\{x\}\) project to private boxes on \(S\).
  There are at most four **in total** across the three slices.

The complement of the shared union must be covered in each slice by its
private boxes. Conversely, any such lists lift to a cover by giving each
private box its slice value and restoring four singleton values per
coordinate outside the free grid. This is an equivalence for existence
and places no laminarity assumption on the lists.

At dimension 12, (1) uses up the private singleton budgets for \(y,z\).
Before the shared \(yz\) lines and private \(yz\) points, the rectangles
that still need covering on the three slices are

| \(x\) | Remaining \(y\) | Remaining \(z\) | Size |
|---|---|---|---:|
| 0 | \(4,5,6\) | all | 27 |
| 1 | all | \(4,5,6,7,8\) | 35 |
| 2 | all | all | 63 |

There are at most four shared \(yz\) lines and four private \(yz\)
points across these rectangles. The later coordinates remain free.
The restriction (1) has only been established for dimension 12.

Run `python3 artifacts/joint_prefix/check.py` from the repository root.

## 5. Necessary use of the other two prefix directions

**[proved]** In the labelling (1), let \(b\) count the distinct \(yz\)
lines of the actual restricted family, without filling. Let \(c\) count
distinct \(xyz\) points outside all the \(xy,xz,yz\) boxes. Then
\[
 b+c\ge6,\qquad
 \#\{(y,z)\text{ in the }yz\text{ list}: y\ge4\text{ or }z\ge4\}\ge2 .
\]
In particular both \(b\) and \(c\) are at least two. These claims
refer to points on the prefix grid, with all tail coordinates still free.

**Proof.** Inequality (2) did not require filling in its derivation.
Use the actual lists, and fix \(b\) and the \(b\) edges. Use the
preliminary weight from Section 3 with all these edges removed. Only
the \(c\) effective points can decrease its remaining mass, so
\(W\ge W_0-cM_0\). To certify \(c\ge h\) it suffices to contradict
(2) with \(W_0-(h-1)M_0\) on the left and the preliminary statistics
on the right. The value \(h=5\) excludes the edge set since \(c\le4\).

The [second checker](remaining.py) starts at the empty edge set of
root `11112222`. At each level it tries every unused pair among the 63
possible pairs and normalizes the resulting set as in Section 3.
This covers every set of at most four edges by induction. The
normalization also distinguishes different orbits under the permitted
permutations. Equivalent sets have corresponding edge orders with
identical first-occurrence labels, and identical normalized lists imply
equivalence by composing the two label changes.

Each row in [levels.txt](levels.txt) gives the key, the asserted \(h\)
and the integer table, using the encoding from Section 3. The following
are counts of classes certified at each stated level. A lower bound
need not be sharp.

| \(b\) | \(h=2\) | \(h=3\) | \(h=4\) | \(h=5\) (excluded) | Total |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 1 | 1 |
| 1 | 0 | 0 | 0 | 4 | 4 |
| 2 | 0 | 0 | 5 | 17 | 22 |
| 3 | 0 | 11 | 44 | 45 | 100 |
| 4 | 29 | 116 | 200 | 113 | 458 |

For all 585 rows the difference of the two sides of (2) at \(c=h-1\)
is positive, with minimum \(294{,}979{,}277{,}375\). Every row with
\(h\le4\) satisfies \(b+h\ge6\) and contains at least two edges outside
the indicated block. Both properties are invariant under the labelling
permutations. This proves the claims.

For a search one may fill to four \(yz\) lines and keep only the
\(29+116+200=345\) classes with \(h\le4\). Even for these classes the
existence of a full cover is [open]. Linear programming was used to
find the weights [numerical]. The integer checks [verified] run with
`python3 artifacts/joint_prefix/remaining.py` after `check.py`.
