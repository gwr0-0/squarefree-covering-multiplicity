# Checkpoint verification record

Verified on 2026-12-24 in this repository, copied from the original workspace without changing the canonical witnesses.

## Command

```sh
python3 scripts/verify_core.py
```

Environment: macOS arm64, Python 3.15.3, NumPy 2.5.5.

Result:

```text
[PASS] manifest integrity: 130 files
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
- The p=11,r=5,n=27 certificate reproduces the exact value with sign LESS.
- All 35 current staircase records satisfy exact sum equality and total below 1 when loaded from JSON; the older parent JSON still parses and satisfies its own identities, but its envelope is not current.

## Deliberately not rerun

`artifacts/p7cert/final_check.py` and `artifacts/smallprime_audit/corrected_certificate.py` are the heavyweight analytic-tail computations. Their scripts, proof notes and original logs are preserved. They were not rerun by `verify_core.py` to keep the standard checkpoint check short. On the original machine the reported outputs were:

- p=7,r=3: total upper \(0.892335531282636\ldots<1\);
- shifted p>=11,r=4: repaired total upper \(0.7770965548313518905\ldots<1\).

If a new session needs to rely on these again from scratch, run those scripts in an isolated copy and compare their exact Fraction output to the logs, or write an independent verifier. Do not present this curated check as a full rerun of the analytic-tail proofs.
