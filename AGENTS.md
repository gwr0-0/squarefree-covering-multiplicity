# Agent instructions

## Scope

This repository concerns squarefree box covers and the critical multiplicity \(r^*_\infty(p)\). It began as an attempt at the official Erdős–Selfridge / Erdős #7 odd-covering problem, but the accepted checkpoint is a distinct problem. Never describe the checkpoint as resolving that official problem.

Current guidance states this distinction here and in `README.md`. Do not repeat a scope disclaimer as boilerplate in every report or summary; mention the official problem only where it is actually discussed. Historical reports may retain their original wording.

## Authoritative reading order

1. `START_HERE.md`
2. `STATUS.md` — accepted claims and their evidence levels
3. `OPEN_PROBLEMS.md` — live targets
4. `RETRACTIONS.md` — forbidden resurrection of invalid ideas
5. Relevant proof or certificate under `artifacts/` or `docs/originals/`

Historical reports in `docs/originals/` may contain status text that was true at the time but is superseded. When they conflict with `STATUS.md`, `STATUS.md` and the later dated report govern.

## Evidence labels

Use only the labels documented in `README.md`: `[proved]`, `[verified]`, `[computer-assisted]`, `[searched]`, `[numerical]`, `[open]`. State every extra hypothesis, especially the scalar comparison used by the large-prime staircase.

## Working rules

- Do not silently modify a witness, certificate, or historical report. Add a new audited file and document the change.
- Put generated scratch data in `.work/` and do not commit it.
- Make new scripts path-relative and record dependencies.
- An exact cover claim requires exact enumeration of all points (or an equivalent complete argument), not sampling.
- A solver returning infeasible is `[computer-assisted]`, unless an independently checkable certificate is supplied.
- Numerical optimization is `[numerical]`; do not call a sampled optimum a global minimum.
- Do not commit, push, publish, or choose a license without explicit user permission.

## Verification

Run `python3 scripts/verify_core.py` before and after changing tracked files. It should exit 0 and end with `CHECKPOINT VERIFICATION: PASS`.
