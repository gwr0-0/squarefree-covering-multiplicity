# Extremal multiplicity: Lean definitions and basic theorems

2027-01-02. Status: definitions and elementary structural results are
machine-checked in `ScalFormal/Extremal.lean`. This does not change any
evidence label in `STATUS.md` and does not formalize the downstream rational
certificates or analytic tails.

## Definitions

- `consecutivePrime p i` is the `i`-th prime at least `p`, implemented as
  `Nat.nth Nat.Prime (Nat.count Nat.Prime p + i)`.
- `primeSizes p n : Fin n → ℕ` sends `i` to `consecutivePrime p i`. For prime
  `p`, these are the coordinate sizes of the consecutive-prime box `B_n(p)`.
- `rStar p n` is
  $$r_p^*(n)=\min\{r:\exists F\subseteq (\text{boxes on }\prod_{i<n}\text{primeSizes }p\,n\,i),\ F\text{ covers},\ \text{each nonempty direction occurs at most }r\}.$$
  It is defined as `sInf` of the corresponding set of `r`.
- `rStarInfty p` is
  $$r^*_\infty(p)=\inf_{n\ge1} r_p^*(n)=\inf_{n\in\mathbb N} r_p^*(n+1).$$

The definitions accept arbitrary `p : ℕ`; the prime hypothesis is used only
to identify the first coordinate with `p` (`consecutivePrime_zero`). The
degenerate `n = 0` case has no nonempty-direction cover; its `sInf` is the
default `0`. Every theorem about covers assumes `1 ≤ n` where needed, and
`rStarInfty` uses the shifted range `n + 1`, so the degenerate value does not
affect the limit.

## Checked results

| Lean declaration | Content |
|---|---|
| `consecutivePrime_prime`, `consecutivePrime_pos`, `consecutivePrime_strictMono` | The enumeration consists of primes, is positive, and is strictly increasing. |
| `consecutivePrime_zero` | For prime `p`, the zero-th coordinate is `p`. |
| `primeSizes_prime`, `primeSizes_pos` | All coordinate sizes are positive primes. |
| `covers_allPointBoxes`, `admissibleFull_allPointBoxes`, `nonempty_coverSet` | A finite cover with a finite multiplicity exists for every `n > 0`. |
| `rStar_le_of_cover` | If `F` covers and is `AdmissibleFull r`, then `rStar p n ≤ r`. |
| `rStar_spec` | For `n > 0`, the minimum is attained by an `AdmissibleFull (rStar p n)` cover: every nonempty direction occurs at most `rStar p n` times, not necessarily exactly, and not every direction need occur. |
| `rStar_le_iff` | For `n > 0`, `rStar p n ≤ r` if and only if an `AdmissibleFull r` cover exists. |
| `boxCastLE`, `covers_boxCastLE`, `admissibleFull_boxCastLE` | Boxes lift along `Fin n ↪ Fin m`, leaving the new coordinates free and preserving coverage and admissibility. |
| `rStar_succ_le`, `rStar_antitone` | `rStar p (n+2) ≤ rStar p (n+1)`. |
| `rStarInfty_mem`, `eventually_rStar_eq_rStarInfty` | The infimum is attained and the sequence is eventually equal to `rStarInfty p`. |
| `tendsto_rStarInfty`, `tendsto_rStar` | `rStar p (n+1)` and `rStar p` both tend to `rStarInfty p` along `atTop`. |

All listed theorems use only the standard axioms `propext`,
`Classical.choice`, and `Quot.sound`; see `CHECK.txt` for the recorded build.

## What is still outside Lean

- No concrete rational choice of `c` is instantiated with `scal_statement` or
  `scal_of_cover`, and no exact rational or analytic-tail bound (G3) is
  formalized.
- In particular no numerical statement such as a bound on
  `rStar p n` from `U_n < 1` is derived in Lean yet. The definitions here
  provide the target notation; G3 and the numerical instantiation part of G4
  remain separate work.
- The normalized/full-box SCAL inequalities and the general
  Lorentz–Tchen/stage-union statements keep the scope described in
  `README.md`.

## Replay

```sh
cd research/scal_formal
lake build SCAL
```

`SCAL.lean` prints the axiom dependencies of `rStar_spec`, `rStar_le_iff`,
`rStar_succ_le`, and `tendsto_rStarInfty`, in addition to the six earlier
SCAL targets.
