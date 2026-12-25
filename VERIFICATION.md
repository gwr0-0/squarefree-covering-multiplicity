# Checkpoint verification record

Verified on 2026-12-24 in this repository, copied from the original workspace without changing the canonical witnesses.

## Command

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
- The reported exact rational values of \(U_{10}^{(4)}\) and \(U_{11}^{(4)}\) are reproduced with `fractions.Fraction`.
- The weighted prefix check recomputes the exact tail coefficients, 225 degree pairs, three weight tables and the limitation of the direct dimension-12 extension. The mathematical reduction is in [the proof](artifacts/weighted_prefix/PROOF.md).
- The [joint prefix check](artifacts/joint_prefix/PROOF.md) verifies 1,243 positive gaps covering 325 of 326 possible filled pair shapes at dimension 12. For the last shape 585 more tables reduce 458 placements of four \(yz\) lines up to symmetry to 345 cases.
- The [slice obstruction](artifacts/slice_n12/PROOF.md) checks all 35,721 line triples at a fixed center and 994 strictly positive integer margins. It exhausts the 345 cases including all 15 final slice allocations. The smallest margin is 317387115305.
- The [budget examples](artifacts/slice_n12/BUDGET.md) evaluate a fixed test at dimension 11 and lower bounds on per-slice scalar tests at dimension 20 with exact fractions.
- The dimension-12 checker also compares all 994 relative margins with an exact lower bound for a separate added charge at dimension 13.
- The [fixed test limitation](artifacts/joint_prefix/LIMIT.md) checks a rational lower bound above 1.000299 for an average of uncapped costs. This has no implication of coverage.
- The p=11,r=5,n=27 certificate reproduces the exact value with sign LESS.
- All 35 current staircase records satisfy exact sum equality and total below 1 when loaded from JSON; the older parent JSON still parses and satisfies its own identities, but its envelope is not current.

## Deliberately not rerun

`artifacts/p7cert/final_check.py` and `artifacts/smallprime_audit/corrected_certificate.py` are the heavyweight analytic-tail computations. Their scripts, proof notes and original logs are preserved. They were not rerun by `verify_core.py` to keep the standard checkpoint check short. On the original machine the reported outputs were:

- p=7,r=3: total upper \(0.892335531282636\ldots<1\);
- shifted p>=11,r=4: repaired total upper \(0.7770965548313518905\ldots<1\).

If a new session needs to rely on these again from scratch, run those scripts in an isolated copy and compare their exact Fraction output to the logs, or write an independent verifier. Do not present this curated check as a full rerun of the analytic-tail proofs.

## Research archive, 2026-12-26

The root manifest covers the research archive. The core verifier checks the archived bytes. Run `python3 -B scripts/verify_research.py` for the five programs in the revised 0.2815 package. Run `python3 -B scripts/verify_research.py --all` for all 21 packages, including both English counting manuscripts and the independent checks for Revision 2. The replay uses Python 3.11+ with assertions enabled and the standard library. It runs the independent counting verifier with `--verify independent_certificate.json` and never regenerates that certificate.

For the new paper alone run `python3 -B research/strong_blockers_revision3/verify.py` from the repository root. Replace `revision3` with `revision2` to check the reviewed text. Each command verifies 13 file digests and compares four program outputs byte for byte. The full replay also runs the two [review programs](research/strong_blockers_revision2_referee/README.md) in temporary directories. Some of their auxiliary comparisons involve floating-point logarithms, so inspect any platform differences before interpreting a mismatch.

See [scope and review history](research/INDEX.md). The replay does not rebuild external Lean projects, rerun literature searches or establish general mathematical arguments. Original search tables preserve tab-separated empty fields. Historical research reports may refer to local files outside the archive.
