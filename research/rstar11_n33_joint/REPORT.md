# Independent cross-audit: the kappa=2 shared-centre joint test for p=11, r=5, n=33

**Date:** 2026-12-26. **Agent:** r5-joint-b (new context, independent of the
other `.work/` agents). **Evidence:** the weighted-prefix lemma and its
joint refinement are `[proved]`; all finite arithmetic in this report is
`[verified]` by integer/rational scripts (standard library or exact integer
NumPy sums); the LP step is `[numerical]` and is used only to propose
integer weights, which are then checked exactly.

No Git-tracked file was modified, staged, committed or pushed. All scratch
is in `research/rstar11_n33_joint/`. I did not read any other new subagent directory
(in particular `.work/r5_joint_a/`).

## 0. Headline

The corrected six-entry degree sweep at n=33 is fully closed by the
kappa=2 joint inequality.

* Exact coefficients at the n=33 schedule (below) give
  `F(2)/D = 11352295879793517917402969213719870306265180 /
  10163638450988864003124444201401785935760929
  = 1.116951959137134... > 1`; hence the finite threshold condition holds.
* The uniform (separate) test leaves **30,750** negative degree pairs among
  the 63,504 ordered pairs of 252 six-compositions. They form **101**
  orbits under the simultaneous S6 action (orbit sizes sum to 30,750).
* I enumerated the **5,721** Y/Z incidence shapes of those 101
  degree-pair orbits and produced a positive integer weight certificate for
  every one. Exact check: all 5,721 robust gaps are strictly positive; the
  minimum `gap/D` is `7.76800366566727` (LP-proposal value before
  rounding: `7.771509349333897`).
* The remaining 32,754 degree pairs already have a positive separate
  (uniform) gap `>= 0.11037154997996843/D`, hence also a positive joint gap.
  Consequently **all 63,504 degree pairs are excluded**.

No n=33, p_1=11, 5-admissible squarefree box cover exists. A cover at any
n<33 would lift to n=33 by leaving the extra coordinates free (degree stays
<=5), so the same statement holds for all n<=33. This says nothing about
n>=34 or about the official Erdos-Selfridge problem.

## 1. Setup and exact coefficients

Take `q_j = p_j - 5` for p_1=11, so n=33 has

```
Q = (q_4,...,q_33) =
(14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,
 108,122,126,132,134,144,146,152)
K = (0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4)
```

This is the schedule of `research/rstar11_analytic/check_boundary_n33.py`
(30 entries; ten 3's and eight 4's). Put `t_j=2^{k_j}`,
`d_j=q_j-5(t_j-1)`, `D=prod_j d_j`. `coefficients_gen.py` returns
`D=541701602160804473638526627046312386804185993842`, and the integer
scaled coefficients

```
H*D =   47016612633486865267043013597644643937378340850
A*D =   680280737065835078281070100779072999395193505735
B*D =  1179008608973506093111796932394593202510513227455
C*D =  1039315291523454610154054984958673773115170657600
```

(I independently re-derived these from the Poisson-binomial recurrence and
from the alpha/beta item sum below; `A*D`, `B*D`, `C*D` agree with the
corresponding scaled coefficients.)

### Exact finite threshold

For tail index j=0,...,29 set h_j=k_j, x_i=d_i-1 (0<=i<j) and for
`T subset {0,...,j-1}`, `|T|<=h_j-1` define

\[
\alpha_{j,T}=5\Big(\prod_{\ell>j}d_\ell\Big)
   \sum_{q=0}^{j-h_j} e_q(\{x_i:i<j,\ i\notin T\}),
\qquad
\beta_{j,T}=5\Big(\prod_{\ell>j}d_\ell\Big)
   e_{j-h_j+1}(\{x_i:i<j,\ i\notin T\}),
\]
with `e_q` the elementary symmetric polynomial (zero when the index is out
of range).  There are 24,384 contributing `(j,T)` items.  Exact integer
summation gives

```
F(2) = sum_{j,T} min(2 alpha_{j,T}, beta_{j,T})
     = 605054665801234917961743453152841647583321563640
F(2) - D = 63353063640430444323216826106529260779135569798
F(2)/D = 1.116951959137134...
```

For comparison `F(1)/D = 0.5980666891420412... < 1`, so kappa=2 is the
first integer kappa passing.  The alpha/beta formula was independently
checked by enumerating all `U subset {0,...,j-1}` for j<=10 and by checking
`sum_T beta_{j,T} = B*D` (all beta with |T|>=h are zero).  The script
`validate_threshold.py` records this check.  `threshold_n33.py` uses only
integer arithmetic.

### Derivation of the kappa-joint inequality (sign and max audit)

Let `W=sum w`, `P_i` the maximum weight of an i-plane (`i=x,y,z`),
`P=P_x+P_y+P_z`, `L_i` the maximum weight of a line varying only i,
`L=L_x+L_y+L_z`, `M=max w`, and for a centre `v=(v_x,v_y,v_z)` and
`u in G` let

\[
s_v(u)=\#\{i\in\{x,y,z\}:u_i=v_i\},\qquad
P_v=\sum_u w(u)s_v(u),\qquad
E_v=\sum_u w(u)(s_v(u)-1)_+.
\]
Set `E=max_v E_v` and `J_kappa=max_v(P_v+kappa E_v)`.  In particular
`J_kappa` is a **single maximum over 576 centres**, not a sum of plane,
line or centre maxima.  The n=33 weighted-prefix lemma (the same union
bound proof as in `research/rstar11_analytic/PROOF.md`, with r=5) gives,
for every w supported on the residual R,

\[
(D-H)W\le AP+(A+B)(L+M)+BE+4CM. \tag{1}
\]

The n=33 refinement is obtained by retaining, for each successful tail set
`U` (|U|=s, m=2^s) and each `T subset U`, the random centre v_T chosen from
the three singleton-direction padded prefix patterns, the three random
lines and the random point:

\[
N_T(u)=s_{v_T}(u)+\ell_T(u)+1_{\{u=p_T\}}.
\]
The same union-bound/convexity proof, using
`m F_sing(u)=sum_{T subset U} E[s_{v_T}(u)]` and convexity for
`(F_sing-1)_+` and `(F-3)_+`, yields

\[
(D-H)W\le
\sum_{j,T}\mathbb E\bigl[
 a_{j,T}\langle N_T\rangle+b_{j,T}\langle(N_T-1)_+\rangle
 +c_{j,T}\langle(N_T-3)_+\rangle\bigr], \tag{2}
\]
where
\[
a_{j,T}=\sum_{U\supseteq T,\ m\ge t_j}g_{j,U},\quad
b_{j,T}=\sum_{U\supseteq T,\ 2m=t_j}g_{j,U},\quad
c_{j,T}=\sum_{U\supseteq T,\ 4m=t_j}g_{j,U},
\]
`g_{j,U}=5D P(U)/d_j`.  For T with `|T|>=h_j`, `b=c=0`; such T occur only
through `a` and do not affect `F`.  The sums of a and b are `A*D` and
`B*D` (for b, all nonzero terms have |T|<h).

Now fix kappa>0 and choose `0<=lambda_{j,T}<=min(kappa a_{j,T},b_{j,T})`.
With `Lambda=sum lambda`:

\[
aP_v+bE_v=(a-\lambda/\kappa)P_v+(b-\lambda)E_v
          +(\lambda/\kappa)(P_v+\kappa E_v).
\]
Using `E[P_v]<=P`, `E[E_v]<=E`, `P_v+kappa E_v<=J_kappa` in (2), and
`<N_T> = E[s_v]+E[ell]+1_p <= P_v+...` with the multiset terms charged to
`(L+M)`, gives (with `A=sum a`, `B=sum b`)

\[
(D-H)W\le (A-\Lambda/\kappa)P+(B-\Lambda)E
          +(\Lambda/\kappa)J_\kappa +(A+B)(L+M)+4CM. \tag{3}
\]

If `F(kappa)=sum_{j,T} min(kappa alpha_{j,T},beta_{j,T}) >= D`, choose the
lambda's (scaling if necessary) so that `Lambda=D`.  Multiplying (3) by
kappa is the inequality

\[
\boxed{\ \kappa(D-H)W\le(\kappa A-D)P+\kappa(B-D)E+D J_\kappa
       +\kappa(A+B)(L+M)+4\kappa C M.\ } \tag{J}
\]

At kappa=2 all coefficients on the right are positive
(`2A-D=1.51164... D`, `2(B-D)=2.35298...D`, `A+B>0`, `C>0`), and
`D-H>0`; this is the monotonicity needed when residual points are deleted.

**Audit note on the old docstring.**  The old `.work/r3_adaptive/joint_lp.py`
docstring contains the line `+D(J_kappa-P-kappa E) because J_kappa <= P+kappa E`.
As an upper-bound argument that sign is wrong: `J<=P+kappa E` makes
`D(J-P-kappa E)<=0`.  The correct comparison is in gap form,
\[
\mathrm{gap}_{J}(w)=\kappa\,\mathrm{gap}_{\rm sep}(w)
   +D(P+\kappa E-J_\kappa)\ge\kappa\,\mathrm{gap}_{\rm sep}(w),
\]
i.e. the joint RHS is smaller than `kappa` times the separate RHS when
`J<=P+kappa E`.  Equivalently (J) is proved above by the threshold
argument, not by adding a nonpositive term.  The LP code itself correctly
constrains the single maximum variable `j` by `P_v+2E_v<=j` for all v and
does not use the erroneous line.  My derivation uses the correct direction.

## 2. The correct six-tuple uniform scan

Let r=(r_0,...,r_5) and s=(s_0,...,s_5) be the numbers of xy boxes and xz
boxes at each x-value; both are compositions of 5 into 6 entries (252
each).  Put

\[
e_0=\sum_i r_i s_i,\qquad
t=\min_{0\le i<6}(12r_i+8s_i-r_i s_i).
\]
For a weight `w=1_R`, with `e=130-|xy union xz union yz|`, the same
counting as the old proof gives `W>=441+e`, `P_y<=67`, `P_z<=43`,
`P_x<=91-max(0,t-e)`, `E<=25`, `L<=26`, `M=1`.  Therefore the separate
gap is at least

\[
(D-H)(441+e)-A(201-\max(0,t-e))-27(A+B)-25B-4C. \tag{4}
\]
For fixed (r,s) this is piecewise linear in e; since `D-H<A` at n=33 its
minimum is attained at `e=max(e0,t)` (and remains at the endpoint 130 if
needed).  Evaluating (4) for all 252^2=63,504 pairs gives:

* **32,754** pairs with positive gap (best positive `gap/D =
  0.11037154997996843`; attained at `r=(0,0,0,0,0,5)`,
  `s=(0,0,0,0,4,1)`), giving a positive joint gap as well by the gap
  identity above for kappa=2;
* **30,750** pairs with negative gap, worst `gap/D =
  -4.455656938343295` (at `r=(0,0,0,0,0,5)`, `s=(0,0,0,0,5,0)`);
* these 30,750 form **101 simultaneous-S6 orbits** (out of 300 degree-pair
  orbits).  Distribution by number of x-values used: 30 (2 x-values),
  1,440 (3), 10,620 (4), 18,660 (5).  No six-x-value pair is negative.
* orbit count distribution: 1, 12, 38, 50 orbits for support sizes
  2,3,4,5.

**Optional refinement (valid; does not change the negative set).**  Since
`|(xy union xz) intersect yz| = e-e_0`, the plane bound can be sharpened
to `P_x<=91-max(0,t+e0-e)`.  Rescanning all pairs with this stronger bound
still gives exactly 30,750 negative pairs and the same worst pair.  The
reported counts therefore do not depend on using the weaker historical
bound.

## 3. All shape classes and exact certificates

For a fixed degree pair (r,s), the actual xy/xz lists are determined by
sets `Y_i,Y'_i subset [8]`, `Z_i subset [12]` with `|Y_i|=r_i`, `|Z_i|=s_i`
(here only the xy y-sets and xz z-sets matter; the notation `Y,Z` below
is these).  Up to relabeling y and z values, a side is a multiset of
membership masks `M subset [6]` with column sums r (resp. s): a y-value
with mask M belongs exactly to the Y_i for i in M.  Enumerating these
mask-count vectors gives the exact shape-class counts.

For the 101 negative degree-pair orbits the total is **5,721** classes
(support-size split: 1, 55, 874, 4,791 for support 2,3,4,5).  With the
uniform weight `w0=1_R0` (and robust deletion) the kappa=2 gap is
negative for all 5,721 classes (worst -21.46953/D), so the nonuniform
weights below are genuinely needed.  This is
exhaustive: every labeled y-side/z-side realization is isomorphic
(by S8 x S12) to one listed shape; the simultaneous S6 permutation
already reduced the degree pairs to the 101 canonical representatives.

For a shape let `R0=G\(xy union xz)` (this residual is determined only by
xy/xz) and let `w0` be a nonnegative weight supported on R0.  The actual
residual `R` is obtained by additionally deleting five arbitrary yz boxes
(lines varying only x) and five arbitrary xyz points.  With
`W=sum w0`, `L_x=max line weight`, `M=max w0`,

\[
W_{\rm actual}\ge W-5L_x-5M,
\]
and every statistic `P,E,J_2,L_x,L_y,L_z` can only decrease when passing
from w0 to the actual residual.  Hence the exact **robust gap** checked
for an integer weight table W0 (scaled by 10000) is

\[
\begin{aligned}
G={}&2(D-H)\bigl(W-5L_x-5M\bigr)
 -(2A-D)P-2(B-D)E-DJ_2\\
   &-2(A+B)(L_x+L_y+L_z+M)-8CM .
\end{aligned}
\tag{5}
\]
`P=P_x+P_y+P_z`; `E=max_v E_v`; `J_2=max_v(P_v+2E_v)` over **all 576
centres** (not a sum over centres).  Equation (5) is exactly (J) after
substituting the deletion bound.  All RHS coefficients are positive, so
the monotonicity argument is valid.

### LP proposal and exact certificates

For each of the 5,721 shape classes I solved the linear program [numerical]
maximising (5) with `0<=w<=1` on R0 (`w=0` outside), with explicit
variables for `P_x,P_y,P_z,L_x,L_y,L_z,E,J`; the J constraints are
`P_v+2E_v<=J` for all 576 centres.  The LP solution was rounded to
integers scaled by 10^4 and **the rounded weights, not the LP value, were
checked exactly** by integer arithmetic.  All 5,721 passed.  Results:

* exact certificates: `certificates.npz` (`weights` shape (5721,576)
  int32, `allowed` bool mask, `den=10000`);
* minimum robust `gap/D` over all certificates:
  **7.76800366566727** (at orbit 11, `r=(0,0,0,0,1,4)`,
  `s=(0,0,0,5,0,0)`); minimum unrounded LP proposal:
  `7.771509349333897`;
* maximum robust gap/D: `50.51900569029289`; no failures;
* no unresolved shape classes.

The min robust gap in integer units is
`42079400312829624656831589723508597579817336146263444` (weights scaled by
10^4; divide by `D*10^4` for the normalized value).  The verifier
`verify_certificates.py` recomputes all weights from the saved array,
asserts the mask matches a fresh shape enumeration, asserts zeros outside
R0, and checks (5)>0 for all 5,721 entries.  It uses integer NumPy sums
(well below 2^63) and Python big integers for the coefficient products;
the arithmetic is exact.

## 4. Assembly of the n=33 exclusion

1. The weighted-prefix lemma and its T-refinement prove (J) for kappa=2
   for every weight supported on R (all quantities are exact integers).
2. For every one of the 63,504 ordered six-entry degree pairs, either the
   uniform separate gap (4) is positive (32,754 pairs; then the joint gap
   is at least twice the separate gap plus `D(P+2E-J_2)>=0`), or the pair
   lies in the 30,750-pair/101-orbit negative set, in which case
   section 3 gives an exact rational weight with (5)>0.
3. For a fixed degree pair, section 3 exhausts every shape of the xy/xz
   lists; for any yz/xyz deletion the robust bound (5) applies.  Thus no
   choice of the 20 prefix boxes and no residual tail cover can satisfy
   (J), contradicting the necessary inequality.
4. Hence no 5-admissible squarefree box cover of `B_33` with p_1=11
   exists.  If one existed for some n<33, replacing every box by the same
   pattern on the first n coordinates and keeping the remaining
   coordinates free gives a 5-admissible cover of B_33 (the degree never
   increases), a contradiction.  So no such cover exists for n<=33.
   Nothing beyond n=33 follows; n>=34 is untouched.

**Evidence labels.** The finite threshold and all certificates are
`[verified]` exact integer statements. The weighted-prefix/J derivation is
`[proved]` (given the base weighted-prefix lemma, itself proved in the
tracked literature). LP proposals are `[numerical]` only and are not used
for any claim.  This route does not use SCAL, a forgoing assumption or an
infinite tail; it is a finite obstruction at n=33.

## 5. Files and reproduction

Run from the repository root:

```
bash research/rstar11_n33_joint/run_all.sh
```

Individual pieces (all relative to `research/rstar11_n33_joint/`):

* `threshold_n33.py` – exact F(kappa) items and threshold;
* `validate_threshold.py` – independent subset-enumeration check of
  alpha/beta for j<=10;
* `check_A_identity.py` – independent all-T alpha-sum identity
  `sum_{j,T} alpha_{j,T}=A*D` (includes the h=0 stage);
* `orbits.py`, `orbits_summary.json` – six-entry uniform scan and the 101
  negative S6 orbits;
* `uniform_scan.py` – exact 63,504-pair scan and worst bounds;
* `common.py` – shared exact coefficients, shape enumeration and w0 stats;
* `count_shapes.py` – shows 5,721 shape classes (same order as solver);
* `lp_shape.py` – LP builder (numerical proposal) and exact gap evaluator;
* `solve_all.py` – runs the 5,721 LPs with 8 workers, rounds to 10^4 and
  exact-checks; `solve_all_results.pkl` caches its output;
* `make_certificates.py` – writes `certificates.npz` + norm-gap cache;
* `verify_certificates.py` – **the exact verifier** (PASS, 5,721 classes);
* `build_results.py` – writes `results.json` (all constants, counts,
  101 orbit representatives, min gaps, empty `unresolved`);
* `certificates.npz` – exact weight tables (int32, den=10000);
* `results.json` – machine-readable summary;
* `audit` note in section 1 records the sign error in the old joint_lp
  docstring, which was not used in the proof.

`verify_certificates.py` ends with
`PASS exact kappa=2 joint certificates for all 5721 shape classes`.
The full-set count is `63,504 = 32,754 + 30,750` and the orbit-size sum is
`30,750 = sum_{i=0}^{100} orbit_size(i)`.

## 6. Verdict on the old claims

* The old 3-entry enumeration/57-class certificate package was only a
  restricted subset; it is superseded by the six-entry degree sweep here.
* With the correct 252^2 six-entry degree pairs, the uniform separate gap
  is negative for 30,750 pairs, not six.  Those 30,750 are exactly the
  101 orbits handled by the exact kappa=2 weights here, so the old
  "six-exception" claim is not used.
* The old `joint_lp.py` docstring sign issue is real but does not affect
  the LP constraints or the proven inequality; see section 1.
* I found no error in the threshold formula: `F(2)>=D` exactly, with the
  corrected n=33 schedule and six-entry degree vectors.
