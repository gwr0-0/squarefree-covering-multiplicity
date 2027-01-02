# New-session entry point

Read this file first, then [STATUS.md](STATUS.md), [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md), and [RETRACTIONS.md](RETRACTIONS.md). Do not start by reading every historical report.

Choose the question before choosing a verifier. The [research index](research/INDEX.md) gives a Chinese overview and the version history. For the squarefree checkpoint, read the relevant proof in [STATUS.md](STATUS.md). For related work, use these starting points.

- [Independent transversals, Revision 4](research/strong_blockers_revision4/README.md) · [Revision 3 review](research/strong_blockers_revision3_referee/README.md) · [Follow-up checks](research/strong_blockers_revision3_followup/FOLLOWUP.md) · [Response](research/strong_blockers_revision4/RESPONSE.md). Run `python3 -B scripts/verify_research.py --counts`. The [0.2815 recovery proof](research/overlap_02815_followup/revision/PROOF.md) is an additional input beyond the self-contained range.
- [Coverings with large prime factors](research/theorem_d_revision1/README.md) · [Second-order improvement](research/second_order_revision1/README.md). Run `python3 -B scripts/verify_research.py --all` to include both packages.
- [SCAL review](research/scal_review/REPORT.md) · [Lean 4.37.1 formalization](research/scal_formal/README.md). Run `cd research/scal_formal && lake build SCAL` (separate from `verify_core.py`). The normalized free-box/full-box inequalities, the §1.1 free-box normalization/recovery, consecutive-prime indexing, the definitions of $r_p^*(n)$ and $r^*_\infty(p)$, cover-lifting monotonicity, and limit convergence are machine-checked; the exact rational/analytic-tail certificates and the derivation of specific numerical bounds from `U<1` are not.

## Checkpoint in one paragraph

The object is $r^*_\infty(p)$, the limiting minimum direction multiplicity for squarefree box covers supported on consecutive primes starting at $p$. We know $r^*_\infty(5)=3$ (explicit cover plus all-n no-2 theorem) and $4\le r^*_\infty(7)\le5$. Moreover $r^*_\infty(p)\ge5$ for $p\ge11$, and the sharper certified staircase reaches $r^*_\infty(p)\ge46$ for $p\ge167$, using the Lean-verified scalar comparison. The key unresolved question is whether $r^*_\infty(7)$ is 4 or 5. The finite target $P(12,4)$ is now excluded (S12), with the 2026-12-29 strict all-fifteen repair archived separately; the conditional S15 all-slab theorem further excludes all 495 four-coordinate slab targets and 149 of 220 three-coordinate targets at dimension 12. This does not by itself prove the value is 5. Forgoing-tree exclusions are solver-assisted and cover only a subclass; at $n=16$, 15 of its 16 root ranks are excluded and root rank 2 remains open. The finite $r=5$ shape-class closure at $p=11$ now reaches $n=36$ on the inherited exact baseline (eight final rows verified in the new package). Explicit finite covers give $6\le r^*_\infty(13)\le10$ and $7\le r^*_\infty(17)\le13$ (S16).

## First actions in a fresh session

1. Confirm the repository with `pwd`, `git remote -v` and `git status --short --branch`.
2. Follow the reading order above, then read the proof or certificate for the question at hand.
3. Run `python3 scripts/verify_core.py`. For dependencies and the expected output see the [verification guide](README.md#reproduce-the-checks). The checkpoint checks file hashes for the research archive. Run the relevant research programs separately.

## Squarefree research priorities

- **Decide** whether a 4-admissible cover of $B_n(7)$ exists for some $n\ge13$. A witness would prove $r^*_\infty(7)=4$. An all-n obstruction for arbitrary overlapping covers would prove the value 5. The finite target $P(12,4)$ is already excluded and is frozen; see [S12](STATUS.md#s12) and the [strict all-fifteen repair](research/rstar7_p12_exclusion_repair/REPORT.md). The conditional [S15](STATUS.md#s15) package now excludes all 495 four-coordinate slab targets and 149 of 220 three-coordinate targets.
- **Finite alternatives.** The four-coordinate slab route at dimension 12 is closed by S15. The remaining finite targets are general $Q_n$ covers for some $n\ge13$, or dimension-13/14 slab targets such as $P_S(13,4)$ and $P_S(14,4)$; for the roof, codimension-one/two slabs and 71 remaining codimension-three triples with $|C(H)|=3$ remain open. Any witness must be checked by exact enumeration.
- **Study** the [dimension-11 comparison](artifacts/weighted_prefix/PROOF.md), the [dimension-12 reduction](artifacts/joint_prefix/PROOF.md) and the [slice proof completing dimension 12](artifacts/slice_n12/PROOF.md). The [dimension-13 reduction](research/rstar7_n13/PROOF.md) leaves 82 filled and nine unfilled pair shapes. The [larger alphabet tests](research/rstar7_alphabets/PROOF.md) force eleven primes and at least 27 of 28 classes across seven moduli. The [seven-pattern reduction](research/rstar7_seven/PROOF.md) then forces all four classes modulo 77 and leaves only two unfilled shapes, `11110222` and `11110026`. Read the [limitations of count tests](artifacts/slice_n12/BUDGET.md) and the [sharp dimension boundary for fixed prefix tests](research/rstar7_n13/LIMIT.md). For the difficult prefix I, start from the [adaptive nine-list comparison](research/rstar7_prefix_i/PROOF.md) and its surviving example.
- **Forgoing-tree route (paused):** 15 of the 16 $n=16$ root ranks are excluded; root rank 2 remains open. This is `[computer-assisted]` and addresses only forgoing trees. See [STATUS S9](STATUS.md#s9).
- **Structural bounds:** see [STATUS S11](STATUS.md#s11) and [research/p7_recent_structural/REPORT.md](research/p7_recent_structural/REPORT.md) for the last-coordinate and roof constraints, moment reload bounds, the block-lift obstruction, and the corrected scope limits. The new [S13](STATUS.md#s13) and [research/p7_structural_round2/REPORT.md](research/p7_structural_round2/REPORT.md) add the univariate Hall-load theorem, residual-slack/support-propagation bounds, and the polynomial 2-orientation condition.
- **Search** for an explicit 4-admissible general cover at $n\ge13$, especially a genuinely non-forgoing one. Verify any candidate by exact enumeration before calling it a cover.
- **Secondary target.** Decide whether $r^*_\infty(11)\le6$: the bracket is now $5\le r^*_\infty(11)\le7$, the upper bound coming from the explicit [7-admissible cover at n=9](artifacts/p11r7n9/FINDINGS.md). The [finite proof](research/rstar11_r6_boundary/PROOF.md) gives $r^*_{11}(9)=r^*_{11}(10)=7$. For a general 6-cover start at $n=11$ and see the [limit of the three-coordinate comparison](research/rstar11_r6_boundary/LIMIT.md). The archived 720-box base cannot be completed through dimension 14 with its seven-dimensional boxes fixed.
- **Next finite values.** $p=13$ and $p=17$ now have explicit covers giving $r^*_\infty(13)\le10$ and $r^*_\infty(17)\le13$, with $r_{13}^*(3)=11$ and $r_{17}^*(3)=13$; see [S16](STATUS.md#s16). Further finite searches or new constructions are open.
- **Method limitation.** The best fixed schedule found at $n=11$ has $U_{11}>1$, so the old scalar-distortion route is not an all-n proof for $p_1=7$. Any new method must be checked against `RETRACTIONS.md`.

## Evidence discipline

- Do not upgrade `[computer-assisted]` to `[proved]` without an independent certificate or a written derivation.
- Do not label numerical optimizer output as a rigorous lower bound.
- A finite cover is proved by exact enumeration of every point, not by sampling or estimated coverage.
- Add new material without silently editing historical originals. Record new claims in `STATUS.md`, new dead ends in `RETRACTIONS.md`, and raw runs outside tracked source files.

## Working convention for new work

Use a scratch directory such as `.work/<topic>/` for generated logs and solver dumps (it is ignored by Git). Copy only small, checked results and scripts into `research/` or `artifacts/`. Keep scripts path-relative; do not reuse the original machine's `/Users/gwr0-0/...` paths.
