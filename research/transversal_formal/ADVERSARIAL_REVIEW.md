> Archived copy of the clean-context adversarial review report originally
> written to `.work/transversal_formal_adversarial_review/REPORT.md` on
> 2026-12-30. The hashes, line references, and manifest counts in this report
> describe the snapshot **before** the corrections recorded in
> [ADVERSARIAL_RESPONSE.md](ADVERSARIAL_RESPONSE.md). Raw logs remain in the
> untracked `.work/transversal_formal_adversarial_review/` directory and are
> not part of this archive.
>
> The report's finding about the earlier review's "28 declarations" is
> correct; an erratum is recorded in [RESPONSE.md](RESPONSE.md).

# Adversarial clean-context referee report: `research/transversal_formal/`

Date: 2026-12-30 (UTC; snapshot taken 2026-12-30T13:21:12Z).
Reviewer: independent adversarial subagent `adversarial-review`.
Repository: `/Users/gwr0-0/GitHub/squarefree-covering-multiplicity`.

## Verdict

**PASS WITH CORRECTIONS.**

No mathematical or Lean statement error, no vacuous main theorem, no broken build, no reproducibility failure, no custom/unsafe axiom, and no substantive scope overclaim was found. The finite avoidance-probability calculus is faithfully stated and proved; every one of the **29** theorem/lemma declarations in `TransversalFormal/Basic.lean` was independently axiom-checked and uses only `propext`, `Classical.choice`, and `Quot.sound`.

The three findings are all **MINOR** documentation/archive defects:

1. The archived prior review falsely says it checked **all 28** theorem/lemma declarations. There are **29**; it omitted `System.Budget.budgetOn`. The omitted theorem is harmless and also uses only the standard axioms, so the substantive result is unaffected, but the archived evidence-coverage claim must be corrected.
2. `OPEN_PROBLEMS.md:74` has a broken relative link (`transversal_formal/README.md` instead of `research/transversal_formal/README.md`).
3. Several statement summaries in `STATEMENT_AUDIT.md` and `README.md` omit the `Weighted` hypothesis of the actual Lean theorem. The Lean signatures are correct; this is documentation hypothesis hygiene, not a missing Lean assumption.

No BLOCKING or MAJOR finding was found. Details and concrete fixes are in §10.

## 1. Reviewed snapshot and repository state

- Branch: `main`
- HEAD: `8d2f1f07428507a87744a504aa3d8f139c4f7f14d876ab72c31c7b5f1391dd9b`
- HEAD subject: `Archive all-slab thresholds and finite p=13/p=17 bounds`
- HEAD date: `2026-12-30T19:02:19+08:00`
- All package files are staged as `A`; the three modified tracked files are staged as `M`. The exact `git status --short` at review time and at the end of the review:

```text
M  MANIFEST.sha256
M  OPEN_PROBLEMS.md
M  research/INDEX.md
A  research/transversal_formal/CHECK.txt
A  research/transversal_formal/README.md
A  research/transversal_formal/RESPONSE.md
A  research/transversal_formal/REVIEW.md
A  research/transversal_formal/STATEMENT_AUDIT.md
A  research/transversal_formal/TransversalFormal.lean
A  research/transversal_formal/TransversalFormal/Basic.lean
A  research/transversal_formal/lake-manifest.json
A  research/transversal_formal/lakefile.toml
A  research/transversal_formal/lean-toolchain
```

- `git diff --name-only` (unstaged): empty.
- `git ls-files --others --exclude-standard`: empty.
- `git diff --cached --name-only`: exactly the 13 files above.
- No tracked file, package file, or git index entry was changed, staged, committed, or pushed by this review.
- `.lake` is untracked and ignored by `.git/info/exclude:8:.lake`; `.work` is ignored by `.gitignore:5:.work/`. No `.lake` file is tracked.
- The source package's `.lake/packages` is a symlink to the shared cache; that link is not part of the distribution. The fresh build used only the isolated copy under `.work`.

Current SHA-256 hashes of the reviewed inputs:

```text
56219f650e481cff266240d09f0ebb6904d1bd807fbbfc5ce01b28881daf5b2a  AGENTS.md
d9b73c7ae1252e2ca9c4d781c10cd07d4e2754448b0c71bc6067127a9a967a07  research/transversal_formal/CHECK.txt
f587c1958c8852ee181402c624cc33a92e92684819d0ddaeb43780790f421745  research/transversal_formal/README.md
f1e0918e4f4c78d14e9f62060193abc287a3b2ebc292d4bee37af0d36af2e280  research/transversal_formal/RESPONSE.md
f9211a50456a93cc305df5116f259e73623facfeae8f7ba307fad0c14e89cf1b  research/transversal_formal/REVIEW.md
a9a8fdef81b084043d355f224ae979af79d92016cc9b4fc919a9345449cb21e7  research/transversal_formal/STATEMENT_AUDIT.md
757fa4a21a561805dc160f2f9f40af53cae0bc03544b08179439e18403db4e9a  research/transversal_formal/TransversalFormal/Basic.lean
6cf655cf8ee436db3c6af647d6c9cb0f766b6e06c1f58c6f3112c72eae9e6012  research/transversal_formal/TransversalFormal.lean
26d6639802b784027e0ca03895a656f6ce0986771fc72d0f386e7e6cc9061b90  research/transversal_formal/lake-manifest.json
21c00bab53f1a7c6e62d598e098fb6ce9fedfac2341e475f18f5a92d2eb35788  research/transversal_formal/lakefile.toml
8fb7c58358b1b6d48fcc33c9b1346e0b3e1e0fca517e1e3c0f8d36860b75c205  research/transversal_formal/lean-toolchain
05f322cf5ed0f9b238ea9910509899a722210a79f2e27b9fcaa84a7f62dfe32d  research/INDEX.md
c582949946f9b14ae22494785f7b0747af0b4ec5ff39b31c835a31a403371724  OPEN_PROBLEMS.md
6be97afef230c8da41171a7e0de3f12af460903ee163e590e8511ff286dc61e9  MANIFEST.sha256
```

These hashes were rechecked at the end of the review (`sha256sum -c` against the saved hash file; all OK). Logs and the exact snapshot are in this same `.work/transversal_formal_adversarial_review/` directory.

## 2. Environment and exact commands

Versions, resolved from the package directory (the repository root has no default Lean toolchain; `.lake` project resolution requires the package directory):

```text
lean: Lean (version 4.37.1, arm64-apple-darwin24.6.0, commit 6be762c4573d467cf3159beda61a8e74cc269a36, Release)
lake: Lake version 5.0.0-src+6be762c (Lean version 4.37.1)
python: Python 3.15.3
uname: Darwin APSYD-BJ03-MAC 27.3.0 Darwin Kernel Version 27.3.0: Sat Nov 14 16:59:08 PST 2026; root:xnu-13432.61.2~6/RELEASE_ARM64_T8112 arm64
toolchain: leanprover/lean4:v4.37.1
```

`PATH` required `$HOME/.elan/bin`. The Lean and Lake versions and the toolchain/manifest pins are consistent. Full environment record: `env.txt`.

### 2.1 Fresh-copy build

I created a new copy from the current package with **no** previous `.lake` contents:

```sh
OUT=.work/transversal_formal_adversarial_review
mkdir -p "$OUT/pkg/.lake"
rsync -a --exclude='.lake' research/transversal_formal/ "$OUT/pkg/"
ln -s /Users/gwr0-0/GitHub/squarefree-covering-multiplicity/.work/scal37/.lake/packages "$OUT/pkg/.lake/packages"
export PATH="$HOME/.elan/bin:$PATH"
cd "$OUT/pkg"
/usr/bin/time -p lake build TransversalFormal
```

Result: **exit 0**, **Build completed successfully (6673 jobs)**, elapsed `54.03s`. Both package modules were compiled from source in the copy:

```text
✔ [6669/6673] Built TransversalFormal.Basic (27s)
ℹ [6671/6673] Built TransversalFormal (10s)
...
Build completed successfully (6673 jobs).
real 54.03
```

The Mathlib cache was reused via the symlink; this was **not** a from-scratch Mathlib/network rebuild. No package artifact was copied and the package itself was recompiled. Full log: `fresh_build.log`; exit code: `fresh_build.exit`.

### 2.2 Repository verification

From the repository root:

```sh
cd /Users/gwr0-0/GitHub/squarefree-covering-multiplicity
python3 scripts/verify_core.py
```

Result: **exit 0**, `CHECKPOINT VERIFICATION: PASS`, with `[PASS] manifest integrity: 1799 files`. Elapsed `155.16s`. Full log: `verify_core.log`.

### 2.3 Forbidden-declaration scan

The check from `CHECK.txt`, run in the package directory:

```sh
grep -nE '^\s*(private\s+|protected\s+)?(axiom|unsafe)\b|\bsorry\b|\badmit\b|\bnative_decide\b' \
  TransversalFormal/Basic.lean TransversalFormal.lean
```

Result: no output, **exit 1** (no match), as `CHECK.txt` reports. A broader scan for `impl`, `implemented_by`, `extern`, `run_cmd`, `run_elab`, `macro`, `elab`, `syntax`, `partial`, `opaque`, `constant`, `unsafe`, `axiom`, `sorry`, `admit`, `native_decide`, and `#eval` also found no hits. Logs: `forbidden_scan.log`.

### 2.4 All-declaration axiom audit

`TransversalFormal/Basic.lean` has **29** theorem/lemma declarations (27 `theorem` + 2 `lemma`). I generated `.work/transversal_formal_adversarial_review/AxiomsAll.lean` to print `#print axioms` for all 29, including `System.Budget.budgetOn` at `Basic.lean:94`, which the prior review's list omitted. Command:

```sh
cd "$OUT/pkg"
export PATH="$HOME/.elan/bin:$PATH"
lake env lean ../AxiomsAll.lean
```

Result: **exit 0**. All 29 output lines have exactly:

```text
depends on axioms: [propext, Classical.choice, Quot.sound]
```

Including:

```text
'IndependentTransversal.System.Budget.budgetOn' depends on axioms: [propext, Classical.choice, Quot.sound]
```

There is **no `sorryAx`**, no custom axiom, no `native_decide`, and no unsafe declaration. Logs: `axioms_all.log`, `AxiomsAll.lean`; exact inventory: `declarations.txt`. The archived prior-review claim of "28" is addressed in §8 and §10.

### 2.5 Manifest, hash, and git checks

```sh
python3 scripts/update_manifest.py --check
```

Result: exit 0, `Manifest matches all 1799 tracked files other than MANIFEST.sha256.`

```sh
sha256sum -c MANIFEST.sha256
```

Result: exit 0, all **1799** entries `OK`, including all ten package files and the modified `OPEN_PROBLEMS.md` and `research/INDEX.md`. Logs: `update_manifest_check.log`, `manifest_check.log`.

Git hygiene is recorded in `git_hygiene.txt` and `final_git.txt`: only the 13 expected staged files, no unstaged changes, no nonignored untracked files, no tracked `.lake` files, and `.lake` ignored by the local exclude.

## 3. Per-file adversarial review

### 3.1 `TransversalFormal/Basic.lean` (663 lines; read in full)

- Lines 14–59: finite index/value data, `System`, `Assign`, `sum_fun_prod`, and the delta lemmas. Correct. `Fintype`/`DecidableEq` are explicit structure fields; no hidden classical/search assumption in the definitions.
- Lines 64–92: `weight`, `Avoids`, `Z`, `Weighted`, `pairProb`, `Budget`, `BudgetOn`. `Avoids` reads only `i < j`; `Budget`/`BudgetOn` read only `i < j`; `BudgetOn` uses the original total `Fintype.card ι`, matching the paper's `n`. No statement uses `E i j` for `i ≥ j` in a paper-facing avoidance condition.
- Lines 94–257: `Budget.budgetOn`, normalization, nonnegativity and probability bounds, `Z_empty`, `Avoids.mono`, `Z_mono`, complement identity, indicator inequality, and `union_bound`. The proofs are finite-sum/algebraic and do not conceal positivity or nonemptiness assumptions. All needed `Weighted` hypotheses are present in the actual signatures.
- Lines 259–389: `Refinement`, `fiberEquiv`, weighted change of variables, refinement invariance, and budget invariance. The proof uses only the fiber-sum and all-pair pullback data, not normalization or positivity. No hidden nonempty-fiber requirement.
- Lines 392–656: `Rest`, `assignEquiv`, weight factorizations, `pin`, conditioning, and post-conditioning pair/budget results. The `pin` casts and the `Rest` subtype indices are handled correctly. No denominator is silently omitted from the conditioning identity; the identity is an algebraic expansion, not a normalized conditional-probability formula requiring `μ_i(a) > 0`.
- Every theorem/lemma declaration was typechecked by the fresh build and independently axiom-checked; see `declarations.txt` and `axioms_all.log`. I found no mathematical, logical, or proof error and no counterexample to any Lean statement.

### 3.2 `TransversalFormal.lean` (16 lines)

Imports `TransversalFormal.Basic` and prints axioms for eight named declarations. Those eight lines reproduce exactly in the fresh build and in `CHECK.txt`. The file adds no independent mathematical claim.

### 3.3 `README.md`

- Scope is consistently limited to the finite avoidance-probability calculus; lines 5–7 and 93–98 explicitly disclaim Theorems 1–3, recovery, comparison, balanced labels, asymptotics, and `verify.py`.
- The model-convention section now correctly states the conditions on the two-coordinate identification of `pairProb` with `π_ij(E_ij)`, the diagonal `i = j` case, directionality of `E`, zero-mass atoms, zero-mass conditioning, and stronger all-ordered-pair condition in `Refinement.forbidden`. This closes F1, F3, F4, and F5.
- The `Z_mono` row has the F2 fix: monotonicity is only in the part set `S ⊆ T` for fixed `E`; monotonicity in `E` is explicitly not formalized.
- Remaining precision point: some table rows state the theorem name and formula without repeating the `Weighted` hypothesis. Since the surrounding model setup introduces the probability interpretation under `Weighted`, this is a summary-hygiene issue rather than a false claim. See §10, F-C.
- The build/cache disclosure, toolchain pins, and independent-review description are accurate. The review's snapshot qualification at lines 105–108 is accurate.

### 3.4 `STATEMENT_AUDIT.md`

- The object table is an honest translation record, including the full-product definition of `pairProb`, the `i ≠ j`/`Weighted` condition for the `π_ij` interpretation, the `i = j` diagonal caveat, arbitrary `E` direction, and the all-ordered-pair scope of `Refinement.forbidden`.
- It correctly says `Refinement.forbidden` is stronger than the paper's `i < j`-only needs, that genuine atom splittings satisfy it, and that no paper statement uses `i > j` or `i = j` pair probabilities.
- It correctly states that the untouched `E_ji = E_ij^T` coherence is not imposed.
- It correctly highlights that `Z_condition` and `Z_pin_eq_sum` do not assume `Weighted`, and that the conditional-probability interpretation of `pin` requires `μ_i(a) > 0`.
- The "deliberately not included" list matches the scope.
- Remaining precision point (F-C): the statements in items 3–5 and 8 omit the `Weighted` hypothesis that the actual Lean declarations require (for `Z_empty`, `Z_mono`, `one_sub_Z_eq`, `union_bound`, and `budget_pin_erase`). Item 4's “using only nonnegative weights” is a proof remark, not the Lean signature; the signature assumes `Weighted`. The Lean statements themselves are correct.

### 3.5 `CHECK.txt`

Accurate as a build/axiom/scan record: Lean/Mathlib versions, 6673 jobs, the eight root `#print axioms` lines, no `sorry`/`admit`/`native_decide`/unsafe/custom-axiom declarations, and the finite scope disclaimer. It does **not** claim that all 29 declarations were listed in the root axiom block. It also does not itself provide an all-declaration axiom report; that gap is supplied by this review and by the prior review's intended all-declaration check (which, however, miscounted; see F-A).

### 3.6 `REVIEW.md` and `RESPONSE.md`

- `REVIEW.md` is a faithful archive of the earlier report: a `diff` against `.work/transversal_formal_clean_review/REPORT.md` shows only the seven-line archival header was added; the report body is unchanged. This is good archival hygiene.
- Its F1–F5 findings are all substantively fixed in the current README/audit (verified against current line numbers in §8).
- Its snapshot hashes are stale for the current README and `STATEMENT_AUDIT.md`, but the header explicitly says they describe the pre-correction snapshot. Current manifest entries and hashes differ, and current README acknowledges the corrections. This is **not** misleading.
- Its manifest count of 1797 is a snapshot count; the current archive has 1799 files after adding `REVIEW.md` and `RESPONSE.md`. The header and response explain the review snapshot; current manifest checks pass on 1799.
- Defect F-A: lines 135, 230, 273, and 335 claim 28/all theorem-lemma declarations; the actual count is 29 and `System.Budget.budgetOn` was omitted. This is an inaccurate evidence-coverage statement in the product archive. It does not hide a bad declaration: the omitted theorem is standard-axiom-clean.
- `RESPONSE.md` accurately reports that the fixes to F1–F5 were documentation-only in README/STATEMENT_AUDIT, that the manifest was regenerated, that the fresh build remains 6673 jobs, and that `verify_core.py` passes. Those claims were independently reproduced. It also honestly discloses that the reviewer did not re-review the corrected docs and that raw logs are untracked.

### 3.7 `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`

Lean 4.37.1 / Mathlib v4.37.1 pins are mutually consistent; the manifest pins the Mathlib commit and transitive packages; the fresh build succeeds. No issue.

### 3.8 `research/INDEX.md` and `OPEN_PROBLEMS.md`

- `research/INDEX.md:24` is substantively accurate: finite foundation only, no Theorem 1–3, labels unchanged, and links to README, CHECK, audit report, and response. The link to `transversal_formal/README.md` resolves from `research/`.
- `OPEN_PROBLEMS.md:74` accurately describes the finite package and remaining targets, but its package link is broken (`transversal_formal/README.md` resolves under the repo root, where it does not exist). See F-B.
- Both modifications preserve existing evidence labels; no `STATUS.md` label was changed.

### 3.9 `AGENTS.md`

The read-only review followed the working rules: scratch in `.work`, no tracked changes, no commit/push/publish, and `verify_core.py` run. No issue.

## 4. Statement-focused audit of the highlighted declarations

| Declaration | Exact Lean content | Adversarial verdict |
|---|---|---|
| `Z_condition` (`Basic.lean:529`) | For every finite `s`, `i`, `S`: `s.Z S = ∑ a, s.μ i a * (s.pin i a).Z S`. No `Weighted` hypothesis. | True as an algebraic identity. If `s.Weighted` and `μ_i(a) > 0`, `(pin).Z S` is the conditional avoidance probability; at `μ_i(a)=0` it is a formal pin and the identity still holds. The prose now says exactly this. |
| `Z_pin_eq_sum` (`Basic.lean:488`) | No `Weighted`: `(pin i a).Z S = ∑_{y : Rest} (∏_{k≠i} μ_k(y_k)) * 1[Avoids S (extend a y)]`. | True by `assignEquiv`, delta substitution, and `Z_pin_eq_sum`'s proof. No division by `μ_i(a)`, so no hidden positivity/support hypothesis. |
| `Z_refinement` (`Basic.lean:319`) | For any `r : Refinement s t`: `t.Z S = s.Z S`. No `Weighted`. | True by fiber reindexing and `sum_weight_comp`; no nonempty-fiber hypothesis. Positive old mass forces a nonempty fiber by the fiber-sum equation; empty fibers are possible only for zero old mass. |
| `Z_atom_split` (`Basic.lean:349`) | Same equality with `π`, `hweight`, `hforbidden` written out. | Literally `Z_refinement` applied to the constructed `Refinement`; not vacuous. It covers all finite-atom splits satisfying the fiber-sum and pullback equations. |
| `pairProb_refinement` (`Basic.lean:356`) | For every `i,j`: `t.pairProb i j = s.pairProb i j`. | True with the all-pair pullback condition. It holds for `i = j` and `i > j` as a formal relation between the defined quantities, though those are outside the paper's pair-budget domain. |
| `budget_iff_of_refinement` (`Basic.lean:381`) | `t.Budget c ↔ s.Budget c`. | True pointwise from `pairProb_refinement`; no hidden hypotheses. |
| `pairProb_pin_of_ne` (`Basic.lean:556`) | If `s.Weighted`, `k,l ≠ i`, `a : s.V i`, then `(s.pin i a).pairProb k l = s.pairProb k l`. | True. `Weighted` is used for normalization `∑ μ_i = 1`; nonnegativity of individual atoms is not needed. This also holds when `k = l` (provided both differ from `i`), though the paper only uses `k < l`. |
| `budget_pin_erase` (`Basic.lean:649`) | If `s.Weighted` and `s.Budget c`, then `(s.pin i a).BudgetOn c (T.erase i)`. | True. The denominator remains `Fintype.card ι`; all pairs in `T.erase i` are pairs not involving `i`, whose pair probabilities are unchanged. Pairs involving `i` are correctly excluded and can violate the old bound. |

The `pairProb = π_ij(E_ij)` statement is **not** itself a Lean theorem; the docs correctly say so. Mathematically, under `Weighted s` and `i ≠ j`, marginalizing all other coordinates gives `∑_{a,b} μ_i(a)μ_j(b)1[E_ij(a,b)] = π_ij(E_ij)`. For `i = j`, `pairProb s i i = ∑_a μ_i(a)1[E_ii(a,a)]` under `Weighted`, which is not the `μ_i ⊗ μ_i` diagonal mass. The current README/audit state both facts. No false claim remains.

## 5. Edge-case audit

| Case | Behavior | Verdict |
|---|---|---|
| Empty `ι` | `Assign` is a singleton; `Weighted` is vacuously true; `Z ∅ = 1` under `Weighted`; `Budget`/`BudgetOn` have no `i<j` pairs. | Harmless; no paper theorem is stated for `n = 0`. |
| Singleton `ι` | No `i<j` pairs; `Avoids` always true; `Z S = 1` under `Weighted`; `Budget`/`BudgetOn` vacuous. | Harmless; paper assumes `n ≥ 2`. |
| `i = j` in `Avoids`/`Budget`/`union_bound` | Every relevant quantifier is guarded by `i < j`. No self-pair or double count. | Correct. |
| `i = j` in `pairProb` | Diagonal event reading the same coordinate twice; not `π_ii`. | Correctly documented; not used by paper-facing budget/union claims. |
| `i > j` in `E`/`pairProb` | `E` is arbitrary per ordered pair; no transpose coherence. Avoidance/budget only use `i < j`. `Refinement.forbidden` requires compatibility for both orientations, stronger than needed. | Correctly documented; representation choice, not a false paper claim. |
| Zero weights / zero-mass atoms | Allowed throughout; `Weighted` requires nonnegativity and total mass one, but no atom-level positivity. `pin` at a zero-mass atom is a formal replacement; `Z_condition` remains valid. | Correct; documentation explicitly limits the conditional-probability interpretation to positive `μ_i(a)`. |
| Negative or unnormalized weights | `Weighted` excludes them. Algebraic identities (`Z_condition`, `Z_pin_eq_sum`, refinement invariance, sum identities) do not need `Weighted` and remain true even for signed/unnormalized data. | No statement claims a probability interpretation without `Weighted`. |
| `c < 0` | For `card ι ≥ 2`, a `Weighted` system with nonnegative pair probabilities cannot satisfy `Budget`; for `card ι ≤ 1` there are no pairs, so it is vacuous. No theorem asserts existence. | No statement error; paper's `0 < c` is not needed for the implications. |
| `c / |ι|` at `|ι| = 0` | Lean's real division by zero is `0`, but no `i<j` pair ever evaluates it; `Budget` is vacuously true. `|ι| = 1` has no pairs either. | Harmless; no hidden division assumption. |
| Empty fiber in `Refinement` | Allowed only when the old atom has mass zero: an empty subtype sum is `0`, so `weights` forces `s.μ_i(a) = 0`. Positive old mass forces a nonempty fiber. | No hidden nonemptiness hypothesis. |
| `s.V i` empty / `V` with empty part | `Weighted` is impossible (sum would be `0 ≠ 1`), so all probability interpretations requiring `Weighted` do not apply. Algebraic identities remain valid. Conditional theorems quantify over `a : s.V i`, so cannot instantiate when empty. | No hidden nonemptiness assumption. |
| `k = l` in `pairProb_pin_of_ne` | Holds when both differ from `i`; event reads one coordinate. | Correct; paper only uses `k < l` for budgets. |

No counterexample to any Lean statement was found.

## 6. Non-vacuity witnesses

These are scratch witnesses, not modifications to the package. Exact files: `Examples.lean` (Lean; exits 0) and `finite_examples.py` / `finite_examples.out` (exact rational enumeration).

### 6.1 Genuine atom-splitting refinement (Lean)

`Examples.lean` constructs two `Weighted` systems on `ι = Fin 2`:

- old `two`: each old value set is `Bool`, weights `1/2` each; `E 0 1 x y` is true only for `x = true ∧ y = true`; all other `E` entries are false;
- new `twoSplit`: each value set is `Bool × Fin 2`, weights `1/4` each; `π i (a,c) = a`; new forbidden relations are the pullback of the old relations.

Each old atom has a fiber equivalent to `Fin 2`, via the explicit `splitFiberEquiv`; the fiber mass is `2 * (1/4) = 1/2`. `splitRef : System.Refinement two twoSplit` is constructed with all fields proved, and then `System.Z_refinement` and `System.pairProb_refinement` are applied. The file proves `two.Weighted` and `twoSplit.Weighted`. Thus the splitting theorem is genuinely inhabited, not vacuous. Exact rational enumeration also gives `Z = 3/4` for both old and new systems.

### 6.2 Conditioning, union bound, and post-conditioning budget (exact enumeration)

Take `ι = Fin 3`, `V_0 = V_1 = {0,1}`, `V_2 = {*}`, weights uniform on parts 0 and 1 and `1` on part 2. Set

```text
E_01(x0,x1) = (x0 = 1 and x1 = 1)
E_02(x0,*)  = (x0 = 1)
E_12(x1,*)  = (x1 = 1)
```

and set other ordered-pair entries to `false` (the paper would transpose the upper-triangular ones). With `c = 3/2`, `c / 3 = 1/2`, and the pair probabilities are

```text
pairProb(0,1) = 1/4,   pairProb(0,2) = 1/2,   pairProb(1,2) = 1/2,
```

so the budget holds. Exact values:

- `Z({0,2}) = 1/2`. Conditioning on `X_0`: `pin(0,0).Z({0,2}) = 1`, `pin(0,1).Z({0,2}) = 0`, and `(1/2)*1 + (1/2)*0 = 1/2`, an instance of `Z_condition`.
- `Z({0,1,2}) = 1/4`. The union-bound instance is `1 - Z = 3/4 ≤ 1/4 + 1/2 + 1/2 = 5/4`; it is strict and non-trivial, with three pair events and no `i = j` term.
- After `pin 0 1` (condition on `X_0 = 1`), `pairProb(0,2) = 1`, exceeding the original `1/2` budget, while `pairProb(1,2) = 1/2` is unchanged and still satisfies the budget. This witnesses both why pairs containing the conditioned part must be excluded and that `budget_pin_erase` has non-trivial remaining pairs when `T` contains at least two other parts.

## 7. Prior review and response audit

### 7.1 F1–F5 status

| Prior finding | Fixed in current docs? | Evidence |
|---|---|---|
| F1: `pairProb = π_ij` needs `Weighted` and `i ≠ j`; factored sum not separately Lean-proved | **Yes** | `README.md:30-35,62-67`; `STATEMENT_AUDIT.md:19`. Explicitly states full-product definition, `Weighted`, `i ≠ j`, paper's `i<j` usage, `i = j` diagonal caveat, and no separate factored theorem. |
| F2: README implied monotonicity in `E` | **Yes** | `README.md:45`: fixed `E`, explicitly says monotonicity in `E` is not formalized. |
| F3: README omitted that `Z_condition` needs no `Weighted` | **Yes** | `README.md:50,73-79`; `STATEMENT_AUDIT.md:82-84`. |
| F4: zero-mass conditioning wording | **Yes** | `README.md:76-81`; `STATEMENT_AUDIT.md:23,85-88`. Positive case is usual conditional probability; zero case is formal only. |
| F5: no transpose coherence and `i ≥ j` outside scope | **Yes** | `README.md:68-72`; `STATEMENT_AUDIT.md:28-33`. |

The response's claim that the F1–F5 fixes touch only README/STATEMENT_AUDIT wording is consistent with the current files.

### 7.2 Snapshot and hash statements

- `REVIEW.md`'s body is unchanged from the original clean-review report; only the header was added. The current README/audit hashes differ from the old hash block, and `MANIFEST.sha256` now lists the new hashes. The header explicitly says the hash/line references describe the pre-correction snapshot; this is not misleading.
- The manifest count changed from 1797 at the clean review to 1799 now because `REVIEW.md` and `RESPONSE.md` were added. This is consistent and current checks pass on 1799.
- The archived review's **F-A count error** is the one non-snapshot factual error: it is not merely a stale hash, but an inaccurate statement about what its own axiom check covered. It should be corrected by a dated erratum or response note rather than silently rewriting the historical body. Because the omitted theorem is standard-axiom-clean, the substantive package conclusion is unaffected.

### 7.3 Response claims verified

`RESPONSE.md`'s build (6673 jobs), `verify_core.py` PASS, manifest regeneration, inclusion of REVIEW/RESPONSE, and documentation-only scope all reproduce. Its statement that no second independent review had been done is accepted; this report is that independent review.

## 8. Evidence labels, scope, and `STATUS.md`/`START_HERE.md`

- `STATUS.md` is untracked in the diff and was not modified. No evidence label changed.
- `README.md:5-7`, `README.md:93-98`, and `STATEMENT_AUDIT.md:97-114` explicitly say that Theorems 1–3, recovery, `Lemma half`, comparison, balanced label systems, asymptotics, `d_n`/`F_n(c)` definitions, and `verify.py` arithmetic are not formalized. Nothing in the package or modified indexes implies otherwise.
- `research/INDEX.md:24` and `OPEN_PROBLEMS.md:74` describe the package as finite-machine-checked only and explicitly list remaining targets. Apart from the broken link (F-B), this is accurate.
- Not updating `START_HERE.md` or `STATUS.md` is acceptable: their current transversal sections refer to the paper and its written proofs, make no claim contradicted by this package, and the package itself states that labels do not change. Linking the new package from `START_HERE.md`/`STATUS.md` would be an optional discoverability improvement, not a scope correction.
- No text implies that the paper's Theorems 1–3 are Lean-verified, or that `verify.py` is covered.

## 9. What is genuinely clean

- Fresh-copy `lake build TransversalFormal`: **PASS**, exit 0, 6673 jobs, both package modules compiled.
- Root `python3 scripts/verify_core.py`: **PASS**, exit 0, ends `CHECKPOINT VERIFICATION: PASS`.
- All 29 theorem/lemma declarations: standard `[propext, Classical.choice, Quot.sound]` only; no `sorryAx`; no custom/native/unsafe declarations.
- Manifest and hash checks: both exit 0; 1799 files.
- Git hygiene: no unexpected tracked changes, no unstaged changes, no nonignored untracked files, no tracked `.lake`.
- No math/Lean statement error, broken proof, serious vacuity, or substantive scope overclaim found. The Lean package itself is clean.

## 10. Prioritized findings and concrete fixes

### F-A — MINOR (evidence/archive accuracy): prior review's "all 28" axiom audit is false; it omitted `System.Budget.budgetOn`

**Locations:** `REVIEW.md:135`, `REVIEW.md:230`, `REVIEW.md:273`, `REVIEW.md:335`; `TransversalFormal/Basic.lean:94`; prior scratch list `.work/transversal_formal_clean_review/AxiomsAll.lean` (28 entries, missing `System.Budget.budgetOn`).

**Evidence:** a theorem/lemma regex over `Basic.lean` yields 27 `theorem` plus 2 `lemma` = 29 declarations. The prior list has 28 and does not include `System.Budget.budgetOn`. My fresh-copy audit of all 29 (`AxiomsAll.lean`, `axioms_all.log`) shows all 29, including `Budget.budgetOn`, depend only on `propext`, `Classical.choice`, and `Quot.sound`.

**Assessment:** The archived review's mathematical conclusion ("no custom axiom, no `sorryAx`") remains true, and the omitted declaration is a one-line helper. This is nonetheless an inaccurate evidence-coverage statement in the archive and should not remain uncorrected. Not BLOCKING because no hidden/unsafe axiom exists and no package theorem or user-facing mathematical claim relies on the missing report.

**Fix:** Add a dated erratum in `RESPONSE.md` or a new erratum file stating that the all-declaration audit was of 29 declarations, not 28, and that `System.Budget.budgetOn` also uses only the three standard axioms. Keep the historical `REVIEW.md` body intact per the repo's no-silent-modification rule (or clearly mark any edit as an erratum). Optionally extend `TransversalFormal.lean`/`CHECK.txt` to print all 29 axiom statements so the archive is self-contained. Regenerate `MANIFEST.sha256` and rerun `verify_core.py`.

### F-B — MINOR (broken documentation link): `OPEN_PROBLEMS.md:74` points to the wrong path

**Location:** `OPEN_PROBLEMS.md:74`.

**Evidence:** the target is `transversal_formal/README.md`, resolved relative to the repository root; that file does not exist (`test -e transversal_formal/README.md` fails). The actual file is `research/transversal_formal/README.md` (`test -e` succeeds). The adjacent link `research/INDEX.md:24` uses the correct relative path from `research/`.

**Fix:** change the target to `research/transversal_formal/README.md` (the displayed label may remain `research/transversal_formal`). Regenerate `MANIFEST.sha256` and rerun `verify_core.py`.

### F-C — MINOR (documentation hypothesis precision): several summaries omit `Weighted`

**Locations:** `STATEMENT_AUDIT.md:49` (`Z_empty`), `:51-52` (`Z_mono`, including the proof-only “only nonnegative weights” remark), `:53-58` (`one_sub_Z_eq`, `union_bound`), `:93-94` (`budget_pin_erase`); `README.md:44-46`, `:51` similarly.

**Evidence:** the actual Lean signatures require `hs : s.Weighted` for `Z_empty` (`Basic.lean:147`), `Z_mono` (`:159`), `one_sub_Z_eq` (`:175`), `union_bound` (`:234`), and `budget_pin_erase` (`:649`). The summaries omit that hypothesis; e.g. `Z_empty` is false for the unweighted one-part Boolean system with both weights `1` (`Z ∅ = 2`, not `1`), so the qualifier matters. Conversely `Z_condition`, `Z_pin_eq_sum`, refinement invariance, and the sum identities genuinely need no `Weighted`, and the docs say so correctly.

**Assessment:** The Lean statement is not missing a hypothesis; only the prose summaries are under-specified. The context of the README model-convention section supplies the probability interpretation, so this is documentation precision, not a false formal theorem. Item 4's “using only nonnegative weights” should be phrased as a proof observation (the formal theorem still assumes `Weighted`), not as the theorem's hypothesis.

**Fix:** add “under `Weighted s`” or an explicit “unless stated otherwise” convention to these summaries, and change the item-4 phrase to “the proof uses only nonnegativity, but the Lean signature assumes `Weighted`.” This prevents a reader from trying to apply an unweighted instance. No Lean change is required.

### NIT — optional improvements

- `CHECK.txt` and `TransversalFormal.lean` print axioms only for eight selected root declarations. That is accurate as written, but adding the all-29 report (or a documented all-declaration command) would make the package's own evidence self-contained and avoid the F-A kind of omission.
- `START_HERE.md` and `STATUS.md` do not link the new finite package. Not updating them is acceptable and creates no contradiction; a short link under the transversal section would improve discoverability.

## 11. Reviewed declaration inventory

All 29 theorem/lemma declarations, in source order (exact line numbers in `declarations.txt`):

```text
IndependentTransversal.sum_fun_prod
IndependentTransversal.sum_delta
IndependentTransversal.sum_delta_mul
IndependentTransversal.System.Budget.budgetOn
IndependentTransversal.System.sum_weight_eq_one
IndependentTransversal.System.weight_nonneg
IndependentTransversal.System.Z_nonneg
IndependentTransversal.System.Z_le_one
IndependentTransversal.System.pairProb_nonneg
IndependentTransversal.System.pairProb_le_one
IndependentTransversal.System.Z_empty
IndependentTransversal.System.Avoids.mono
IndependentTransversal.System.Z_mono
IndependentTransversal.System.one_sub_Z_eq
IndependentTransversal.System.avoid_indicator_le
IndependentTransversal.System.union_bound
IndependentTransversal.System.sum_weight_comp
IndependentTransversal.System.Z_refinement
IndependentTransversal.System.Z_atom_split
IndependentTransversal.System.pairProb_refinement
IndependentTransversal.System.budget_iff_of_refinement
IndependentTransversal.System.weight_assignEquiv_symm
IndependentTransversal.System.pin_weighted
IndependentTransversal.System.weight_pin_assignEquiv_symm
IndependentTransversal.System.Z_pin_eq_sum
IndependentTransversal.System.Z_condition
IndependentTransversal.System.extendAssign_apply_ne
IndependentTransversal.System.pairProb_pin_of_ne
IndependentTransversal.System.budget_pin_erase
```

Every one was checked by the fresh build and by the all-declaration `#print axioms` run.

## 12. Evidence and artifact index

All paths below are under `.work/transversal_formal_adversarial_review/` (ignored, never staged):

- `REPORT.md` — this report.
- `snapshot.txt`, `hashes.txt`, `env.txt` — snapshot, hashes, environment.
- `fresh_build.log`, `fresh_build.exit` — isolated Lake build.
- `verify_core.log`, `verify_core.exit` — repository verification.
- `axioms_all.log`, `axioms_all.exit`, `AxiomsAll.lean` — all 29 `#print axioms`.
- `forbidden_scan.log`, `declarations.txt` — scan and declaration inventory.
- `manifest_check.log`, `update_manifest_check.log` and their `.exit` files — manifest checks.
- `git_hygiene.txt`, `final_git.txt` — git and ignore-state records.
- `Examples.lean`, `examples.log`, `examples.exit` — Lean splitting/non-vacuity witness (exit 0).
- `finite_examples.py`, `finite_examples.out` — exact rational conditioning/union/budget checks.
- `pkg/` — fresh source copy and its isolated build outputs (shared Mathlib cache symlink only).
- `TestInstances.lean`, `test_instances.log` — scratch typeclass probe (not a package claim).

No tracked file, package file, or git index entry was modified by this review.
