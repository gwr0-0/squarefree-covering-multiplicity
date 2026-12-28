# Round 6: A-hole concentration targets and why the relaxed route still needs a P12-level A

*Independent scratch work continuing `.work/p7_relaxed_p12/` (round 5).
All new round-6 files are under `.work/p7_relaxed_p12/round6/`. No
Git-tracked file was modified. This is the squarefree box-cover checkpoint,
not the official Erdős–Selfridge / Erdős #7 problem.*

## 0. Bottom line

**No new A passing the fibre-union necessary condition was found; no Q13
4-cover was constructed.** P(12,4) and \(r^*_\infty(7)\) remain `[open]`.

The round-5 exact obstruction for all 11 round-4 A candidates is unchanged.
Round 6 asks what kind of hole set \(H\subseteq Q_{12}\) could make
`A + containing-13 B` viable. The exact fibre-union criterion gives a sharp
answer at the level of structured targets:

* For \(H\) a product set \(H=\prod_i[s_i]\) and asymptotically large finite
  samples, the fibre-union ratio is
  \[
    \frac{U}{49|H|}
      =\frac4{49}\left(\prod_{i=1}^{12}\left(1+\frac1{s_i}\right)-1\right).
  \]
  Hence one needs \(\prod_i(1+1/s_i)\ge 53/4=13.25\).
* A dynamic program (log-gain grid \(5\cdot10^{-4}\)) over the twelve
  coordinate sizes found the best product target
  \[
     s=(1,1,1,4,15,19,25,27,33,37,39,43),
  \]
  of exact volume
  \[
     |H|/|Q_{12}|=\frac{4}{2457}=0.001628\ldots,
  \]
  exact factor \(\prod(1+1/s_i)=15597568/1159839=13.448\ldots\), and
  asymptotic fibre-union ratio
  \[
     (4/49)\bigl(15597568/1159839-1\bigr)=1.016167\ldots .
  \]
  This is only a numerical DP maximum on the stated grid, not a proved
  optimum over all hole sets, but it is the best product target found.
* Thus even the best product-shaped hole set that passes the necessary
  condition has volume below \(0.163\%\) of \(Q_{12}\). A would have to cover
  at least \(99.837\%\) of \(Q_{12}\).
* The best round-4 A candidate `opt2M_p6` has only about \(7.177\%\) holes
  on a fresh uniform Q12 sample (21,532/300,000); its fibre-union ratio on
  the 2,000-hole screen is 0.431. The gap to a B-compatible structured target
  is therefore enormous. No new A search was able to close it; indeed the
  product-target analysis shows that doing so is essentially the P12
  problem.

## 1. Exact criteria and structured targets

For a finite A-hole set \(F\), round 5 proved the exact necessary condition
\[
 U(F)=\sum_{\varnothing\ne T\subseteq[12]}4\max_p
        |\{x\in F:x_T=p\}|
 \ \ge\ 49|F|.
\tag{1}
\]
The left side is the maximum number of points of \(F\times[49]\) coverable
by B boxes of all known containing-13 directions; hence (1) is exact.

For product hole sets \(H=\prod_i[s_i]\), sampling uniformly from \(H\) and
letting the finite sample grow gives
\[
 \frac{U(F)}{49|F|}
 \longrightarrow \frac4{49}\left(\prod_i(1+1/s_i)-1\right).
\tag{2}
\]
In particular:

| hole set \(H\) | exact volume \(|H|/|Q_{12}|\) | asymptotic \(U/(49|H|)\) | F=2000 sample ratio |
|---|---:|---:|---:|
| first 2 coordinates fixed | \(1/21=0.04762\) | \(0.44381\) | 0.77698 |
| first 3 coordinates fixed | \(1/189=0.00529\) | \(0.86416\) | 1.24767 |
| first 4 coordinates fixed | \(1/2457=0.000407\) | \(1.67485\) | 2.11853 |
| product best, \(s=(1,1,1,4,15,\ldots,43)\) | \(4/2457=0.001628\) | \(1.01617\) | — |

The third column is exact (rational product). The fourth is finite-sample
evidence; it can be **higher** than the asymptotic value (compare the
second and third rows). In particular the fact that the fixed-3-coordinate
target has sample ratio 1.24 does **not** mean it is asymptotically viable:
its exact asymptotic ratio is 0.86416. A finite-sample pass at F=2,000 is
not a proof of a viable target, while a finite-sample failure is a genuine
obstruction for that finite subset.

A separate elementary bound applies to every hole set, product or not.
If \(H\) has density \(h=|H|/|Q_{12}|\), then for each \(T\),
\(\max_p P_H(x_T=p)\le\min(1,1/(h q_T))\), hence
\[
 \frac{U(H)}{49|H|}\le
 \frac4{49}\sum_{\varnothing\ne T\subseteq[12]}
   \min\left(1,\frac1{h\,q_T}\right).
\]
Numerically the right side is below 1 for \(h\ge0.093488\ldots\). Therefore
any A that can be completed by B must have hole density below about 9.35%.
The round-4 candidates (about 7--9% holes) are below this threshold, so their
failure is genuinely a shape/pattern obstruction, not a density obstruction.

We also tested non-product unions of slabs at F=2,000 (all inequivalent
candidate shapes tried):

| hole set | exact volume | F=2000 \(U/(49|F|)\) | obstruction |
|---|---:|---:|---|
| \(x_1=x_2=0\) or \(x_1=x_3=0\) | \(5/63=0.07937\) | 0.75143 | yes |
| \(x_1=x_2=0\) or \(x_3=x_4=0\) | \(137/2457=0.05576\) | 0.78902 | yes |
| \(x_1=0\) and one of \(x_2,x_3,x_4=0\) | \(9/91=0.09890\) | 0.73282 | yes |
| product optimum above | \(4/2457=0.001628\) | (asymptotic 1.01617) | not at F→∞ |

Thus among the structured non-product targets we tried, all of size 5--10%
failed the fibre bound already on finite samples; the only targets that pass
the asymptotic bound are extremely small (below 0.2%).

## 2. Best A status

No new A was produced in round 6. The best candidate remains the round-4
`opt2M_p6` family (781 directions, 3,124 boxes). On an independent uniform
Q12 sample of 300,000 points (seed 20261260), it has 21,532 holes, i.e.
\[
  7.1773\%\quad\text{holes on }Q_{12}.
\]
This is a numerical sample estimate, not an exact count; the round-4 report
gave 21,465/300,000=7.155% holes on target points. The exact fibre-union
ratios for the 11 round-4 A candidates at F=2,000 are all below 0.444 (round
5); the best value is `cegis_fib` at 0.4438, while `opt2M_p6` gives 0.4310.
No B CEGIS was rerun this round because there was no new A passing (1);
running B for the old candidates is already excluded by round 5.

## 3. Files

Round-6 files under `.work/p7_relaxed_p12/round6/`:

* `shape_search.py` — product-target DP and structured slab-union sampling;
* `shape_search.json` — all product and slab results, the exact
  by-\(T\)-arity upper bounds, and the saved 2,000-point fibre samples;
* `verify_shape.py` — independent recheck: reconstructs the exact product
  volume/factor, verifies every saved fibre lies in its target hole set and
  recomputes every U value; PASS;
* `bestA_hole_density.json` — the fresh 300,000-point Q12 hole count for
  `opt2M_p6`;
* `REPORT.md` — this report.

## 4. Evidence labels and next step

* `[proved]`: the fibre-union criterion (1) (round 5) and the asymptotic
  product formula (2); exact volume/factor identities in the tables.
* `[verified]`: exact rational volumes/factors of the displayed product and
  slab targets; exact U values from the round-5 screen for the 11 candidates.
* `[numerical]`/`[searched]`: the product DP (grid \(5\cdot10^{-4}\)), the
  fresh 300,000-point hole-density estimate, and the F=2,000 slab-union
  samples. The DP is not a proved global optimum over all product sizes or
  over all hole sets.
* `[open]`: P(12,4); a new A passing (1); any Q13 4-cover;
  \(r^*_\infty(7)\in\{4,5\}\).

The concrete next step is a P12-level A search with holes restricted to a
B-compatible structured set of volume at most about \(0.16\%\), or a proof
that no such A exists. The relaxed route does not appear to avoid the
original P(12,4) difficulty.
