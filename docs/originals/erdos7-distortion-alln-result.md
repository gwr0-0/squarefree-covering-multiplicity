
> **UPDATE (2026-12-22, later round):** `r*_infty(5)=3` is now resolved by the verified n=8 3-admissible cover in `erdos7-rstar3-equals3.md`. The statement below that the value is in `{3,4}` was the status before that construction.
# A uniform scalar-distortion theorem for 2-admissible squarefree boxes

*2026-12-22. Work directories `.oma/scratch/n7-r1/{joint1,allnD1}`; independent
audit `.oma/scratch/n7-r1/refdist1/REFEREE.md`: **PASS WITH CORRECTIONS** (all
points repaired here). No commit.*

## 0. Verdict

**[proved]** For every `n` and all distinct odd primes `p_1<...<p_n` with
`p_1>=5`, no `2`-admissible family of coordinate boxes covers
`B_n = prod_{i=1}^n Z/p_i`.

Equivalently, using the definitions of `erdos7-critical-multiplicity.md`,
the conjectured lower half of Problem A is now a theorem:

```
r*(n) >= 3 for every n,      r*_infty(p_1) >= 3 for every p_1 >= 5 .
```

Together with the previously verified `4`-admissible cover at `n=5` (which
lifts to every `n`) this gives only

```
r*_infty(5) in {3,4} .
```

It does **not** determine which of `3,4` occurs and does **not** solve the
official Erdos–Selfridge problem (Erdos #7). The squarefree box theorem is a
residual statement; the general odd-modulus reduction carries extra
prime-power/excess bookkeeping and is not the object proved here. It also
does not touch `omega(L)>=10` and does not determine whether `r*_infty(5)` is
`3` or `4`.

The mechanism is **not Shearer**. It is the scalar independent-exponent
convex comparison of Dai–Li–Li–Yi (`arXiv:2611.15110`, Nov 2026), applied
to the `e=1` case, followed by an explicit Poisson-binomial comparison.
At `n=15`, where the Shearer certificate first becomes negative
(`Q(2,15)=-7.5413e-5<0`), the new bound is already
`U_15=0.618514...<1`. The all-`n` tail is closed analytically by explicit
Rosser–Schoenfeld estimates; no further finite rank is left.

Independent referee: `.oma/scratch/n7-r1/refdist1/REFEREE.md` (**PASS WITH
CORRECTIONS**). Corrections: the stage inequality is now written box-wise
(not by a nonexistent common residue pattern), the monotonicity reduction
and tail proof are written below, and the transcendental rounding in the
tail certificate is guarded at 220 digits. The mathematical conclusion and
the margin `0.0214607...` are unchanged.

---

## 1. Statement and the distortion inequality

Let `p_1<...<p_n` be primes all at least `5`, `B=prod_i Z/p_i`. A **box of
direction** `S` (nonempty) fixes `x_i` for `i in S`. A family is
**`2`-admissible** if it has at most two boxes of each direction.

For `c>1` put `delta=1-1/c`. Fix a `2`-admissible family `F`. Assign every
box `Q` to the largest coordinate `j` in its direction; write
`S_Q=T_Q union {j}`, `T_Q subset [j-1]`. Let `E_j` be the union of the boxes
assigned to stage `j`, and let `alpha_j(x)` be the fraction of the `j`-th
coordinate fibre over `x in prod_{i<j}Z/p_i` that lies in `E_j`.

The standard distortion construction (Dai et al., §2 and Lemma 2.13; it is
also the Balister–Bollobas–Morris–Sahasrabudhe–Tiba construction) gives
probability measures `mu_j` on `prod_{i<=j}Z/p_i` such that, with
`c_j=c` and `delta_j=delta`:

1. `mu_j` has the same marginal as `mu_{j-1}` on the first `j-1` coordinates;
2. `mu_j(E_j) = c E_{mu_{j-1}}[(alpha_j-delta)_+]`;
3. conditional on any earlier coordinates, every residue modulo `p_i`
   (`i<=j`) has `mu_j`-probability at most `c/p_i`;
4. if `F` covers `B`, then `sum_j mu_j(E_j) >= 1`.

Only the last item needs comment: later distortion steps preserve the joint
law of the earlier coordinates, so `mu_n(E_j)=mu_j(E_j)`; after all `n`
steps the final probability measure sees every covered point, and a union
bound over the stages gives the displayed inequality.

Now use the **scalar comparison** in the special case of squarefree
moduli, all exponents equal to one. It says: if `mu` satisfies the
one-coordinate conditional bound of item 3, and `C_Q` are cylinder
conditions (`Q` ranging over a finite collection), then for every
nondecreasing convex function `Phi`,

```
E_mu Phi( sum_Q 1_{C_Q} )
   <= E Phi( sum_Q prod_{i in T_Q} B_i ),             (SC)
```

where the `B_i` are independent Bernoulli variables with
`P(B_i=1)=c/p_i`. This is the scalar-comparison theorem of the cited paper
with the nested independent-exponent indicators; a proof replaces the
coordinates one at a time by the nested-indicator rearrangement lemma.

For stage `j`, let `Z_j(x)=sum_Q 1{x_{T_Q}=a_Q}` over the boxes `Q` assigned
to `j`. That is, `alpha_j(x) <= Z_j(x)/p_j` (the direction-`{j}` boxes are included
with `T_Q=empty`). By (SC) with `Phi(t)=(t/p_j-delta)_+` and
`mu=mu_{j-1}`,

```
E_{mu_{j-1}}[(alpha_j-delta)_+]
  <= E[( (1/p_j) sum_Q prod_{i in T_Q} B_i - delta)_+].
```

Because each direction occurs at most twice, for every realization of the
independent `B_i`,

```
sum_Q prod_{i in T_Q} B_i
   <= 2 sum_{T subset [j-1]} prod_{i in T} B_i
   = 2 prod_{i<j}(1+B_i)
   = 2^{K_{j-1}+1},        K_{j-1}=B_1+...+B_{j-1}.        (1)
```

Consequently, multiplying by `c` and summing over `j`,

```
sum_j mu_j(E_j) <= U_n(c) :=
   sum_{j=1}^n c E[ ( 2^{K_{j-1}+1}/p_j - delta )_+ ].      (2)
```

If `U_n(c)<1`, the cover is impossible by item 4.

(The displayed upper bound in an earlier scout note used a single `a_T` for
both boxes of every direction; that is not literal when the two boxes use
different residues on the same `T`. Equation (1) is the correct box-wise
form and uses the same constant `2`.)

---

## 2. The uniform evaluation at `c=3/2`

Fix `c=3/2`, hence `delta=1/3`. Let `B_i~Bernoulli(3/(2p_i))` be
independent and `K_j=sum_{i<=j}B_i`, `K_0=0`.

**Worst-case primes.** `U_n` is coordinatewise nonincreasing in the
`p_i`. Indeed, increasing `p_i` lowers the Bernoulli probability
`3/(2p_i)`, hence `K_{j-1}` can be coupled to decrease stochastically for
every `j>=i`; the coefficient `(2^{K_{j-1}+1}/p_j-delta)_+` is increasing
in `K` and decreasing in `p_j`. It is increasing in `n` because all
summands are nonnegative. Therefore, for arbitrary distinct primes with
`p_1>=5`, writing `q_i` for the `i`-th prime at least `5`,
`p_i>=q_i` and `U_n(p)<=U_n(q)`; and a bound at one `N` controls every
`n<=N` by taking a partial sum. We may thus compute with the initial
primes `5,7,11,...`.

Two useful values are

```
U_15 = 0.6185145671518512... < 1       (while Q(2,15)=-7.5413e-5<0)
U_10000 = 0.9339358450553943760... .
```

The exact rational value at `n=15` is certified in
`joint1/check_distortion.py`; the interval value at `n=10000` is certified
below.

### 2.1 Finite exact/interval calculation

`sieve` gives the first `10000` primes at least `5`, ending in
`P_0=p_10000=104759`. The Poisson-binomial law of `K_j` is updated by the
convolution

```
P'_{k}=P_k(1-q_j)+P_{k-1}q_j,      q_j=3/(2p_j).
```

`allnD1/certify.py` performs this with directed Decimal intervals for `k<=200`
(`ROUND_FLOOR`/`ROUND_CEILING`, and only exact elementary operations), giving

```
U_10000 in [0.933935845055394376061828671785630785812266168545266395234485,
            0.933935845055394376061828671785630785812266168545266395244952] .
```

The mass with `K_{j-1}>200` is bounded separately. For every term and
`theta=3/2`,

```
2^K 1_{K>200} <= 2^{-300} 2^{(5/2)K},
E[2^{(5/2)K_{j-1}}] = prod_{i<j}(1+alpha_0/p_i),   alpha_0=(3/2)(2^{5/2}-1)<7.
```

Summing gives the certified truncation bound
`3.3287451743...e-85` (`allnD1/final_check.py`). It is negligible relative
to the gap.

### 2.2 Analytic tail `j>10000`

Put `theta=3/2` and

```
alpha = (3/2)(2^{1+theta}-1) = 6 sqrt(2)-3/2 = 6.9852813742...,
P_{j-1}=prod_{i<j}(1+alpha/p_i).
```

Let `m_j` be the least integer with `2^{m_j}>p_j/6` (equivalently
`2^{m_j+1}/p_j>1/3`); the positive part in stage `j` vanishes for
`K_{j-1}<m_j`. For any `K>=m_j`,

```
2^K <= 2^{-theta m_j} 2^{(1+theta)K}
    <= (6/p_j)^theta 2^{(1+theta)K}.
```

Using `E[2^{(1+theta)K_{j-1}}]=P_{j-1}` gives, for every `j`,

```
term_j <= 3*6^theta * p_j^{-1-theta} P_{j-1}.                   (3)
```

Now use the explicit Rosser–Schoenfeld estimates, valid for the indicated
ranges:

```
pi(x) <= 1.25506 x/log x                                  (x>=17),
|S(x)-log log x-M| <= 1/(2 log^2 x),   S(x)=sum_{p<=x}1/p (x>=286).
```

Both sides of the second estimate are used; the Mertens constant `M`
therefore cancels. For `j>10000` and `u_0=log P_0`,

```
sum_{10000<i<j}1/p_i
  <= S(p_j)-S(P_0)
  <= log(log p_j/u_0) + 1/(2log^2 p_j)+1/(2u_0^2)
  <= log(log p_j/u_0)+1/u_0^2.
```

Therefore

```
P_{j-1} <= P_N (log p_j/u_0)^alpha e^{alpha/u_0^2},
N=10000,  P_N=prod_{i<=N}(1+alpha/p_i).
```

Let `f(x)=x^{-1-theta}(log x)^alpha`. Partial summation, using the `pi`
estimate, gives

```
sum_{p>P_0} f(p) <= 1.25506 (1+theta) I,
I := int_{u_0}^{infty} u^{alpha-1} e^{-theta u} du.
```

Indeed the exact Abel expression also contains negative lower-boundary
terms and the positive multiple `alpha` of the lower incomplete integral;
dropping only negative terms gives the displayed bound. Finally put
`u=u_0+s` and use `(1+s/u_0)^{alpha-1} <= exp((alpha-1)s/u_0)`:

```
I <= u_0^{alpha-1} e^{-theta u_0} / (theta-(alpha-1)/u_0).
```

(Here `u_0=11.5594...`, `alpha-1=5.9853...`, and the denominator is
`0.9824...>0`.)

Combining (3), the product estimate and the integral estimate gives the
explicit tail

```
T_N := 3*6^theta*1.25506*(1+theta)*P_N*exp(alpha/u_0^2)*exp(-theta u_0)
       / (theta u_0-(alpha-1)).                                    (4)
```

`allnD1/tail_bound.py` evaluates (4) at 220 decimal digits with explicit
`10^-180` monotonicity/rounding guards (Decimal `exp`/`ln` always round to
nearest, so directed transcendental rounding is not claimed). It yields

```
T_10000 = 0.044603442283878497268290139945443885... .
```

Adding the directed finite upper bound, the `3.3e-85` truncation bound and
the guarded tail gives

```
U_n(3/2) <= 0.978539287339272873330118811731074671... < 1
```

with margin `0.021460712660727126669881188268925... >0`. This proves the
all-`n` assertion.

Reproduce with

```
cd .oma/scratch/n7-r1/allnD1 && python3 final_check.py
```

---

## 3. What is genuinely different from the dead Shearer targets

* The functional is **not** a polynomial/allocation inequality in the
  Shearer values `Q`. It is a reweighted probabilistic comparison bound
  using independent Bernoulli indicators. It remains meaningful after
  `Q(2,n)` changes sign.
* `U_15=0.6185<1` where `Q(2,15)=-7.5413e-5<0`; this is an explicit
  separation at the first rank where the old Shearer test stops.
* The bound is not an expansion in degree; it has a finite analytic tail,
  so it gives a uniform statement rather than another rank.
* It is unrelated to the failed universal `(SC)/(P)/M` targets: those used
  sheared Shearer values. This is the scalar distortion comparison.

Sanity checks: a direct exact exhaustive evaluation was run against all
154 CP-SAT rows in the older `boxsweep_out.txt`. All 114 feasible rows have
`U>1`; the smallest is `U(3,5,8)=47/40=1.175`. All 37 infeasible rows
include some ordering with `U<1` (32 with the natural order). No feasible row
has `U<1`, so the criterion is consistent with the known cover/no-cover
table. `[3,5,7]` has `U=1.2607>1` and is indeed coverable, showing the
`p_1>=5` boundary is genuine. The `4`-admissible cover at `n=5` is outside
the `r=2` theorem (a general `r` version uses `r 2^{K}`, not `2^{K+1}`); for
`r=3` the same fixed-`c` scalar bound is already `>1` at small ranks, so it
does not prove `r*_infty(5)>=4`.

**Open after this theorem:** `r*_infty(5)=3` or `4`; the official
Erdos–Selfridge problem; the remaining old B1/CDL targets; `omega(L)>=10`.
No claim is made for any of them.

---

## 4. Files

* `.oma/scratch/n7-r1/joint1/` — scouting report (`FINDINGS.md`) and first
  numeric `U_n` script; a banner now points here for the completed tail.
* `.oma/scratch/n7-r1/allnD1/certify.py` — directed finite U_10000
  interval and truncation; `tail_bound.py` — guarded analytic tail;
  `final_check.py` — combined final certificate.
* `.oma/scratch/n7-r1/refdist1/REFEREE.md` — independent adversarial audit
  and independent exact/CP-SAT crosschecks.
