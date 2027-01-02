# SCAL evidence-status audit (after Lean normalization)

> Addendum 2027-01-02. This file is the 2026-12-29 audit record. The
> subsequent [Extremal formalization](../scal_formal/EXTREMAL_NOTES.md) defines
> \(r_p^*(n)\) and \(r^*_\infty(p)\), formalizes cover-lifting monotonicity,
> and proves existence of the limit in
> [../scal_formal/ScalFormal/Extremal.lean](../scal_formal/ScalFormal/Extremal.lean).
> Therefore the second bullet under "What remains outside Lean" below is
> superseded to that extent: limit and lifting are no longer outside Lean.
> The downstream rational/analytic-tail certificates, the numerical
> instantiation (G3 and the remaining part of G4), and the general
> comparison/Lorentz–Tchen statements remain outside Lean. No evidence label
> is upgraded by this addendum.

2026-12-29. This audit answers whether the previous "conditional on SCAL"
qualification can be withdrawn now that the Lean formalization includes the
free-box normalization. It does not re-audit the analytic-tail inequalities,
the exact rational computations, or any other proof in the repository.

## Inputs

- Independent review: [REPORT.md](REPORT.md) (ACCEPT WITH CORRECTIONS).
- Lean files: [../scal_formal/SCAL.lean](../scal_formal/SCAL.lean),
  [../scal_formal/ScalFormal/Normalization.lean](../scal_formal/ScalFormal/Normalization.lean),
  [../scal_formal/ScalFormal/Proof.lean](../scal_formal/ScalFormal/Proof.lean).
- Build/axiom record: [../scal_formal/CHECK.txt](../scal_formal/CHECK.txt).
- Claim register: [../STATUS.md](../../STATUS.md) and
  [../OPEN_PROBLEMS.md](../../OPEN_PROBLEMS.md).

## What is now machine-checked

`lake build SCAL` succeeds with Lean 4.37.1 / Mathlib v4.37.1. The final
`SCAL.lean` states and proves:

- `scal_statement`: the normalized singleton-free free-box SCAL inequality
  for arbitrary finite coordinate sizes \(q_i\ge2\);
- `scal_full_statement`: the full-box version allowing singleton directions;
- `normalization_free_cover` and `recovery_full_cover`: the two directions of
  the free-box normalization;
- `exists_full_cover_iff_exists_free_cover`: the resulting existence
  equivalence;
- `scal_of_cover`: directly from an arbitrary `AdmissibleFull` cover of
  \(B_n(p)\), with \(p_i\ge r+2\), it obtains \(1\le U(q,r,c)\) for
  \(q_i=p_i-r\) and all \(1\le c_i\le q_i\).

All six print-axiom checks list only
`[propext, Classical.choice, Quot.sound]`; there is no `sorryAx`. A scan of
the Lean sources finds no `sorry`, `admit`, custom `axiom`, `unsafe`, or
`native_decide`.

The Lean theorem is stated for arbitrary finite coordinate sizes with
\(p_i\ge r+2\). It therefore covers the repository's consecutive-prime
instance without a separate primality hypothesis. The earlier statement
that the "prime specialization" is a missing formalization step should be
read as "not separately named"; it is an immediate instance of
`scal_of_cover`.

Direct checks of the hypothesis margins: S1 has \(p_1=5,r=2\) (margin 3),
S4 has \(7-3=4\), S6 has \(7-4=3\), S7 has \(11-4=7\) and \(11-5=6\);
the 35 records of `artifacts/staircase_more/certificates2.json` have
\(\min(\mathit{start}-r)=8\). No SCAL application in this audit falls
outside \(p_i\ge r+2\).

## Decision on the `using SCAL` qualifier

The former qualification "conditional on SCAL (Dai–Li–Li–Yi, Theorem 2.6)"
is withdrawn for the conclusions whose only external mathematical input was
SCAL:

| STATUS item | Former SCAL dependence | After audit |
|---|---|---|
| S1, all-$n$ no-2 theorem | SCAL-full | `scal_full_statement` (Lean-proved); qualifier withdrawn |
| S3, \(r^*_\infty(5)=3\) | S1 + verified witness | follows from the internal S1 chain and S2; qualifier withdrawn |
| S4, all-$n$ no-3 at \(p_1=7\) | SCAL, \(r=3\) | `scal_of_cover`; qualifier withdrawn |
| S6, \(r=4\) obstruction through \(n=10\) | SCAL, \(r=4\), plus exact rational computation | `scal_of_cover`; arithmetic remains checked, not Lean-formalized |
| S7, shifted \(r=4\) obstruction and \(r=5,n\le27\) | SCAL | `scal_of_cover`; qualifier withdrawn for the SCAL dependence |
| S8, prime staircase | SCAL for every record | `scal_of_cover`; qualifier withdrawn |

The `[proved]` labels in `STATUS.md` are unchanged. In the current
`STATUS.md`, `using SCAL` refers to the internal, Lean-verified theorem, not
to an external assumption. The review's recommendation 8 (written before the
formalization) is superseded only in this respect; its mathematical verdict
and its other corrections remain.

Claims that did **not** use SCAL are unaffected: S2, S5, S6a–S6e, S9–S14,
and the explicit witnesses whose evidence was already `[verified]` or
`[proved]` independently. In particular, the finite obstructions and
witnesses are not recast as Lean theorems by this audit.

## What remains outside Lean

- The downstream exact rational computations, Poisson-binomial certificates,
  truncation bounds and analytic-tail estimates are not formalized in Lean.
  The `[verified]` computations and the written analytic certificates remain
  the evidence for those parts.
- Defining \(r^*_\infty(p)\) as a limit and the routine lifting/monotonicity
  argument to pass from the finite \(n\) statements to the limit are not
  formalized in Lean. (The Lean statement is uniform in \(n\), but no limit
  object is defined there.)
- Neither the general statement of Dai–Li–Li–Yi Lemma 2.5/Theorem 2.6 nor the
  stronger stage-union variant is stated or formalized.
- No theorem in `STATUS.md` is claimed to be fully machine-checked from the
  original definition through the final numerical constants. This audit only
  removes the mathematical dependence on an unproved external comparison
  lemma.

## Superseded wording

Some earlier reports contain "conditional on SCAL" or "external SCAL input"
on their date. Those are historical statements; they have not been silently
rewritten. The current interpretation is the one in `STATUS.md` and this
audit. In particular, the independent review's §6 recommendation 8 is
superseded by the Lean proofs plus this audit, not by a change of the
mathematical results.

## Attribution

The mathematical route is still based on the comparison idea and proof
structure of Dai–Li–Li–Yi, arXiv:2611.15110v1, §2 (Lemma 2.1, Lemma 2.5,
Theorem 2.6) and on the independent review's counting rewrite. "SCAL is now
Lean-verified" is a proof-status statement; it does not claim that the
original paper proved the repeated-direction/free-box version verbatim.
