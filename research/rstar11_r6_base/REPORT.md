# Improved \(r=6\), \(n=7\) construction base for \(p_1=11\)

**Status:** `[verified]` for the finite partial cover and its exact counts;
`[searched]` for the ILS that found it. **Scope:** this is a construction
seed only. It is not a 6-admissible cover and does not change
\(r^*_\infty(11)\le 7\).

## Result

On the free box
\[
q=(5,7,11,13,17,23,25),\qquad |F|=48{,}923{,}875,
\]
there is a singleton-free 6-admissible family of **720 boxes** using all 120
non-singleton directions exactly six times, with
\[
|H|=6{,}481{,}571
\]
holes. Thus
\[
6{,}481{,}571/48{,}923{,}875
  =0.13248278064646352\ldots
\]
of the free box is uncovered, i.e. 86.7517% is covered. The exact
multiplicity histogram is
```
[6481571, 28347188, 12483295, 1537449, 73277, 1095, 0, 0]
```
with minimum 0 and maximum 5.

This improves the previously archived 720-box partial cover with 6,861,056
holes by **379,485 holes**. It is still not a cover, so no upper bound on
\(r^*_\infty(11)\) is improved. The canonical witness is
[best_base.json](best_base.json), SHA-256
`2c46f65044a9f99d4567715dc9274e2b31e488a8c7c6fb7f11ec109dc3c82582`.

## Exact verification

[verify_base.py](verify_base.py) is independent of the search code. It
enumerates all 48,923,875 points, checks the 720 boxes and their direction
counts, and produces:
```
boxes 720 directions 120 max/dir 6
N 48923875 marks 58224708 holes 6481571 fraction 0.13248278064646352
hist [6481571, 28347188, 12483295, 1537449, 73277, 1095, 0, 0] min 0 max 5
```
It then extracts the exact hole digits, computes the frozen-prefix pattern
maxima
\[
S=\sum_{\emptyset\ne T\subseteq[7]}\max_p |H_T(p)|,
\]
and evaluates the exact frozen-prefix union bound. The resulting values are
```
S 9256353 S/M 1.4281033101388536
t=4 (n=11): all-direction bound 1.0316802264534468
t=4 (n=11): pure single-new-layer bound 0.9617998514705175
t=5 (n=12): all-direction bound 1.2502713045681002
t=5 (n=12): pure single-new-layer bound 1.1441109123393074
```
Labels: the witness and counts are `[verified]`; the incidence formulas are
inherited and their evaluation here is exact.

## What the new base changes

For the old 6,861,056-hole base, the frozen-prefix all-direction bound was
\(0.9543246600\ldots<1\) at \(n=11\) and first exceeded 1 at \(n=12\).
With the improved base, the corresponding exact values are

| new coordinates \(t\) | \(n=7+t\) | all-direction bound | pure single-new-layer bound |
|---:|---:|---:|---:|
| 1 | 8 | 0.2764070923 | 0.2764070923 |
| 2 | 9 | 0.5346521020 | 0.5212248026 |
| 3 | 10 | 0.7905507215 | 0.7528091232 |
| 4 | 11 | **1.0316802265** | 0.9617998515 |
| 5 | 12 | 1.2502713046 | **1.1441109123** |
| 6 | 13 | 1.4506492541 | 1.3057829852 |

Thus the standard frozen-prefix incidence bound now first passes at \(n=11\).
However, if one restricts to the simplest completion template in which every
hole is assigned to one new coordinate and covered by directions \(T\cup\{j\}\)
for that coordinate, the exact bound at \(n=11\) is still
\(0.9617998515<1\). Such a pure single-new-coordinate layer completion cannot
cover this base at \(n=11\); at \(n=12\) its bound passes, but no such
completion was found. These are conditional statements about the fixed
720-box prefix, not obstructions to general 6-covers.

## Search provenance and limits

The improvement was found by the existing exact-objective ILS for this 7D
base, run in scratch under `.work/r11_r6_construct/`. It starts from the
archived 7,589,312-hole state and performs same-direction box swaps with
random kicks, accepting a state only when the exact full-box hole count
decreases. The final saved state (seed 314, 1,000 kicks) has 6,481,571 holes.
Search logs and intermediate states are scratch data and are not needed for
the witness check.

No 6-admissible cover was found. The global bracket remains
\[
5\le r^*_\infty(11)\le 7,
\]
and the finite lower records are unchanged. This package records a stronger
construction seed, not a proof of a new upper bound.

## Reproduction

From the repository root:
```sh
python3 research/rstar11_r6_base/verify_base.py
```
The verifier defaults to the sibling witness and exits 0 with
`PASS independent exact enumeration of r=6,n=7 base`.

Nothing here concerns the official Erdős--Selfridge / Erdős #7 problem.
