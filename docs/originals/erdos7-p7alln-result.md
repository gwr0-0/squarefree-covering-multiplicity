# All-n no-3 theorem for `p1=7`: `4 ≤ r*_∞(7) ≤ 6`

> **Update (ROUND-45):** the upper bound is now 5: an explicit 5-admissible
> cover at n=5 exists (`erdos7-p7r5-cover-result.md`).  Thus
> `4 <= r*_infty(7) <= 5`, and `r*(n)=5` for `5<=n<=10`.  The no-3 theorem
> and the old slice upper bound in this report remain valid.

*2026-12-22. Work dirs `.oma/scratch/n7-r1/{p7cert,refp7,p7distortion}`.
No commit.*

## 0. Final result

**[proved + certified]** For primes starting at 7,
`p1=7,11,13,17,...` and `q_i=p_i−3`, there is **no 3-admissible squarefree
box cover for any n**. Consequently

```
r*_infty(7) >= 4.
```

Combined with the previously verified slice upper bound `r*_infty(7)≤6`
and the all-n no-2 bound gives

```
4 <= r*_infty(7) <= 6.
```

No 4-cover is known; the exact value remains open. `r*_infty(5)=3` is
unaffected, official Erdős–Selfridge is untouched.

Independent referee `.oma/scratch/n7-r1/refp7/REFEREE.md`:
**PASS WITH CORRECTIONS**. The corrections are documentary/justification
only (box-wise alpha inequality wording, a few monotonicity checks added);
the exact certificate and conclusion stand.

---

## 1. The certified scalar bound

Define (all quantities integer/rational):

```
q_i = p_i−3,
k_i = max(0, floor(log2(q_i/6))),
c_i = q_i/(q_i−3(2^{k_i}−1))         (raw)
c'_i = min(17/10, c_i)               (capped)
delta'_i = 1−1/c'_i
B_i ~ Bernoulli(c'_i/q_i) independent,
K_{j-1}=B_1+...+B_{j-1}.
```

Scalar comparison in the free-box model gives: if a 3-admissible cover exists,
then for every allowed choice of c_i,

```
1 <= U_n(c) := Σ_j c_j E[ (3(2^{K_{j-1}}−1)/q_j − delta_j)_+ ].
```

Taking the capped schedule `c=c'`, it suffices to prove `U_n(c')<1` for all n.
Since every summand is nonnegative, `U_n` is nondecreasing in n. At N=200000
(`p_N=2750177`, `q_N=2750174`) the exact certificate gives:

```
U_N(c') interval upper    0.8597596081499300184292413359238893875490605964389379921794445431781371
K>60 truncation upper     3.0095656494361515720173244311377326124596257363858974565883215172211e−20
analytic tail j>N upper   0.03257592313270605305888636390777557478966524492415096771563732450222219
total upper               0.8923355312826360715182233563260264780588990856744662860196781250442182
margin 1−total            0.1076644687173639284817766436739735219411009143255337139803218749557819
```

All comparisons are exact rationals; the finite DP uses a 2^256 fixed-point
directed integer interval, and the tail uses exact rational interval arithmetic
plus guarded 260-digit Decimal `ln/exp` (explicit 10^−150 guard). Re-running
`p7cert/final_check.py` prints `ALL-N p=7,r=3 CERTIFICATE: True`.

## 2. Structure of the proof

* Free-box model: after removing at most3 singleton boxes per coordinate,
  directions have |S|≥2 and at most3 boxes per direction; the `2^{K}−1`
  accounts for nonempty T subsets.
* Scalar distortion comparison (Dai–Li–Li–Yi type) reduces a hypothetical
  cover to `U_n(c)≥1`.
* The schedule's thresholds make the stage coefficients exact closed forms;
  the DP tracks the Poisson-binomial law with directed ceilings.
* For the tail: choose θ=3/2, `A=(17/10)(2^{1+θ}−1)`, bound
  `P_{j−1}≤P_N (log p_j/u0)^A exp(A/u0²+6A/P0)` using
  `1/(p−3)≤1/p+6/p²`, Rosser–Schoenfeld `S(x)` error and
  `π(x)≤1.25506 x/log x`; Abel summation plus an explicit integration by
  parts yields the rational tail formula.

The full derivation, all constants, the constant `gamma=δ0/3`, `rho,rho'`,
`Phi`, and the exact tail formula are in `p7cert/FINDINGS.md` §4.

## 3. Scope and next open items

* `r*_infty(7)` is now proved `4≤...≤6`.
* To get `=4`, one would need an explicit 4-admissible cover (smallest
  capacity-allowed target: p1=7,n=6, q=(3,7,9,13,15,19), |F|=700,245);
  no such cover is known.
* The slice upper bound `≤6` came from slicing the n=8 p1=5 3-cover.
* `r*_infty(5)=3` and official Erdős–Selfridge #7 are unchanged.

## 4. Files

* `.oma/scratch/n7-r1/p7cert/FINDINGS.md` — proof, all constants, exact checks.
* `.oma/scratch/n7-r1/p7cert/{certify.py,tail_bound.py,final_check.py}` + logs.
* `.oma/scratch/n7-r1/refp7/REFEREE.md` — independent PASS WITH CORRECTIONS.
