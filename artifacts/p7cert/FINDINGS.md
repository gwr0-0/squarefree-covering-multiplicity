# p1=7, r=3: rigorous all-n no-3-admissible-cover certificate

*2026-12-22, `.oma/scratch/n7-r1/p7cert/`.  Writes only in this directory; no commit.*

## 0. Verdict

**Proved** (from the scalar distortion reduction quoted in
`../p7distortion/FINDINGS.md` §§0–1 and `../../../../erdos7-p7distortion-result.md` §1;
the reduction itself is not reproved here).

Let `p_1=7,11,13,17,...` be the primes starting at 7, `q_i=p_i-3`, and define the
n-independent schedule

```
  k_i  = max(0, floor(log2(q_i/6))),
  c_i  = q_i / (q_i - 3(2^{k_i}-1)),          (raw schedule)
  c'_i = min(17/10, c_i),                    (capped schedule)
  delta'_i = 1 - 1/c'_i,
  B_i ~ Bernoulli(c'_i/q_i) independent,  K_{j-1}=B_1+...+B_{j-1},
```

```
  U_n(c') = sum_{j=1}^n c'_j E[(3(2^{K_{j-1}}-1)/q_j - delta'_j)_+].
```

Then **`U_n(c') < 1` for every n**, and consequently (given the scalar
distortion comparison) there is no 3-admissible squarefree box cover of
`B_n = product_i Z/p_i` for any n.  In particular this proves the p1=7, r=3
all-n statement; with the already-known 4-admissible cover it gives
`r*_infinity(7) >= 4` in the notation of the parent notes.

The certified numbers at the cutoff `N=200000` (`p_N=2750177`, `q_N=2750174`)
are

| quantity | certified value (rounded up where an upper bound) |
|---|---:|
| `U_N(c')`, interval partial upper | `0.8597596081499300184292413359238893875490605964389379921794445431781371` |
| same, interval lower (sanity) | `0.8597596081499300184292413359238893875490605964389379907148459434020327` |
| truncation `K>Kmax`, `Kmax=60` | `3.00956564943615157201732443113773261245962573638589745658832151722112820217028941410559702892236496097015373250322180865e-20` |
| analytic tail `sum_{j>N}` | `0.03257592313270605305888636390777557478966524492415096771563732450222219` |
| **total upper** | **`0.8923355312826360715182233563260264780588990856744662860196781250442182`** |
| **margin `1-total`** | **`0.1076644687173639284817766436739735219411009143255337139803218749557819`** |

The exact rational comparison is `U_upper + O + T < 1` (scripts below), not a
floating comparison.  The interval width for `U_N` is about `1.46e-54`.

What is *not* claimed: nothing about the case `r>=4`, nothing about other
`p_1`, and no independent re-proof of the free-box scalar comparison.

## 1. Reduction to a scalar inequality

In the free-box normal form of `../p7distortion/FINDINGS.md` §1 (singleton
directions removed; at most 3 boxes per nonempty direction `T`), a
3-admissible cover of `B_n` implies, for every choice of `c_i in [1,q_i]` with
`delta_i=1-1/c_i` and independent `B_i~Bernoulli(c_i/q_i)`,
```
  1 <= U_n(c) := sum_{j=1}^n c_j E[ (3(2^{K_{j-1}}-1)/q_j - delta_j)_+ ].
```
This is the quoted scalar comparison (Dai-Li-Li-Yi type nested-indicator
comparison) with the at-most-3 boxes; the `-1` is the absence of singleton
directions.  We use it as a black box exactly as recorded in the input.

Our `c'_i` satisfies `1 <= c'_i <= 17/10 < q_i` (all `q_i >= 4`), so it is an
allowed choice.  Every summand of `U_n` is nonnegative, hence `U_n(c')` is
nondecreasing in n.  It therefore suffices to prove:

```
  for all n <= N:  U_n(c') <= U_N(c') <= 0.85975960815
  for n >  N:      U_n(c') <= U_N(c') + sum_{j>N} term_j <= U_N(c') + T < 1.
```

Both right-hand assertions are certified below.

## 2. Elementary facts about the schedule (verified exactly)

Let `k_i=max(0,floor(log2(q_i/6)))`.  For `q_i>=6` (all i>1), exact integer
arithmetic verifies

```
  6*2^{k_i} <= q_i < 6*2^{k_i+1},
  den_i := q_i - 3(2^{k_i}-1) > 0,
  1 <= c_i := q_i/den_i < 2,
  c'_i = min(17/10,c_i) in [1,17/10],   delta'_i = 1-1/c'_i in [0,7/17].
```

The exceptional first term `q_1=4` has `k_1=0`, `c_1=c'_1=1`, `delta'_1=0`.
In particular `c'_i` lies in the admissible range `[1,q_i]`.

The stage coefficient is, exactly,

```
  c'_i(3(2^K-1)/q_i - delta'_i) =
     3(2^K - 2^{k_i}) / den_i                 if c_i <= 17/10 (uncapped),
     (51(2^K-1) - 7 q_i)/(10 q_i)             if c_i >  17/10 (capped).
```

Hence it is positive for `K>k_i` in the uncapped case, and for
`K>floor(log2(1+7q_i/51))` in the capped case.  `verify_schedule.py` checks
these thresholds for all `i<=200000` and `K<=70`.

For the tail we also need a lower bound on `delta'_i` for large `q_i`.  If
`c_i<=17/10`, then with `k_i>=1` and `2^{k_i}>q_i/12`,
```
  delta'_i = delta_i = 3(2^{k_i}-1)/q_i > 1/4 - 3/q_i.
```
If the schedule is capped, `delta'_i=7/17>1/4-3/q_i`.  Therefore, for all
`i>N` (in fact for all `q_i>=24`),

```
  delta'_i >= delta_0 := 1/4 - 3/q_N,     gamma := delta_0/3 > 0.
```

## 3. Rigorous finite upper bound for `U_N(c')`

`certify.py` (`interval_U_upper`) computes an integer fixed-point upper
envelope with `S=2^256`.  Stored values `H(k)` satisfy at every step
`H(k) >= S*P(K_{j-1}=k)`; all rational multiplications are followed by a
ceiling division.  Concretely, with `p_j=c'_j/q_j=a_j/b_j` (`(1,den_j)` in the
uncapped case, `(17,10q_j)` in the capped case) and with the exact
integer weights `w_j(k)` from §2 and denominators `D_j` (`den_j` or `10q_j`),

```
  stage contribution  <= ceil( sum_{k<=Kmax} H(k) w_j(k) / D_j )
  H_new(0)   = ceil(H(0)(b_j-a_j)/b_j)
  H_new(k)   = ceil((H(k)(b_j-a_j)+H(k-1)a_j)/b_j),  1<=k<=Kmax.
```

By induction `H` remains an upper bound for `S` times the actual truncated
Poisson-binomial law.  Summing the stage contributions gives
`U_upper_partial` in the table.  The computation used `Kmax=60`; it takes
about 15 s for `N=200000` (Python big integers, no floats).

### Truncation `K>Kmax`

Put `theta=3/2` and `alpha=(17/10)(2^{1+theta}-1)=(17/10)(4 sqrt2-1)`.
For any `theta>0` and `K>Kmax`,
```
  2^K 1_{K>Kmax} <= 2^{-theta Kmax} 2^{(1+theta)K}.
```
Also
```
  E 2^{(1+theta)K_{j-1}} = prod_{i<j}(1+p_i(2^{1+theta}-1))
                         <= prod_{i<=N}(1+alpha/q_i) =: P_N,
```
since `p_i=c'_i/q_i<=17/(10q_i)`, and
`sum_{j<=N} c'_j 3/q_j <= 3*(17/10) sum_{j<=N}1/q_j`.  Therefore

```
  O := P_N * 2^{-theta Kmax} * (51/10) * sum_{j<=N} 1/q_j
```

is a rigorous upper bound for all dropped `K>Kmax` terms.  The code evaluates
this with directed Decimal multiplication/division (`ROUND_CEILING`) using
`alpha_hi` and reports the `Kmax=60` value in the table.  (At `Kmax=40` the
same bound is `3.23149650987331796047...e-11`, also harmless.)

`certify.py` also computes the analogous lower interval envelope
(`interval_U_lower`) as a sanity check; it differs from the upper one only in
the 54th decimal digit.

## 4. Rigorous tail bound for `j>N`

Fix `theta=3/2`, `alpha=(17/10)(2^{1+theta}-1)`, `P_0=p_N`, `u_0=log P_0`.
For `j>N` put
`tau_j=1+delta'_j q_j/3` and `m_j=floor(log2 tau_j)`.
A positive term requires `2^{K_{j-1}}>tau_j`, so `K_{j-1}>m_j`; hence, since
`2^K 1_{K>m} <= 2^{-theta m} 2^{(1+theta)K}`,

```
 term_j <= c'_j (3/q_j) E[2^{K_{j-1}} 1_{K_{j-1}>m_j}]
        <= c'_j (3/q_j) 2^{-theta m_j} prod_{i<j}(1+alpha/q_i)
        <= (17/10)*3*2^theta * gamma^{-theta} q_j^{-1-theta}
             * prod_{i<j}(1+alpha/q_i).                                    (1)
```

Here we used `m_j >= log2(tau_j)-1` and `tau_j >= delta'_j q_j/3 >= gamma q_j`
with `gamma=delta_0/3` from §2: `2^{-theta m_j} <= 2^theta gamma^{-theta} q_j^{-theta}`.
Let

```
  C_0 = 3*(17/10)*2^theta*gamma^{-theta},
  P_N = prod_{i<=N}(1+alpha/q_i),   Q_j = prod_{N<i<j}(1+alpha/q_i).
```

Using `log(1+x)<=x`,
```
  log Q_j <= alpha sum_{N<i<j} 1/q_i
          <= alpha (S(p_j)-S(p_N)) + alpha*6/P_0,
```
where `S(x)=sum_{p<=x}1/p`: indeed
`1/(p_i-3)=1/p_i+3/(p_i(p_i-3)) <= 1/p_i+6/p_i^2` and
`sum_{p>P_0}1/p^2 <= sum_{n>P_0}1/n^2 <= 1/P_0`.
Rosser–Schoenfeld (1962), Thm 5 (with threshold 286) gives, for `x>=286`,

```
  |S(x) - log log x - B_1| <= 1/(2 (log x)^2).
```

Since `p_j>P_0>=286` and `log p_j>u_0`,
```
  S(p_j)-S(p_N) <= log(log p_j/u_0) + 1/(2 log^2 p_j) + 1/(2 u_0^2)
                 <= log(log p_j/u_0) + 1/u_0^2.
```
Thus

```
  prod_{i<j}(1+alpha/q_i) = P_N Q_j
     <= P_N (log p_j/u_0)^alpha exp(alpha/u_0^2 + 6 alpha/P_0).           (2)
```

Let `f(t)=(t-3)^{-1-theta}(log t)^alpha`.  It is decreasing for `t>=P_0`
(need `alpha<(1+theta)log P_0`, true with huge room).  Abel summation gives

```
  sum_{p>P_0} f(p) = -pi(P_0) f(P_0) + int_{P_0}^\infty pi(t)(-f'(t)) dt.
```
Use Rosser–Schoenfeld's `pi(t)<=1.25506 t/log t` for `t>=17` (our `t>=P_0`).
Set
```
  rho = (1-3/P_0)^{-1-theta},   rho' = (1-3/P_0)^{-2-theta}.
```
Then `(t-3)^{-1-theta}<=rho t^{-1-theta}` and
`(t-3)^{-2-theta}<=rho' t^{-2-theta}`, and monotonicity of `log t` gives

```
  -f'(t) <= t^{-2-theta}(log t)^{alpha-1}
              * [ (1+theta) rho' log t - alpha rho ].
```

Hence, with `J_k:=int_{u_0}^\infty u^k e^{-theta u} du`,
```
  sum_{p>P_0} f(p)
   <= 1.25506 [ (1+theta) rho' J_{alpha-1} - alpha rho J_{alpha-2}
                - rho u_0^{alpha-1} e^{-theta u_0} ].
```
Use `J_{alpha-1}=u_0^{alpha-1}e^{-theta u_0}/theta + (alpha-1)/theta * J_{alpha-2}`
and `J_{alpha-2} <= u_0^{alpha-2}e^{-theta u_0}/theta` (the integrand is
decreasing on `[u_0,\infty)`).  This yields

```
  sum_{p>P_0} f(p) <= (1.25506/theta) u_0^{alpha-1} e^{-theta u_0} Phi,
```
```
  Phi = (1+theta) rho' - theta rho
        + [ (1+theta) rho'(alpha-1)/theta - alpha rho ] / u_0.            (3)
```

Combining (1)–(3), the powers `u_0^{alpha-1}` and `u_0^{-alpha}` cancel:

```
  T := sum_{j>N} term_j
     <= C_0 P_N (1.25506/theta) Phi
        exp(alpha/u_0^2 + 6 alpha/P_0 - theta u_0) / u_0.                  (4)
```

`tail_bound.py` evaluates (4).  It uses exact rational interval arithmetic for
`rho,rho'`, `gamma`, `alpha`, `u_0`, `Phi` and directed decimal products for
`P_N`; only `log P_0` and one exponential are transcendental.  They are
computed by Python `Decimal` at 260-digit precision (`Decimal.ln/exp` are
correctly rounded to the working precision, though they ignore the context
rounding mode) and then explicitly widened by `10^{-150}`; the resulting
rational intervals are used in the proof above.  `alpha` is enclosed by
integer-square-root bounds on `sqrt 2` at 110 digits, so `alpha_lo<alpha<alpha_hi`
with width `<7e-110`.  Numerically
`P_0=2750177`, `u_0=14.8271758312...`, `alpha=7.9166522241...`,
`P_N(alpha_hi)<=3405823.892805232`, and the final rational upper bound is
the `T` printed in §0.  All direction choices (`alpha_hi` in increasing
factors, `u_0` lower in decreasing ones) are implemented in `tail_bound.py`.

## 5. Independent checks performed

`verify_schedule.py` and `verify_schedule.log`:

* for all 200000 primes: the `k_i` interval identity `6*2^{k_i}<=q_i<6*2^{k_i+1}`
  (with the documented `q_1=4` exceptional base case), `den_i>0`,
  `c'_i in [1,1.7]`, `delta'_i in [0,7/17]`, the cap comparison
  `c_i>17/10`, and the positivity thresholds of the coefficient for `K<=70`;
  `49528` terms are capped;
* exact rational `U_n` for `n=15,30` lies inside the directed interval DP
  (values `0.5261586822818453` and `0.6452796867338394`); exact monotonicity
  `U_n>=U_{n-1}` holds for `n<=15`;
* a separate float64 evaluation gives `U_N=0.8597596081447793`, agreeing with
  the interval upper to `5.2e-12`;
* the finite certificate is stable for `Kmax=40` and `Kmax=60` (both sums
  below 1).

`final_check.py`/`final_check.log` performs the exact Fraction comparison and
prints the values quoted in §0.  No floating point enters it.  A rerun of
`python3 final_check.py` reproduces the log.

## 6. Files

* `certify.py` — exact-integer interval DP for the finite part, truncation
  bound, and the schedule definitions.
* `tail_bound.py` — rational interval tail bound (4) and its ``Decimal``
  guards.
* `final_check.py` / `final_check.log` — combined exact certificate.
* `verify_schedule.py` / `verify_schedule.log` — independent schedule, capping,
  threshold, small-exact and Kmax-stability checks.
* `diagnostics.py` / `diagnostics.log` — tail-bound component values.

Reproduce:
```
cd .oma/scratch/n7-r1/p7cert
python3 final_check.py       # ~16 s; prints ALL-N p=7,r=3 CERTIFICATE: True
python3 verify_schedule.py   # ~65 s
```
