# Squarefree box covering: critical multiplicity

Research checkpoint, 2026-12-24. Public repository: <https://github.com/gwr0-0/squarefree-covering-multiplicity>. It is prepared for transfer to another machine and a fresh agent session.

This is **not** a solution of the official Erdős–Selfridge / Erdős #7 odd-covering problem. It studies a different, explicitly defined squarefree box-covering problem. Some conclusions use a cited scalar-comparison theorem; others are exact finite certificates or solver-assisted statements. See [STATUS.md](STATUS.md) for the exact support of every claim.

The [research index](research/INDEX.md) links the related projects. In a separate pairwise model, [*Minimum counts and stability for independent transversals under pairwise density bounds*](research/strong_blockers_revision3/output/pdf/transversals.pdf) determines the limiting minimum avoidance probability on the exponential scale and characterizes near-minimizers for fixed \(0<c\le1/4\). See the [source and finite checks](research/strong_blockers_revision3/README.md) and the [AI-assisted review of Revision 2](research/strong_blockers_revision2_referee/README.md). Revision 3 incorporates minor revisions and has not been independently reviewed.

## Mathematical object

For consecutive primes \(p_1<p_2<\cdots\) with \(p_1=p\), put

\[
B_n(p)=\prod_{i=1}^n \mathbf Z/p_i\mathbf Z .
\]

A **box of direction** \(S\subseteq\{1,\dots,n\}\), \(S\ne\varnothing\), fixes the coordinates in \(S\) to specified residues and leaves the other coordinates free. A family is **\(r\)-admissible** if for each direction \(S\) it contains at most \(r\) boxes.

Let \(r^*_p(n)\) be the least \(r\) for which an \(r\)-admissible family covers \(B_n(p)\). Lifting a cover to larger \(n\) shows that \(r^*_p(n)\) is nonincreasing, so

\[
r^*_\infty(p):=\lim_{n\to\infty}r^*_p(n)
\]

exists and is a finite nonnegative integer for each fixed \(p\). It is the critical direction multiplicity for covers supported on primes at least \(p\).

## Accepted checkpoint

| Statement | Evidence |
|---|---|
| No 2-admissible cover for any \(n\) when \(p_1\ge5\); hence \(r^*_\infty(p)\ge3\) | `[proved]`, analytic distortion argument; see [STATUS.md](STATUS.md#s1) |
| \(p_1=5,n=8\): explicit 3-admissible cover; exact free-box and full-box checks have zero holes | `[verified]`, exact enumeration |
| \(r^*(n)=3\) for every \(n\ge8\), and \(r^*_\infty(5)=3\) | `[proved]` from the two rows above |
| \(p_1=7\): no 3-admissible cover for any \(n\); \(r^*_\infty(7)\ge4\) | `[proved]` with an exact directed-arithmetic certificate |
| \(p_1=7,n=5\): explicit 5-admissible cover | `[verified]`, exact enumeration |
| \(r^*_7(n)=5\) for \(5\le n\le12\), and \(4\le r^*_\infty(7)\le5\) | `[proved]` by the [slice obstruction](artifacts/slice_n12/PROOF.md) with `[verified]` integer tables, the dimension-5 witness and [S4](STATUS.md#s4) |
| \(r^*_\infty(p)\ge5\) for every prime \(p\ge11\); also \(5\le r^*_\infty(11)\le10\) | `[proved]` from the repaired shifted certificate and slicing |
| For the listed primes from \(13\) through \(167\), \(r^*_\infty(p)\ge6,\dots,46\), and \(r^*_\infty(p)\ge46\) for all \(p\ge167\) | `[proved]` conditional on the scalar comparison plus exact certificate identities |
| No finite 4-admissible *forgoing tree* with at most 15 split primes | `[computer-assisted]`, HiGHS status evidence, not an independent certificate |
| n=16 forgoing-tree search is partial: only root ranks 0, 1, 3 excluded | `[computer-assisted]` |

The central open value is

\[
r^*_\infty(7)\in\{4,5\}.
\]

It is \(4\) exactly when a 4-admissible cover exists at some \(n\ge13\). Otherwise it is \(5\). The forgoing-tree exclusions apply only to that subclass.

## Verify the checkpoint

Python 3.11 or newer and NumPy are required for the exact finite-cover checks.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 scripts/verify_core.py
```

The script checks:

1. SHA-256 hashes of the two canonical witnesses;
2. structural/CRT consistency of the \(p=5,n=8\) JSON witness;
3. exact free-\(F\) and full-\(B_8\) coverage by independent NumPy enumerations;
4. the \(p=7,n=5\) witness on its free and full boxes by pure Python enumeration;
5. the exact rational values \(U^{(4)}_{10}=928138856/940355325<1\) and \(U^{(4)}_{11}=110644325768/105354624375>1\);
6. the weighted prefix obstruction at \(p=7,r=4,n=11\) and the [dimension-12 reduction](artifacts/joint_prefix/PROOF.md) and [exclusion](artifacts/slice_n12/PROOF.md)
7. the limitations of [fixed tests](artifacts/joint_prefix/LIMIT.md) and [projected integer budgets](artifacts/slice_n12/BUDGET.md)
8. the scalar certificate at \(p=11,r=5,n=27\) and the exact identities in both staircase certificate JSON files.

The full-box \(p=5\) check allocates a slab of roughly 215 million bytes (about 2.2 GB peak RSS on the checkpoint machine) and takes several seconds. The original heavy certificate generators are preserved under `artifacts/`, but are not run by `verify_core.py`.

## Layout

```text
README.md                    this overview
START_HERE.md                first read for a new session
NEW_SESSION_PROMPT.md        paste into a fresh session
STATUS.md                    claim-by-claim status and proof pointers
OPEN_PROBLEMS.md             unfinished questions and viable routes
RETRACTIONS.md               invalid or superseded claims: do not resurrect
TRANSFER.md                  moving to another machine; raw-data boundary
AGENTS.md                    working rules for an AI agent
artifacts/                   small witnesses, verifiers, exact certificates
docs/originals/              selected contemporaneous reports, verbatim
research/                    related drafts, reviews, literature and selected solver code
scripts/verify_core.py       one-command checkpoint verifier
scripts/verify_research.py   separate replay of archived research checks
MANIFEST.sha256              hashes for the curated files
```

The 1.7 GB original scratch tree and the full run history are **not** in this repository. [TRANSFER.md](TRANSFER.md) explains what remains local and how to archive it separately.

## Labels

- `[proved]`: a written proof is present, possibly using a stated cited theorem.
- `[verified]`: reproducible exact finite computation with the witness in this repository.
- `[computer-assisted]`: depends on a solver run/status or a non-independent computation.
- `[searched]`: heuristic search only.
- `[numerical]`: floating-point evidence only; never a proof.
- `[open]`: not settled.

No license has been selected yet. Public visibility is not a license; choose one before inviting reuse. This is a working research checkpoint, not a peer-reviewed publication.
