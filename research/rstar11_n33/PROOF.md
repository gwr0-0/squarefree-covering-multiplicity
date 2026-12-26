# An unconditional weighted-prefix obstruction for $p_1=11,r=5,n=33$

**Date:** 2026-12-26.  All files for this note are under
`research/rstar11_n33/`; no tracked file was modified.

## Result

**Theorem [proved].** There is no 5-admissible squarefree box cover of
$B_{33}$ for the primes starting at $11$. Consequently there is no such
cover for any $n\le 33$, and
\[
 r_{11}(n)\ge 6 \qquad (1\le n\le 33).
\]
The proof uses only the finite weighted-prefix inequality, exact integer
arithmetic and the rational weight table below. It is unconditional: no
SCAL input and no solver output is used in the proof.

Previously the same weighted-prefix test proved $n\le32$
(`research/rstar11_analytic/PROOF.md`).  At $n=33$ the uniform-weight test
has exactly six bad degree pairs.  The new ingredient is a nonuniform
weight for those six shapes.  A finite convex deletion bound makes the
same weight work for all choices of the remaining $yz$ and $xyz$ boxes.

## 1. The inherited weighted-prefix inequality

Let $q_i=p_i-5$ for the primes $p_1=11,p_2=13,p_3=17,\ldots$, so
$q=(6,8,12,14,18,24,\ldots)$.  Retain six, eight and twelve values in the
first three coordinates and call them $x,y,z$; put
$G=[6]\times[8]\times[12]$ ($|G|=576$).  Fill the lists in the four
prefix directions $xy,xz,yz,xyz$ to five distinct patterns each, and let
$R\subseteq G$ be the points missed by all twenty patterns.  For
nonnegative $w$ supported on $R$ define
\[
 W=\sum_G w,\quad M=\max_G w,\quad
 P_i=\max_{\text{$i$-plane}}\sum w,\quad
 L_i=\max_{\text{line varying only $i$}}\sum w,
\]
\[
 P=P_x+P_y+P_z,\qquad L=L_x+L_y+L_z,\qquad
 E=\max_{v\in G}\sum_{u\in G}w(u)\left(\sum_{i=x,y,z}{\bf1}_{u_i=v_i}-1\right)_+.
\]
For tail coordinates $4,\ldots,n$, choose $t_j=2^{k_j}$ and
\[
 d_j=q_j-5(t_j-1)>0,\qquad D=\prod_{j=4}^n d_j.
\]
Define $(H,A,B,C)$ by the exact recurrence in
`coefficients_gen.py`/`research/rstar11_analytic/PROOF.md` Section 1:
\[
 (H,A,B,C)=\sum_{j=4}^n\sum_{U}\frac{5D\,P(U)}{d_j}
 \big((m-t_j)_+,\ m{\bf1}_{m\ge t_j},\ m{\bf1}_{2m=t_j},\ m{\bf1}_{4m=t_j}\big),
\]
where $m=2^{|U|}$ and $P(U)=\prod_{i\in U}d_i^{-1}\prod_{i<j,i\notin U}(1-d_i^{-1})$.

The weighted-prefix lemma in that proof is valid for every tail length
$n$; its derivation never uses $n\le32$.  It states that every
5-admissible cover satisfies, for every such $w$,
\[
 (D-H)W\ \le\ A P+(A+B)(L+M)+B E+4CM. \tag{1}
\]
All constants below are exact integers: $D$ as above and
$H D,A D,B D,C D$ are the integers returned by the checker.

At $n=33$ use the schedule from `check_boundary_n33.py`:
\[
 (q_4,\ldots,q_{33})=
 (14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126,132,134,144,146,152),
\]
\[
 (k_4,\ldots,k_{33})=(0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4).
\]
Then
\[
 D=541701602160804473638526627046312386804185993842.
\]
The exact checker computes $(H D,A D,B D,C D)$ and uses them in every
comparison below.

## 2. The uniform-weight boundary

For $w={\bf1}_R$, write $r_i=\#\{xy\text{ boxes with }x=i\}$ and
$s_i=\#\{xz\text{ boxes with }x=i\}$.  Both triples sum to five.  Put
\[
 e_0=\sum_i r_i s_i,\qquad t=\min_i(12r_i+8s_i-r_is_i).
\]
For $e$ in $[e_0,130]$ one has
\[
 W\ge 441+e,\quad P\le 201-\max(0,t-e),\quad L\le26,\quad E\le25,\quad M=1.
\]
(The formulas are exactly those of `check_boundary_n33.py`; $e=130-|xy\cup xz\cup yz|$.)
Checking all $21^2=441$ degree pairs and all integer $e$ gives:

* 435 degree pairs have a strictly positive worst-case gap;
* exactly six have a negative gap, all with worst value
  \[
  \frac{\text{gap}}D=-4.455656938343295\ldots;
  \]
* they are the six ordered pairs
  \[
  ((0,0,5),(0,5,0)),\ ((0,0,5),(5,0,0)),\ ((0,5,0),(0,0,5)),
  \]
  \[
  ((0,5,0),(5,0,0)),\ ((5,0,0),(0,0,5)),\ ((5,0,0),(0,5,0)).
  \]

The output is reproduced by `python3 check_n33_complete.py`.

## 3. The six exceptional shapes and a nonuniform weight

For one of the six exceptional degree pairs, all five $xy$ boxes have
the same $x$-value $a$ and all five $xz$ boxes have a different
$x$-value $b$.  Since the five filled $xy$ patterns are distinct and
share $x=a$, their $y$-values are five distinct values; relabel $y$ so
that they are $0,1,2,3,4$.  Relabel $z$ similarly for the $xz$ boxes.
A permutation of the six $x$-labels puts $a=2,b=1$.  Thus every one of
the six cases is equivalent to the canonical shape
\[
 \text{all five }xy\text{ boxes have }(x,y)=(2,y),\ y<5;
 \qquad
 \text{all five }xz\text{ boxes have }(x,z)=(1,z),\ z<5. \tag{2}
\]
The $yz$ and $xyz$ lists are still arbitrary (five distinct patterns each).

Define the rational weight $w_0$ on all of $G$ by $w_0=w/8$, where the
integer table $w(x,y,z)$ is listed below (values $0,\ldots,8$).  It is
zero on the $xy$ and $xz$ boxes of (2).  This table is also stored
verbatim in `n33_exception_weight.json` (SHA-256
`bd7584a443399e2f4386bce7c4072ae2e48e2f358f41e6cf5baa4d9690b57947`).

```
x=0:
  y=0: 8 8 8 8 8 8 8 8 0 2 8 8
  y=1: 8 8 8 8 8 8 2 0 8 8 8 8
  y=2: 8 8 8 8 8 6 0 4 8 8 8 8
  y=3: 8 8 8 8 8 2 8 8 8 8 0 8
  y=4: 8 8 8 8 8 8 8 6 4 8 8 0
  y=5: 2 4 2 8 4 8 5 0 0 8 0 8
  y=6: 8 6 8 2 6 0 8 8 8 2 0 8
  y=7: 8 8 8 8 8 8 8 8 8 8 0 2
x=1:
  y=0: 0 0 0 0 0 8 8 8 8 8 8 8
  y=1: 0 0 0 0 0 8 8 8 8 8 8 8
  y=2: 0 0 0 0 0 8 8 8 8 8 8 8
  y=3: 0 0 0 0 0 8 8 8 8 8 8 8
  y=4: 0 0 0 0 0 8 8 8 8 8 8 8
  y=5: 0 0 0 0 0 8 8 8 8 8 8 2
  y=6: 0 0 0 0 0 8 2 2 8 8 8 8
  y=7: 0 0 0 0 0 2 8 8 2 2 2 8
x=2:
  y=0: 0 0 0 0 0 0 0 0 0 0 0 0
  y=1: 0 0 0 0 0 0 0 0 0 0 0 0
  y=2: 0 0 0 0 0 0 0 0 0 0 0 0
  y=3: 0 0 0 0 0 0 0 0 0 0 0 0
  y=4: 0 0 0 0 0 0 0 0 0 0 0 0
  y=5: 8 8 8 8 8 8 0 8 8 2 8 8
  y=6: 8 8 8 8 8 8 8 6 8 8 4 0
  y=7: 8 8 8 8 8 6 8 8 0 6 6 8
x=3:
  y=0: 8 8 8 8 8 4 8 2 8 8 4 8
  y=1: 8 8 8 8 8 4 6 8 8 0 8 8
  y=2: 8 8 8 8 8 8 8 4 8 8 6 0
  y=3: 8 8 8 8 8 8 8 8 2 0 8 8
  y=4: 8 8 8 8 8 8 8 2 8 8 0 8
  y=5: 8 8 6 4 8 0 3 8 8 6 8 2
  y=6: 4 2 6 6 2 2 8 0 0 0 8 8
  y=7: 6 8 6 8 8 0 7 5 8 8 8 8
x=4:
  y=0: 8 8 8 8 8 4 8 8 8 6 8 0
  y=1: 8 8 8 8 8 4 8 8 8 8 6 0
  y=2: 8 8 8 8 8 8 8 8 8 0 2 8
  y=3: 8 8 8 8 8 8 0 8 6 8 8 4
  y=4: 8 8 8 8 8 8 2 8 8 0 8 8
  y=5: 6 8 8 4 8 8 8 8 8 8 0 4
  y=6: 4 8 8 8 8 6 0 8 0 6 8 8
  y=7: 8 2 2 6 2 8 1 2 6 0 8 0
x=5:
  y=0: 8 8 8 8 8 8 0 6 8 8 4 8
  y=1: 8 8 8 8 8 8 8 8 0 8 2 8
  y=2: 8 8 8 8 8 2 8 8 0 8 8 8
  y=3: 8 8 8 8 8 6 8 0 8 8 8 4
  y=4: 8 8 8 8 8 0 6 8 4 8 8 8
  y=5: 8 4 8 8 4 0 8 0 0 0 8 8
  y=6: 8 8 2 8 8 8 6 8 8 8 4 0
  y=7: 2 6 8 2 6 8 0 1 8 8 8 6
```

For this table the exact statistics are:
\[
 W_0=3072,\quad M=8,\quad
 (P_x,P_y,P_z)=(605,384,256),\quad
 (L_x,L_y,L_z)=(32,58,82),\quad E=164
\]
in the units $1/8$ (so $W_0/8=384$, $M/8=1$, etc.).

Now let $R$ be the residual set after also deleting the five arbitrary
$yz$ boxes and the five arbitrary $xyz$ boxes, and set
$w=w_0{\bf1}_R$.  Each $yz$ box is a line varying only in $x$, hence has
$w_0$-weight at most $L_x$; each $xyz$ box is a point of weight at most
$M$.  Therefore
\[
 W(w)\ \ge\ W_0-5L_x-5M=3072-160-40=2872 \quad\text{(units $1/8$)}. \tag{3}
\]
Moreover, pointwise $w\le w_0$, so all five right-side statistics of (1)
can only decrease:
\[
 P(w)\le P(w_0),\quad L(w)\le L(w_0),\quad M(w)\le M(w_0),\quad E(w)\le E(w_0).
\]
Consequently the gap of (1) for the actual residual weight $w$ is at least
\[
 \begin{aligned}
 &(D-H D)(W_0-5L_x-5M)-A D\cdot P(w_0)\\
 &\qquad -(A+B)D\cdot(L(w_0)+M(w_0))-B D\cdot E(w_0)-4C D\cdot M(w_0),
 \end{aligned}
\]
where all statistics are in units $1/8$.  Exact integer evaluation gives
\[
 12498188788004541136988139951977110972018822432929
\]
for that numerator, i.e.
\[
 \frac{\text{robust gap}}D
 =\frac{7347553667257225830092968813625579642574263629}
 {2547685371714541910116527346484714341230739536}
 =2.884011404560708\ldots>0. \tag{4}
\]
Thus (1) is violated for every possible choice of the five $yz$ and five
$xyz$ patterns.  Hence none of the six exceptional prefixes can occur in
a cover.  Combined with the 435 positive uniform gaps, no 5-admissible
cover exists at $n=33$.

Finally, a cover at any $n<33$ lifts to $n=33$ by ignoring the added
coordinates (each box becomes a cylinder).  Hence no cover exists for any
$n\le33$.  This proves the theorem.

## Reproduction and scope

Run, from the repository root,
```
python3 research/rstar11_n33/check_n33_complete.py
```
(only the standard library).  It redoes the 441-pair scan, checks the six
negative pairs, verifies zero weight on (2), computes all five statistics
and the robust gap exactly, and prints the PASS lines.  The standalone
`python3 research/rstar11_n33/exact_weight_check.py` repeats the weight
computation with `Fraction`.

The nonuniform table was found with the linear program in `lp_weight.py`.
The LP is `[numerical]` exploration only and is not part of the proof; the
proof uses only the displayed rational table and the exact inequality
check.  The earlier exploratory LP `.work/route_analytic/lp_bad_n33.py` charged all
plane, all line and all-center variables separately instead of using
maxima, so its negative result was not a bound for (1).

No claim is made here about $n=34$ or about $r^*_\infty(11)$ in general.
The all-$n$ statement remains `[open]`.  This note only extends the
unconditional finite obstruction from $n\le32$ to $n\le33$.
