# Squarefree coverings and independent transversals

[中文研究索引](research/INDEX.md) · [Results and proofs](STATUS.md) · [Open problems](OPEN_PROBLEMS.md) · [Verification](VERIFICATION.md) · [Corrections](RETRACTIONS.md)

How much repetition is needed to cover a product of residue spaces? How many choices survive if each pair of coordinates rules out only a small fraction of possibilities? This repository collects proofs, explicit constructions and reproducible checks for three related questions.

| Question | Current result | Read first |
|---|---|---|
| Squarefree box covers | $r^*_\infty(5)=3$. At $p=7$ the answer is 4 or 5. Dimension 13 is the first open case for a 4-cover. | [Claim register](STATUS.md#s1) · [Dimension 12 proof](artifacts/slice_n12/PROOF.md) |
| Independent transversals | Exact minimum exponential rate and stability under pairwise density bounds for fixed $0<c\le 1/4$. | [Revision 4 PDF](research/strong_blockers_revision4/output/pdf/transversals.pdf) · [Source and checks](research/strong_blockers_revision4/README.md) |
| Coverings with large prime factors | Three models share the leading saving and bounds on its next term. | [Asymptotic bounds](research/theorem_d_revision1/output/pdf/rough_coverings.pdf) · [Strict improvement](research/second_order_revision1/output/pdf/two_sided.pdf) |

**Scope.** The project began as an attempt at the official Erdős–Selfridge / Erdős #7 odd-covering problem; the results here concern the distinct squarefree repeated-modulus problem and do not settle the official one.

## Squarefree box covers

Take the consecutive primes starting at $p_1=p$ and form

$$
B_n(p)=\prod_{i=1}^n \mathbf Z/p_i\mathbf Z.
$$

A box fixes one residue on each coordinate in a nonempty set $S$, its **direction**, and leaves all other coordinates free. An $r$-admissible family uses at most $r$ boxes per direction. Boxes may overlap. Write $r_p^*(n)$ for the least such $r$ that permits a cover. Every cover lifts to higher dimensions, so the integer sequence decreases weakly to $r^*_\infty(p)$.

| Starting prime | What is known | Evidence |
|---|---|---|
| 5 | $r_5^*(n)=3$ for $n\ge8$. The explicit cover has 765 boxes and covers all 1,078,282,205 points. | [Lower bound](STATUS.md#s1) · [Witness and enumeration](STATUS.md#s2) |
| 7 | $r_7^*(n)=5$ for $5\le n\le12$ and $4\le r^*_\infty(7)\le5$. The finite target $P(12,4)$ is excluded; conditionally, all 495 four-coordinate slab targets and 149/220 three-coordinate slab targets are excluded. | [Adaptive tests on prefix I](STATUS.md#s6i) · [Four classes modulo 77 and two seven-pattern cases](STATUS.md#s6h) · [Eleven forced primes and 27 of 28 classes at dimension 13](STATUS.md#s6g) · [Dimension 13 method boundary](STATUS.md#s6f) · [All-dimension lower bound](STATUS.md#s4) · [5-cover](STATUS.md#s5) · [Obstruction through 12](STATUS.md#s6d) · [Recent structural bounds](research/p7_recent_structural/REPORT.md) · [Finite $P(12,4)$ exclusion](STATUS.md#s12) · [Repair of the all-fifteen census](research/rstar7_p12_exclusion_repair/REPORT.md) · [Conditional all-slab thresholds](research/p7_allslab_threshold/README.md) · [Further structural bounds](research/p7_structural_round2/REPORT.md) · [Isolated-hole and roof bounds](research/p7_structural_round3/REPORT.md) |
| 11 and above | $5\le r^*_\infty(11)\le7$ and $r_{11}^*(9)=r_{11}^*(10)=7$. The first open dimension for a 6-cover is 11. For $5\le n\le8$ the value is 7 or 8. The inherited $r=5$ baseline gives $r_{11}^*(n)\ge6$ through $n=36$. The lower bound 5 holds for all $p\ge11$ and reaches 46 for $p\ge167$. | [Status and scope](STATUS.md#s7) · [Nine-dimensional 7-cover](artifacts/p11r7n9/FINDINGS.md) · [Lower bounds at 9 and 10](research/rstar11_r6_boundary/PROOF.md) · [Comparison limit](research/rstar11_r6_boundary/LIMIT.md) · [Corrected finite sweep](research/rstar11_six_tuple/REPORT.md) · [Joint closure at n=33](research/rstar11_n33_joint/REPORT.md) · [Joint closure at n=34](research/rstar11_n34_joint/REPORT.md) · [n=36 closure](research/rstar11_n35_n36/REPORT.md) · [Prime staircase](STATUS.md#s8) |
| 13 | $6\le r^*_\infty(13)\le10$; the finite value $r_{13}^*(3)=11$ is also proved. | [Finite upper bounds](STATUS.md#s16) · [Staircase lower bound](STATUS.md#s8) |
| 17 | $7\le r^*_\infty(17)\le13$; the finite value $r_{17}^*(3)=13$ is also proved. | [Finite upper bounds](STATUS.md#s16) · [Staircase lower bound](STATUS.md#s8) |

The all-dimension lower bounds above use the [scalar comparison theorem (SCAL)](STATUS.md#standing-external-input), now proved in Lean 4.37.1. The finite slice proof retains shared box positions across slices. A single 4-cover at any $n\ge13$ would settle the [main open question](OPEN_PROBLEMS.md) at 4. Proving 5 requires excluding arbitrary overlapping covers in all remaining dimensions. The finite target $P(12,4)$ is now completely excluded ([S12](STATUS.md#s12)), with the 2026-12-29 strict all-fifteen allocation repair archived in [research/rstar7_p12_exclusion_repair](research/rstar7_p12_exclusion_repair/REPORT.md). The conditional [S15](STATUS.md#s15) extension in [research/p7_allslab_threshold](research/p7_allslab_threshold/README.md) excludes all four-coordinate slab targets and 149 of 220 three-coordinate targets; its independent audit is archived there. Neither result determines the value at $p=7$. [Solver exclusions through 15](STATUS.md#s9) apply only to forgoing trees. At \(n=16\), 15 of the 16 root ranks have been excluded in that subclass; root rank 2 remains open.

**SCAL audit and Lean formalization (2026-12-29).** The independent [SCAL
review](research/scal_review/REPORT.md) verdict is ACCEPT WITH CORRECTIONS:
the $r$-version is a derived consequence of Dai–Li–Li–Yi
arXiv:2611.15110v1 §2 (Lemma 2.1, Lemma 2.5, Theorem 2.6), not a verbatim
theorem of that paper. The normalized free-box and full-box SCAL
inequalities, the §1.1 free-box normalization/recovery in both directions,
the existence equivalence, and the direct `scal_of_cover` corollary for
arbitrary $r$-admissible $B_n(p)$ covers are machine-checked in Lean
4.37.1 / Mathlib v4.37.1 in
[research/scal_formal](research/scal_formal/README.md), with only the
standard axioms `propext`, `Classical.choice`, `Quot.sound`. The
[evidence-status audit](research/scal_review/EVIDENCE_STATUS_AUDIT.md)
therefore withdraws the former "conditional on SCAL" qualification for
S1, S3, S4, S6, S7 and S8; the `[proved]` labels remain. The Lean theorem
is stated for arbitrary finite coordinate sizes. The consecutive-prime
indexing, the definitions of $r_p^*(n)$ and $r^*_\infty(p)$, cover-lifting
monotonicity, and limit convergence are also formalized (2027-01-02). The
downstream exact rational computations and analytic-tail certificates, and
the derivation of specific numerical bounds from `U<1`, are not formalized
in Lean and keep their individual evidence descriptions; this is not a
claim that the full numerical theorems are machine-checked.

## Independent transversals

**[Minimum counts and stability for independent transversals under pairwise density bounds](research/strong_blockers_revision4/output/pdf/transversals.pdf)** · [LaTeX](research/strong_blockers_revision4/transversals.tex) · [Review and corrections](research/strong_blockers_revision3_referee/README.md) · [Revision notes](research/strong_blockers_revision4/RESPONSE.md)

Choose one value independently from each of $n$ finite probability spaces. On each pair of parts, the forbidden pairs have product probability at most $c/n$. Let $Z$ be the probability of avoiding every conflict. For fixed $0<c\le1/4$ the paper proves

$$
\lim_{n\to\infty}\inf Z^{1/n}=h(c)=\frac{1+\sqrt{1-2c}}{2},
$$

where the infimum ranges over all admissible systems of size $n$. For example, at $c=1/4$ and with $q$ equally likely choices per part, the guarantee is at least $(q(2+\sqrt2)/4)^n\exp(-o(n))$ independent transversals.

The paper characterizes sequences attaining this rate by their distance to balanced label systems. The result up to $c=1/2$ permits omitting $o(n)$ whole parts. Full existence at that endpoint remains open. See [theorem ranges and the separate recovery estimate](STATUS.md#transversal-counts).

Revision 4 incorporates the independent AI-assisted review of Revision 3. Revision 4 has not received a separate review. The manuscripts have not undergone human journal peer review.

## Coverings with large prime factors

Let $R(p)$ be the smallest possible cap on repetitions of each modulus in a covering by congruences with moduli greater than one and all prime factors at least $p$. Consider unrestricted moduli, squarefree moduli, or just primes in $[p,2p]$ and products of two distinct such primes. For each model set $D_R=(p-R(p))/(p/\log p)-\log\log p$. The [first paper](research/theorem_d_revision1/README.md) and [follow-up](research/second_order_revision1/README.md) give

$$
\gamma-1\le\liminf D_R\le\limsup D_R\le\gamma-0.003.
$$

Existence and equality of these limits remain open. These asymptotic estimates do not determine the fixed-prime value at 7.

## Reproduce the checks

Run from the repository root with Python 3.11 or newer and assertions enabled. The research programs use the standard library.

```sh
python3 -B research/strong_blockers_revision4/verify.py
python3 -B scripts/verify_research.py --counts
python3 -B scripts/verify_research.py --all
```

The first command checks the paper alone. The second adds the third-draft review programs and [supplementary tests](research/strong_blockers_revision3_followup/FOLLOWUP.md). The third replays the registered research archive. Finite checks do not establish the asymptotic proofs.

The squarefree checkpoint also needs NumPy. Allow about 2.2 GB of peak memory for the full enumeration on the original test machine.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 scripts/verify_core.py
```

Expect `CHECKPOINT VERIFICATION: PASS`. The [verification record](VERIFICATION.md) lists the tests and the heavy analytic-tail computations omitted from the routine replay.

The normalized SCAL inequalities and the free-box normalization/recovery
have a separate Lean check (not part of `verify_core.py`). With Lean 4.37.1
and Mathlib v4.37.1:

```sh
cd research/scal_formal
lake build SCAL
```

See [research/scal_formal/README.md](research/scal_formal/README.md) and
[CHECK.txt](research/scal_formal/CHECK.txt).

## Evidence and archive

| Label | Meaning |
|---|---|
| `[proved]` | Written proof, with any external assumptions stated |
| `[verified]` | Reproducible exact finite calculation |
| `[computer-assisted]` | Solver status or computation without independent verification |
| `[searched]` | Heuristic search or literature search within the reported scope |
| `[numerical]` | Floating-point evidence |
| `[open]` | Unsettled question |

[Artifacts](artifacts/) contain witnesses and certificates. [Historical reports](docs/originals/) retain their original claims. Use [STATUS.md](STATUS.md) and [RETRACTIONS.md](RETRACTIONS.md) for the current interpretation. [The research index](research/INDEX.md) separates manuscripts, reviews and earlier drafts. [MANIFEST.sha256](MANIFEST.sha256) records file integrity.

[New session](START_HERE.md) · [Environment](ENVIRONMENT.md) · [Transfer and archive scope](TRANSFER.md)

No license has been selected.
