# New-session entry point

Read this file first, then [STATUS.md](STATUS.md), [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md), and [RETRACTIONS.md](RETRACTIONS.md). Do not start by reading every historical report.

## Checkpoint in one paragraph

The object is \(r^*_\infty(p)\), the limiting minimum direction multiplicity for squarefree box covers supported on consecutive primes starting at \(p\). We know \(r^*_\infty(5)=3\) (explicit cover plus all-n no-2 theorem) and \(4\le r^*_\infty(7)\le5\). Moreover \(r^*_\infty(p)\ge5\) for \(p\ge11\), and the sharper certified staircase reaches \(r^*_\infty(p)\ge46\) for \(p\ge167\), conditional on the scalar comparison. The key unresolved question is whether \(r^*_\infty(7)\) is 4 or 5. Forgoing-tree exclusions are solver-assisted and cover only a subclass.

## First actions in a fresh session

1. Run the deterministic checkpoint:

   ```sh
   python3 -m venv .venv
   . .venv/bin/activate
   python3 -m pip install -r requirements.txt
   python3 scripts/verify_core.py
   ```

2. Read [STATUS.md](STATUS.md) for the accepted claim table and exact evidence levels.
3. Read [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md) to choose a task.
4. Read [RETRACTIONS.md](RETRACTIONS.md) before using any older idea from the archive.

## What to work on next

- **Central question:** decide whether a 4-admissible cover of \(B_n(7)\) exists for some \(n\ge11\). A witness would prove \(r^*_\infty(7)=4\); an all-n obstruction for a sufficiently large class of general covers would prove the value 5.
- **Finite next step:** continue the n=16 forgoing-tree MILP for the remaining root ranks, or derive a stronger integrality/cutting-plane argument. This is `[computer-assisted]` and only addresses forgoing trees.
- **Construction route:** search for an explicit 4-admissible general cover at \(n\ge11\), especially a genuinely non-forgoing one. Verify any candidate by exact enumeration before calling it a cover.
- **Secondary target:** tighten \(5\le r^*_\infty(11)\le10\), for example by an explicit 5- or 6-admissible cover or a new obstruction.
- **Methods, not resubmission:** the adaptive scalar schedule crosses 1 at \(n=11\) numerically, so the old scalar-distortion route is not an all-n proof for \(p_1=7\). Any new method must be checked against `RETRACTIONS.md`.

## Evidence discipline

- Do not upgrade `[computer-assisted]` to `[proved]` without an independent certificate or a written derivation.
- Do not label numerical optimizer output as a rigorous lower bound.
- A finite cover is proved by exact enumeration of every point, not by sampling or estimated coverage.
- The official Erdős–Selfridge / Erdős #7 problem is not this problem; never claim it has been solved.
- Add new material without silently editing historical originals. Record new claims in `STATUS.md`, new dead ends in `RETRACTIONS.md`, and raw runs outside tracked source files.

## Working convention for new work

Use a scratch directory such as `.work/<topic>/` for generated logs and solver dumps (it is ignored by Git). Copy only small, checked results and scripts into `research/` or `artifacts/`. Keep scripts path-relative; do not reuse the original machine's `/Users/gwr0-0/...` paths.
