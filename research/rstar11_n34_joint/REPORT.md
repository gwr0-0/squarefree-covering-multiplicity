# Independent n=34 closure of the p1=11, r=5 kappa=2 shared-centre joint test

**Date:** 2026-12-26. **Agent:** `r6-n34-joint` (fresh independent context).
**Evidence labels:** the weighted-prefix lemma and its kappa=2 joint
refinement are `[proved]` (in the tracked literature / the n=33 audit);
the exact finite threshold, orbit counts, shape enumeration and every
integer certificate below are `[verified]`; LP values are `[numerical]`
proposals only and are never used as evidence.

No Git-tracked file was modified, staged, committed or pushed. Everything
is under `research/rstar11_n34_joint/`.

## 0. Headline

At the n=34 KSTAR schedule (Q,K below):

* The exact finite threshold is
  `F(2)/D = 1739005599576715476417843279792327190858048265 /
  1538718666987481004126399441023812220246914957
  = 1.130164751287094... > 1`.
* The uniform six-entry separate scan leaves **59,832** negative degree
  pairs among the 63,504 ordered pairs of 252 six-compositions.  They form
  **255 simultaneous-S6 orbits** (sizes sum to 59,832).  The remaining
  **3,672** pairs have positive separate gap and hence positive joint gap.
* Those 255 orbits produce **34,085** Y/Z incidence shape classes.  For
  every one I give an exact integer weight table on R0 (denominator
  10^6).  The independently checked minimum robust kappa=2 joint gap is
  `0.08898893030073493...` (normalized gap/(D*10^6)); all 34,085 gaps are
  strictly positive.
* **Conclusion:** no 5-admissible squarefree box cover exists for
  p1=11 at n=34; by lifting, none exists for any n<=34.  Hence
  `r_{11}^*(n) >= 6` for n<=34.  This says nothing about n>=35 or about
  the official Erdos-Selfridge / Erdos #7 problem.

## 1. Schedule and exact coefficients

```
Q = (14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,
     104,108,122,126,132,134,144,146,152,158)
K = (0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4)
```

Put d_j = q_j - 5(2^{k_j}-1), D = prod_j d_j and x_j = d_j - 1.  The
`coefficients_gen.coeffs_from_tail(5,Q,K)` computaton (exact rationals)
gives

```
D     = 99459697196736797144722207068897174292320088990566
H*D   = 8866880739609460703885836949216226845710444338870
A*D   = 126154557875677817645213117878051609708002797955405
B*D   = 217742267379191401779951001570659013396899276286965
C*D   = 190895243796524790167231258099075759626396675684800
```

Thus D-H > 0, 2A-D > 0, 2(B-D) > 0, A+B > 0, C > 0, the sign conditions
needed for the monotonicity/robust-deletion argument of the joint
inequality (all exact comparisons).

### Exact finite threshold

For tail index j = 0,...,30, h = k_j, and T subset {0,...,j-1},
|T| < h, define
```
alpha_{j,T} = 5 (prod_{l>j} d_l) sum_{q=0}^{j-h} e_q({x_i: i<j, i notin T})
beta_{j,T}  = 5 (prod_{l>j} d_l) e_{j-h+1}({x_i: i<j, i notin T}).
```
Then exactly (27,370 contributing (j,T) items):
```
F(2) = sum min(2 alpha_{j,T}, beta_{j,T})
     = 112405843945439734964696553919216444962682523753070
F(2) - D = 12946146748702937819974346850319270670362434762504
F(2)/D   = 1.130164751287094... > 1.
```
For comparison F(1)/D = 0.6073867043534116 < 1, so kappa=2 is the
first integer kappa passing.  `threshold_n34.py` does only integer
arithmetic.  `validate_threshold.py` independently checks, for j<=10,
all U subsets against the alpha/beta formulas (55 (j,T) checks, 0 errors),
and checks the global A,B,C identities (including the h=0 term of A,
which does not contribute to F): sum_T beta_{j,T}=B*D holds because
beta=0 for |T|>=h, whereas the alpha values with |T|>=h are only needed
for the full A*D identity, not for F.  Both are `[verified]`.

### kappa=2 joint inequality used

The same n=33-audit derivation (the row grid [6]x[8]x[12] is unchanged)
yields for every weight w supported on the actual residual R:

```
2(D-H) W <= (2A-D) P + 2(B-D) E + D J_2
             + 2(A+B)(L+M) + 8 C M.                     (J)
```

Here W=sum w, P=Px+Py+Pz is the sum of the three **respective plane
maxima**, L=Lx+Ly+Lz is the sum of the three **respective axis-line
maxima**, M=max w, E=max_v E_v, and
J_2 = max_v (P_v + 2 E_v) is **one maximum over the 576 centres** (not a
sum over centres).  E_v is the shared-centre excess
`sum_u w(u)(s_v(u)-1)_+` with `s_v(u)=#{i: u_i=v_i}`.  The proof is by
the threshold choice of lambda_{j,T} <= min(2 alpha_{j,T}, beta_{j,T})
with sum lambda = D, as in `research/rstar11_n33_joint/REPORT.md` §1.
The signs checked above make the right side monotone under restricting
the support.

## 2. Uniform separate scan at n=34

For degree pair (r,s) of two six-compositions of 5, put
e0=sum_i r_i s_i and t=min_i(12 r_i+8 s_i-r_i s_i).  With e the
removed-point count, the n=33-audit counting bound at n=34 gives

```
gap_sep(e) >= (D-H)(441+e) - A(201-max(0,t-e)) - 27(A+B) - 25 B - 4 C.
```

It is piecewise linear in e with slopes D-H > 0 and D-H-A < 0, so its
minimum is at an endpoint (e0, t if in [e0,130], or 130).  Evaluating all
252^2 = 63,504 ordered pairs gives exactly

* **59,832 negative** pairs (worst gap/D = -9.028642176430248...),
* **3,672 positive** pairs (best positive gap/D = 0.07985292364327483...),
* 300 S6 degree-pair orbits, 255 of them negative.  Orbit-size
  distribution of the negative set: {6:2, 30:12, 60:13, 120:66, 180:60,
  360:93, 720:9}; by number of used x-values: {2:4, 3:44, 4:85, 5:80,
  6:42}.

The positive separate gap automatically implies a positive joint gap:
for every weight,
```
gap_J(w) = 2 gap_sep(w) + D (P + 2E - J_2) >= 2 gap_sep(w) > 0,
```
because P >= P_v and E >= E_v at every centre.  So only the 59,832
negative pairs need nonuniform certificates.

## 3. All shape classes and exact integer certificates

Fix a negative degree-pair orbit representative (r,s).  Up to relabeling
the y and z values, the xy/xz prefix lists are multisets of nonzero
masks M subset {0,...,5} with column sums r (resp. s).  Enumerating these
multisets gives exactly **34,085** Y/Z shape classes for the 255 negative
degree-pair orbits (independently checked by a column-sum DP:
sum over orbit reps of count(r)*count(s) = 34,085).  Every actual
labeled realization is isomorphic to one of these classes under S8 x S12.

For a shape let R0 = G \ (xy union xz), and let w0 be a nonnegative
integer weight supported on R0.  The actual residual R additionally
removes 5 yz boxes (x-lines) and 5 xyz points.  With W,M,P_x,P_y,P_z,
L_x,L_y,L_z,E,J_2 computed from w0, set

```
G = 2(D-H)(W - 5 L_x - 5 M)
    - (2A-D)(P_x+P_y+P_z) - 2(B-D)E - D J_2
    - 2(A+B)(L_x+L_y+L_z+M) - 8 C M.                       (R)
```

Since every statistic is monotone under deleting points and any 5
x-lines/5 points remove at most 5L_x+5M weight, `G > 0` is a robust
certificate that (J) fails for every allowed yz/xyz completion of this
shape.  All quantities are exact integers; P_x,P_y,P_z are individual
maxima, J_2 is a single max over the 576 centres.

For the **8,168** shape classes where the uniform weight w0=den*1_{R0}
already has positive `G`, that table is the certificate.  The other
**25,917** classes were passed to a linear program (SciPy/HiGHS; weights
0<=w<=1 on R0, auxiliary scalar maxima, all 576 centre constraints for
E and J_2, robust bound (R) as objective).  The LP is only a proposal
step.  Its output was rounded to integers at denominator 10^6 and checked
with exact Python big-integer arithmetic.  To reduce the LP count I
quotiented shapes by the stabilizer of (r,s) in S6 (x-label
permutations), giving 13,893 LP classes; an initial non-quotiented sweep
had already solved the representatives of 4,263 of them, and the
remaining 9,630 representatives were solved in a second pass.  Weights
were propagated through the stabilizer using the analogous y/z row
permutations (and every propagated table was again exact-checked, not
trusted by symmetry).

### Exact verification result

`verify_certificates.py` (standard library + integer NumPy sums; every
coefficient product is a Python big integer) loads `weights.npz`
(34,085 x 576 int32, den=10^6), rebuilds the shape masks and support
from the independent DP metadata, and checks every row:

* support is inside R0 and all weights are nonnegative;
* G > 0 for all **34,085** classes (0 failures);
* minimum exact raw gap is
  `8850812061572611609901009858247612364183314056285742114`
  at shape row 42 (orbit 6; representative r=(0,0,0,0,1,4),
  s=(0,0,0,5,0,0));
* minimum normalized robust gap
  `gap/(D*den) = 12448084382635336390781963126457575425915116152173 /
  139883515180680091284218131002164747295174087000000
  = 0.08898893030073493... > 0`;
* minimum *unrounded LP proposal* gap/D was 0.08903723373192918
  (numerical, not used for the proof).

Thus the exact minimum is a slightly-rounded version of the LP value,
still comfortably positive.  No unresolved shape class remains.

The stabilizer quotient also preserved the uniform-positive/negative split
(8,168/25,917) because the uniform gap is invariant under coordinate
relabeling.

## 4. Assembly of the n=34 exclusion

1. The weighted-prefix lemma and its T-refinement, with the exact
   coefficients above and F(2)>D, prove (J) for every weight supported on
   R.
2. For any degree pair, if its uniform separate gap is positive, then its
   joint gap is at least twice that gap (identity in §2), so (J) is
   violated for every nonempty residual weight.  This covers 3,672 pairs.
3. The remaining 59,832 pairs are exactly the 255 negative S6 orbits.
   Section 3 exhausts all 34,085 Y/Z shapes of those orbits and gives,
   for each, an integer w0 with G>0; the robust bound (R) then yields a
   contradiction for every choice of the remaining five yz boxes and five
   xyz points.  Hence no choice of prefix boxes and residual tail can
   satisfy (J).
4. Therefore no 5-admissible squarefree box cover of B_34 with p1=11
   exists.  If one existed for some n<34, keeping the extra coordinates
   free would give a cover at n=34 with the same admissibility (degree
   does not increase), a contradiction.  So no such cover exists for any
   n<=34, and `r_{11}^*(n) >= 6` for n<=34.

**Not claimed:** n>=35, the all-n bound, or anything about the official
Erdos-Selfridge / Erdos #7 problem.

## 5. Files and reproduction

All paths relative to `research/rstar11_n34_joint/`.

* `common.py` - exact coefficients, shape generation, exact stats/gap.
* `threshold_n34.py` - integer F(kappa) items; `validate_threshold.py` -
  independent subset identities and global A,B,C checks.
* `uniform_orbits.py` - exact 63,504-pair scan and 255 negative orbits
  (`orbits.json`).
* `shape_counts.py`, `mk_allow.py`, `make_shape_meta.py` - shape counts,
  allow masks and compact shape metadata (`shape_meta.npz`,
  `all_shapes.npz`; 34,085 classes).
* `lp_builder.py` - LP proposal matrix (576 cells + 8 scalar maxima;
  1,394 inequalities; all 576 centres).
* `solve_lp.py` - original non-quotiented 25,917-LP sweep (used for the
  initial 6,000 LPs and the reused classes); `build_classes.py`,
  `init_lp.py`, `solve_remaining.py` - stabilizer quotient
  (13,893 classes; 9,630 second-pass representatives).
* `finalize_weights.py` - integer rounding, propagation through
  stabilizers and exact pre-check; writes `weights.npz` (34,085 x 576,
  den=10^6) and `weights.npz` includes `allow_pack`.
* `verify_certificates.py` - **independent exact verifier**; ends with
  `PASS: exact kappa=2 joint certificates for all 34085 shape classes
  (n=34)` and writes `verify_summary.json`.
* `build_results.py` - writes `results.json` (all constants, counts,
  minimum gaps, orbit representatives; `unresolved` is empty).
* `run_all.sh` - fast re-verification (`<2 min`, no LP);
  `run_lp_pipeline.sh` - full LP regeneration; `REPRODUCE.md`.

Fast command:
```
bash research/rstar11_n34_joint/run_all.sh
```
`results.json` records `unresolved: []` and the exact threshold,
orbit and certificate data.  The LP solver is used only for proposals;
the decision procedure for every certificate is the pure-integer checker.
