# p11-row3152: full closure of row 3152 by a 138-orbit line disjunction

Date 2026-12-28. Fresh-context subagent `p11-row3152`. All new files are in
`.work/p11_row3152/`. No Git-tracked file was modified, staged, added,
committed or pushed (`git status --short --branch` showed only the branch
line). Nothing here concerns the official Erdos--Selfridge / Erdos #7
problem.

## 0. Headline

**Row 3152 of the n=36, K=4, p=11, r=5 shape classification is closed.**
This is a full-row closure, not a residual-completion branch: the cover is a
finite disjunction over every possible nonincident yz-line set.

The exact new accounting, if this closure is integrated by the lead, is

```
37,244 of 37,258 shape classes closed; 14 unresolved
```

with unresolved rows

```
0, 1, 42, 43, 44, 45, 84, 85, 87, 147, 148, 183, 258, 5811.
```

`n=36` is **not** excluded by this work, and `r^*_infty(11) >= 6` remains
`[open]` beyond the previously audited finite range. The tracked state was
not edited.

Evidence labels in this report follow `README.md` strictly. The inherited
shared-centre/weighted-prefix inequality, the point-deletion bound, and the
covering lemma are `[proved]` from the cited audited packages. The two finite
checks below are `[verified]`; LP proposal weights are
`[computer-assisted]` / `[numerical]` and are never used as proofs.

## 1. Why a single weight is not enough

For row 3152 the best single-weight G3 restricted-LP upper bound is already
strictly negative. The completion-exact max-min cutting-plane calculation
(LP proposals in `maxmin_lp.py`, exact evaluations at integer roundings)
gives:

| kappa | exact completion max-min value (normalized) |
|---:|---:|
| 5/2 | -0.000257634208 |
| 10/3 | -0.000134512786 |

At kappa=10/3 the value equals the previously reported G3 restricted-LP upper
bound. Thus no single weight in this tested G3 family can close the row.
This is a boundary diagnostic (`[computer-assisted]` / `[numerical]` for the
LP proposals; exact at the saved rounded weights), not the closure method.

## 2. The point-deletion bound used for the closure

Use the n=36 K=4 schedule and kappa=5/2: p=5, q=2, Lambda=F(5/2), with the
audited constants `D,HS,AS,BS,CS` and

```
A = p q (D-HS), B = q(p AS - Lambda), C = p(q BS - Lambda),
F = p q (AS+BS), H = 4 p q CS, c_v(u) = q s_v(u) + p(s_v(u)-1)_+.
```

For a weight `w >= 0` let

```
C0(w) = A W - C E - F (Lx+Ly+Lz+M) - H M,
```

using the raw (not deletion-pruned) plane, E, L and M maxima. For a fixed set
`S` of five yz-lines define

```
G_S(w) = C0(w) - max_{v,i,j,k} [
    Lambda J_v(w) + B (sx_i + sy_j + sz_k)
  + sum_{l in S} ( A c_l(w) - Lambda LCV_l(v)
                   - B( w(i,l) + ([y_l=j]+[z_l=k]) c_l(w) ) )
  + Top5_p( (A - Lambda c_v(p)
             - B([x_p=i]+[y_p=j]+[z_p=k])) w(p) ) ].
```

This is the coupled three-axis centre-deletion inequality of the inherited
G3 package with the line deletion exact for a fixed `S` and only the five
point deletions relaxed by an independent top-5. It is `[proved]` that for
every five-line set `S` and every five-point set `P` nonincident to `S`, the
raw residual gap after deleting `S union P` is at least `G_S(w)` (in fact at
least the analogous bound using the residual E/L/M maxima, which is stronger).

For the per-line-orbit certificates below, the LP uses the stronger residual
form: after deleting the fixed line set `S`, the mask and its stabilizer are
rebuilt and the E/L/M statistics are those of the residual mask. Call that
stronger value `F_S(w)`. We have `F_S(w) >= G_S(w)`. The covering argument
uses only `G_S`; the 138 explicit certificates verify `F_S > 0` (and hence
also `G_S > 0`).

## 3. Exact cover reduction to 138 line orbits

Let `G` be the row-3152 mask stabilizer. The mask has plane classes

```
x: [0,1,2] | [3] | [4] | [5]
y: [0,1,2] | [3] | [4,5,6,7]
z: [0,1,2] | [3] | [4,...,11],
```

so `|G| = 6*6*24*6*40320 = 209,018,880`. The full group acts on the 96 yz-lines.
Burnside (`count_line_orbits.py`) and canonical orbit enumeration
(`line_orbits.py`) both give **12,250 five-line orbits**. (An intermediate
file `line_orbits_1804.json` was produced before fixed-label cycle lengths
were included in the Burnside count; it is superseded by
`line_orbits_12250.json`. Only the canonical enumeration is used below.)

Take the full-mask integer weight `w0` in
`../p11_n36_next/diag_row3152_original_weights.npz` (sum 999,999,962, scale
10^9, SHA-256 in that package). For each of the 2,057 triple orbits under
`G`, compute with Python big integers the top-5 line gain sum and the
point top-5, and define the line sum threshold

```
T_t = C0(w0) - const_t - Top5point_t,
D_t = (sum of the five largest line gains) - T_t.
```

For a line set `S`, `G_S(w0)` can fail only if for some triple `t`,

```
sum_{l in S} gl_t(l) >= T_t.
```

For a fixed triple `t`, let `Z_t` be the set of lines `l` for which
`gl_t(l)` plus the four largest other line gains is at least `T_t`. Every
5-line set with line sum at least `T_t` is contained in `Z_t`; if `D_t <= 0`
then no 5-line set can reach `T_t`, so `Z_t` is irrelevant.

The exact big-int check `exact_cover_check.py` (record
`exact_cover_check.json`) gives:

* 2,057 triple orbits; only **10** have `D_t > 0`;
* these produce **4 distinct** line supersets `Z_t` of sizes
  **18, 27, 27, 30**;
* the set of all 5-subsets of all G-images of these four supersets has
  exactly **138 full-G five-line orbits**;
* the canonical orbit keys agree exactly with
  `bad_line_orbits.json` (`sets_equal: true`).

Therefore, for every 5-line set `S` whose orbit is not one of these 138,
we have `G_S(w0) > 0`. The single full weight `w0` covers all such line sets
and all point completions after them.

## 4. The 138 explicit line-orbit certificates

For each of the 138 bad line orbit representatives `S` in
`bad_line_orbits.json`, `point_robust.py` rebuilds the residual mask
`R0 \ S`, its exact stabilizer, and solves a symmetry-reduced cutting-plane LP
(`[computer-assisted]` proposal) for the residual point-deletion bound
`F_S(w)`. All **138/138** runs returned positive integer weights at a rounded
scale. The records are in `bad_orbits_results.json`; the exact verification
is in `bad_orbits_verified.json`.

The exact verifier `verify_certificates.py` checks, for every certificate:

* nonnegative integer weight, positive total weight, support contained in the
  residual mask after deleting the stated five lines;
* exact Python-big-integer `C0`;
* exact Python-big-integer bracket at the float argmax triple (and at every
  triple within a conservative error margin of `C0`);
* all remaining triple orbits are strictly below `C0` using the conservative
  binary64 error margin `LIMIT * 2^-30`, where `LIMIT` is an explicit
  integer bound on the absolute bracket magnitude. The exact-gap/margin ratio
  is at least **4980.515**, over 4,000 times the safety threshold. The check
  ends in `ALL PASS`.

Results:

```
verified: 138/138
min normalized gap: 0.0003795906542969566
max normalized gap: 0.02415169368411895
min exact-gap / error-margin ratio: 4980.515434022807
max ratio: 316888.42122399434
all n_candidates: 1
all pruned_ok: true
all support_ok: true
```

Each certificate is valid for the residual of its line orbit; applying G to
the representative covers every G-image of that line orbit. Combined with
Section 3, every nonincident 5-line/5-point completion of row 3152 is
excluded. This is the full-row closure.

The exact pruning statement should be read precisely: the verifier computes
the largest bracket in Python big integers and uses a documented conservative
floating error bound to exclude all other triple orbits; it does not claim
that every non-maximizing triple's bracket was recomputed in big integers.
The error bound is far below the exact gap (factor at least 4,980), so the
finite conclusion is established.

## 5. Verification commands and file map

From the repository root:

```sh
python3 .work/p11_row3152/count_line_orbits.py        # Burnside -> 12250
python3 .work/p11_row3152/line_orbits.py              # canonical -> 12250
python3 .work/p11_row3152/exact_cover_check.py        # big-int 10 triples / 4 Z / 138 orbits
python3 .work/p11_row3152/verify_certificates.py      # exact check 138 certificates
python3 .work/p11_row3152/maxmin_lp.py --init diag --kappa_p 10 --kappa_q 3 --maxit 30
```

The last command is only the single-weight boundary diagnostic; it is not
needed for the closure. `verify_certificates.py` needs
`bad_orbits_results.json`, which is already saved; rebuilding it uses
`WORKERS=4 python3 .work/p11_row3152/run_bad_orbits.py`.

Key files:

* `SUMMARY.json` -- compact accounting, hashes and final minima.
* `exact_cover_check.py`, `exact_cover_check.json` -- big-int cover reduction
  (C0, Z_t, 138 bad line orbits).
* `bad_line_orbits.json`, `bad_line_orbits_exact.json` -- canonical 138-orbit
  representatives (two enumerations; canonical orbit sets agree even though
  representative labels may differ).
* `point_robust.py`, `run_bad_orbits.py`, `bad_orbits_results.json` -- LP
  proposal stage and saved integer weights.
* `verify_certificates.py`, `bad_orbits_verified.json` -- exact support and
  gap verification.
* `core.py` -- exact/float completion DP and bracket arithmetic.
* `line_orbits.py`, `count_line_orbits.py` -- 12,250 line-orbit enumeration
  and Burnside audit.
* `maxmin_lp.py`, `run_k103.json`, `alpha_k103.npy` -- single-weight
  completion-exact max-min diagnostic.
* `uniform_diag_candidates.json` -- earlier check of the 25 non-tied top-5
  line candidates of the diag weight; it was a useful diagnostic but is
  superseded by the exact Z_t reduction, which also handles tied lines.

## 6. What remains

Only the accounting update to tracked `STATUS.md`/reports and independent
replay by the lead remain. No new residual-completion list is left for row
3152. The other 14 rows and everything about `n=36` and the all-`n` bound
remain unchanged and `[open]` as described in the existing audited records.
