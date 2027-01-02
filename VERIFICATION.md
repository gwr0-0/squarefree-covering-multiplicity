# Checkpoint verification record

Verified on 2026-12-24 in this repository, copied from the original workspace without changing the canonical witnesses.

*The code block immediately below is the historical 2026-12-24 output (145
files). The current manifest has more files and the current checks, including
the corrected six-tuple sweep and the $n=33/34$ joint certificates, are
described at the end of this file and rerun by `scripts/verify_core.py`.*

## Original squarefree checkpoint

```sh
python3 scripts/verify_core.py
```

Environment: macOS arm64, Python 3.15.3, NumPy 2.5.5.

Result:

```text
[PASS] manifest integrity: 145 files
[PASS] witness hash: artifacts/lns8/best_family8.json
[PASS] witness hash: artifacts/lns8/best_family8.init8
[PASS] witness hash: artifacts/p7r5n5/best_p7r5_n5_84.init
[PASS] p=5 n=8 structural/CRT JSON verifier
[PASS] p=5 n=8 free-box independent exact verifier
[PASS] p=5 n=8 full-box independent exact verifier
[PASS] p=7 n=5 free-box exact verifier
[PASS] p=7 n=5 full-box exact verifier
[PASS] exact rational U_10^(4) value
[PASS] exact rational U_11^(4) value at best-found schedule
[PASS] weighted prefix obstruction p=7 r=4 n=11
[PASS] joint prefix restriction p=7 r=4 n=12
[PASS] remaining yz and xyz restrictions p=7 r=4 n=12
[PASS] fixed three-coordinate test limitation p=7 r=4 n>=23
[PASS] slice line intersection bounds
[PASS] general slice obstruction p=7 r=4 n=12
[PASS] projected integer budget limitations
[PASS] exact p=11 r=5 scalar value at n=27
[PASS] current staircase certificate identities
[PASS] parent staircase JSON readability (audit dependency; old envelope not used)
CHECKPOINT VERIFICATION: PASS
```

The manifest count changes whenever a file is added; the stored `MANIFEST.sha256` is authoritative for the current tree.

## What the checks establish

- The canonical JSON/init witnesses have the hashes recorded in the original reports.
- The p=5,n=8 JSON is structurally consistent with the init8 representation under CRT.
- Independent NumPy enumeration sees no uncovered point in the 74,547,200-point free box and no uncovered point in the full 1,078,282,205-point box.
- Pure-Python enumeration sees no uncovered point for the p=7,n=5 witness on its 16,128-point free box or its 323,323-point full box.
- The new p=11, r=8, n=4 witness has 61 non-singleton boxes in 11 directions and at most 8 boxes per direction. The independent pure-Python verifier enumerates its 1,485-point free box and its 46,189-point full box, finding zero holes in both. The expected SHA-256 is `9122a6e54e57014e5ebe63cd5ccc87daf7ca71635d4c3898a04d9de58c6dac9b`.
- The new p=11, r=7, n=9 witness has 1,848 boxes in 340 directions, at most 7 per direction, on free-box sizes q=(4,6,10,12,16,22,24,30,34). The layered exact verifier first exhausts the 24,330,240 points on the first seven coordinates (29,661 holes) and then exhausts all 30,254,220 points of H×[30]×[34] with the remaining boxes (0 holes). Expected SHA-256 is `304ef9dba922a5d2bf4ee87255d10fba7b846e1a5120ea29d7b2926bcb806f9c`. This gives r*_infty(11)≤7.
- The [research/rstar7_p12_exclusion_repair/](research/rstar7_p12_exclusion_repair/REPORT.md) package is rerun by `scripts/verify_core.py`. A strict audit showed that the original P12 verifier closed a depth-four branch on any one first-stage allocation, while the S6d reduction requires all fifteen. Under strict all-fifteen semantics the original 1,550-record tables leave 106 missing \((E,q)\) branches (109 robust-only). The repair uses a valid stronger S6d first-stage inequality averaging over the actual \(y4,z4\) counts, plus 20 q-robust integer tables covering all 210×495 = 103,950 count pairs and four supplementary robust rows. The strict all-fifteen census over all 458 roots and 53,626 \((E,q)\) candidates has zero missing (per-\(q\): empty 50,779, singletons 1,946, deeper 901; robust: 50,743, 1,965, 918). This is conditional on S6b/S6d and saturation and does not give a value for \(r^*_\infty(7)\). The original [research/rstar7_p12_exclusion/](research/rstar7_p12_exclusion/REPORT.md) package is retained as historical data and its report carries a superseding note; its old verifier is not run by `scripts/verify_core.py`.
- The new [research/p7_allslab_threshold/](research/p7_allslab_threshold/README.md) package is rerun by `scripts/verify_core.py`. It records the conditional all-slab threshold \(9s_T\le p_T\): all 495 four-coordinate slab targets and 106/220 three-coordinate targets are excluded, and exact-sum plus fixed-support reductions add 10 tail-only and 33 one-prefix-coordinate three-sets, giving 149/220 excluded and 71 remaining. Its independent clean-room audit verdict is PASS WITH CORRECTIONS (the corrections are documented in the package). It is conditional on accepted S6b/S6d, the strict all-fifteen repaired S12 census and refined stage-4 input, and S14 for five \(k=1\) triples; it does not exclude a general \(Q_{13}\) cover.
- The new [research/rstar13_rstar17_finite/](research/rstar13_rstar17_finite/README.md) package is rerun by `scripts/verify_core.py`. It exactly enumerates the free and full boxes for the \(p=13,n=4,r=10\) witness (2,457 and 96,577 points), the \(p=13,n=3,r=11\) witness (96 and 4,199 points), and the \(p=17,n=3,r=13\) witness (240 and 7,429 points), finding zero holes in every case. It also exhausts the integer obstruction giving \(r_{13}^*(3)=11\) and checks the exact capacity \(288/385<1\) giving \(r_{17}^*(3)=13\). This yields \(r^*_\infty(13)\le10\), \(r^*_\infty(17)\le13\), and, with S8, \(6\le r^*_\infty(13)\le10\) and \(7\le r^*_\infty(17)\le13\). The CP-SAT search statuses and staircase \(H\)-grid probes in the package report are search boundaries, not inputs to these claims or rejection evidence.
- The [p=11, r=6 package](research/rstar11_r6_boundary/PROOF.md) checks the dimension-9 uniform inequality, the dimension-10 weight tables, the [comparison limit](research/rstar11_r6_boundary/LIMIT.md) from dimension 11, and the fixed seven-dimensional base through dimension 14. The four scripts run under `scripts/verify_core.py` with Python 3.11+, standard-library lzma and NumPy 2.x. The ten-dimensional verifier reads only the adjacent `tables.xz`, rebuilds its shape census, checks all branches and requires at least 101,630,015 uncovered points.
- The archived [research/rstar11_r6_base/](research/rstar11_r6_base/REPORT.md) package is rerun by `scripts/verify_core.py`. Its independent NumPy verifier enumerates all 48,923,875 points of the \(r=6,n=7,p=11\) free box, checks the 720 boxes and six per non-singleton direction, and finds 6,481,571 holes (histogram `[6481571, 28347188, 12483295, 1537449, 73277, 1095, 0, 0]`). This is a construction seed, not a cover, and does not change \(r^*_\infty(11)\le7\).
- The new [research/p7_structural_round3/](research/p7_structural_round3/REPORT.md) package is rerun by `scripts/verify_core.py`: it checks all 1,243 optimized S6b integer tables and the 1,380-node union accounting giving the singleton-free \(Q_{12}\) hole lower bound 485,406,225, and exactly enumerates the 190-box full-R6 toy roof pair on \(Q_5=(5^5)\) and all 260,993 top-direction subsets covering its two holes. The toy satisfies R6, TLD, support closure and TI but fails M1; actual \(M1^{\mathrm{ext}}\) and the main value remain open.
- The new [research/p7_structural_round2/](research/p7_structural_round2/REPORT.md) package is rerun by `scripts/verify_core.py`: its arithmetic checker verifies the residual-slack/support-propagation vectors for $n=13,\ldots,20$, the exact univariate Hall integer/continuous optima at $n=13$, the 292-box boundary family, and the polynomial/local counterexample checks. The theorems themselves are in the archived reports and independent audits.
- The original three-value degree-vector checks in `research/rstar11_analytic/` and `research/rstar11_n33/` remain withdrawn; see `RETRACTIONS.md` §21 and the `ERRATA.md` files. A corrected six-tuple sweep in `research/rstar11_six_tuple/` is rerun by `scripts/verify_core.py`: it revalidates the unconditional $n\le32$ 5-cover obstruction (0 negative of 63,504 pairs at $n=32$) and the $r=6,n=5$ 6-cover obstruction (0 of 44,100), while showing 30,750 negative pairs at $n=33$ and 59,832 at $n=34$ under KSTAR. The new [research/rstar11_n33_joint/](research/rstar11_n33_joint/REPORT.md) and [research/rstar11_n34_joint/](research/rstar11_n34_joint/REPORT.md) packages are also rerun by `scripts/verify_core.py`: exact threshold checks and exact verifiers confirm all 5,721 (n=33) and 34,085 (n=34) shape-class certificates, giving the unconditional $n\le34$ 5-cover obstruction via the $\kappa=2$ joint inequality. The old scripts are restricted three-label calculations, not complete obstructions.
- The reported exact rational values of $U_{10}^{(4)}$ and $U_{11}^{(4)}$ are reproduced with `fractions.Fraction`.
- The weighted prefix check recomputes the exact tail coefficients, 225 degree pairs, three weight tables and the limitation of the direct dimension-12 extension. The mathematical reduction is in [the proof](artifacts/weighted_prefix/PROOF.md).
- The [joint prefix check](artifacts/joint_prefix/PROOF.md) verifies 1,243 positive gaps covering 325 of 326 possible filled pair shapes at dimension 12. For the last shape 585 more tables reduce 458 placements of four $yz$ lines up to symmetry to 345 cases.
- The [slice obstruction](artifacts/slice_n12/PROOF.md) checks all 35,721 line triples at a fixed center and 994 strictly positive integer margins. It exhausts the 345 cases including all 15 final slice allocations. The smallest margin is 317387115305.
- The [budget examples](artifacts/slice_n12/BUDGET.md) evaluate a fixed test at dimension 11 and lower bounds on per-slice scalar tests at dimension 20 with exact fractions.
- The dimension-12 checker also compares all 994 relative margins with an exact lower bound for a separate added charge at dimension 13.
- For the [adaptive tests on prefix I](research/rstar7_prefix_i/PROOF.md), run `python3 -B research/rstar7_prefix_i/check.py` separately with NumPy 2.x and a C11 compiler (GCC or Clang on Linux or macOS). The checker compiles the integer loops under `.work/`, verifies the two-box requirement with 69 tables, and checks the full count and a surviving allocation with all 100 tables. The core replay checks the file hashes only.
- For the [dimension-13 seven-pattern reduction](research/rstar7_seven/PROOF.md), run `python3 -B research/rstar7_n13/check_shapes.py` followed by `python3 -B research/rstar7_seven/check.py`. The latter verifies 14,449 tables, the 15 allocations on the final three-$xy$ prefix and the 480 labelled quadruples in 29 orbits for `11110026`, and the 225 joint allocations excluding one of these orbits. It imports the S6g integer routines and uses Python 3.11+, lzma and NumPy.
- The [dimension-13 alphabet tests](research/rstar7_alphabets/PROOF.md) use the S6f shape input below. Run `python3 -B research/rstar7_n13/check_shapes.py` followed by `python3 -B research/rstar7_alphabets/check.py`. The second check verifies 9,798 tables across eight tests, including all 15 fourth-coordinate allocations on each final prefix. It uses Python 3.11+, lzma and NumPy.
- The [p=7 dimension-13 package](research/rstar7_n13/PROOF.md) checks 12,214 integer weight tables and enumerates partial and filled pair lists. Its [fixed-test checks](research/rstar7_n13/LIMIT.md) use 62 groups of coefficients at dimension 12 and 326,876 endpoint sequences on each of 17 orbits at dimension 13. All three checks use Python 3.11+, standard-library lzma and NumPy, with no solver.
- The [fixed test limitation](artifacts/joint_prefix/LIMIT.md) checks a rational lower bound above 1.000299 for an average of uncapped costs. This has no implication of coverage.
- The p=11,r=5,n=27 certificate reproduces the exact value with sign LESS.
- All 35 current staircase records satisfy exact sum equality and total below 1 when loaded from JSON; the older parent JSON still parses and satisfies its own identities, but its envelope is not current.

## Deliberately not rerun

`artifacts/p7cert/final_check.py` and `artifacts/smallprime_audit/corrected_certificate.py` are the heavyweight analytic-tail computations. Their scripts, proof notes and original logs are preserved. They were not rerun by `verify_core.py` to keep the standard checkpoint check short. On the original machine the reported outputs were:

- p=7,r=3: total upper $0.892335531282636\ldots<1$;
- shifted p>=11,r=4: repaired total upper $0.7770965548313518905\ldots<1$.

If a new session needs to rely on these again from scratch, run those scripts in an isolated copy and compare their exact Fraction output to the logs, or write an independent verifier. Do not present this curated check as a full rerun of the analytic-tail proofs.

## Current verification commands

Run from the repository root. Keep assertions enabled. The core verifier and the new `P(12,4)` verifier need Python 3.11+ and NumPy; the other research replays use the standard library.

| Command | Scope |
|---|---|
| `python3 scripts/verify_core.py` | Checks the hashes in the root manifest and replays the squarefree tests above. The $p=11,n=27$ generator runs in a temporary directory. Its output JSON must match the archived certificate byte for byte. |
| `python3 -B research/strong_blockers_revision4/verify.py` | Checks the exact set of 13 listed file digests and four finite program outputs in [Revision 4](research/strong_blockers_revision4/README.md). |
| `python3 -B scripts/verify_research.py --counts` | Runs eight programs across Revision 4, the [Revision 3 review](research/strong_blockers_revision3_referee/README.md) and the [supplementary checks](research/strong_blockers_revision3_followup/FOLLOWUP.md). |
| `python3 -B scripts/verify_research.py` | Preserves the original default of five programs in the revised 0.2815 package. |
| `python3 -B scripts/verify_research.py --all` | Runs 66 registered programs across 24 packages, including all three archived English counting manuscripts, both rounds of review and the two large-prime manuscripts. |
| `python3 -B research/rstar7_p12_exclusion_repair/verify_refined_tables.py` | Rechecks the 20 valid refined S6d tables, their 44-group weights, q-robustness and coverage of all 103,950 \(y4/z4\) count pairs. Run by `scripts/verify_core.py`. |
| `python3 -B research/rstar7_p12_exclusion_repair/verify_census.py` | Rebuilds the 1,550 original plus four supplementary tables and runs the strict all-fifteen census over all 458 roots (baseline missing 106; refined per-\(q\) and robust missing 0). Run by `scripts/verify_core.py`. |
| `bash research/p7_allslab_threshold/run_audit.sh` | Reruns the independent codim-three slab audit (about 67 seconds; logs under `.work/p7_allslab_threshold_audit/`). Checks the \(9s_T\le p_T\) census, the ten \(k=0\) and 33 \(k=1\) exclusions, and the S6b/S6d audit cross-checks. Run by `scripts/verify_core.py`. |
| `python3 -B research/rstar13_rstar17_finite/verify.py` | Verifies the \(p=13\) and \(p=17\) free/full-box witnesses, the \(r=10,n=3\) obstruction, and the \(r=12,n=3\) capacity bound. Run by `scripts/verify_core.py`. |
| `python3 -B research/rstar11_r6_base/verify_base.py` | Enumerates the 48,923,875-point \(r=6,n=7\) base, verifies its 720 boxes and 6,481,571 holes, and recomputes the frozen-prefix bounds. Run by `scripts/verify_core.py`. |
| `python3 -B research/p7_structural_round2/verify_structural.py` | Rechecks the arithmetic for the univariate Hall optimum, residual-slack/support-propagation bounds, and boundary examples. Also run by `scripts/verify_core.py`. |
| `python3 -B research/p7_structural_round3/verify_isoholes.py` | Rechecks all 1,243 optimized S6b integer certificates and the 1,380-node union accounting yielding the singleton-free \(Q_{12}\) hole lower bound 485,406,225. Run by `scripts/verify_core.py`. |
| `python3 -B research/p7_structural_round3/verify_fullr6_toy.py` and `python3 -B research/p7_structural_round3/pg_fullr6.py` | Reconstruct the full-R6 toy (104 A-boxes, 86 top boxes, 49 labels), verify TLD/R6/TI, and exhaust all 2^18 top-direction subsets for the PG obstruction. Run by `scripts/verify_core.py`. |
| `python3 scripts/update_manifest.py --check` | In a Git checkout, compares the root manifest with all tracked paths except the manifest itself and their working-tree bytes. Requires no write. |

### Lean check of the normalized SCAL inequalities and free-box normalization

Separate from `verify_core.py`: with Lean 4.37.1 and Mathlib v4.37.1,
`cd research/scal_formal && lake build SCAL` proves
`SquarefreeBoxCover.scal_statement` (free boxes),
`SquarefreeBoxCover.scal_full_statement` (singleton directions allowed), the
§1.1 free-box normalization `normalization_free_cover` and recovery
`recovery_full_cover`, the existence equivalence, and the direct
`scal_of_cover` corollary for arbitrary `AdmissibleFull` covers of
$B_n(p)$, all with no `sorry`. `#print axioms` for these six theorems lists
only `propext`, `Classical.choice`, `Quot.sound`. The proof route is the
independent review [research/scal_review/REPORT.md](research/scal_review/REPORT.md)
(ACCEPT WITH CORRECTIONS) and its formalization notes are in
[research/scal_formal/](research/scal_formal/README.md). The
[evidence-status audit](research/scal_review/EVIDENCE_STATUS_AUDIT.md)
withdraws the former conditional-on-SCAL qualification for S1, S3, S4, S6,
S7 and S8; the `[proved]` labels remain. The consecutive-prime indexing, the
definitions of $r_p^*(n)$ and $r^*_\infty(p)$, cover-lifting monotonicity,
and limit convergence are formalized in `ScalFormal/Extremal.lean` and
checked by the separate `lake build SCAL`; they are not rerun by
`verify_core.py`. This check does **not** formalize the downstream
rational/analytic-tail certificates or the derivation of specific numerical
bounds from $U_n<1$, and does not claim the full numerical theorems are
machine-checked.

The [Revision 3 referee programs](research/strong_blockers_revision3_referee/README.md) are preserved for reproducibility. Read the [corrections](RETRACTIONS.md) before interpreting the historical output. The two follow-up programs verify 67,756 recovery comparisons and 424 matrix distances on finite inputs. The Revision 2 referee programs run in temporary directories. The independent counting verifier uses `--verify independent_certificate.json` and does not regenerate the certificate.

The original `research/rstar7_p12_exclusion/verify_p12.py` is retained for
historical/table-audit provenance only. It uses the insufficient
any-allocation depth-four quantifier and is not part of the repaired proof
or the current `scripts/verify_core.py` replay. See
[`research/rstar7_p12_exclusion_repair/REPORT.md`](research/rstar7_p12_exclusion_repair/REPORT.md).

The research replay compares expected outputs, including some numerical diagnostics. Investigate platform differences in floating-point output or seeded streams before interpreting a mismatch. Neither the core nor the research verifier builds the separate Lean project in `research/scal_formal`, repeats literature searches or validates asymptotic arguments. See the [research index](research/INDEX.md) for proof and review history.
