> Archived copy of the clean-context review report originally written to
> `.work/transversal_formal_clean_review/REPORT.md` on 2026-12-30. The file
> hashes and line references in this report describe the snapshot **before**
> the documentation-only corrections recorded in [RESPONSE.md](RESPONSE.md).
> Raw logs remain in the untracked `.work/transversal_formal_clean_review/`
> directory and are not part of this archive.

# Independent clean-context referee report: `research/transversal_formal/`

Date: 2026-12-30 (UTC). Reviewer: clean-context subagent (`clean-review`), working only from the files and fresh commands below. No prior conversation was assumed.

## Verdict

**PASS WITH CORRECTIONS.**

No mathematical or Lean statement error, no broken proof, no build or hygiene failure, and no substantive scope overclaim was found. The finite avoidance-probability calculus is faithfully formalized and the package builds and audits cleanly. The corrections are minor documentation-precision items listed in §8; none changes the mathematical content or blocks the package.

## 1. Reviewed snapshot

- Repository: `/Users/gwr0-0/GitHub/squarefree-covering-multiplicity`
- Branch: `main`
- HEAD: `8d2f1f07428507a87744a504aa3d8f139c4f7f14d876ab72c31c7b5f1391dd9b`
- HEAD subject: `Archive all-slab thresholds and finite p=13/p=17 bounds`
- The package is **staged but not committed**. The complete `git status --short` at review time was:

```text
M  MANIFEST.sha256
M  OPEN_PROBLEMS.md
M  research/INDEX.md
A  research/transversal_formal/CHECK.txt
A  research/transversal_formal/README.md
A  research/transversal_formal/STATEMENT_AUDIT.md
A  research/transversal_formal/TransversalFormal.lean
A  research/transversal_formal/TransversalFormal/Basic.lean
A  research/transversal_formal/lake-manifest.json
A  research/transversal_formal/lakefile.toml
A  research/transversal_formal/lean-toolchain
```

- `git diff --name-only` (unstaged) was empty; `git ls-files --others --exclude-standard` was empty. No unexpected tracked file is modified.
- The staged diff contains only the three expected documentation/manifest changes plus the eight new package files.
- The reviewed package hashes (all equal both the current files and the entries in `MANIFEST.sha256`) are:

```text
d9b73c7ae1252e2ca9c4d781c10cd07d4e2754448b0c71bc6067127a9a967a07  research/transversal_formal/CHECK.txt
e9c727570fd9833e7e86e77c04ae4494584891df3c6dd6b0a0cce72ad7afa898  research/transversal_formal/README.md
00d7fc6197ca4a23cfbce93d0eba2f7faf4c366df302bb14ed5e9df21d4f1548  research/transversal_formal/STATEMENT_AUDIT.md
757fa4a21a561805dc160f2f9f40af53cae0bc03544b08179439e18403db4e9a  research/transversal_formal/TransversalFormal/Basic.lean
6cf655cf8ee436db3c6af647d6c9cb0f766b6e06c1f58c6f3112c72eae9e6012  research/transversal_formal/TransversalFormal.lean
26d6639802b784027e0ca03895a656f6ce0986771fc72d0f386e7e6cc9061b90  research/transversal_formal/lake-manifest.json
21c00bab53f1a7c6e62d598e098fb6ce9fedfac2341e475f18f5a92d2eb35788  research/transversal_formal/lakefile.toml
8fb7c58358b1b6d48fcc33c9b1346e0b3e1e0fca517e1e3c0f8d36860b75c205  research/transversal_formal/lean-toolchain
```

- `.lake` is not tracked. It is ignored by the local `.git/info/exclude:8:.lake` (not by the tracked `.gitignore`); `.work/` is ignored by `.gitignore:5`. The package's `.lake/packages` is a symlink to `../../../.work/scal37/.lake/packages`. Thus the README/CHECK statements that the cache link is uncommitted and not part of the distribution are accurate.

## 2. Environment and exact commands

Versions resolved from `research/transversal_formal/` (where the pinned `lean-toolchain` is found):

```text
lean-toolchain: leanprover/lean4:v4.37.1
Lake version 5.0.0-src+6be762c (Lean version 4.37.1)
Lean (version 4.37.1, arm64-apple-darwin24.6.0, commit 6be762c4573d467cf3159beda61a8e74cc269a36, Release)
Python 3.15.3
```

`PATH` needs `$HOME/.elan/bin` for the following commands. From the repository root there is no project toolchain, so `lake`/`lean` were run from the package (or the copied package) directory.

### 2.1 Fresh-copy build

I copied the package sources and manifest, removed the copied `.lake`, and made a new `.lake` containing only a symlink to the existing shared Mathlib cache. No previous package build artifacts were present in the copy, so the package itself had to compile from source. (Mathlib and its dependencies were reused from the existing cache, not rebuilt; this is not a fully disconnected from-scratch Mathlib build, and no network was used.)

```sh
export PATH="$HOME/.elan/bin:$PATH"
ROOT=/Users/gwr0-0/GitHub/squarefree-covering-multiplicity
OUT="$ROOT/.work/transversal_formal_clean_review"
mkdir -p "$OUT/pkg/.lake"
cp -R "$ROOT/research/transversal_formal/." "$OUT/pkg/"
rm -rf "$OUT/pkg/.lake"
mkdir -p "$OUT/pkg/.lake"
ln -s "$ROOT/.work/scal37/.lake/packages" "$OUT/pkg/.lake/packages"
cd "$OUT/pkg"
/usr/bin/time -p lake build TransversalFormal
```

Result: **exit 0**. Key output (log: `fresh_build.log`):

```text
✔ [6669/6673] Built TransversalFormal.Basic (43s)
ℹ [6671/6673] Built TransversalFormal (2.5s)
...
Build completed successfully (6673 jobs).
real 106.68
```

The package was recompiled (`TransversalFormal.Basic` and the root `TransversalFormal`); job count `6673` matches `CHECK.txt` exactly. The build emitted the eight `#print axioms` lines below, all with exactly `[propext, Classical.choice, Quot.sound]`.

### 2.2 `verify_core.py`

```sh
cd /Users/gwr0-0/GitHub/squarefree-covering-multiplicity
python3 scripts/verify_core.py
```

Result: **exit 0**, elapsed 156.09 s. The final script output (before the `/usr/bin/time` trailer) is:

```text
CHECKPOINT VERIFICATION: PASS
```

Its first check reported `[PASS] manifest integrity: 1797 files` (log: `verify_core.log`).

### 2.3 Forbidden-declaration scan

Run in `research/transversal_formal`:

```sh
grep -nE '^\s*(private\s+|protected\s+)?(axiom|unsafe)\b|\bsorry\b|\badmit\b|\bnative_decide\b' \
  TransversalFormal/Basic.lean TransversalFormal.lean
```

Result: **no output, exit 1** (no match), exactly as `CHECK.txt` says. A broader scan for `impl`, `implemented_by`, `extern`, `run_cmd`, `macro`, `elab`, `partial`, `opaque`, custom `axiom`/`constant` also found no hits (log: `forbidden_scan.log`).

### 2.4 Manifest

```sh
sha256sum -c MANIFEST.sha256
```

Result: **exit 0**, all 1797 entries `OK`, including the eight package files and the modified `OPEN_PROBLEMS.md` and `research/INDEX.md` (log: `manifest_check.log`).

### 2.5 Extra all-declaration axiom check

I wrote only-scratch `.work/transversal_formal_clean_review/AxiomsAll.lean` importing `TransversalFormal.Basic` and ran `#print axioms` for **28** declarations (all theorems/lemmas in `Basic.lean`, including those not in the root file). Command:

```sh
cd "$OUT/pkg"
lake env lean ../AxiomsAll.lean
```

Result: **exit 0**; every declaration depends on exactly `[propext, Classical.choice, Quot.sound]`. Log: `axioms_all.log`. No `sorryAx`.

## 3. Per-file review notes

### `TransversalFormal/Basic.lean` (663 lines; read in full)

- Lines 18–33: `System` (value types with `Fintype`/`DecidableEq`, real weights, all-ordered-pairs relation `E`), `Assign`, and the `Fintype` instance for assignments.
- Lines 65–92: `weight`, `Avoids`, `Z`, `Weighted`, `pairProb`, `Budget`, `BudgetOn`. The definitions match the stated objects. `Avoids` quantifies only over `i ∈ S`, `j ∈ S`, `i < j`; it never reads `E i j` for `i ≥ j`.
- Lines 94–257: normalization, nonnegativity, `Z ≤ 1`, `Z(∅)=1`, monotonicity, the complement identity, the indicator inequality, and `union_bound`. Proofs are algebraic/Finite-sum arguments with no hidden assumptions beyond those in the signatures.
- Lines 259–389: `Refinement`, `fiberEquiv`, weighted change of variables, refinement invariance of `Z` and `pairProb`, and budget invariance. No normalization, nonnegativity, or nonempty-fiber hypothesis is needed for the change-of-variables identity.
- Lines 392–656: `Rest`, `assignEquiv`, the one- and two-coordinate weight factorizations, `pin`, `pin_weighted`, the conditioned `Z` expansion, `Z_condition`, and the post-conditioning pairwise/budget results.
- No `sorry`, `admit`, `native_decide`, `unsafe`, custom axioms, or suspicious declaration/elaboration escapes.

### `TransversalFormal.lean` (16 lines)

- Imports `TransversalFormal.Basic` and prints axioms for eight declarations. It adds no mathematical claim beyond those already in `Basic.lean`. The eight lines reproduced in `CHECK.txt` match the fresh build exactly.

### `README.md`

- Scope language is consistently "finite calculus only"; explicitly excludes Theorems 1–3, recovery, comparison, balanced labels, asymptotics, and `verify.py` checks. Model-convention section is largely accurate (with the wording/precision findings below).
- Fresh-build instructions, toolchain pins, and the untracked cache-link disclosure match the actual setup.
- The claim that the `.lake/packages` symlink reuses the shared cache and that dependencies are fetched per manifest on a clean reproducibility run is accurate.

### `STATEMENT_AUDIT.md`

- The object table is an honest translation record. It explicitly says `pairProb` is the full-product-measure expectation and that no separate factored `pairMass` definition is introduced (line 19), and that `Z_condition` does not require `Weighted` (lines 73–77).
- The "deliberately not included" list matches the prompt's excluded scope; no claim of formalizing Theorems 1–3 or changing `STATUS.md` labels.
- The remark that arbitrary finite atom splittings are the intended special case of `Refinement` is correct.

### `CHECK.txt`

- Accurately records the command, Lean/Mathlib versions, successful build with 6673 jobs, all eight axiom lines, the no-match scan (and exit-1 convention), and the finite scope. The job count happened to reproduce exactly, so there is no stale-count issue.

### `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`

- Consistent Lean 4.37.1 / Mathlib v4.37.1 pins; the fresh build resolved them successfully. No issue.

## 4. Mathematical fidelity (Task A)

### `Avoids` and `Z`

- `Avoids s S x` is
  `∀ i ∈ S, ∀ j ∈ S, i < j → ¬ E i j (x i) (x j)`.
  This counts exactly the forbidden pairs internal to `S` in one orientation, as in the paper. `E` on pairs with `i ≥ j` is never consulted. ✓
- `Z s S = ∑_{x : ∏ V_i} (∏_i μ_i(x_i)) · 1[Avoids S x]`.
  This is the full product weight over all coordinates with an event indicator that depends only on `S`. Under `Weighted s`, each coordinate outside `S` sums to one, so it equals the paper's `Z(S)`. Under `Weighted`, `Z s ∅ = 1`. ✓
- The documentation should (and does, in the audit) be read with that `Weighted` hypothesis; without it `Z` is a weighted sum, not necessarily a probability. The README's object line is slightly compressed (see F1/context), but no theorem misuses the unweighted case.

### `pairProb`

- Definition (line 84):
  `pairProb s i j = ∑_{x : ∏ V_k} weight s x · 1[E i j (x i) (x j)]`.
  This really is the full product-measure expectation of the cylinder event read from coordinates `i` and `j`.
- If `Weighted s` and `i ≠ j`, marginalizing all other coordinates gives
  `pairProb s i j = ∑_{a : V_i} ∑_{b : V_j} μ_i(a) μ_j(b) · 1[E i j a b] = π_ij(E_ij)`.
  Thus it is mathematically the correct paper quantity on the paper's domain `i < j` (or any `i ≠ j`). ✓
- At `i = j`, however, the identification with a product measure `π_ii` is **not** true: the event reads one coordinate twice, and `pairProb s i i = ∑_a μ_i(a)·1[E i i a a]` under `Weighted`, not `∑_{a,b} μ_i(a)μ_i(b)·1[E i i a b]`. Example: one part, `V={0,1}`, uniform weights, `E(0,0)=true` only. Then `pairProb = 1/2`, while the product-measure mass on the diagonal event would be `1/4`. This is harmless to the package because `Budget`, `Avoids`, and `union_bound` only use `i < j`; `pairProb i i` is never used for a paper claim. It is a documentation-precision issue only (F1).
- The factored two-coordinate sum is **not** separately stated as a Lean theorem. The audit honestly says no separate `pairMass` is defined. The identity follows by finite marginalization, but if a literal machine-checked equality is wanted, it would be a short additional lemma. Its absence does not make the current definition wrong.
- For `i > j`, `System.E` is not required to be the transpose of `E j i`. Again, no paper-facing theorem uses `i > j`; this is a representation choice, not a false formalization (F5, nit).

### `Budget` and `BudgetOn`

- `Budget s c` is `∀ i j, i < j → pairProb s i j ≤ c / (Fintype.card ι : ℝ)`. With `ι = Fin n` this is the paper's `π_ij(E_ij) ≤ c/n` for all `i<j`, under `Weighted s`. ✓
- `BudgetOn s c T` restricts the same inequality to `i,j ∈ T` with `i<j`. ✓
- Neither definition assumes `Weighted`; as abstract inequalities they are well-formed. The meaningful probability interpretation again uses `Weighted`. All theorems that need normalization assume it.
- Paper assumption `n ≥ 2` is not imposed. For `card ι = 0` or `1` there are no `i<j` pairs, so `Budget` is vacuous; for card 0 the term `c / 0` is Lean's junk `0`, but no quantifier ever sees it. No theorem is affected (see §6).

### `Refinement` / arbitrary atom splitting

- `Refinement s t` supplies coordinate maps `π_i : V'_i → V_i`, the fiber-sum condition
  `∑_{y : π_i y = a} μ'_i(y) = μ_i(a)`, and the pullback condition
  `t.E i j x y ↔ s.E i j (π_i x)(π_j y)`.
- This is exactly the paper's atom-splitting operation: every old atom `a` is replaced by a finite fiber of new atoms whose masses sum to `μ_i(a)`, and all incidences with other parts are duplicated through the old atom. It is also more general than the paper in two harmless ways: it permits nonnormalized/signed weights (the `Z` identity is purely algebraic), and it states the relation condition for all ordered pairs `i,j`, while the avoidance event only needs `i<j`.
- **No hidden nonemptiness, positivity, or normalization hypothesis is required for `Z_refinement`.** If an old atom has positive mass, the fiber-sum equation forces its fiber to be nonempty; an empty fiber is possible only when the old mass is zero (sum over empty = 0), consistent with the README's retained-zero-mass convention. The paper discards zero-mass atoms, so every paper atom has a nonempty fiber. ✓
- `Z_atom_split` is literally `Z_refinement` with the three data fields written out. It is not vacuous: the change of variables is proved in `sum_weight_comp` via `fiberEquiv`.
- `pairProb_refinement` and `budget_iff_of_refinement` correctly preserve forbidden masses and the `c/card ι` budget. ✓

### `pin` and conditioning

- `pin s i a` keeps `V`, `E`, and all other coordinates' weights and replaces only `μ_i` by the Dirac mass at `a`. This is the correct formal operation for conditioning on `X_i = a`. ✓
- Under `Weighted s`, `(pin s i a).Weighted` holds (`pin_weighted`). For `μ_i(a) > 0`, `(pin s i a).Z S` is the conditional avoidance probability given `X_i = a`, because the joint probability of `Avoids S ∧ X_i=a` is `μ_i(a)·(pin s i a).Z S`. For `μ_i(a)=0` it is a formal pin, not a classical conditional probability; the algebraic identity still holds. See F4 for the wording caveat. ✓
- `Z_condition`:
  `s.Z S = ∑_{a : V_i} s.μ i a * (s.pin i a).Z S`.
  This holds **without** `Weighted s`, because it is a termwise algebraic identity from splitting the `i`-coordinate. The audit states this correctly (lines 73–77); the README does not mention the no-`Weighted` fact (F3). There is no hidden `Weighted` hypothesis in the Lean signature.
- `budget_pin_erase` claims only `(s.pin i a).BudgetOn c (T.erase i)` from `s.Weighted` and `s.Budget c`. This is the correct scope: pairs among other parts are unchanged by conditioning (`pairProb_pin_of_ne`), while pairs involving `i` need not retain the original budget. Example: two parts, `c=1/2`, `V_1={a,b}`, `V_2={*}` with `μ_1(a)=1/4`, `μ_1(b)=3/4`, and only `E_12(a,* )` forbidden. Then `π_12(E)=1/4=c/2` respects the budget, but after pinning `X_1=a`, the pair probability `(pin 1 a).pairProb 1 2 = 1`, far above `1/4`. So excluding `i` is necessary, not an underclaim. ✓

## 5. Statement and proof correctness (Task B)

All declarations in the package were typechecked by the fresh build; the eight root `#print axioms` reports and all 28 declarations' axiom reports contain only the standard three axioms. I also inspected the proof scripts for the focus list. No semantic or counterexample bug was found.

- **`Z_empty`**: `Avoids ∅` is true for every assignment; `Z ∅` reduces to the total weight, which is one by `Weighted`. Correct.
- **`Z_mono`**: for `S ⊆ T`, `Avoids T x → Avoids S x`; terms with `weight ≥ 0` give `Z T ≤ Z S`. The proof only uses nonnegativity, as the audit says (the signature nevertheless assumes `Weighted`). Correct.
- **`Z_nonneg`, `Z_le_one`, `pairProb_nonneg`, `pairProb_le_one`**: each term is nonnegative; upper bounds use the indicator ≤ 1 and `sum_weight_eq_one`. Correct.
- **`one_sub_Z_eq`**: uses `1 = ∑ weight` and splits each term into `weight·1` and `weight·indicator`; the complement indicator is exactly `if Avoids then 0 else 1`. Correct.
- **`avoid_indicator_le`**: if avoiding, the indicator is 0 and the double sum is a nonnegative sum; if not avoiding, a violating pair with `i<j` in `S` contributes 1, and the double sum is at least that term. Correct.
- **`union_bound`**: exchanges finite sums and identifies the inner sum with `pairProb`; the `if i<j` guard ensures each unordered pair is counted once (no double counting). The exact statement is `1 - Z S ≤ ∑ i∈S ∑ j∈S if i<j then pairProb i j else 0`. Correct.
- **`fiberEquiv`, `sum_weight_comp`**: fiberwise reindexing of full assignments, then `sum_fun_prod` on the dependent product of fibers. The weight-sum on each fiber is exactly the old weight. The identity is linear and needs no probability hypotheses. Correct.
- **`Z_refinement`, `Z_atom_split`**: avoidance is invariant under pullback (only pairs with `i<j` are inspected, using the `forbidden` iff), then apply `sum_weight_comp` to the indicator test function. Correct.
- **`pairProb_refinement`, `budget_iff_of_refinement`**: same argument with the `E i j` indicator; the budget equivalence follows pointwise for all `i<j`. Correct.
- **`Rest`, `assignEquiv`**: `Assign s ≃ V_i × Rest s i`; left/right inverse proofs account for the `k=i` vs `k≠i` cases. Correct.
- **Weight factorization lemmas**: `weight_assignEquiv_symm` splits the product at `i` using `mul_prod_erase` and `prod_subtype`; `weight_pin_assignEquiv_symm` replaces the `i`-factor by the delta and leaves the remaining product. Correct.
- **`Z_pin_eq_sum`**: reindexes by `assignEquiv`, splits the product sum, substitutes the delta weights, and uses `sum_delta_mul` to evaluate at `a`. No `Weighted` assumption is needed. Correct.
- **`Z_condition`**: expands `s.Z S` by `assignEquiv`, replaces `(pin).Z` with the remaining-coordinate sum, and matches the `μ_i(a)` factor weight-for-weight. Pure algebra; no normalization. Correct.
- **`pin_weighted`**: at coordinate `i`, weights are `1` at `a` and `0` elsewhere (nonnegative, sum 1); other coordinates are unchanged. Correct.
- **`pairProb_pin_of_ne`**: for `k,l ≠ i`, the `E k l` indicator is independent of the `i` coordinate; the proof expands `pairProb` with `assignEquiv`, collapses the delta at `a`, and uses `∑_b μ_i(b)=1`. It uses `Weighted` only through the normalization of `μ_i` (nonnegativity is not needed). Correct. The statement also remains true when `k=l` (as long as both differ from `i`), though the paper's domain of interest is `k<l`.
- **`budget_pin_erase`**: for `k,l ∈ T.erase i`, `pairProb_pin_of_ne` gives equality, and the original `Budget` gives the desired inequality. Correct.

No proof step needs a secret hypothesis; no theorem is trivially true except in the harmless degenerate cases analyzed below. No counterexample to any Lean statement was found.

## 6. Edge-case analysis

| Case | Effect | Verdict |
|---|---|---|
| `ι` empty | `Assign` is a singleton; `Z S = 1` (`S=∅`); `Budget`/`BudgetOn` have no pairs; `c/0` is Lean junk `0` but is never evaluated under a quantifier. | Harmless; no paper claim for `n=0`. |
| `ι` one part | No `i<j` pairs; `Avoids` is always true; `Z S=1`; budget vacuous; `budget_pin_erase` gives vacuity. | Harmless; paper assumes `n≥2`. |
| `i = j` in `Avoids`/`Budget`/`union_bound` | Excluded by all `i<j` guards. | Correct; no self-pair or double counting. |
| `i = j` in `pairProb` | Lean value is `∑_a μ_i(a)[E i i a a]` (under `Weighted`), not a `μ_i⊗μ_i` mass. It is not used by any paper-facing claim. | Documentation precision issue only (F1). |
| Duplicate pairs | `S` is a `Finset`; only the orientation with `i<j` contributes. | No double counting. |
| Zero weights | All definitions and proofs use only nonnegativity/linearity; no positive-atom hypothesis. | Allowed, as documented. |
| Zero-mass atom `a` in `pin` | Formal pin is defined; `Z_condition` holds; the conditional-probability reading is undefined classically. | Statement correct; docs need a wording caveat (F4). |
| `Refinement` empty fiber | Allowed only when the old atom has mass 0, because the sum over an empty fiber is 0. Positive old mass forces a nonempty fiber. | No hidden nonemptiness. |
| `Refinement` signed/unnormalized weights | `Z_refinement` is still true algebraically. If `t` is to be a probability system, `Weighted t` must be assumed separately; for nonnegative splittings of a `Weighted` system it follows from fiber sums. | The Lean theorem is stronger, not weaker; docs' mass-splitting description is safe. |
| `Refinement.forbidden` for all ordered pairs | Stronger than the paper's `i<j` need; a paper system extended by transpose relations satisfies it for genuine splittings, and every used pair is `i<j`. | Harmless extra generality/burden (F5, nit). |
| `c < 0` | For `card ι ≥ 2`, no `Weighted` system can satisfy `Budget` since `pairProb ≥ 0 > c/n`; implications using `Budget` are vacuous. For `card ι ≤ 1` there are no pairs, so vacuous. | Not a statement error; paper restricts `0<c`. |
| `Budget` for `i=j` | Not quantified (`i<j` only). | Correct. |

## 7. Build, axioms, scan, manifest, and git hygiene (Task C)

- **Fresh build:** succeeded, exit 0, from a copy with no package build artifacts; both package modules were compiled. Reused shared Mathlib cache via symlink; not a network/from-scratch Mathlib rebuild. Exact command/version/output in §2.1.
- **`verify_core.py`:** exit 0, ended `CHECKPOINT VERIFICATION: PASS`, manifest integrity `[PASS] manifest integrity: 1797 files`.
- **Forbidden scan:** no matches (exit 1); matches `CHECK.txt`'s description.
- **Axiom output:** all eight declarations in `TransversalFormal.lean` printed exactly `[propext, Classical.choice, Quot.sound]`, matching `CHECK.txt`; additionally all 28 theorem/lemma declarations in `Basic.lean` do as well. No `sorryAx`.
- **Manifest:** `sha256sum -c MANIFEST.sha256` exit 0; all files OK; package and modified docs included.
- **Git:** only the expected three modified tracked files and eight added package files are staged; no unstaged changes; no nonignored untracked files. No staging/commit/index modification was performed by this review. `.lake` is untracked and ignored via local `.git/info/exclude`.

## 8. Prioritized findings

No blocking, major, or substantive mathematical findings. All findings below are minor documentation-precision items.

### F1 — Minor: `pairProb = π_ij(E_ij)` needs `Weighted` and `i ≠ j` (and is not a separately proved factored sum)

- **Locations:** `research/transversal_formal/README.md:30-31`, `README.md:58-60`, `STATEMENT_AUDIT.md:19`.
- **Issue:** The README's object bullet says `pairProb s i j` is "the probability ... i.e. the paper's `π_ij(E_ij)`"; the model-convention bullet says "when computed against the product measure, `pairProb s i j` is `π_ij(E_ij)`"; the audit row identifies the same without explicitly qualifying `i<j`/`i≠j`. The identification holds for `Weighted s` and `i ≠ j` (the paper uses `i<j`). At `i=j`, Lean's `pairProb i i` is the single-coordinate diagonal sum, not a `μ_i⊗μ_i` mass (explicit example in §4). Also, the factored two-coordinate sum identity is not a separate Lean theorem; the audit is honest that no separate `pairMass` is defined, but the README's "is π_ij" wording is stronger than what is machine-checked.
- **Concrete fix:** In both the README object bullet and the audit table row, write explicitly: "For `Weighted s` and `i ≠ j` (in particular `i<j`), `pairProb s i j = π_ij(E_ij)` by marginalization of the other coordinates. The factored sum over `V_i × V_j` is not separately stated as a Lean theorem; `pairProb` is defined as the full-product expectation. `pairProb s i i` is not interpreted as a product-measure mass and is outside the paper's usage." Optionally add the short Lean lemma for the factored sum to make the identification fully machine-checked.
- **Why minor:** Every paper-facing statement uses `i<j`; the semantic gap is a routine marginalization; the audit already discloses the full-product definition and lacks only the explicit domain qualifier. No theorem is wrong.

### F2 — Minor: README's `Z_mono` summary suggests monotonicity in the forbidden relation `E`, which is not formalized

- **Location:** `research/transversal_formal/README.md:41`.
- **Issue:** The table row reads "禁配集合变大（或部的集合变大）时避让概率下降" ("when the forbidden set grows (or the set of parts grows), the avoidance probability decreases"). `Z_mono`/`Avoids.mono` formalize only the second monotonicity, `S ⊆ T` with the relation `E` fixed. No theorem varies `E` to a larger forbidden relation. The audit (lines 43–45) states the actual content correctly.
- **Concrete fix:** Replace with "部的集合 `S` 变大时避让概率下降（固定 `E`；未形式化对 `E` 的单调性）" or simply "`Avoids` 在更小的部集上成立；`Z(S)` 关于 `S` 反单调". If the `E`-monotonicity is desired, state and prove it separately.
- **Why minor:** The actual Lean theorem and audit are correct; only the README's parenthetical is ambiguous/overbroad.

### F3 — Minor: README does not record that `Z_condition` is purely algebraic / needs no `Weighted`, while the audit does

- **Locations:** `research/transversal_formal/README.md:46` and `README.md:61-64`; contrast `STATEMENT_AUDIT.md:73-77`.
- **Issue:** The task's description ("README correctly says `Z_condition` is purely algebraic and not needing `Weighted`") is not fully borne out: the **audit** says this correctly (lines 73–77), but the README does not mention it. The README table row only says "conditioning identity." This is an omission, not a false statement; it makes the two documents less consistent than the audit's careful wording.
- **Concrete fix:** Add to the README table row and/or the `pin` model bullet: "`Z_condition`（以及 `Z_pin_eq_sum`）不假设 `Weighted`；它是逐项代数恒等式；`Weighted` 只用于条件概率解释/归一化." (The Lean signatures confirm this.)
- **Why minor:** The formal statement is correct and the audit records the qualification; only README documentation completeness is affected.

### F4 — Minor (terminology): "conditioning on `X_i = a`" for zero-mass atoms

- **Locations:** `research/transversal_formal/README.md:54-55`, `README.md:61-64`; `STATEMENT_AUDIT.md:23`, `STATEMENT_AUDIT.md:73-77`.
- **Issue:** The package explicitly retains zero-mass atoms, but the docs describe `pin s i a` as "conditioning on `X_i = a`" without noting that `μ_i(a)=0` is a null event. The pin operation and the identity are well-defined for every `a`; the probabilistic conditional-probability interpretation requires `μ_i(a)>0`.
- **Concrete fix:** Add "（当 `s.μ i a > 0` 时这是通常意义下的条件概率；`s.μ i a = 0` 时 `pin` 仍是一个形式上的单点替换，`Z_condition` 仍作为代数恒等式成立）" to the `pin` convention in README and the conditioning row/notes in the audit.
- **Why minor:** No mathematical statement is false; the identity itself holds for all `a`. It is only the word "conditioning" that needs the support caveat.

### F5 — Nit / optional: no transpose coherence for `E`, and `pairProb i i` / `i>j` are outside the paper's domain

- **Locations:** `research/transversal_formal/TransversalFormal/Basic.lean:18-23`, `Basic.lean:82-84`; README/audit object descriptions.
- **Issue:** The paper sets `E_ji = E_ij^T`; Lean's `System.E` is an arbitrary relation for every ordered pair. `pairProb i j` for `i>j` or `i=j` therefore has no direct paper counterpart (for `i>j` the transpose relation is not enforced; for `i=j` the event is diagonal, as in F1). Every theorem that carries paper meaning only uses `i<j`, so no verified claim is affected. `Refinement.forbidden` demands relation compatibility for all ordered pairs, a stricter hypothesis than the `i<j` avoidance event needs.
- **Concrete fix (optional):** Document that `E i j` is meaningful for `i<j` and that the extra entries are unconstrained / unused; or add a predicate/assumption `∀ i j, E i j x y ↔ E j i y x` and restrict paper-facing discussion accordingly. No Lean change is required for the stated scope.
- **Why nit:** Purely representational; all conclusions used for the paper are on `i<j`.

## 9. Additional scope and consistency checks (no findings)

- **Scope consistency:** `README.md`, `STATEMENT_AUDIT.md`, `CHECK.txt`, `research/INDEX.md` (new bullet at line 24), and `OPEN_PROBLEMS.md:74` all describe the package as finite avoidance-probability calculus only. None claims to formalize paper Theorems 1–3, recovery, `Lemma half`, comparison, balanced label systems, asymptotics, or `verify.py` finite checks; `STATEMENT_AUDIT.md:86-103` and `README.md:70-81` explicitly disclaim them.
- **Evidence labels:** No file claims a `STATUS.md` evidence label changed; `git status` confirms `STATUS.md` is untouched. The package makes no "Lean-verified" claim about the main transversal theorems.
- **`START_HERE.md` / `STATUS.md`:** Not updated. Their current transversal sections describe the paper and written proofs, not this Lean package; there is no statement contradicting the package. The omission is acceptable for a finite-calculus formalization package; adding a link would be an optional discoverability improvement, not a scope defect.
- **`d_n` wording:** The audit's statement that the refinement framework covers the arbitrary finite splittings used in the definition of `d_n`, while explicitly not defining `d_n` or the distance itself, is honest; I found no overclaim of the stability theorem.
- **`STATEMENT_AUDIT.md:19` honesty:** It explicitly says the full-product-measure expectation is used and no separate factored sum is defined; this is the kind of disclosure the task asked for. Finding F1 asks only for the missing `i<j`/`Weighted` qualifier and the note that the factored identity is not separately proved.
- **Cache/ignore reality:** The README's `./.lake/packages` symlink description and `CHECK.txt`'s "untracked link" wording match reality. `.lake` is ignored via local `.git/info/exclude`; `.work` is ignored via `.gitignore`. No tracked build artifacts are present.

## 10. Evidence and logs

All review artifacts are under `.work/transversal_formal_clean_review/` (ignored, never staged):

- `REPORT.md` — this report.
- `pkg/` — independent source copy used for the fresh build (plus `.lake/packages` symlink and build outputs).
- `fresh_build.log` — full Lake build output and timing.
- `verify_core.log` — full `verify_core.py` output.
- `manifest_check.log` — `sha256sum -c MANIFEST.sha256` output and exit status.
- `forbidden_scan.log` — exact scan command, empty match output, exit status.
- `axioms_all.log`, `AxiomsAll.lean` — all-28-declaration `#print axioms` output.
- `git_status.txt`, `staged_files.txt`, `env.txt` — snapshot/environment records.

No tracked file, no package file, and no git index entry was modified, staged, committed, or pushed by this review.
