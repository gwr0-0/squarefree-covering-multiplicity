# Frontier research code

See the [2026-12-25 handoff](INDEX.md) for the newer papers, audit trail and independent review task. The entries below describe the earlier computational work.

## Original computational material

These directories are selected from the original workspace's `.oma/scratch/n7-r1/` tree. They preserve the most recent lines of attack for a fresh session. They are **not** part of the one-command checkpoint verifier.

## Contents

- `rstar11/`: adaptive scalar search for the first p=11 r=5 obstruction, exact n=27 certificate, CP-SAT decision-tree exclusions, and greedy/staged cover searches. See `FINDINGS.md`.
- `n13_forgoing_milp/`: n=13 compact MILP code and report, included as a dependency of the all-n extraction scripts.
- `n15_forgoing_milp/`: compact MILP construction and runner for n=15 forgoing trees. See `REPORT.md`.
- `n16_forgoing/`: n=16 partial MILP runner, LP scans and decoder. See `REPORT.md`.
- `forgoing_alln_theorem/`: reduced-LP/all-n analysis code and report.

## Important caveats

- Historical code may contain absolute paths, assumptions about the current directory, or references to files not copied into this curated repository.
- `n15_forgoing_milp` and `n16_forgoing` need `highspy` and substantial memory. Large model outputs, solver logs, and compiled local `pylibs/` were deliberately omitted. Install a compatible `highspy` build on the new machine before use.
- `rstar11` scripts depend mainly on NumPy, SciPy and OR-Tools. Some expect the original working-directory layout; adapt path handling before running. Do not silently change the historical certificate JSON used as evidence.
- Solver feasibility/infeasibility here is `[computer-assisted]`, not a standalone proof.
- Numerical searches are `[numerical]`/`[searched]`; only exact fraction calculations and independently checked certificates can become `[verified]`.

For current claims and the actual next-task list, read `../STATUS.md` and `../OPEN_PROBLEMS.md`.
