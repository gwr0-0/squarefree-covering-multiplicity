# Staircase audit and extension: sharper tail, higher `r`

*2026-12-24. Work only in `.oma/scratch/n7-r1/staircase_more/`; no file
outside this directory was modified and no commit was made. Labels:
**[proved]** = proved conditional on the accepted scalar comparison (SCAL)
of `../rstar11/FINDINGS.md` and `../prime_staircase/REPORT.md` (not reproved
here); **[verified]** = exact finite computation; **[numerical]** = float
search only; **[open]**.*

## 0. Result [proved, conditional on (SCAL)]

Let (SCAL) be the accepted statement: if an `r`-admissible squarefree box
cover exists on the initial prime sequence with `q_i=p_i-r`, then for every
`1<=c_i<=q_i`

```
  1 <= U_n^{(r)}(c) := sum_{j=1}^n c_j E[(r(2^{K_{j-1}}-1)/q_j - delta_j)_+],
  delta_j=1-1/c_j,  B_i~Bern(c_i/q_i),  K_{j-1}=B_1+...+B_{j-1}.
```

Using exact integer DP plus a **new sharper analytic tail** (Section 2) we
certify the following strict-record rows. Each row `(r,p0)` proves
`r*_infty(p) >= r+1` for **every** prime `p >= p0` [proved, conditional on
SCAL]. The total is the exact upward `TOTAL^+ < 1` in `certificates2.json`
(all rows `N=50000`, `Kmax=100`, `sbits=256`; `H` is the schedule parameter).

| r | p0 | H | TOTAL^+ |
|---:|---:|---:|---:|
| 5 | 13 | 49/5 | 0.795996355 |
| 6 | 17 | 57/5 | 0.730862543 |
| 7 | 19 | 133/10 | 0.697231739 |
| 9 | 23 | 37/2 | 0.917396282 |
| 10 | 29 | 18 | 0.879269865 |
| 11 | 31 | 99/5 | 0.832122777 |
| 13 | 37 | 27 | 0.935999117 |
| 14 | 41 | 141/5 | 0.886052356 |
| 15 | 43 | 29 | 0.859765746 |
| 17 | 47 | 36 | 0.979694268 |
| 18 | 53 | 71/2 | 0.911689306 |
| 19 | 59 | 36 | 0.890668529 |
| 21 | 61 | 43 | 0.993575411 |
| 22 | 67 | 85/2 | 0.949834720 |
| 23 | 71 | 497/10 | 0.915025923 |
| 25 | 73 | 101/2 | 0.987949311 |
| 26 | 79 | 262/5 | 0.944669865 |
| 27 | 83 | 549/10 | 0.904464791 |
| 29 | 89 | 599/10 | 0.976642058 |
| 30 | 97 | 297/5 | 0.943680537 |
| 31 | 101 | 629/10 | 0.922574818 |
| 32 | 103 | 326/5 | 0.893853268 |
| 33 | 107 | 669/10 | 0.867423322 |
| 34 | 109 | 346/5 | 0.838825263 |
| 35 | 113 | 719/10 | 0.810294703 |
| 37 | 127 | 769/10 | 0.858506517 |
| 38 | 131 | 382/5 | 0.841663733 |
| 39 | 137 | 789/10 | 0.834764769 |
| 40 | 139 | 427/5 | 0.817779738 |
| 41 | 149 | 169/2 | 0.795937959 |
| 42 | 151 | 448/5 | 0.778339779 |
| 43 | 157 | 179/2 | 0.761297587 |
| 44 | 163 | 456/5 | 0.751183447 |
| 45 | 167 | 909/10 | 0.745069461 |

(The full record set also contains a non-record row `r=28,p0=89`; see
`certificates2.json`.) The resulting monotone envelope for all primes
`13<=p<=167` is

```
p:     13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97
bound:  6  7  8 10 11 12 14 15 16 18 19 20 22 23 24 26 27 28 30 31
p:    101 103 107 109 113 127 131 137 139 149 151 157 163 167
bound: 32  33  34  35  36  38  39  40  41  42  43  44  45  46
```

and `r*_infty(p) >= 46` for **every** prime `p >= 167`. Compare with
`../prime_staircase/REPORT.md`: the previous envelope was `>=22` for
`p>=67`. In particular this fills the previous gaps at `p=23` (`9 -> 10`),
`p=37` (`13 -> 14`), `p=41`, `p=43`, `p=47` (`16 -> 18`), `p=53`
(`18 -> 19`), `p=61`, `p=67`, and extends `r` from 21 to 45.

## 1. Audit of `../prime_staircase` [verified], one correction

I re-read `certificates.py`, `staircase_lib.py`, `verify_certificates.py`
and re-derived the DP, truncation and tail inequalities. `audit_independent.py`
(own sieve, own schedule code, own integer DP) checks:

* all 17 records satisfy the exact rational identities
  `U_N^+ + trunc^+ + tail^+ = TOTAL^+ < 1`;
* the independent DP exactly reproduces the recorded `U_N^+` for
  `(r,p0)=(5,13)` (`U_N^+=0.726760188194`) and `(21,67)`
  (`U_N^+=0.629537704673`), and for every row checked the schedule identities
  `2^k<=q/H<2^{k+1}` (for `k>=1`), `1<=c=q/den<=C<=q` and
  `delta=r(2^k-1)/q` hold as exact Fractions;
* the truncation identity
  `trunc^+ = P_N^+ 2^{-theta Kmax} r C sum_{i<=N}1/q_i` holds exactly
  (with `theta=3/2`), and `P_N^+` exceeds the product
  `prod_i(1+(4 sqrt2-1)/den_i)` evaluated with a rational `sqrt2` upper
  bound;
* a separate exact-Fraction Poisson-binomial DP on the first `n=1,2,5,10,
  20,40` stages of `(5,13)` satisfies `U_n^exact <= U_n^+` (widths
  `<=9.3e-67`), confirming the upward direction of the interval DP;
* a float continuation to `N=400000` shows the tail increments are far
  below the recorded tails (e.g. for `r=5,p0=13`: increments
  `3.21e-5, 1.13e-5, 4.24e-6` against `tail^+ = 0.08845`).

No mathematical error was found in the corrected `alpha = C(2^{1+theta}-1)`,
in the use of the exact schedule `P_N = prod_i(1+kappa/den_i)` with
`kappa=2^{1+theta}-1`, in the truncation bound, or in the upward-rounded DP.
The Abel boundary term is correctly dropped. (One harmless omission: the
tail's `delta_j>=delta0` step implicitly needs `k_j>=1` for all `j>N`, which
holds if `H<=q_N`; for the parameters used `H<=40 << q_N~6e5`. Our
`analytic_tail2_upper` asserts it explicitly.)

**Correction to the parent report's numeric remarks.**  §5 of
`../prime_staircase/REPORT.md` says `r=9` at start prime 23 has
`scalar-value-plus-tail budget >1 (~1.109)`. That is wrong: the parent's own
library and its own (corrected) tail at the better schedule `H=379/20` give

```
  U_N^+ = 0.845210, tail^+ = 0.090053, TOTAL^+ = 0.935263 < 1
```

(and `H=37/2` gives `U_N^+=0.835159`, `tail^+=0.103519`, total `0.938678`).
Thus **`r*_infty(p)>=10` for all primes `p>=23` already follows from the
submitted tail**, without any new tail lemma; the claimed obstruction was
only a missed `H` in a numerical search. The old choices of `H` are also not
optimal in general (e.g. `r=5,p0=13` at the same `H=49/5` improves from
`0.815210` to `0.795996` with the sharper tail below).

## 2. Sharper tail bound [proved]

Everything up to the partial-summation step is the same as in
`../prime_staircase/REPORT.md` §4. Write `theta=3/2`,
`C=H/(H-r)`, `alpha=C(2^{1+theta}-1)`, `P0=p_N`, `qN=P0-r`, `u0=log P0`,
`x0=P0/qN`, `beta=alpha/u0`, `gamma=(r/(2H)-r/qN)/r` and
`C0=C r 2^theta gamma^{-theta}`. If `beta<theta` and `H<=qN`, then

```
  sum_{j>N} c_j E[(r(2^{K_{j-1}}-1)/q_j - delta_j)_+]
    <= C0 P_N exp(alpha(1/u0^2 + r/qN)) C_PI e^{-theta u0}
       * [ (1+theta) x0^{2+theta} - beta x0^{1+theta} ] / (u0 (theta-beta)).
```

This is `analytic_tail2_upper` in `stair_lib2.py`. The proof is the parent's
chain up to

```
  T <= C0 P_N exp(alpha B0) (log P0)^{-alpha} sum_{p>P0} (p-r)^{-1-theta}(log p)^alpha,
  B0 = 1/(log P0)^2 + r/(P0-r),
```

and then:

1. `log t <= u0 (t/P0)^{1/u0}` for `t>=P0` (equivalent to `e^x>=1+x`), so
   `(log p)^alpha <= u0^alpha (p/P0)^beta`.
2. Put `f(t)=(t-r)^{-1-theta} t^beta`. It is decreasing because
   `beta<1+theta`. Dropping the negative Abel boundary term and using
   `pi(t)<=C_PI t/log t` gives
   `sum_{p>P0} f(p) <= C_PI int_{P0}^infty (t/log t)(-f'(t)) dt`.
3. With `t=e^u`, `x(t)=t/(t-r)` (increasing in `t`), and
   `(1+theta)x-beta>0`,

```
  int_{P0}^infty (t/log t)(-f'(t))dt
     = int_{u0}^infty e^{u(beta-theta)} x^{1+theta}[(1+theta)x-beta]/u du
    <= x0^{1+theta}[(1+theta)x0-beta] e^{u0(beta-theta)} / (u0(theta-beta)).
```

4. Multiply by `u0^alpha P0^{-beta}` and use `e^{u0 beta}=P0^beta`; the
   `P0` powers cancel and `u0^alpha (log P0)^{-alpha}=1`.

The reader can check this formula independently: it is tighter on the rows
here because it keeps `(log p)^alpha` instead of passing through
`(log q)^alpha`, and it uses the exact sign/direction of every inequality. The `C_PI=1.25506` constant and the Rosser--Schoenfeld bound
`|S(x)-loglog x-B|<=1/(2log^2 x)` are the same accepted inputs. Directed
arithmetic: `alpha` from a 110-digit rational `sqrt2` enclosure, `x0`
rational, `sqrt(x0)` from integer `isqrt`, logs/exps evaluated at 240 digits
and widened by `1e-180`, all other operations `Fraction` interval arithmetic
(`IV` in `stair_lib2.py`). The final comparison is an exact `Fraction` test
`U_N^+ + trunc^+ + tail^+ < 1`.

## 3. Certificates, search and verification

`certificates2.py` written in this directory produced 35 records
(`certificates2.json`, `certificates2.log`); every record satisfies the exact
`Fraction` identity `U_N^+ + trunc^+ + tail^+ = TOTAL^+ < 1`.
`verify_certificates2.py` re-reads the JSON, checks all identities and prints
the envelope above (`verify_certificates2.log`, PASS). The `H` values and new
`(r,p0)` pairs were found by the float scans `numsearch.py`,
`scan_n50000.py`, `scan2_n50000.py` [numerical only]; the certificates
themselves are exact.

Reproduce (all writes inside this directory):

```
cd .oma/scratch/n7-r1/staircase_more
python3 certificates2.py           # ~3 min, rewrites certificates2.json/log
python3 verify_certificates2.py    # exact re-check + envelope
python3 audit_independent.py       # independent parent audit (~1 min)
```

## 4. What is still open / not claimed

* **[open]** Exact values `r*_infty(p)` remain open. At `p=11` we did not
  improve `r*_infty(11)>=5`: according to the numerical search reported in
  `../rstar11/FINDINGS.md` §0, the scalar infimum for `(r=5, start 11)` is
  already `~1.011>1` at `n=28`, so the all-`n` SCAL route cannot prove
  `r*_infty(11)>=6` (that number is [numerical], not reproved here). A
  different inequality would be needed.
* **[numerical, not certified]** With the sharper tail the remaining
  "near-miss" rows are still above 1 at the best H found: e.g.
  `(r=8,19): 1.049`, `(r=12,31): 1.031`, `(r=20,59): 1.024`,
  `(r=24,71): 1.040`, `(r=19,53): 1.082`. They are not claimed. The search
  only scanned `H` in a grid; no statement is made about other schedules.
* **[open]** `r` beyond 45 / start beyond 167 was not explored
  systematically. (The scans stopped at `r=45, p0=167`, where
  `TOTAL^+=0.7451` still leaves visible room.)
