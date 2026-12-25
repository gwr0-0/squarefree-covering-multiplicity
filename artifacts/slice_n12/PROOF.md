# A three-slice obstruction at \(p=7,\ r=4,\ n=12\)

**Theorem [proved].** No 4-admissible family covers \(B_{12}(7)\).
Arbitrary overlaps are allowed. The finite checks are [verified] by
[geometry.py](geometry.py) and [check.py](check.py) with
[tables.txt](tables.txt), together with the earlier S6b checks.

The argument uses the finite comparison in the
[weighted prefix proof](../weighted_prefix/PROOF.md) and the
[dimension-12 reduction](../joint_prefix/PROOF.md). It needs no external
scalar theorem, solver status or tree representation. The older statement
that the last shape is open describes the point reached by that reduction.

## 1. From boxes to three lines and a point

Suppose a cover exists. By S6b, on the free grid the prefix is
\(G=[3]\times[7]\times[9]\), with \([q]=\{0,\ldots,q-1\}\), and the
\(xy,xz\) lists have the form
\[
 x=0,\ y<4\qquad\text{and}\qquad x=1,\ z<4.
\]
Fill \(yz\) to four different lines by adding boxes. The 345 rows with
16-digit keys and second field at most four in
[levels.txt](../joint_prefix/levels.txt) exhaust the possibilities up to
relabelling. Delete any redundant \(xyz\) points already covered by the
pairs and fill to four distinct points outside the pair lists. This
preserves a cover and is possible since at least \(125-12=113\) points
remain before \(xyz\). Let \(R\) be the final residual prefix.

Take a nonnegative weight \(w\) supported on \(R\), of mass \(W\) and
maximum \(M\). The following quantities use the whole grid, including
points of weight zero. For a center \(v\in G\), define
\[
 s_v(u)=\#\{i:u_i=v_i\},\qquad
 P_v=\sum_u w(u)s_v(u),\qquad
 E_v=\sum_u w(u)(s_v(u)-1)_+ .
\]
Thus \(P_v\) sums the three plane weights through \(v\), and \(E_v\)
sums the three line weights through \(v\) and subtracts \(w(v)\).

Use the fixed S6b schedule for \(j=4,\ldots,12\),
\[
 q=(13,15,19,25,27,33,37,39,43),\quad k=(1,1,1,2,2,2,2,3,3),\quad
 t_j=2^{k_j},\quad d_j=q_j-4(t_j-1),\quad D=\prod_j d_j.
\]
The finite union bound and convex comparison of S6a, Section 2 give on
every remaining fibre
\[
 1\le\sum_j\mathbb E_U \frac4{d_j}(m-t_j+mF(u))_+ .
\]
Here \(U\) is the set of earlier successful tail bits, independently of
means \(1/d_i\), and \(m=2^{|U|}\). The term for boxes without a prefix
part was bounded by \(4(m-1)\) since singletons are absent. The quantity
\(4mF(u)\) counts matching boxes with a nonempty prefix part.

For each \(j\) and earlier tail subset \(T\), there are seven lists, one
for each nonempty prefix direction \(S\), of boxes with direction
\(S\cup T\cup\{j\}\). Keep their prefix patterns, pad each list arbitrarily
to length four, then independently draw one entry uniformly from each.
Padding can only increase the upper bound. The singleton prefix patterns
give a center \(v\). The three pair patterns give lines \(L_i\) varying
coordinate \(i\in\{x,y,z\}\). The triple gives a point \(p\). Write
\[
 N(u)=s_v(u)+\ell(u)+{\bf1}_{u=p},\qquad
 \ell(u)=\sum_i {\bf1}_{u\in L_i}.
\]
The padded \(F(u)\) is the mean of \(N(u)\) for uniform \(T\subseteq U\)
and the stated draws. The law for each \(j,T\) is the same whenever
\(T\subseteq U\). In particular \(L_x\) is a shared choice across slices,
while \(L_y,L_z\) each select a particular slice.

Set \(g_{j,U}=4D\Pr(U)/d_j\), an integer. For \(m\ge t_j\) pay the
constant \(m-t_j\) and use linearity for \(mF\). For \(2m=t_j\) or
\(4m=t_j\) use Jensen's inequality on \((F-1)_+\) or \((F-3)_+\),
respectively. For \(8m\le t_j\) the charge vanishes since \(F\le7\).
In the first three regimes \(m\) cancels the \(1/m\) from averaging over
\(T\subseteq U\).

For each \(j,T\), let \(a,b,c\) be the respective sums of \(g_{j,U}\)
over those three regimes with \(U\supseteq T\). These coefficients depend
on \(j,T\). Define \(H=\sum_{j,U}g_{j,U}(m-t_j)_+\).
Then, writing \(\langle f\rangle=\sum_u w(u)f(u)\), we have
\[
 (D-H)W\le
 \sum_{j,T}\mathbb E\Big[
 a\langle N\rangle+b\langle(N-1)_+\rangle+c\langle(N-3)_+\rangle\Big].
 \tag{1}
\]
The checker recomputes
\[
 (D,H,A,B,C)=(25084434375,599983000,10768117160,42200018620,26594870400),
 \qquad (A,B,C)=\sum_{j,T}(a,b,c).
\]
In (1), dropping the one point from \(N\) costs at most \((A+B+C)M\)
in total by the unit slope bound. We next bound the rest **for the
same center and lines in all three terms**.

## 2. Geometry of the three slices

Fix \(v\). Call a line centered if it contains \(v\), aligned if at
least one of its two fixed entries agrees with \(v\), and unaligned
otherwise. Centered lines are aligned. Let \(I\) be the set of indices
of the centered lines. Write \(w(L)=\sum_{u\in L}w(u)\).

**Threshold one.** Let \(S=\{u:s_v(u)\ge1\}\). On \(S\) the excess
over the singleton part \((s_v-1)_+\) is exactly \(\ell\). An aligned
line is entirely in \(S\). An unaligned line meets \(S\) at just one
point. Outside \(S\), only intersections of unaligned lines contribute
and the excess at a point on \(r\ge1\) lines is \(r-1\). Charge one unit
to each of \(r-1\) lines, always leaving \(L_x\) uncharged if present.
Any line meets the two other lines in at most two points in total. Thus
\[
 \langle(s_v+\ell-1)_+\rangle
 \le E_v+\sum_{i\ \mathrm{aligned}}w(L_i)
           +\sum_{i\ \mathrm{unaligned}} h_i M,\qquad (h_x,h_y,h_z)=(1,3,3).
 \tag{2}
\]

**Threshold three.** If \(I=\varnothing\), the total charge is at most
\(M\). At a point with two matches, let \(k\) be the mismatched coordinate.
Line \(L_k\) cannot be present, since it would be centered. Both other
lines must be present to contribute and the excess is one. Each of
these two lines has its unique fixed mismatch at \(k\). There cannot be
two such contributing points, since their pairs of lines would share a
line, forcing the same \(k\), the same pair and the same intersection.
A point with just one match needs all three lines and has excess one.
Such a triple intersection precludes any other pair intersection.
There is no charge at zero matches or at \(v\).

If \(I\ne\varnothing\), the charge at \(v\) is \(|I|w(v)\). A point
with one match cannot have all three lines since every point on a
centered line has at least two matches. At a point with two matches
and mismatch \(k\), a positive charge requires \(L_k\) to be present.
Otherwise both other lines would be noncentered there and \(L_k\)
would also be noncentered, contradicting \(I\ne\varnothing\).
Thus \(k\in I\), and each other line through this point contributes
one additional unit. Each such \(L_i\) has a unique fixed mismatch at
\(k\), and the charged point is its intersection with \(u_i=v_i\).

These two claims can also be checked by relabelling \(v\) to zero and
testing all \(63\cdot27\cdot21=35721\) line triples. The separate
[geometry check](geometry.py) counts any positive coefficient left
unpaid at each point and checks that the total fits the allowed number
of charges of size \(M\).

## 3. Computing the bound

For \(r\in G\) let \(l_i(r)\) be the weight of the line through \(r\)
varying \(i\), and \(l_i^*=\max_r l_i(r)\). Fix \(v,I,a,b,c\). For each
\(i\in I\) put
\[
 Q_i=(a+b)l_i(v)+c\,w(v).
\]
For \(i\notin I\) use the maximum of the following options.

* An unaligned line costs at most \(a l_i^*+b h_i M\).
* An aligned noncentered line differs from the center line in one
  fixed coordinate \(k\ne i\). Its intersection with \(u_i=v_i\) is
  \(r\), obtained from \(v\) by varying only \(k\). Maximize
  \((a+b)l_i(r)+c\,{\bf1}_{k\in I} w(r)\) over both \(k\ne i\) and
  all their values. Allowing \(r=v\) enlarges the bound.

Write
\[
 S_{a,b,c}(v)=aP_v+bE_v+
 \max_{I\subseteq\{x,y,z\}}\left[cM{\bf1}_{I=\varnothing}+\sum_i Q_i\right].
\]
By Section 2 a necessary inequality is
\[
 (D-H)W\le (A+B+C)M+\sum_{j,T}\max_v S_{a,b,c}(v). \tag{3}
\]
All terms on the right are monotone in the point weights. The maximum
for each coefficient triple is homogeneous in that triple. The checker
combines proportional triples using their integer gcd.

**Integer refinement at the first stage.** For \(j=4,T=\varnothing\)
the coefficient triple is \((0,4D/9,0)\). The four padded \(x4\)
patterns give counts \(a_0,a_1,a_2\) of the three \(x\) values, summing
to four. Here \(x4\) denotes the direction consisting of \(x\) and
coordinate 4. In the independent draws of Section 1 the \(y,z\) choices
have the same law for every \(x\). For fixed counts we can therefore
replace this one summand in (3) by
\[
 \frac D9\max_{y,z}\sum_{i=0}^2 a_i S_{0,1,0}(i,y,z).       \tag{4}
\]
This retains the common \(y,z\) choice. There are 15 count triples.
The weights may depend on the given counts because (1) applies to
each fixed padded family. No parameter depends on an observed tail bit.

## 4. Exact exhaustion

Given a partial set of \(d\) of the four \(xyz\) points, the table
provides a preliminary weight \(w_0\) vanishing on the pair lists and
these \(d\) points. Restrict \(w_0\) to \(R\). On the left of (3) use
\(W_0-(4-d)M_0\) as a lower bound for \(W\), and on the right use
\(w_0\) throughout, including in (4) when applicable. The **margin**
is this lower bound for the left side minus this upper bound for the
right side. A positive margin rules out every completion of that subset.

The checker tries the empty subset first. If needed it tries every
remaining labelled single point. A subset of size \(d\ge2\) needs
a check only if all its immediate subsets survived. Any actual set
of four points would have to pass every subset test. The enumeration
works on labelled sets, using symmetry solely to look up weights.

| Test | Distinct tables used |
|---|---:|
| Four \(yz\) lines alone | 325 |
| One specified \(xyz\) point | 569 |
| Two specified points | 79 |
| Three specified points | 6 |
| Four specified points and a first-stage allocation | 15 |

Of the 345 input classes, 20 need single-point tests. The only labelled
set reaching size four without a prior exclusion is
\[
 yz=\{(4,4),(4,5),(4,6),(4,7)\},\qquad
 xyz=\{(0,4,0),(0,4,1),(0,4,2),(0,4,3)\}.
\]
All 15 allocations in (4) are excluded. All 994 margins are strictly
positive, with minimum \(317387115305\). This proves the theorem.

**Table encoding.** Each row has a key and a comma-separated list of
integers. The key starts with the 16-digit S6b key. A colon introduces
the concatenated triples of specified points if any. Another colon
introduces the three digits of the allocation if present. To normalize
a point set, keep the endpoints of the four \(yz\) lines fixed individually.
Try all orders of the points and name previously unused endpoints on
each side in order of first occurrence by the least available label
in the same block (below four or at least four). Take the least sorted
list. Every such renaming extends to a block-preserving permutation.

In lexicographic order of the grid, skip points removed by the pairs
or the specified triples. For each new triple of \(x\), \(y\)-group
and \(z\)-group take the next table entry, reusing the entry on later
occurrences. Each endpoint of a line or specified point has its own
group. Group the remaining values on each side by block.

**Arithmetic.** Entries lie in \([0,100000]\). Before the final scalar
accumulation, the NumPy arrays use signed 64-bit integers. We have
\(P_v\le111M,\ E_v\le19M,\ \sum_i l_i^*\le19M\). The line terms in
any option sum to at most \(19(a+b)M+3cM\), with at most \(cM\) more
for an empty \(I\). Each reduced coefficient is at most \(A+B+C\).
Even \(200(A+B+C)100000<2^{63}\). The special weighted sum in (4)
uses just the unit triple before multiplication by \(D/9\). All final
coefficient multiplications and sums use Python integers.

## 5. Scope and reproduction

Run `python3 scripts/verify_core.py` from the repository root. It checks
the preceding reductions and both scripts here. Python 3.11+ and NumPy
suffice. Linear programming [numerical] suggested the weights. No solver
is used for the certificate checks.

Lifting smaller covers to dimension 12 and lifting the verified S5
5-cover from dimension 5 now give \(r_7^*(n)=5\) for \(5\le n\le12\).
Dimension 13 remains [open]. The proof does not impose the S6b shape in
higher dimensions. See [BUDGET.md](BUDGET.md) for a limitation of using
the slice allocations without their positions.
