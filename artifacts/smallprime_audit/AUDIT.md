# Independent audit: `../smallprime_force/REPORT.md`

*Audit directory: `.oma/scratch/n7-r1/smallprime_audit/`. No file outside this
directory was modified; no commit. Labels as in the source report.*

## 0. Verdict: **CORRECTIONS** (claim is salvageable; submitted certificate as written is invalid)

The main theorem

> **Theorem A.** No 4-admissible squarefree box cover has all prime coordinates
> `>= 11`; equivalently every such cover uses a prime `<= 7`.

is **[proved, conditional on the accepted scalar comparison lemma]** after
correcting the errors below and re-certifying. The logical reduction and the
exact finite DP are sound. However, the analytic-tail/truncation proof in the
submitted `REPORT.md` has two genuine mathematical errors, and as shipped the
claimed total `< 1` is not established:

1. `alpha` is wrong: code/report use `(7/3)(2^{3/2}-1)` where the Chernoff
   inequality requires `(7/3)(2^{1+theta}-1) = (28 sqrt(2)-7)/3`.
2. The Abel-summation boundary term is bounded in the wrong direction: the
   report uses the **upper** bound `pi(t) <= 1.25506 t/log t` in the negative
   term `-pi(P0) f(P0)`.

With only the first error repaired, the reported tail bound changes from
`0.0001467...` to `9.9524...`, making the total `> 1`. With the second error
also repaired, but still using the report's loose `P_N`, the bound gets larger.
The certificate is nevertheless repairable without new ideas: replace the
loose majorant `P_N <= prod(1+alpha/q_i)` by the exact schedule product
`P_N = prod_{i<=N}(1+kappa/den_i)` where `kappa=2^{1+theta}-1`, while keeping
the `p_i <= (7/3)/q_i` majorant only for `i>N`. Then a fully directed rational
calculation gives total `0.7770965548... < 1` (`corrected_certificate.py`).

Two further non-fatal errors in the report are recorded in §4.

## 1. Sound parts

### 1.1 Relabelling equivalence and normalization [proved]

* The coordinate-surjection argument (arbitrary set maps
  `Z/q_i -> Z/p_i`, not necessarily ring maps) correctly transports a cover
  and does not increase any direction multiplicity. Since the sorted support
  primes satisfy `q_i >= p_i`, any finite squarefree cover with all primes
  `>= 7` gives one on the initial prime sequence `7,11,13,...`.
* The free-box normalization is correct: deleting the `<=4` singleton boxes
  at each coordinate removes at most four residues per coordinate; restricting
  to `q_p=p-4` chosen labels leaves a cover with directions `|S|>=2` and
  `<=4` boxes per direction. The converse (add four singleton boxes per
  coordinate) is valid.
* Consequently, conditional on the recorded lower bound `r*_infty(7)>=4`,
  `SPF4 is false <=> some 4-admissible cover exists with least prime 7
  <=> r*_infty(7)=4`. This equivalence is [proved]; the scalar comparison
  itself remains [external/given], and `SPF4` remains [open].

### 1.2 Schedule admissibility [proved]

For `q>=7`, `k=k(q)=max(0,floor log_2(q/(15/2)))`, `den=q-4(2^k-1)`:
`den>0`, `1<=c=q/den<=q`, and `c<15/7<7/3` whenever `k>=1` (for `k=0`,
`c=1`). Thus the cap `7/3` never binds **for any** `i`; the proof is global,
not just a finite check. Exact check over the first 100000 rows:
capped count `0`; first row `(q,k,c)=(7,0,1)`, not `(7/0/7/3)`. The report's
sentence "`c_i=7/3` at the first coordinate `q_1=7`" is false (see §4).
The printed/DP stage weights are algebraically correct for both branches.

### 1.3 Finite interval DP [verified]

`spcert.interval_U_upper` is a valid directed upper envelope: `H[K] >=
S P(K_{j-1}=K)` for `K<=Kmax` is preserved by the upward-rounded convolution
(mass above `Kmax` cannot flow back), and the stage contributions use the
correct weights and upward ceilings. `K>Kmax` is excluded and must be supplied
by the tail bounds. Rerun:

* `python3 spfinal.py` (copy in this directory) reproduces the original exact
  rationals in `spfinal.log` (only the timing line differs).
* `check_schedule.py` reproduces `ALL SCHEDULE/INTERVAL CHECKS PASS`; exact
  Fraction prefixes `n=1,2,5,10,20` lie inside the directed intervals.
* At `N=100000`, `Kmax=80`:
  `U_N_upper = 0.735527699055899935115620174079041457...`.
  The interval width is `1.1729122053701124e-48`, not `<2e-76` as stated in
  the report; this is still far below the proof margin and harmless.

## 2. Analytic-tail and truncation errors [corrections, verified numerically]

### 2.1 Wrong `alpha`

For `theta=3/2`, the valid Chernoff inequality is

```
  2^K 1_{K>m} <= 2^{-theta m} 2^{(1+theta)K}.
```

Since `K_{j-1}` is a sum of independent Bernoullis with parameters
`p_i=c'_i/q_i <= (7/3)/q_i`, one needs

```
  alpha = (7/3)(2^{1+theta}-1) = (7/3)(4 sqrt(2)-1) = (28 sqrt(2)-7)/3
        = 10.8659932488...
```

The submitted `sptail.py` (`alpha_bounds`) and `REPORT.md` §3 instead use
`(14 sqrt(2)-7)/3 = (7/3)(2^{3/2}-1) = 4.2663299577...`, which is
`(7/3)(2^theta-1)`, not `(7/3)(2^{1+theta}-1)`. `spcert.truncation_bound`
imports the same wrong `alpha_bounds`, so both the truncation and the analytic
tail contain the error. (The arithmetic identity in the `sptail.py` docstring
is also wrong.)

Exact re-evaluation (all else as shipped):

| quantity | shipped | corrected alpha, shipped `P_N` | corrected alpha + exact `P_N` + valid boundary |
|---|---:|---:|---:|
| `U_N` upper | 0.735527699055899935 | 0.735527699055899935 | 0.735527699055899935 |
| truncation | 2.86528989317e-32 | 1.45894374627e-27 | 2.93763085575e-30 |
| analytic tail | 1.46732163272e-4 | **9.9523881768** | **0.04156885578** |
| total | 0.73567443122 | **10.687915876 > 1** | **0.77709655483 < 1** |

Thus the reported `total < 1` does **not** follow from the submitted formulas;
it is an artifact of the too-small `alpha` (and, additionally, the boundary
term below).

### 2.2 Wrong direction for the Abel boundary term

In the proof of the tail, Abel summation gives

```
  sum_{p>P0} f(p) = -pi(P0) f(P0) + int_{P0}^infty pi(t)(-f'(t)) dt.
```

The boundary term is **negative**. Bounding `pi(t) <= 1.25506 t/log t` is valid
for the integral, but substituting that same *upper* bound into
`-pi(P0)f(P0)` gives a **lower**, not an upper, bound on the boundary term.
The report's `Phi` contains the resulting spurious `-theta*rho` contribution.
A rigorous upper bound is obtained either by dropping the negative boundary
term or by using a lower bound `pi(P0) >= P0/log P0`; dropping it gives the
valid `Phi = (1+theta)rho' + (((1+theta)rho'(alpha-1))/theta - alpha rho)/u_0`
(no `-theta rho` term). Our repaired calculation uses this valid version.
The remaining integral algebra and the Rosser--Schoenfeld bounds
`|S(x)-log log x-B1| <= 1/(2 log^2 x)` and `pi(x) <= 1.25506 x/log x`
(for `x>=286` and `x>=17` respectively) are used in the correct direction.

### 2.3 Repaired certificate [verified]

`corrected_certificate.py` (all writes in this directory) evaluates the
certificate with:

* exact upward-rounded finite DP as in `spcert.py`;
* `alpha=(28 sqrt(2)-7)/3`, enclosed by a 110-digit integer-square-root bound;
* exact schedule `P_N = prod_{i<=N}(1+kappa/den_i)`, `kappa=4 sqrt(2)-1`,
  evaluated by directed `Decimal` arithmetic (ROUND_CEILING, 130 digits);
* the valid boundary-free `Phi`.

Exact result (`corrected_certificate.log`):

```
  U_N_upper                = 0.735527699055899935115620174079041457...
  P_N exact upper          = 220873.305578955721170002134127872980...
  truncation upper         = 2.937630855754077693e-30
  tail upper               = 0.041568855775451955395099945...
  TOTAL upper              = 0.777096554831351890510720119...  < 1
```

The final comparison is an exact `Fraction` comparison; every approximation
is directed upward. Hence `U_n(c') < 1` for every `n`, and, conditional on the
accepted scalar comparison, Theorem A is **[proved]**. This is a correction to
the submitted proof, not a refutation of the theorem.

## 3. Rerun instructions and evidence files

```
cd .oma/scratch/n7-r1/smallprime_audit
python3 spfinal.py                  # shipped formulas: exact rationals reproduced
python3 check_schedule.py           # schedule/prefix checks pass
python3 audit_alpha_check.py        # shows corrected-alpha failure of shipped bound
python3 corrected_certificate.py    # repaired rigorous total < 1
```

Key logs: `rerun_spfinal.log`, `rerun_check_schedule.log`,
`audit_alpha_check.log`, `corrected_certificate.log`.

## 4. Other corrections and scope

* **Cap sentence** (`REPORT.md` §3): "`c_i=7/3` at first coordinate `q_1=7`"
  is false; `c_1=1`, `delta_1=0`, and capped count is zero. The correct
  statement is `c_i < 15/7 < 7/3` for all `i` with `k_i>=1`, and `c_i=1` for
  `k_i=0`; the cap never binds.
* **Interval width** (§0): actual `U_N` directed interval width is
  `1.1729122053701124e-48`, not `<2e-76`.
* **Not independently reproved:** the scalar distortion comparison itself
  (accepted from `../joint1`, `../p7distortion`, `../p7r4dist`) is used as a
  black box; it is not verified here. The constructed repaired certificate
  proves only the implication "normalized cover => `1 <= U_n(c')`", hence the
  nonexistence of covers with all primes `>=11`.
* **Open:** `SPF4` (equivalently `r*_infty(7)=5`) remains open; a cover with
  least prime exactly `7` is not excluded.

## 5. File inventory (all inside this audit directory)

`AUDIT.md` (this file), `corrected_certificate.py/.log`,
`audit_alpha_check.py/.log`, `audit_tail_variants.py/.log`,
`check_schedule.py`, `spcert.py`, `sptail.py`, `spfinal.py`,
`rerun_spfinal.log`, `rerun_check_schedule.log`, `inspect_interval.py`,
`REPORT_snapshot.md`.
No top-level report, source, or git state was touched.
