# SCAL proof-obligation dependency graph

Updated 2026-12-29 after the independent review
[../scal_review/REPORT.md](../scal_review/REPORT.md) (ACCEPT WITH CORRECTIONS).
This is a mathematical/formalization dependency map, not a verified proof DAG.
"Reviewed" means the review supplies a written mathematical derivation;
"Lean" describes what is machine-checked in this directory.

## Nodes

| ID | Obligation | Where now supplied | Lean status |
|---|---|---|---|
| **G0** | `scal_statement`: normalized r-admissible cover ⇒ `1 ≤ U q r c` for all `1≤c≤q` | review §1, §3; repository SCAL | **formally proved (`scal_statement_proof`), no `sorry`** |
| **G0F** | `scal_full_statement`: full-box version (singleton directions allowed) | review §1.2, coefficient \(r2^{K_{j-1}}/p_j\) | **formally proved (`scal_full_statement_proof`), no `sorry`** |
| G1 | Free-box normalization/equivalence between `B_n(p)` covers and singleton-free covers of \(\prod_i\mathrm{Fin}(p_i-r)\) | review §1.1 | **not formalized in Lean** |
| G2 | From a normalized cover to \(1\le U\) | review §3.2–3.3; synthesis of G2a–G2d | **formalized for SCAL by a self-contained finite comparison** |
| G2a | Distortion setup, conditional density bounds | Dai–Li–Li–Yi §2.1 (Lemma 2.1 and around; paper pp.4–5) | **formalized: `dist`, `dist_cond_le`, `dist_stage_mass`** |
| G2b | Scalar convex comparison via nested indicators / Lorentz–Tchen rearrangement | Dai–Li–Li–Yi Lemma 2.5 (p.6) | **specialized chord/first-moment comparison `convex_step_indexed`; general Lemma 2.5 not formalized** |
| G2c | Independent-exponent comparison \(\mathbb E_\mu\Phi(\sum_j b_j\mathbf1_{C_j})\le \mathbb E\Phi(\sum_j b_j\mathbf1_{\{m_j\mid R\}})\) | Dai–Li–Li–Yi Theorem 2.6 (pp.7–8) | **formalized for SCAL (`comparison_stage`); not the paper's general theorem** |
| G2d | r-adaptation: direction multiplicity ≤\(r\), no singleton directions → coefficient \(r(2^{K_{j-1}}-1)/q_j\) and the \(-1\) | **review §3.3** (counting rewrite of Theorem 2.6); no verbatim numbered theorem in the paper | **formalized: `stage_count_le`, `stage_reference_le`, `stage_contribution_bound`; full-box analogues** |
| G2e | Joint directional-convexity comparison | Dai–Li–Li–Yi §3; **not needed for SCAL** according to review §2.2 | not needed (out of this target) |
| G2f | Extend distortion algebra from the paper's illustrative \(c\le2\) to all \(1\le c\le q\) | review §3.2 | **formalized: all `1≤c≤q` via `delta_*`, `stepWeight_*`, `fiber_stage_sum`** |
| G3 | Choose a specific admissible \(c\) and rigorously bound \(U_n(c)<1\) | repository certificates | not formalized in Lean |
| G4 | Instantiate SCAL for specific \((p,r,n)\), combine with G3, lift to \(r^*_\infty\) | repository STATUS claims | not formalized |

## Edges

```text
G0 scal_statement (formally proved, no sorry)
 |- G1 free-box normalization                      [reviewed §1.1; NOT Lean]
 `- G2 normalized cover => 1 ≤ U                  [formalized for SCAL; see PROOF_NOTES]
    |- G2a distortion setup                       [formalized]
    |- G2b scalar convex order                    [specialized chord/first-moment comparison]
    |- G2c independent-exponent comparison        [formalized for SCAL by comparison_stage]
    |- G2d r-admissible adaptation                [formalized by stage counting]
    `- G2f c up to q                              [formalized]

G0F scal_full_statement (formally proved, no sorry)
 `- same route with directions nonempty and coefficient r·2^K/p_j  [formalized]

G0 + G3 + G4  ──> selected STATUS conclusions marked "using SCAL"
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

The formalization now closes G0, G0F and the specialized G2 route for both
the free-box and full-box normalized statements.  G1 (the §1.1 normalization
from arbitrary covers) and the downstream certificates G3–G4 remain outside
Lean.  Accordingly, `STATUS.md` S1–S8 keep their conditional labels; the
machine-checked statements are the normalized scalar inequalities, not the
entire chain from arbitrary box covers and downstream arithmetic.

## Pinning

- Repository: after commit `a44225b` (2026-12-29) plus this `research/scal_formal/` directory.
- External comparison paper: arXiv:2611.15110v1 (2026-11-11).
- Review: `research/scal_review/REPORT.md` (2026-12-29), ACCEPT WITH CORRECTIONS.
- Lean: 4.37.1 / Mathlib v4.37.1, as pinned in `lean-toolchain` and
  `lake-manifest.json`.
