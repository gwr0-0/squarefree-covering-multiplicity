# A weighted three-coordinate obstruction at \(p=7,\ r=4,\ n=11\)

**[proved]** No 4-admissible family covers \(B_{11}(7)\), even with arbitrary
overlaps. **[verified]** The finite inequalities below are checked by
[check_n11.py](check_n11.py) using Python 3.11+ and only the standard library.
The proof includes the squarefree convex comparison it needs.

## 1. Keep the first three coordinates

In each coordinate retain any \(p_i-4\) values missed by the singleton boxes.
Restriction preserves a putative cover, removes every singleton and leaves
at most four boxes per direction of size at least two. Write the free grid as
\[
 G\times\prod_{j=4}^{11}[q_j],\qquad
 G=[3]\times[7]\times[9],\quad
 (q_4,\ldots,q_{11})=(13,15,19,25,27,33,37,39),
\]
where \([d]=\{0,\ldots,d-1\}\). Call the first coordinates \(x,y,z\).
We may fill each of \(xy,xz,yz,xyz\) to four distinct boxes by adding
arbitrary unused patterns on that direction. This preserves coverage.
Let \(R\) be the points of \(G\) missed by these sixteen boxes.

For any nonnegative weight \(w\) supported on \(R\), put \(W=\sum_G w\),
\(M=\max_G w\). Let \(P_i\) be the largest weight of a plane fixing \(i\),
and \(L_i\) that of a line varying only \(i\), for \(i=x,y,z\).
Write \(P=\sum_i P_i,\ L=\sum_i L_i\) and
\[
 E=\max_{v\in G}\sum_{u\in G}w(u)
       \left(\sum_{i=x,y,z}{\bf1}_{u_i=v_i}-1\right)_+ .
\]
Here \(s_+=\max(s,0)\). The key necessary condition for a cover is
\[
 \boxed{(D-H)W\ \le\ A P+(A+B)(L+M)+B E+4 C M.} \tag{1}
\]
The constants in order \(D,H,A,B,C\) are
\(1672295625,33853384,652763096,2641729924,1463333760\).
Sections 2 and 3 prove (1). Section 4 gives weights contradicting it for
every possible prefix family.

## 2. A fixed schedule on each remaining fibre

Fix \(u\in R\). Assign each box meeting this fibre to its largest tail
coordinate \(j\). Use the same numbers on every fibre and every history,
\[
 (k_4,\ldots,k_{11})=(1,1,1,2,2,2,2,3),\qquad
 t_j=2^{k_j},\qquad d_j=q_j-4(t_j-1).
\]
Thus \(d=(9,11,15,13,15,21,25,11)\).
Given all earlier tail values, let \(f\) be the number of values forbidden
by boxes at this stage whose earlier requirements hold. Assign probability
\(1/d_j\) to each of \(d_j\) distinct values, taking as many allowed values
as possible. The conditional probability of a stage hit is exactly
\((f-4(t_j-1))_+/d_j\). This defines a probability law even after earlier
hits. It preserves all earlier marginals. Under coverage, a union bound gives
a sum of stage hit probabilities at least one. We may upper bound \(f\) by
the number of matching boxes, counting repetitions.

**Convex comparison.** For a sequential law with each conditional atom at
coordinate \(i\) bounded by \(b_i\), consider a nonnegative weighted sum of
cylinder indicators. Under any increasing convex function, its expectation
is bounded above by replacing every fixed-value test on \(i\) by the same
Bernoulli bit of mean \(b_i\), independent across coordinates.

Indeed, process coordinates in reverse. Condition on the earlier history
and on any independent bits already introduced. The sum as a function of
the current value \(v\) is \(s+a_v\), with \(a_v\ge0\). Put \(a=\sum_v a_v\).
For \(a>0\), the chord bound gives
\[
 \sum_v p_v\Phi(s+a_v)
 \le \Phi(s)+\frac{\sum_v p_v a_v}{a}\big(\Phi(s+a)-\Phi(s)\big)
 \le (1-b_i)\Phi(s)+b_i\Phi(s+a).
\]
The case \(a=0\) is immediate. The new sum still has nonnegative
coefficients for fixed later bits, so iteration proves the claim.

Apply this to the positive part at stage \(j\) with independent bits
of means \(1/d_i\) for \(4\le i<j\). For a fixed pattern with \(K\) ones
let \(m=2^K\), the number of subsets of the successful earlier tail indices.
With empty prefix at most \(4(m-1)\) boxes survive, since the singleton
\(\{j\}\) is absent. For each nonempty direction \(S\) in \(G\) at most
\(4m\) prefix patterns survive, with repetitions allowed. Write \(F_S(u)\)
for the number matching \(u\), divided by \(4m\), and \(F=\sum_S F_S\).
Each \(F_S\) is a convex combination of pattern indicators and zero.
These lists are built from the original boxes by filtering only on tail
bits, so the same lists work simultaneously for every \(u\). The stage
bound inside the bit expectation is therefore
\[
 \frac4{d_j}\big(m-t_j+mF(u)\big)_+ . \tag{2}
\]
The bit law is common to all fibres even though their actual conditional
distributions can differ.

## 3. Sum (2) with the prefix weights

For each fixed bit pattern the following bounds apply.

- If \(m\ge t_j\), the weighted sum inside (2), omitting \(4/d_j\),
  is at most \((m-t_j)W+m(P+L+M)\), by linearity.
- If \(2m=t_j\), then \(\sum w(F-1)_+\le E+L+M\).
  First charge the pair and triple directions linearly using
  \((a+b-1)_+\le(a-1)_++b\) for \(b\ge0\). For the three singleton
  prefix directions use convexity to replace each mixture by a single
  pattern attaining at least the average value. Zero can be replaced
  by any pattern by monotonicity. The resulting bound is exactly \(E\).
- If \(4m=t_j\), then \(\sum w(F-3)_+\le4M\). Bound \(w\) by \(M\)
  and sum over the whole grid. By convexity as above one may take one
  pattern per nonempty prefix direction. Apply the comparison of Section 2
  to uniform independent coordinates on \(G\). The comparison sum is
  \(2^J-1\) with \(J\) the number of successful bits with probabilities
  \(1/3,1/7,1/9\). Only \(J=3\) contributes after subtracting 3, giving
  \(189\cdot 4/189=4\) in the unweighted sum.
- For \(8m\le t_j\), use \(F\le7\) to obtain zero.

These exhaust the powers of two. Put \(D=\prod_j d_j\). Define the four
coefficients by summing over stages and taking expectations over earlier
bits in each term,
\[
 (H,A,B,C)=D\sum_{j=4}^{11}\frac4{d_j}
 \mathbb E\left((m-t_j)_+,\ m{\bf1}_{m\ge t_j},\
             m{\bf1}_{2m=t_j},\ m{\bf1}_{4m=t_j}\right).
\]
The script sums the \(1+2+\cdots+128=255\) bit strings across stages
exactly. Summing the union bounds from Section 2 against \(w\) gives (1).
This argument permits weights chosen after the prefix boxes are known.
It uses a fixed tail schedule throughout.

## 4. Exhaust the prefix cases

Define the **gap** as the left side of (1) minus its right side. A positive
lower bound contradicts coverage.

### Uniform weights

Take \(w={\bf1}_R\). For each value \(i\) of \(x\) let \(r_i,s_i\) count
the \(xy,xz\) boxes fixing \(x=i\), respectively. Both triples sum to four.
Set
\[
 e_0=\sum_i r_i s_i,\qquad t=\min_i(9r_i+7s_i-r_i s_i).
\]
The twelve pair boxes have total size \(4(9+7+3)=76\) counting overlaps.
Write their union size as \(76-e\). The \(xy,xz\) intersections alone cost
\(e_0\), hence \(e\ge e_0\). Deleting at most four more points gives
\(W\ge109+e\).

Every \(x\)-plane loses four points to \(yz\) and at least \(t\) points
to the union of \(xy,xz\). Any overlap between these two deletions is
at most \(e\), since even their total overlap across planes is \(e-e_0\).
Thus \(P_x\le59-\max(0,t-e)\). Similarly the opposite pairs give
\(P_y\le23,\ P_z\le17\). Also \(L\le19,\ M\le1,\ E\le18\), the last by
counting the three lines through a center with its weight counted twice.
Consequently the gap is at least
\[
 (D-H)(109+e)-A(99-\max(0,t-e))-(A+B)20-18B-4C.
\]
This increases with \(e\) since \(D-H>A\). Substitution of \(e_0\) and
enumeration of all \(15^2=225\) ordered degree pairs give 213 positive
bounds, the smallest \(547191557\). Up to a **common** permutation of the
three \(x\) values the remaining pairs \((r_i,s_i)\) are
\[
 ((4,0),(0,4),(0,0)),\qquad ((4,0),(0,3),(0,1)).
\]

### Three weight tables

In either case relabel values within each coordinate so the \(xy\) boxes
have \(x=0,\ y<4\). In case 0 the \(xz\) boxes have \(x=1,\ z<4\).
In cases 1 and 2 three have \(x=1,\ z<3\). The fourth has \(x=2\) and
either shares a \(z\) value (relabel it 0, case 1) or uses a new value
(relabel it 3, case 2). There are no restrictions on \(yz,xyz\).

For a preliminary weight \(w_0\), first set every point on \(xy,xz\)
to zero. For all other points use the entry below indexed by \(x\)
and the indicated row. Within each entry read the list from left to
right as \(z\) increases, starting a new block at each cut.

| Case | Cuts in \(z\) | Row | \(x=0\) | \(x=1\) | \(x=2\) |
|---|---|---|---|---|---|
| 0 | 4 | \(y<4\) | 0,0 | 0,100 | 68,87 |
| 0 | 4 | \(y\ge4\) | 100,61 | 0,97 | 100,42 |
| 1 | 3 | \(y<4\) | 0,0 | 0,100 | 82,100 |
| 1 | 3 | \(y\ge4\) | 100,77 | 0,97 | 100,42 |
| 2 | 3,4 | \(y<4\) | 0,0,0 | 0,93,100 | 81,0,100 |
| 2 | 3,4 | \(y\ge4\) | 100,100,68 | 0,100,91 | 100,0,41 |

In particular \(x=2,z=0\) in case 1 stays zero. The following statistics are computed
on all 189 points, including all 189 possible centers for \(E\).
In each case \(M_0=100\).

| Case | \(W_0\) | Planes \(x,y,z\) | Lines varying \(x,y,z\) | \(E_0\) | Gap lower bound |
|---|---:|---|---|---:|---:|
| 0 | 10228 | 4658, 1800, 1348 | 200, 691, 707 | 1282 | 130307409844 |
| 1 | 10844 | 4412, 1796, 1448 | 216, 691, 764 | 1392 | 601553709176 |
| 2 | 10744 | 4487, 1800, 1400 | 200, 673, 743 | 1367 | 769574496724 |

Use \(w=w_0{\bf1}_R\). The four \(yz\) lines and four \(xyz\) points
remove weight at most \(4(L_{0,x}+M_0)\). All right-side statistics
can only decrease. The final column uses \(W_0-4(L_{0,x}+M_0)\) on the
left and the preliminary statistics on the right. Every gap is positive.

This proves the obstruction. Lifting any smaller cover to dimension 11
and using the verified dimension-5 upper witness yields
\(r^*_7(n)=5\) for \(5\le n\le11\). The existence of a 4-cover in any
dimension at least 12 remains [open].

## Reproduction and scope

Run `python3 artifacts/weighted_prefix/check_n11.py` from the repository root.
Linear programming helped find weights [numerical]. Only the displayed
inequalities and the exact checks of the fixed tables enter the proof.
The earlier scalar value \(U_{11}>1\) at the recorded schedule is unchanged.
No optimality, infinite tail or forgoing-tree assumption is used.
