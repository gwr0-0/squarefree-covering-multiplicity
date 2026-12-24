# Retractions, invalid arguments, and dead ends

This file exists to prevent a fresh session from trusting superseded claims that still appear in old reports. Unless a new proof repairs the exact issue, do not cite these as evidence.

## 1. State-dependent scalar DP: invalid

An earlier DP allowed \(c_j\) to depend on \(K\) or on the current state. It produced a value below 1 at \(n=11\), but the known verified \(p_1=5,n=8\) 3-admissible cover gives a counterexample to that purported implication: an exact DP evaluation gives about \(0.999676<1\) even though a cover exists. Four coordinates were permuted in that test; static scalar comparison does not justify state-dependent coefficients. Use only a fixed coordinate schedule \(c_i\) (or another proved theorem).

## 2. Reordering/allocation bounds: invalid

Several earlier "forced distribution" bounds were computed by rearranging \(q_i,c_i\) bounds as though the allocations could be permuted independently. The bound is attached to a coordinate; reordering changes the problem. Claims such as all 55 pairs being forced, or aggregate lower bounds from those tables, were withdrawn. The explicit examples \((3,4,4)\) through \((4,4,4)\) also show why early triple allocations cannot be forced.

## 3. Early Shearer calculations: retracted

Old Shearer recursion values (including Q9/Q10 positive and Q11 slightly negative) omitted the unused-coordinate option. The correct symmetric calculation at \(n=11\) is negative and already fails at \(n=7\); earlier positive claims and downstream "bounds" are void.

## 4. Weighted/asymmetric Shearer, LLL, and low-order inequalities: no result

Weighted Shearer/LLL variants tested did not give a solution; uniform dependency in the standard variable model fails for the relevant range. Raw Bonferroni, antichain/Hall/private-point counts, low-order moments, entropy and total-variation bounds were numerically vacuous. These are dead ends, not proofs of nonexistence.

## 5. Uniform-density forcing: invalid

The distortion measure is not the uniform counting measure. An explicit singleton-direction configuration covers \(4/15\) of the uniform box while the distortion quantity is 0. Therefore any inference that a positive uniform density forces distortion coverage is false. Any bound for \(n\le24\) derived only from uniform-density forcing is withdrawn.

## 6. Other scalar variants: no all-n obstruction shown

Permuted schedules, hybrid singleton-removal variants, full-box non-normalized variants, KKL moment criteria and global second-moment estimates tested so far gave values above 1 at the critical range. These are `[numerical]` or `[searched]` negative results, not proofs that no such method can work.

## 7. Initial shifted \(r=4,p\ge11\) certificate: repaired

The first submitted certificate for no 4-cover with all primes at least 11 had:

- a wrong Chernoff exponent \(\alpha\): it used (7/3)(2^{3/2}-1) instead of (7/3)(2^{1+3/2}-1)= (28√2-7)/3;
- an invalid use of an upper bound on \(\pi(P_0)\) inside a negative Abel boundary term;
- a needlessly loose product bound \(P_N\).

With only the exponent repaired, the claimed total exceeds 10. The correct replacement uses the repaired exponent, drops the negative boundary term, and uses the exact schedule product. The repaired total is \(0.7770965548\ldots<1\). Cite only `artifacts/smallprime_audit/AUDIT.md` and `corrected_certificate.py`.

## 8. Saturation MILP encoding bug: initial claims retracted

An initial saturation encoding duplicated each \(b[D]\) coefficient once per prime \(p\in D\), effectively giving \(4|D|b[D]\) instead of the intended coefficient. Initial n=12–14 infeasibility claims made with that model were retracted and the models rebuilt. Only the later rebuilt runs summarized in `STATUS.md` are current, and they remain `[computer-assisted]`.

## 9. SAT/CEGIS false positives: corrected

An earlier SAT/CEGIS search used an exactly-one encoding incorrectly and produced false positive covers. The correctly pairwise-encoded version is the only one usable. Never trust a claimed cover without independent exact enumeration of all points.

## 10. Old prime-staircase envelope: superseded

The initial `artifacts/prime_staircase` certificate has an older, weaker envelope and contains a numerical-search mislabelling at the \(r=9,p=23\) row. The improved `artifacts/staircase_more` certificate gives the current bounds, for example 10 (not 9) at \(p\ge23\) and 11 at \(p\ge29\). Keep the old JSON only because the independent audit script reads it; never cite its envelope.

## 11. Numerical optimizer values are not lower bounds

The statement \(m_{11}\approx1.050208535>1\) is the best value found by multistart optimization and snapping. It is `[numerical]`; it is not a proof that every schedule has \(U_{11}>1\). The exact value at one schedule is verifiable but does not certify optimality.

## 12. Adjacent covering-system results do not apply automatically

HSW-style bounded-multiplicity covering systems with prime powers or different prime sets are not this squarefree model. For example, results using modulus set \(\{3,5\}\) or odd covering with \(t_7\le4\) do not yield covers or obstructions here. Do not import them without checking every modulus and assumption.

## 13. Generalization traps

- A cover of \(B_n\) for one prime set is not automatically a cover for a different set of primes; relabelling/slicing needs an explicit argument.
- A forgoing tree excluded by MILP is only a restricted subclass. General covers can cross and the verified \(p_1=5,n=8\) cover does contain crossing boxes.
- A small numeric value of \(U_n(c)\) at one coordinate vector is not an infimum and not an all-\(n\) tail proof.
- A finite enumeration without a tail certificate cannot prove an all-\(n\) statement.
