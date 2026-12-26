# Corrected six-tuple degree sweep for the $p=11,r=5$ weighted-prefix test

**Date:** 2026-12-26. **Evidence:** exact integer computations `[verified]`;
the derivation of the weighted-prefix inequality remains the one in
`artifacts/weighted_prefix/PROOF.md`.

The earlier scripts enumerated only three-entry $x$-degree vectors. In the
retained grid $G=[6]\times[8]\times[12]$, the $x$-coordinate has six values,
so the correct enumeration uses the 252 compositions of 5 into six entries
(and 210 compositions of 6 into five entries for the $r=6,n=5$ check).

## Results

`python3 research/rstar11_six_tuple/scan_uniform.py` computes the exact
minimum over all integer $e\in[e_0,130]$ using the piecewise-linear form of
the gap (endpoints $e_0$, $t-1$, $t$). The key outputs are:

| check | negative degree pairs | worst gap/D |
|---|---:|---:|
| $n=32$, published schedule | 0 | 0.434335684857... |
| $n=33$, published schedule | 30,750 | -4.455656938343... |
| $n=34$ KSTAR | 59,832 | -9.028642176430... |
| $r=6,n=5$, five-tuple vectors | 0 | $11789/77$ |

With the KSTAR schedule truncated to each tail length, all $n=4,\ldots,32$
give 0 negative pairs; the minimum at $n=32$ is
$18861659160084858977548921784105883060152348/
43426455199679691649713534315080358089160333>0$. At $n=33$ the count jumps
to 30,750 and at $n=34$ to 59,832. Full per-$n$ output is in `results.json`.

## Consequences

- The unconditional weighted-prefix obstruction at $n=32$ is revalidated:
  no 5-admissible cover exists for $p_1=11$ and $n\le32$.
- The $r=6,n=5$ uniform test is revalidated: no 6-admissible cover exists
  at $n=5$, hence $r_{11}^*(5)\ge7$; with the explicit $r=8,n=4$ cover
  lifted to $n=5$, $r_{11}^*(5)\in\{7,8\}$.
- The previous $n=33$ proof and the claims relying on its six exceptional
  degree pairs remain **withdrawn**. The 57 nonuniform three-label
  certificates cover only a restricted subset of the 30,750 negative
  degree-pair classes.
- At $n=33$ the uniform test alone has 30,750 negative pairs. The
  subsequent $\kappa=2$ shared-centre joint certificates in
  `research/rstar11_n33_joint/` close all of them and exclude $n=33$;
  the same method in `research/rstar11_n34_joint/` closes the 59,832
  negative pairs at $n=34$ and excludes $n=34$ as well. $n=35$ remains
  open.
