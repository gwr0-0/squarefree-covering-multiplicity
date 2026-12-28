# p11-n36-generalalloc: general-allocation three-axis G3 scan; no new closure

Date 2026-12-27. Fresh-context subagent `n36-generalalloc`. All new files are
in `.work/n36_generalalloc/`. No Git-tracked file was modified, staged,
committed or pushed. Nothing here concerns the official Erdos--Selfridge /
Erdos #7 problem.

## 0. Headline

* **No new exact closure.** All 15 assigned rows remain `[open]`:

  ```
  0, 1, 42, 43, 44, 45, 84, 85, 87, 147, 148, 183, 258, 3152, 5811.
  ```

* The exact global state therefore remains, from the audited prior package
  `.work/n36_g3lp/final_verify_g3.json`:

  ```
  37,243 of 37,258 n=36 shape classes closed, 15 unresolved.
  ```

* I optimized the general allocation `0 <= Lambda <= p*AS` of the valid
  coupled three-axis bound `G3`, in an outer LP scan (925 proposals plus 36
  fine-allocation proposals) and with fresh symmetry-reduced cutting-plane
  weight proposals. Every tested LP boundary was strictly negative, and
  every best rounded integer weight was checked exactly and had strictly
  negative `G3`.
* The best (least negative) exact normalized gap among the 15 rows is
  `-0.000134512807896...` at row 3152, kappa `10/3`, `Lambda=Fnum`.
* In every scanned case the old-allocation endpoint `Lambda=Fnum` was best.
  The P-free/N endpoint `Lambda=p*AS` was much worse; no interior allocation
  beat `Fnum`. This is a finite `[searched]`/`[numerical]` allocation boundary,
  not a theorem excluding other inequalities, schedules or weights.
* New rigorous ingredients: the general-allocation three-axis bound
  `G3_Lambda`, including its P-free endpoint at `Lambda=p*AS`, its complete
  derivation, an exact general evaluator, and random nonincident-completion
  validation (`6000` completions, all `G_actual >= G_bound`). Existing
  certificates and tracked files were not altered.

## 1. Inherited state and accounting `[verified]`

`final_accounting.py` reads the audited prior record
`.work/n36_g3lp/final_verify_g3.json` (37,243 closed, 15 unresolved with
exactly the list above), checks that all 15 best rounded weights have
strictly negative exact `G3`, and checks that no local LP record contains a
positive certificate. Output: `final_accounting.json` and
`final_accounting.log`, ending in

```
PASS accounting: no new closure; 37,243/37,258 closed, 15 open
```

Thus this package adds no closure and does not change the global count.

## 2. General-allocation three-axis inequality `[proved]`

### 2.1 Base inequality

Use the published K=4 schedule `Q36=Q35+[168]`, `K36=K35+[4]`, with exact
integers `D,HS,AS,BS,CS`, and let

```
Fnum = threshold_num(p,q) = sum_T min(p a_T, q b_T) = q F(p/q).
```

For an allocation parameter `0 <= Lambda <= p AS`, set

```
S = min(Lambda, Fnum),
A = p q (D-HS),
B = q (p AS - Lambda),
C = p (q BS - S),
F = p q (AS+BS),
H = 4 p q CS.
```

The shared-centre allocation derivation of `.work/p11_obstruct4/REPORT.md`,
equations (5)-(6), gives for every nonnegative residual weight

```
(D-HS)W <= (AS-Lambda_real/kappa)P + (BS-S_real)E
             + (Lambda_real/kappa)J_kappa
             + (AS+BS)(Lx+Ly+Lz+M) + 4 CS M,                 (1)
```

where `Lambda = q*Lambda_real`, `S = q*S_real`, `kappa=p/q`,
`J_kappa=max_v(P_v+kappa E_v)`, and `P=Px+Py+Pz`. Multiplying (1) by `pq`
and using `Jnum = q J_kappa = max_v sum_u w(u)c_v(u)` with
`c_v(u)=q s_v(u)+p(s_v(u)-1)_+` gives the integer inequality

```
A W <= B P + C E + Lambda Jnum + F (Lx+Ly+Lz+M) + H M.       (J_Lambda)
```

Every coefficient is nonnegative under `D>HS`, `Lambda<=pAS`,
`S<=qBS`. Both allocation regimes are valid:

* `0 <= Lambda <= Fnum`: take per-tail allocations below the old caps so
  that `S_real=Lambda_real` and `S=Lambda`.
* `Fnum <= Lambda <= pAS`: start with the old maximal allocation
  (`Lambda=Fnum`, `S=Fnum`) and increase coordinates up to `kappa*a_T`;
  the E-overlap sum `S` remains `Fnum`, so `S=min(Lambda,Fnum)`.

At `Lambda=Fnum` this is the audited old-extreme inequality; at
`Lambda=pAS` it is the P-free/N-extreme inequality (`B=0`, `C=p(qBS-Fnum)`).
The earlier intermediate-allocation `G_T` of
`.work/n36_newbound/REPORT.md` is the two-axis/y,z-uncoupled version; the
following `G3_Lambda` is its three-axis coupled generalization for every
allocation, including allocations below `Fnum`.

### 2.2 Completion bound `G3_Lambda` and its derivation

For a shape, let `R0=G\(xy union xz)` and let `w0>=0` be supported on `R0`.
After removing redundant points on selected yz-lines, the filling lemma of
`.work/p11_obstruct7/REPORT.md` extends every cover to exactly five yz-lines
and five xyz-points with no point on a selected line (a nonincident
completion `U`). Let `R=R0\U` and `w=w0|_R`. Put

```
sx_i=sum_{u:x_u=i} w0(u),  sy_j=sum_{u:y_u=j} w0(u),
sz_k=sum_{u:z_u=k} w0(u),
Jnum_v=sum_u w0(u)c_v(u),
LCV_l(v)=sum_x w0(x,l)c_v(x,l).
```

For every nonincident completion `U`, exact bookkeeping in (J_Lambda),
using `W(w)=W0-sum_U w0`, `E(w)<=E0`, `Lx/Ly/Lz/M` nonincreasing,

```
Px(w)=max_i (sx_i - sum_{u in U:x_u=i} w0(u)),
```

and the analogous formulas for `Py,Pz,Jnum`, shows

```
G_Lambda(w) >= G3_Lambda(w0) := C0_Lambda(w0) - Q3_Lambda(w0),

C0_Lambda(w0) = A W0 - C E0 - F(Lx0+Ly0+Lz0+M0) - H M0,

Q3_Lambda(w0) = max_{v,i,j,k} [
  Lambda Jnum_v + B(sx_i+sy_j+sz_k)
  + Top5_l( A c_l - Lambda LCV_l(v)
            - B( w0(i,l) + [y_l=j] c_l + [z_l=k] c_l ) )
  + Top5_p( (A - Lambda c_v(u)
             - B([x_u=i]+[y_u=j]+[z_u=k])) w0(u) )
].                                                              (G3_Lambda)
```

Here `Top5` is the sum of the five largest entries, lines `l` range over the
96 yz-lines and points `u` over the 576 cells. The terms are:

* For a deleted yz-line `l`, `A c_l` is its `W` loss, `Lambda LCV_l(v)` its
  `Jnum` loss at centre `v`, `B w0(i,l)` its x-plane saving, and
  `B([y_l=j]+[z_l=k])c_l` its y- and z-plane savings.
* For a deleted point `u`, the analogous three plane indicators multiply
  `B w0(u)`, and `Lambda c_v(u)w0(u)` is its centre loss.

For the actual completion `U` and the actual maximising indices
`(V,I,J,K)`, all deletion losses are bounded above by the sum of the five
selected line gains plus five selected point gains. Dropping the
nonincidence restriction gives an upper bound by the five largest line gains
plus five largest point gains; maximizing over `(V,I,J,K)` gives
`Q3_Lambda`. A positive exact `G3_Lambda` contradicts (J_Lambda) for every
nonincident completion and hence for every cover of the shape.

Special cases:

* `Lambda=Fnum`: exactly the previously audited `G3` (with
  `C=p(qBS-Fnum)`).
* `Lambda=pAS`: `B=0` and `C=p(qBS-Fnum)`, a genuine **P-free/N-extreme
  three-axis** deletion bound. Its bracket still couples the centre `v`
  and all three plane indices with both yz-line and xyz-point top-five
  terms.
* `Lambda=0`: `B=q pAS`, `C=pqBS`, no `Jnum` term; the weighted-prefix
  endpoint.
* Any `0<Lambda<Fnum` or `Fnum<Lambda<pAS`: an interior-allocation
  three-axis bound.

The derivation uses no union of the retracted `max_v(C E_v + Lambda J_v)`
bound of `.work/n36_groupb/RETRACTED.md`; `E` stays a separate global
maximum, and only the centre/three-plane completion terms are coupled.

### 2.3 Exact evaluation and validity tests `[verified]`

`g3exact.py` is the exact symmetry-reduced evaluator (general `Lambda` and
`S=min(Lambda,Fnum)`). `g3_full_exact.py` is an independent full-quadruple
evaluator with no symmetry assumption, also using `S=min`.

`test_special_cases.py` checks:

* At `Lambda=Fnum`, both general evaluators reproduce the pre-existing
  audited `G3` and the groupD `c3_true` O-extreme evaluator on the tested
  rows.
* At an interior allocation and at `Lambda=pAS`, the full and
  symmetry-reduced exact evaluators agree.

`test_threeaxis_validity.py` runs `3 rows x 2 kappas x 5 allocations`
(`0, F/2, F, midpoint, pAS`) = 30 cases, and for each case generates
`200` random nonincident completions (five random yz-lines and five random
points not on them). It computes the exact residual gap

```
G_Lambda(w) = A W - B(Px+Py+Pz) - C E - Lambda Jnum
              - F(Lx+Ly+Lz+M) - H M
```

with Python big integers and asserts `G_Lambda(w) >= G3_Lambda(w0)` in
all `6000` tests. All passed; minimum margins are recorded in
`validity_test_results.json` and `validity.log`. These are finite tests of
the deletion inequality, not a substitute for the proof above.

## 3. LP scan and exact negatives

### 3.1 Proposal LP

For a fixed `(row,kappa,Lambda)`, `G3_Lambda` is concave and invariant under
the mask's plane-class label symmetry group `G`: `C0` is linear in the
weights and `Q3` is a maximum of linear-in-weight completion pieces.
Averaging any feasible weight over `G` preserves nonnegativity and support
and does not decrease the concave invariant gap. Thus restricting to
`G`-orbit weights loses no certifiable weight.

`sym_g3lp.py` solves a cutting-plane LP over orbit weights, the five global
statistics `(Lx,Ly,Lz,E,M)` and one gap epigraph `HC >=` each active
completion piece, separates violated completion pieces using the triple-orbit
top-five relaxation, adds them, and iterates. HiGHS/SciPy is used only to
propose weights; all certifying decisions are exact Python integers.

### 3.2 Coverage

The scan produced `101` record files and `925` LP evaluations over the 15
rows:

* all 15 rows at `Lambda in {0, F/2, F, midpoint(F,pAS), pAS}`;
* 7 rows (`0,1,42,43,44,45,84`) additionally at a denser 11-point allocation
  grid (`F/4,3F/4,9F/10,11F/10` and three upper-interval quarters);
* 14 distinct rational kappas, with 4-10 tested kappas per row
  (`{3/2,2,9/4,5/2,8/3,3,10/3,7/2,4}` plus historical candidates
  `{7/3,12/5,13/5,11/5,61/20}` as appropriate).

A further `fine_alloc.py` scan refined the allocation locally around `Fnum`
for the four closest rows (`1,43,87,3152`) at their best kappas, using
`F-F/100`, `F-F/20`, `F`, and `F+gap/200`, `F+gap/100`, `F+gap/50`,
`F+gap/20`, `F+gap/10`, `F+gap/5`, where `gap=pAS-Fnum` (36 more LP
evaluations). In every row the fine-grid LP boundary was maximized at
`Fnum`; the values on both sides decreased. For example, row 3152 gave
`-0.000185914` at `F-F/100`, `-0.000134513` at `F`, and `-0.000779346`
at `F+gap/200`. This sharp local decline reinforces that the improvement
found in the coarse scan is concentrated at the old endpoint.

The LP boundary `lp_ub` below is `-LP_objective`, an upper bound on
`max G3_Lambda/(p q D)` over normalized `G`-invariant weights for the
restricted piece set and that `(kappa,Lambda)`. It is `[numerical]` /
`[computer-assisted]`; no exact Farkas dual was extracted. The last two
columns are exact big-integer checks of rounded weights at scale `10^12`.
The exact gaps agree with the LP boundaries to about `1e-11`, and all are
strictly negative.

| row | best kappa | Lam tag | lp_ub | exact G3(scale 1e12) | exact normalized G3 | arg (v,i,j,k) | best pAS lp_ub (kappa) |
|---:|---:|:---:|---:|---|---:|---|---:|
| 0 | 8/3 | F | -0.00676339942875 | `-130624792230863294262255344759574236340601381219329127055881974720` | -0.00676339943828 | (0,0,5,5) | -0.0547006321 (3/2) |
| 1 | 9/4 | F | -0.00225897891030 | `-65443123246622545117843849971719157774592369453585132872250853112` | -0.00225897894494 | (4,0,5,4) | -0.0502273015 (3/2) |
| 42 | 8/3 | F | -0.00726394952645 | `-140292157520272528831987184688944960016135711636873415680905188008` | -0.00726394953946 | (432,4,4,5) | -0.0547679277 (3/2) |
| 43 | 7/3 | F | -0.000306712148612 | `-5183220299015537278947582248883618595461657392585130655993241412` | -0.000306712191549 | (444,4,5,5) | -0.0485092685 (3/2) |
| 44 | 3/1 | F | -0.00281540423372 | `-6796907340617177899133667508745015755123912385164944068986214196` | -0.00281540424322 | (436,4,4,4) | -0.0500991311 (3/2) |
| 45 | 8/3 | F | -0.00113036635389 | `-21831310498010858915221328186889045904459892475105594060426004608` | -0.00113036637714 | (437,4,4,5) | -0.0482511719 (3/2) |
| 84 | 7/2 | F | -0.00507678836949 | `-57196101933042564155354671937798329039192752730243011569701550094` | -0.00507678839407 | (0,0,3,5) | -0.0524930851 (3/2) |
| 85 | 5/2 | F | -0.00238860234323 | `-19221761739413345438188042657759810069224952234085029498714240500` | -0.00238860235330 | (0,0,4,5) | -0.0480246531 (3/2) |
| 87 | 10/3 | F | -0.000875607933824 | `-21138798569079146312288293715409596447566196001827531871020273760` | -0.00087560798177 | (232,2,3,4) | -0.0827634295 (5/2) |
| 147 | 5/2 | F | -0.00338902376434 | `-27272437128506248535424604442063339069549912774186506417492030410` | -0.00338902377361 | (329,0,3,5) | -0.0690348539 (2/1) |
| 148 | 5/2 | F | -0.00422418527339 | `-33993219156588861699381253627805775746945899118587383789649808160` | -0.00422418529449 | (329,0,3,5) | -0.0691197053 (2/1) |
| 183 | 9/4 | F | -0.00298777511542 | `-86556511385041951039959415702884091237367805111236156672356763748` | -0.00298777514071 | (24,0,2,5) | -0.0673249366 (2/1) |
| 258 | 8/3 | F | -0.00220146636716 | `-42517981011083693848162666335710075966991569386849437155143031232` | -0.00220146638303 | (4,0,4,4) | -0.0873775417 (5/2) |
| 3152 | 10/3 | F | -0.000134512785796 | `-3247388340762475397080019790645396370959427559348270168138535270` | -0.000134512807896 | (436,0,4,4) | -0.107166174 (3/1) |
| 5811 | 12/5 | F | -0.00166520390088 | `-80402213915797318177698632859882482869480735423562111134405923540` | -0.00166520391465 | (5,0,4,5) | -0.0671087326 (2/1) |

The exact normalized values above are exact rationals
`G3/(p q D * 10^12)`; only their decimal display is rounded. The exact
integer `G3` values and weights are in `best_row*.json`; all weights are
576-entry nonnegative integer arrays supported in `allow36[row]` (checked
separately). `best_weights.npz` archives the 15 best negative weight rows.

### 3.3 Allocation conclusion `[searched]`

Across the completed scans, the maximizing allocation for every row was
`Lambda=Fnum`. No tested interior value exceeded it, and the P-free
endpoint was uniformly far worse. This is consistent with the fixed-weight
two-extreme envelope theorem of `.work/p11_obstruct4`: for fixed `w`, the
max over allocations is attained at `Fnum` or `pAS`; interior allocations
can only help through the completion minimum or through jointly
reoptimized weights. All tested jointly optimized cases still preferred
`Fnum`.

This is a `[searched]` grid boundary, not a continuous global optimality
claim about the allocation. No exact Farkas dual was produced for any row.

## 4. What is and is not proved

* `[proved]`: the general-allocation three-axis inequality `G3_Lambda`
  from (1)-(J_Lambda) and the nonincident filling lemma; the P-free
  endpoint at `Lambda=pAS`; all special cases and sign conditions.
* `[verified]`: the random `6000`-completion inequality
  `G_actual >= G_bound`; the exact evaluator agreement at old, interior and
  P-free allocations; the exact big-integer evaluation of all 15 best
  rounded negative candidates at scale `10^12`; the accounting
  `37,243/37,258 closed, 15 open`.
* `[searched]` / `[numerical]` / `[computer-assisted]`: the 925 HiGHS LP
  proposals plus the 36 fine-allocation proposals and their LP boundary
  values, the finite allocation/kappa grids, and all comparisons of
  allocations. Solver output is never used as a proof.
* `[open]`: the 15 rows, n=36 exclusion, all n>=36 and the all-n bound
  `r_11^*(infty) >= 6`. A positive exact `G3_Lambda` would close one of these
  rows; none was found. No cover is constructed here.

Possible next directions (not claimed): optimize the completion maximum
over the nonincident constraint rather than the independent top-five
relaxation, use a per-completion allocation choice (selecting the better
endpoint separately for each completion) instead of one fixed `Lambda`, or
search schedules and additional valid inequalities. None of these is a
result of this package.

## 5. Files and reproduction

All under `.work/n36_generalalloc/`:

* `REPORT.md` — this report.
* `sym_g3lp.py`, `g3sym.py`, `trisym.py`, `lp_tools.py`, `symmetry.py`,
  `gclib.py`, `n36_setup.json`, `allow36.npz` — read-only copies / local
  path-adjusted copy of the LP and symmetry tooling (LP proposal only).
* `g3exact.py`, `g3_full_exact.py`, `c3_true.py`, `c3_exact.py` — exact
  evaluators; `g3_full_exact.py` uses `S=min(Lambda,Fnum)` and has no
  symmetry assumption.
* `run_scan.py`, `run_target.py`, `records/*.json` — LP proposal scan
  (101 record files, 925 LP evaluations).
* `fine_alloc.py`, `fine_alloc_row*.json`, `fine_alloc_results.json`,
  `fine_alloc.log` — local allocation refinement around `Fnum` (36 LP
  evaluations; `Fnum` remains the best point in all four rows).
* `exact_best.py`, `best_row*.json`, `best_weights.npz`,
  `exact_best_results.json`, `exact_best_all.log` — rounding to integer
  weights and exact negative checks.
* `test_threeaxis_validity.py`, `validity_test_results.json`, `validity.log`
  — 6000 random nonincident completion tests.
* `test_special_cases.py`, `special_cases.log`, `special_cases_results.json`
  — consistency with the existing `G3` and the exact full evaluator.
* `final_accounting.py`, `final_accounting.json`, `final_accounting.log` —
  final 37,243/37,258 accounting and no-new-certificate check.
* `verify_general_cert.py` — standalone exact verifier for any future positive
  general-allocation certificate (not invoked here because no positive
  candidate was found).
* `hashes.json` — SHA-256 hashes of the report, best-weight archive and
  final/test logs.

Representative reproduction commands from the repository root:

```
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python3 .work/n36_generalalloc/final_accounting.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python3 .work/n36_generalalloc/test_threeaxis_validity.py \
    --rows 1,43,3152 --kappas 5/2,2 --ncomp 200
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python3 .work/n36_generalalloc/test_special_cases.py
```

Dependencies: Python 3 with NumPy and SciPy/HiGHS for the proposal LP only.
The final exact decisions use Python big integers and the read-only exact
kernels; no solver status is used as a certificate.

## 6. Bottom line

**No new n=36 closure.** The global exact state is unchanged:
**37,243 of 37,258 shape classes closed; the same 15 classes remain
`[open]`.** The three-axis general-allocation bound `G3_Lambda`, including
the P-free/N endpoint, was rigorously derived and validated, and its
allocation scan closed no remaining row. n=36, all n>=36 and the all-n
statement remain `[open]`.
