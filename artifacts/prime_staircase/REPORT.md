# Prime staircase: all-n scalar certificates for lower bounds on `r*_infty(p)`

*2026-12-23. Work only in `.oma/scratch/n7-r1/prime_staircase/`. No top-level
file was modified, no commit. Labels: **[proved]** = proved conditional on
the accepted scalar comparison, with the arithmetic here verified in exact
directed form; **[verified]** = exact finite computation; **[numerical]** =
float/search evidence only; **[open]**.*

## 0. Result (conditional on the accepted scalar comparison)

Let (SCAL) be the accepted r-version of the scalar distortion comparison
(recorded, e.g., in `../rstar11/FINDINGS.md`; not re-proved here): if an
r-admissible squarefree box cover exists on the initial prime sequence
`p_1,...,p_n` with `q_i=p_i-r`, then for every `1<=c_i<=q_i`

```
  1 <= U_n^{(r)}(c) := sum_{j=1}^n c_j E[ ( r(2^{K_{j-1}}-1)/q_j - delta_j )_+ ],
  delta_j = 1-1/c_j,  B_i ~ Bernoulli(c_i/q_i),  K_{j-1}=B_1+...+B_{j-1}.   (SCAL)
```

Then, for every prime `p`,

```
   r*_infty(13) >= 6          r*_infty(43) >= 15
   r*_infty(17) >= 7          r*_infty(47) >= 16
   r*_infty(19) >= 8          r*_infty(53) >= 18
   r*_infty(23) >= 9          r*_infty(59) >= 20
   r*_infty(29) >= 11         r*_infty(61) >= 21
   r*_infty(31) >= 12         r*_infty(67) >= 22
   r*_infty(37) >= 13         r*_infty(41) >= 14
```

and more importantly, as uniform statements for all consecutive primes
(starting at larger `p` only makes the estimate stronger):

```
   r*_infty(p) >= 6    for every prime p >= 13,
   r*_infty(p) >= 7    for every prime p >= 17,
   ... (the full monotone envelope) ...
   r*_infty(p) >= 22   for every prime p >= 67.
```

In detail, the monotone envelope proved by the certificates below is

```
   p in [13,17) : 6      p in [37,41) : 13      p in [53,59) : 18
   p in [17,19) : 7      p in [41,43) : 14      p in [59,61) : 20
   p in [19,23) : 8      p in [43,47) : 15      p in [61,67) : 21
   p in [23,29) : 9      p in [47,53) : 16      p >= 67      : 22
   p in [29,31) : 11     p in [31,37) : 12
```

(These interval bounds hold for all primes in the displayed interval.  The
statement for `p >= 67` includes all larger primes.)  The first two lines
`>=6 for p>=13` and `>=7 for p>=17` were the requested targets.  Rows with
`r = 5,...,21` are new here.

The previous audited shifted `r=4`, start-11 certificate gave `>=5 for all
p>=11`; the first row below is an improvement only for `p>=13` (nothing
new is claimed at `p=11`, where the all-n scalar route is open).

The transfer from a certificate for the initial sequence `p_1,...` starting
at `p0` to every start `p>=p0` is the standard one (coordinate surjections
between prime fields; see `../smallprime_audit/AUDIT.md` S1.1): any cover
supported on primes all `>=p0` transports to a cover on the initial sequence
without increasing any direction multiplicity.  Hence the certificate for
start `p0` excludes every cover with all primes `>=p0`.

## 1. Certificates (all exact, all `TOTAL < 1`)

All rows use `N=50000`, `Kmax=100`, `sbits=256`.  `H` is the schedule
parameter (Section 2); `U_N^+` is the exact upward-rounded finite DP bound,
`tail^+` the interval analytic tail (Section 4), `trunc^+` the K>Kmax
truncation bound (Section 3).  Every entry is a rational number; the exact
numerator/denominator of every quantity is in `certificates.json`.

| r | p0 | H | U_N^+ | tail^+ | trunc^+ | TOTAL^+ |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 13 | 49/5 | 0.726760188 | 0.088450102 | 7.27e-40 | 0.815210289916746 |
| 6 | 17 | 57/5 | 0.633485629 | 0.125764684 | 7.54e-40 | 0.759250312485882 |
| 7 | 19 | 133/10 | 0.605576776 | 0.118374569 | 5.39e-40 | 0.723951345563263 |
| 8 | 23 | 72/5 | 0.536535998 | 0.186570461 | 6.78e-40 | 0.723106459174365 |
| 9 | 29 | 83/5 | 0.494108219 | 0.144539413 | 4.22e-40 | 0.638647632214328 |
| 10 | 29 | 18 | 0.709236999 | 0.224453135 | 5.68e-40 | 0.933690134217289 |
| 11 | 31 | 99/5 | 0.662393945 | 0.224051718 | 4.78e-40 | 0.886445662771492 |
| 12 | 37 | 108/5 | 0.606776366 | 0.228778626 | 4.16e-40 | 0.835554991941078 |
| 13 | 41 | 114/5 | 0.572882693 | 0.288470342 | 4.55e-40 | 0.861353035654651 |
| 14 | 43 | 49/2 | 0.549754643 | 0.286384088 | 3.96e-40 | 0.836138731195927 |
| 15 | 47 | 27 | 0.513466740 | 0.240442052 | 2.93e-40 | 0.753908792373636 |
| 16 | 53 | 30 | 0.493972196 | 0.185746784 | 1.99e-40 | 0.679718979794891 |
| 17 | 53 | 32 | 0.617361942 | 0.204937529 | 2.01e-40 | 0.822299471721072 |
| 18 | 59 | 34 | 0.585330888 | 0.203252909 | 1.79e-40 | 0.788583796389094 |
| 19 | 59 | 36 | 0.710515196 | 0.232910224 | 1.90e-40 | 0.943425420001836 |
| 20 | 61 | 38 | 0.664839916 | 0.230030790 | 1.71e-40 | 0.894870706288304 |
| 21 | 67 | 40 | 0.629537705 | 0.230338763 | 1.56e-40 | 0.859876468166691 |

Each row (r,p0) proves: no r-admissible squarefree box cover exists with all
coordinate primes `>= p0`; hence

```
   r*_infty(p) >= r+1      for every prime p >= p0.
```

The largest value is `TOTAL^+ = 0.9434254200...` for `(r,p0)=(19,59)`; all
rows have a positive margin.  The finite-part interval width is negligible
because `S=2^256` and only 50000 stages (`< 50000/S` per term).

`verify_certificates.py` re-reads `certificates.json`, recomputes the exact
`Fraction` identities `U_N^+ + trunc^+ + tail^+ = TOTAL^+ < 1`, and prints the
monotone envelope above.  Rerun:

```
cd .oma/scratch/n7-r1/prime_staircase
python3 certificates.py        # ~2 min, rewrites certificates.log/json
python3 verify_certificates.py # exact rational re-check
```

## 2. The schedule and its algebra [proved]

Fix a prime `p0`, an integer `r` with `1<=r<p0`, and a rational `H>r`.
For the consecutive primes `p_1,p_2,...` starting at `p0`, put

```
   q_i = p_i - r,
   k_i = max(0, floor(log_2(q_i/H))),
   D_i = q_i - r(2^{k_i}-1),
   c_i = q_i/D_i.
```

Then, for every `i`, exactly:

* `2^{k_i} <= q_i/H`; hence `D_i >= q_i(1-r/H)+r > 0`
  and `1 <= c_i < C := H/(H-r) <= q_i` (for the parameters used).
* `delta_i := 1-1/c_i = r(2^{k_i}-1)/q_i`.
* `p_i := c_i/q_i = 1/D_i`.
* For `K >= 0`, the stage weight is
  `c_i( r(2^K-1)/q_i - delta_i ) = r(2^K-2^{k_i})/D_i` if `K>k_i`,
  and `<=0` otherwise.

Thus every stage term in (SCAL) is a rational number for integer `K`, and
`U_N(c)` depends only on the Poisson-binomial distribution of `K`.  The
inequality `c_i < C` is global (it uses only `2^{k_i} <= q_i/H`), so it also
covers all indices `i>N` in the tail.

## 3. Finite DP and truncation [verified]

For `S=2^256` we keep integers `h_K >= S * Pr(K_{j-1}=K)` for `0<=K<=Kmax`
and add, at row `j`, the upward-ceiled stage contribution

```
   (1/S) * ceil( sum_{K=k_j+1}^{Kmax} h_K * r(2^K-2^{k_j}) / D_j )
```

(implemented as integer ceil).  The convolution uses `p_j=1/D_j` and is
rounded upward in every entry:

```
   h'_0   = ceil( h_0 (D_j-1) / D_j ),
   h'_K   = ceil( (h_K (D_j-1) + h_{K-1}) / D_j )   (1<=K<=Kmax).
```

This is exactly `interval_U_upper` in `staircase_lib.py`.  mass pushed above
`Kmax` never returns; its total contribution is bounded separately.

For `K>Kmax`, using `2^K 1_{K>Kmax} <= 2^{-theta Kmax} 2^{(1+theta)K}`,
`theta=3/2`, and `E[2^{(1+theta)K_{j-1}}] <= P_N`,
`P_N := prod_{i<=N}(1+(2^{1+theta}-1)/D_i)`,
the dropped part of the finite sum is at most

```
   P_N * 2^{-theta Kmax} * (r C) * sum_{i<=N} 1/q_i.               (TRUNC)
```

`P_N` is evaluated by directed `Decimal` (`ROUND_CEILING`, 130 digits) using
the rational interval `4 sqrt(2)-1` for `2^{1+theta}-1 = 2^{5/2}-1`.
At `Kmax=100` all rows have `TRUNC^+ < 1e-39`.

## 4. Analytic tail [proved from Rosser--Schoenfeld + verified exact]

Write `alpha = C(2^{1+theta}-1) = C(4 sqrt(2)-1)`, `theta=3/2`,
`q_i=p_i-r`, and let

```
   delta0 = r/(2H) - r/q_N,      gamma = delta0/r,
   C0 = C r 2^{theta} gamma^{-theta},
   q_N = P0-r,  P0=p_N,  u0=log q_N,
   B0 = 1/(log P0)^2 + r/(P0-r) + r/(q_N log q_N).
```

For `j>N`, `delta_j = r(2^{k_j}-1)/q_j >= delta0` (from
`2^{k_j} > q_j/(2H)`), and every positive stage term satisfies
`c_j(r(2^K-1)/q_j-delta_j)_+ <= c_j(r/q_j) 2^K 1_{K>m_j}` with
`m_j=floor(log_2(1+delta_j q_j/r))`.  The Chernoff inequality
`2^K 1_{K>m} <= 2^{-theta m} 2^{(1+theta)K}` and
`2^{-theta m_j} <= 2^{theta}(gamma q_j)^{-theta}` give

```
   term_j <= C0 q_j^{-1-theta} E[2^{(1+theta)K_{j-1}}],
   E[2^{(1+theta)K_{j-1}}]
      <= P_N exp( alpha sum_{N<i<j} 1/q_i ).                      (TAIL0)
```

Now use the explicit Rosser--Schoenfeld bounds

```
   |S(x)-log log x-B| <= 1/(2 log^2 x)  (x>=286),  S(x)=sum_{p<=x}1/p,
   pi(x) <= 1.25506 x/log x             (x>=17).
```

For `x>=P0>=286` they imply

```
   sum_{P0<p<=x} 1/(p-r) <= log log x - log log P0 + 1/(log P0)^2 + r/(P0-r).
```

Also `log p <= log q + r/q` gives, for `q>=q_N`,
`(log p)^alpha <= (log q)^alpha exp(alpha r/(q_N log q_N))`.  Therefore,
with `P0=p_N` and `g(t)=(t-r)^{-1-theta}(log(t-r))^alpha` (which is decreasing
on this range since `t-r > exp(alpha/(1+theta))`),

```
   sum_{j>N} term_j
     <= C0 P_N exp(alpha B0) (log P0)^{-alpha}
        sum_{P0<p} q^{-1-theta} (log q)^alpha.
```

Partial summation with `pi(t) <= C_PI t/log t`, `C_PI=1.25506`, and the
substitution `q=t-r=e^u` gives

```
   sum_{P0<p} q^{-1-theta}(log q)^alpha
      <= C_PI (1+theta) [ J_{theta}(alpha-1) + r J_{theta+1}(alpha-1) ],
   J_a(k) = int_{u0}^infinity e^{-a u} u^k du.
```

Finally, for `a u0>k>0`, integration by parts gives the elementary bound
`J_a(k) <= e^{-a u0} u0^k / (a(1-k/(a u0)))`, and
`u0^{alpha-1}/(log P0)^alpha <= 1/log P0` because `0<u0<log P0` and
`alpha-1>0`.  Hence

```
   Tail <= C0 P_N exp(alpha B0) C_PI (1+theta) / log P0
            * [ e^{-theta u0} / ( theta (1-(alpha-1)/(theta u0)) )
                + r e^{-(theta+1)u0} / ( (theta+1)(1-(alpha-1)/((theta+1)u0)) ) ].
```

This is the formula implemented in `analytic_tail_upper` (Section 4 of
`staircase_lib.py`).  It is deliberately somewhat looser than the
`Phi`-formula of `../smallprime_audit/corrected_certificate.py` (our tail
for `(4,11)` would be about 0.067 instead of 0.0416), but the margins of the
new rows are large enough.

### Directed arithmetic used [verified]

* `theta=3/2`; `alpha` is enclosed by rational endpoints from 110-digit
  `sqrt(2)` bounds (`C(4 sqrt(2)-1)`).
* `log`/`exp` are evaluated by 240-digit Decimal and widened by
  `(1+-10^{-180}) +- 10^{-180}`; all other operations are `Fraction`
  interval operations with outward rounding (class `IV`).
* `P_N` and `TRUNC` use `Decimal` with `ROUND_CEILING` and 130 digits.
* The final comparison is an exact `Fraction` comparison `TOTAL^+<1`; all
  denominator/numerator strings are in `certificates.json`.

No step uses the invalid tail devices corrected in the earlier audit:
`alpha` is `C(2^{1+theta}-1)` (not `C(2^{theta}-1)`), `P_N` is the exact
schedule product `prod(1+(2^{1+theta}-1)/D_i)` (not `prod(1+alpha/q_i)`),
the negative Abel boundary term is dropped (not bounded upward), and the
`S(x)` bound is used with its sharp error term rather than with `1.25506`
in the exponent.

## 5. What is and is not proved here

* **[proved, conditional on (SCAL)]** The monotone envelope in Section 0.
  The scalar comparison itself is an accepted input, not reproved here.
* **[verified]** All arithmetic (`certificates.json`,
  `verify_certificates.py`); the finite DP, truncation and tail inequalities
  were explicitly directed.
* **[numeric/open]** `r=7` at start `17` is not certified: the best
  `H`-schedule found has `U_1500 ~ 1.064 > 1` (and the optimizer at
  `n=200` gives only `0.9838 < 1`, so the finite-horizon infimum is below 1
  but the all-n value is not).  We did not prove that no other schedule can
  give `U_n<1` for all `n`; this is [open] as a scalar-comparison route.
  Similarly `r=9` at start `23` has scalar-value-plus-tail budget `>1`
  (`~1.109`), and `r=8` at start `19` gives `~1.208`; neither is claimed.
* **[open]** The exact values `r*_infty(p)` remain open.  The labels
  `[proved]` above are conditional on (SCAL) exactly as requested.

## 6. Files

```
staircase_lib.py       rigorous directed library (schedule, DP, trunc, tail, IV)
certificates.py        driver for the 17 certificates (N=50000,Kmax=100)
certificates.json      exact Fraction strings and logs for all 17 rows
certificates.log       printed summary
verify_certificates.py exact rational re-check + monotone envelope
REPORT.md              this file
```

Numerical-exploration only (not used in proofs): `budget_float.py`,
`explore_numeric.py`, `explore_schedule.py`, `explore_opt.py`,
`scan_frontier.py`, `scan_frontier.log`.
