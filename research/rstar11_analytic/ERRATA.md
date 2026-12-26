# ERRATA: withdrawn weighted-prefix finite claims

**Status: the scripts in this directory are retained as restricted
three-label calculations.** Their original complete-obstruction claims
are withdrawn, but the $n\le32$ and $r=6,n=5$ conclusions have been
revalidated by the corrected sweep in `research/rstar11_six_tuple/`.
See `RETRACTIONS.md` §21.

The scripts `check_n32.py`, `check_r6_n5.py`, `check_boundary_n33.py` and
the `PROOF.md` claim count degree vectors with three coordinates. In the
retained grid $G=[6]\times[8]\times[12]$ the $x$-coordinate has six values,
so the $xy$ and $xz$ degree vectors have six entries each and sum to five
(to six for the $r=6$ check, where $q_x=5$). Distributions over four, five
or six $x$-values were omitted. Consequently the 441/784 degree-pair
exhaustions do not cover all prefix shapes.

A direct six-tuple sweep of the same uniform-weight formulas gives 30,750
negative degree pairs at $n=33$ instead of six; at $n=34$ KSTAR it gives
59,832 instead of 60. The corrected sweep also confirms that $n=32$ has
zero negative pairs among all 63,504 and that the five-entry $r=6,n=5$
sweep has zero among all 44,100. Use `research/rstar11_six_tuple/` for
those revalidated statements; the scripts here still enumerate only the
restricted three-label subset.

The finite scalar $n\le27$ statement (conditional on SCAL), the explicit
$r=8,n=4$ cover and $r^*_\infty(11)\le8$ are unaffected.
