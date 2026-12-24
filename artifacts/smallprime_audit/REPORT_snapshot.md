# Small-prime forcing for squarefree 4-admissible covers: a sharp eleven-prime barrier

*2026-12-23, `.oma/scratch/n7-r1/smallprime_force/`.  Files only in this
directory; no top-level report, source, or git state was modified.*

Labels: **[proved]** means an argument is given here (or explicitly reduced to
the accepted scalar-comparison lemma of the workspace), **[verified]** means
an exact finite computation in this directory, **[external]** means published
or externally uploaded literature, **[open]** means not established here.

## 0. Verdict

The proposed theorem

> **SPF4.** Every finite 4-admissible squarefree box cover uses at least one
> prime `<= 5`.

is **not proved here**, and no counterexample was found.  More importantly,
it is not a formally weaker or easier lemma: by the relabelling argument in
Section 1 it is **equivalent**, under the currently known bracket
`4 <= r*_infty(7) <= 5`, to the open statement `r*_infty(7)=5`.

What was obtained is a new sharp **small-prime forcing with bound 7**:

> **Theorem A [proved from the accepted scalar-comparison lemma].**
> There is no 4-admissible squarefree box cover whose prime support
> is contained in `{11,13,17,19,...}`.  Equivalently, every finite
> 4-admissible squarefree box cover uses a prime `<= 7`.

Consequently a counterexample to SPF4, if one exists, must have **least prime
exactly 7**.  This reduces the target to the existing open `p_1=7` case.  The
proof is an all-`n` scalar-distortion certificate; the cutoff 11 is sharp for
this scalar method because the same functional at `p_1=7` has numerical
minimum `>1` from `n=11` onward (`[numerical]`, previous `p7r4dist` work).

Exact certificate at cutoff `N=100000` (last prime `1299791`, `K` truncated at
80):

```
certified U_N(c') upper      0.7355276990558999351156202...
  (directed interval width   < 2e-76)
truncation K>80 upper        2.8652898931726795e-32
analytic tail j>100000 upper 0.00014673216327248120034645...
total upper                  0.7356744312191724163159666... < 1.
```

Thus `U_n(c')<1` for every `n`, and the scalar comparison excludes a cover.
The exact rational comparison and all constants are in `spfinal.log`; the
scripts are listed in Section 6.

## 1. Definitions, normalization, and logical equivalence

Let `Q` be a finite set of odd primes and
`B_Q = product_{p in Q} Z/pZ`.  A **box of direction** `S subseteq Q`,
`S nonempty`, is the set of points whose `p`-coordinate is a prescribed
element of `Z/pZ` for every `p in S`; other coordinates are free.  A family
is **r-admissible** if at most `r` boxes have any one direction `S`, and is
a **cover** if the boxes cover `B_Q`.  If `r=4`, this is exactly a covering
system of `Z` whose moduli are squarefree divisors of `prod Q`, with each
modulus occurring at most four times: CRT identifies a congruence class
`a mod d` (`d=prod_{p in S}p`) with the box fixing `a mod p` in each
coordinate of `S`.

**Free-box normalization [proved].**  Suppose a 4-admissible cover on
`B_Q` exists.  For each `p in Q`, the at most four boxes of singleton
direction `{p}` cover at most four residues.  Delete them and delete those
four (or fewer) residues from the `p`-coordinate.  What remains is a
4-admissible cover of

```
    product_{p in Q} F_p,        |F_p| >= p - 4.
```

Choose inside every `F_p` a subset of exactly `p-4` labels and relabel it as
`{0,...,p-5}`.  This gives a family of boxes on the product of the `q_p=p-4`
labels, with directions `|S|>=2`, at most four boxes per non-singleton
direction.  Adding the four singleton boxes per coordinate conversely
returns a cover on `B_Q`.  Thus it is enough to exclude these normalized
covers.

**Relabelling lemma [proved].**  If a 4-admissible squarefree cover exists
on any finite prime set `Q subseteq {7,11,13,17,...}` with `|Q|=n`, then one
exists on the first `n` primes `p_1=7,p_2=11,...`.  Indeed, for each `i`
choose a surjection `phi_i: Z/q_i -> Z/p_i`, where `q_1<...<q_n` are the
elements of `Q`; by increasingness `q_i>=p_i`.  Map every box in direction
`S` by applying the `phi_i` to its prescribed coordinates.  For any `y` in
the smaller product choose `x_i` with `phi_i(x_i)=y_i`; a box covering `x`
maps to a box covering `y`.  The same-direction counts do not increase.
This is valid for arbitrary bipartite coordinate maps, not only reduction
modulo a common modulus.

Consequently:

```
   SPF4 is false
   <=> some 4-admissible squarefree cover uses only primes >= 7
   <=> some 4-admissible cover exists on the initial sequence 7,11,13,...
   <=> r*_infty(7) = 4       (given the known lower bound r*_infty(7)>=4).
```

So SPF4 is exactly the still-open decision `r*_infty(7)=5`.  A proof of SPF4
would solve the central remaining question; it cannot be obtained merely by
weakening the existing target unless a genuinely new argument is supplied.

## 2. Accepted scalar comparison

After the normalization of Section 1, take `q_i=p_i-4` for the initial
primes `p_1,p_2,...`.  The scalar distortion comparison used repeatedly in
the workspace gives the following black box.

> **Scalar lemma [external/established in the workspace].**  If boxes with
> directions `|S|>=2`, at most four per direction, cover
> `product_i {0,...,q_i-1}`, then for every choice of reals `1<=c_i<=q_i`,
> with `delta_i=1-1/c_i` and independent
> `B_i ~ Bernoulli(c_i/q_i)`, `K_{j-1}=B_1+...+B_{j-1}`,

```
  1 <= U_n(c) := sum_{j=1}^n c_j E[ (4(2^{K_{j-1}}-1)/q_j - delta_j)_+ ].   (1)
```

This is the r=4 version of the scalar comparison recorded in earlier work
(see in particular `../p7r4dist/FINDINGS.md` and `../joint1/FINDINGS.md`,
and the published nested-indicator/Dai-Li-Li-Yi comparison).  The relabelling of arbitrary
finite coordinate sets needed for composite `q_i` is the standard one; no
new probabilistic theorem is used here.

Since every term is nonnegative, for fixed `c` the right side is
nondecreasing in `n`.  It therefore suffices to find one admissible `c`
with `U_n(c)<1` for all `n`.

## 3. The shifted schedule and Theorem A

For the primes starting at 11 write `p_i` for the `i`-th such prime
(`11,13,17,19,23,29,...`) and

```
   q_i = p_i - 4 = 7,9,13,15,19,25,27,33,37,39,43,...
   H   = 15/2
   k_i = max(0, floor(log_2(q_i/H)))
   D_i = q_i - 4(2^{k_i}-1) > 0
   c_i = q_i/D_i,          c'_i = min(7/3, c_i)
   delta'_i = 1 - 1/c'_i.
```

For every `i`, exactly (checked in `check_schedule.py`),

```
  1 <= c'_i <= 7/3 <= q_i,
  2q_i < 15*2^{k_i+1}, and 15*2^{k_i} <= 2q_i when k_i>0,
  delta'_i = 4(2^{k_i}-1)/q_i             if c_i <= 7/3,
  delta'_i = 4/7                           otherwise.
```

The cap never actually binds: `c_i=7/3` at the first coordinate `q_1=7`,
and `c_i<15/7<7/3` for all later `i`.  The stage weights accordingly are

```
  c'_j (4(2^K-1)/q_j - delta'_j)
     = 4(2^K - 2^{k_j}) / D_j                 if uncapped,
     = 4[7(2^K-1)-q_j] / (3 q_j)              if capped.
```

**Finite upper bound.**  `spcert.interval_U_upper` maintains an integer
upper bound `H(K) >= 2^256 P(K_{j-1}=K)` for the Poisson-binomial
distribution, using exact upward-rounded integer arithmetic at each
convolution and stage sum.  With `N=100000`, `Kmax=80`, it gives

```
   U_N(c') <= 0.7355276990558999351156202...
```

(`spfinal.log`; the independent lower directed DP lies in the same interval).
The part with `K>80` is bounded by the elementary Chernoff/geometric tail
`P_N 2^{-theta Kmax} (28/3) sum_{i<=N}1/q_i` with `theta=3/2` and
`P_N=prod_{i<=N}(1+alpha/q_i)`,
`alpha=(7/3)(2^{3/2}-1)`.  Its certified value is
`2.8652898931726795e-32`.

**Analytic tail.**  For `j>N`, every positive stage term is at most
`c'_j (4/q_j) 2^{K_{j-1}} 1_{K_{j-1}>m_j}`, where
`m_j=floor(log_2(1+delta'_j q_j/4))`.  Using `2^K 1_{K>m} <=
2^{-theta m}2^{(1+theta)K}`, the definition of `m_j`, and the lower bound

```
   delta'_j >= delta_0 = 4/15 - 4/q_N,      gamma = delta_0/4 > 0,
```

one has

```
  sum_{j>N} term_j <= C_0 P_N sum_{j>N} (p_j-4)^{-1-theta} (log(p_j-4))^alpha
```

with `C_0=4(7/3)2^theta gamma^{-theta}`, `theta=3/2`,
`alpha=(7/3)(2^{1+theta}-1)`.  Rosser-Schoenfeld bounds for
`S(x)=sum_{p<=x}1/p` and `pi(x)`, Abel summation, and
`J_k=integral_{u_0}^infinity u^k e^{-theta u}du` give

```
  tail <= C_0 P_N (1.25506/theta) Phi
             exp(alpha/u_0^2 + 7 alpha/P_0 - theta u_0)/u_0,
  P_N=prod_{i<=N}(1+alpha/q_i),  u_0=log P_0,  P_0=p_N,
  Phi=(1+theta)rho' - theta rho
      + [(1+theta)rho'(alpha-1)/theta - alpha rho]/u_0,
  rho=(1-4/P_0)^{-1-theta}, rho'=(1-4/P_0)^{-2-theta}.
```

`sptail.py` evaluates this with rational interval arithmetic and
260-digit directed `log/exp` with a `10^-150` guard.  Its exact upper bound
at `N=100000` is `0.00014673216327248120034645...`.

Adding the finite, truncation, and tail bounds gives

```
  U_n(c') <= 0.7356744312191724163159666... < 1       for every n.
```

By the scalar lemma, no normalized cover exists, hence no 4-admissible
squarefree cover with all primes `>=11` exists.  This proves Theorem A.

**Why 11 is the boundary of this particular argument.**  For primes starting
at 7, the same scalar expression was evaluated in `../p7r4dist`: its
numerical infimum is `0.987008...` at `n=10` and `1.050208...` at `n=11`,
and increases with `n`; this is where the scalar method stops.  This is
`[numerical]` for the global infimum, not used as a proof above.  Our
certificate removes the `p=7` coordinate completely: the remaining
`q=(7,9,13,15,...)` allows `U_n<1` with a large margin.  Thus the scalar
comparison supplies exactly "some prime `<=7`", not "some prime `<=5`".

## 4. What this says about the proposed small-prime theorem

Combining Theorem A with the existing `r*_infty(7)` bracket:

* Any finite 4-admissible squarefree cover must use a prime `<=7`
  (`[proved]`, scalar lemma).
* If a cover avoids all primes `<=5`, its support must therefore contain
  **7**.
* The remaining SPF4 question is exactly: can a 4-admissible squarefree cover
  have least prime 7?  By Section 1 this is exactly `r*_infty(7)=4` versus
  `5`, and by existing finite work any such cover has `n>=11` and must obey
  all already-recorded `n=11` scalar-forcing constraints (all 55 pair
  directions used, etc.).
* No counterexample to SPF4 was found.  The explicit 5-admissible cover at
  `p_1=7,n=5` (`../p7r5n5/`) shows the analogous forcing statement with 7
  in place of 5 is **false at r=5**; hence a hypothetical theorem at r=4
  is genuinely a multiplicity-threshold phenomenon, not a formal consequence
  for all r.

The naive Hough-Nielsen/shearer route does not transfer.  For r=4, the
exact Shearer polynomial of the worst-case direction profile is already
negative at `n=7` (see `../weighted_shearer/REPORT.md`); applying the
distinct-moduli arguments with four parallel classes per direction raises
the event weights from `1/(p-1)` to `4/(p-r)`, far outside the Shearer
region.  Union-bound capacity is already `>1` at a small finite `n`.  The
all-`n` distortion certificate above is doing substantive work; it proves
the cutoff 7 but not the desired cutoff 5.

There is also no simple local-slice descent from the 7-coordinate to a
smaller cover.  For a fixed residue mod 7, the projected slice has
multiplicity `m_T + c_T(y)` (base boxes plus boxes using 7 with that
label), which can be up to 8, not at most 4.  The already-recorded
`blocking_relaxation.py` in `../reduce_n11/` gives an explicit 4-admissible
family on 12 primes in which every mod-7 slice is blocked
(`m_T+c_T(y)>=5` somewhere) but the family is not a cover.  So merely
assuming every slice is non-4-admissible cannot give a contradiction.

## 5. Other attempted routes and their concrete obstructions

1. **Pure union bound / capacity.** For normalized side sizes `q_i`, the
   maximum fraction coverable by 4 boxes per non-singleton direction is

   ```
      4( prod_i(1+1/q_i) - 1 - sum_i 1/q_i ).
   ```

   For `q=(3,7,9,13,15,...)` it crosses 1 already at `n=6`; for the shifted
   `q=(7,9,13,...)` it also crosses 1 and tends to infinity.  Thus capacity
   gives no global prime restriction at any fixed finite prime list.
2. **Shearer / LLL with only direction-intersection data.** The exact full
   Shearer polynomial for the worst-case weights at `p_1=7,n=11` is
   negative (already at `n=7`), and no choice of activity/weights can
   improve it; see `../weighted_shearer/REPORT.md`.  This rules out a large
   family of purely dependency-graph proofs.  It does not rule out
   distortion or arithmetic-structure proofs.
3. **Hough-Nielsen style induction, or BBMST distinct-squarefree method.**
   Both use the one-class-per-modulus fact (`1` parallel class) to bound
   the contribution of a direction, or lower-bound the uncovered density via
   hyperplane covers.  Replacing one class by four parallel classes makes
   the corresponding quantities four times larger and destroys the
   positivity/Shearer inequalities at small primes.  No transfer to r=4
   was found.  (The Hough-Nielsen theorem is only stated for distinct
   moduli [external, arXiv:1703.02133]; BBMST no-distinct-squarefree is also
   a multiplicity-one theorem [external, arXiv:1901.11465].)
4. **Shifted scalar distortion (successful for cutoff 11).** This is
   Section 3.  It gives a wholly rigorous new forcing result at prime
   bound 7, and explains the precise wall at prime 7.
5. **Covers using a known smaller-r cover.** The verified `p1=5` 3-cover
   uses the prime 5, so is outside a hypothetical counterexample to SPF4;
   the verified p1=7 5-cover uses multiplicity 5.  Slices only increase
   local multiplicity, as above.  No construction or obstruction beyond
   the recorded `n<=10` nonexistence and `n>=11` lower conditions resulted.

## 6. Files and reproduction

All paths relative to `.oma/scratch/n7-r1/smallprime_force/`.

* `REPORT.md` — this note.
* `spcert.py` — exact-integer finite DP for the shifted schedule
  `N=100000,Kmax=80`; `python3 spcert.py 100000 80`.
* `sptail.py` — rational/260-digit interval analytic tail; `python3 sptail.py 100000`.
* `spfinal.py` — combines the two and compares the exact `Fraction` upper
  bound with 1; writes `spfinal.log`.
* `spfinal.log` — full exact rational values and the printed comparison
  `total < 1 = True`, total `0.7356744312191724163159666...`.
* `spcert_100000_80.log` — finite component and truncation bound.
* `check_schedule.py`, `check_schedule.log` — checks the schedule
  admissibility for all 100000 primes and compares exact prefix values with
  the directed interval DP; ends `ALL SCHEDULE/INTERVAL CHECKS PASS`.
* `shift_probe.py`, `shift_probe.log`, `shift_tail_probe.log` — floating
  exploratory probe for shifted starts; numerical only, not used in the
  proof.  It shows the start-7 scalar value grows past 2 while start-11
  stays around 0.7355.

Reproduce the certificate:

```
cd .oma/scratch/n7-r1/smallprime_force
python3 spfinal.py       # exact Fraction total_upper < 1, prints True
python3 check_schedule.py
```

## 7. Status summary

```
[proved, from scalar lemma]  no 4-admissible squarefree cover with all primes >= 11.
[proved, consequence]        every 4-admissible squarefree cover uses a prime <= 7.
[proved, equivalence]        SPF4 <=> no 4-admissible cover on the initial sequence p1=7
                              <=> r*_infty(7)=5 (given 4<=r*_infty(7)<=5).
[verified, exact]            scalar certificate total 0.735674431219... < 1 at N=100000.
[external]                   Hough-Nielsen distinct-moduli theorem; BBMST squarefree
                              distinct theorem; Dai-Li-Li-Yi scalar comparison.
[open]                        SPF4 itself, equivalently r*_infty(7)=5; a cover with
                              least prime exactly 7 remains the only possible
                              counterexample to the proposed theorem.
```

No top-level report or commit was touched.
