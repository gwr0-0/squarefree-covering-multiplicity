# SCAL proof-obligation dependency graph

Updated 2026-12-29; extremal definitions added 2027-01-02 after the independent review
[../scal_review/REPORT.md](../scal_review/REPORT.md) (ACCEPT WITH CORRECTIONS)
and the subsequent Lean formalization of its §1.1 free-box normalization.
This is a mathematical/formalization dependency map, not a verified proof DAG.
"Reviewed" means the review supplies a written mathematical derivation;
"Lean" describes what is machine-checked in this directory.

## Nodes

| ID | Obligation | Where now supplied | Lean status |
|---|---|---|---|
| **G0** | `scal_statement`: normalized r-admissible cover ⇒ `1 ≤ U q r c` for all `1≤c≤q` | review §1, §3; repository SCAL | **formally proved (`scal_statement_proof`), no `sorry`** |
| **G0F** | `scal_full_statement`: full-box version (singleton directions allowed) | review §1.2, coefficient \(r2^{K_{j-1}}/p_j\) | **formally proved (`scal_full_statement_proof`), no `sorry`** |
| G1 | Free-box normalization/equivalence between `B_n(p)` covers and singleton-free covers of \(\prod_i\mathrm{Fin}(p_i-r)\) | review §1.1; Lean file `ScalFormal/Normalization.lean` | **formally proved (`normalization_free_cover`, `recovery_full_cover`, `exists_full_cover_iff_exists_free_cover`), no `sorry`; combined corollary `scal_of_cover`** |
| G2 | From a normalized cover to \(1\le U\) | review §3.2–3.3; synthesis of G2a–G2d | **formalized for SCAL by a self-contained finite comparison** |
| G2a | Distortion setup, conditional density bounds | Dai–Li–Li–Yi §2.1 (Lemma 2.1 and around; paper pp.4–5) | **formalized: `dist`, `dist_cond_le`, `dist_stage_mass`** |
| G2b | Scalar convex comparison via nested indicators / Lorentz–Tchen rearrangement | Dai–Li–Li–Yi Lemma 2.5 (p.6) | **specialized chord/first-moment comparison `convex_step_indexed`; general Lemma 2.5 not formalized** |
| G2c | Independent-exponent comparison \(\mathbb E_\mu\Phi(\sum_j b_j\mathbf1_{C_j})\le \mathbb E\Phi(\sum_j b_j\mathbf1_{\{m_j\mid R\}})\) | Dai–Li–Li–Yi Theorem 2.6 (pp.7–8) | **formalized for SCAL (`comparison_stage`); not the paper's general theorem** |
| G2d | r-adaptation: direction multiplicity ≤\(r\), no singleton directions → coefficient \(r(2^{K_{j-1}}-1)/q_j\) and the \(-1\) | **review §3.3** (counting rewrite of Theorem 2.6); no verbatim numbered theorem in the paper | **formalized: `stage_count_le`, `stage_reference_le`, `stage_contribution_bound`; full-box analogues** |
| G2e | Joint directional-convexity comparison | Dai–Li–Li–Yi §3; **not needed for SCAL** according to review §2.2 | not needed (out of this target) |
| G2f | Extend distortion algebra from the paper's illustrative \(c\le2\) to all \(1\le c\le q\) | review §3.2 | **formalized: all `1≤c≤q` via `delta_*`, `stepWeight_*`, `fiber_stage_sum`** |
| G3 | Choose a specific admissible \(c\) and rigorously bound \(U_n(c)<1\) | repository certificates | not formalized in Lean |
| G4 | Instantiate SCAL for specific \((p,r,n)\), combine with G3, lift to \(r^*_\infty\) | repository STATUS claims; `ScalFormal/Extremal.lean` | **partially formalized (2027-01-02)**: the consecutive-prime indexing, definitions of \(r_p^*(n)\) and \(r^*_\infty(p)\), cover-lifting monotonicity, and limit convergence are in Lean; the concrete numerical instantiation and the derivation of bounds from \(U_n<1\) remain **not formalized** |

## Edges

```text
G0 scal_statement (formally proved, no sorry)
 `- G2 normalized cover => 1 ≤ U                  [formalized for SCAL; see PROOF_NOTES]
    |- G2a distortion setup                       [formalized]
    |- G2b scalar convex order                    [specialized chord/first-moment comparison]
    |- G2c independent-exponent comparison        [formalized for SCAL by comparison_stage]
    |- G2d r-admissible adaptation                [formalized by stage counting]
    `- G2f c up to q                              [formalized]

G0F scal_full_statement (formally proved, no sorry)
 `- same route with directions nonempty and coefficient r·2^K/p_j  [formalized]

G1 free-box normalization/recovery                [formally proved in Normalization.lean, no sorry]
 `- normalization_free_cover
 `- recovery_full_cover
 `- exists_full_cover_iff_exists_free_cover
 `- combined with G0: scal_of_cover               [formally proved: arbitrary B_n(p) cover => 1≤U]

G0/G0F + G1 + G3 + G4  ──> selected STATUS conclusions marked "using SCAL"
```

G2e (the joint comparison from the paper's §3) is **not** a node on the SCAL
path after review; the review states that the scalar statement follows from
the §2 machinery.

The paper's headline quantitative results (45 | Q, least modulus ≤ 14000,
squarefree least modulus ≤ 7) are not nodes here: they are not needed merely
to prove SCAL and should not be formalized as part of this target.

## What the review changed

Before review, G2d was the primary missing mathematical link: no numbered
theorem in arXiv:2611.15110 states the repeated-direction/free-box version.
The review now:

1. gives a step-by-step derivation of G2d from Lemma 2.5 and Theorem 2.6
   (review §3.1–3.3);
2. proves G1 and the exact \(q_i=p_i-r\) normalization (review §1.1);
3. extends the distortion step from the paper's \(c\le2\) display to all
   \(1\le c\le q\) (review §3.2);
4. identifies the full-box SCAL-full version needed for S1 (review §1.2);
5. says G2e is not needed for SCAL and that overlaps/repeated directions do
   not introduce a hidden assumption.

The formalization now closes G1, G0, G0F and the specialized G2 route for
both the free-box and full-box normalized statements.  In particular,
`normalization_free_cover` and `recovery_full_cover` formalize the two
directions of review §1.1, and `scal_of_cover` combines normalization with
G0 to obtain the scalar inequality directly from an arbitrary
`AdmissibleFull` cover of \(B_n(p)\).  The downstream rational certificates
G3 and the numerical part of G4 remain outside Lean.  The definitions and
elementary theory needed to state G4 are in
`ScalFormal/Extremal.lean` (2027-01-02): consecutive primes, `rStar`,
`rStarInfty`, lifting monotonicity, and convergence.  The 2026-12-29
[evidence-status audit](../scal_review/EVIDENCE_STATUS_AUDIT.md) accordingly
withdraws the former conditional-on-SCAL qualification for S1, S3, S4, S6,
S7 and S8; their `[proved]` labels remain.  The machine-checked statements
do not include the downstream arithmetic or the derivation of concrete
numerical bounds from \(U_n<1\); the limit itself is now defined and its
existence is proved.

## Pinning

- Repository baseline: formalization commits `fad5d1b` and `da102db`
  (2026-12-29), on top of `a44225b`.
- External comparison paper: arXiv:2611.15110v1 (2026-11-11).
- Review: `research/scal_review/REPORT.md` (2026-12-29), ACCEPT WITH CORRECTIONS.
- Lean: 4.37.1 / Mathlib v4.37.1, as pinned in `lean-toolchain` and
  `lake-manifest.json`.
