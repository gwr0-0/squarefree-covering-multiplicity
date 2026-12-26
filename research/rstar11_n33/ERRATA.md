# ERRATA: withdrawn $n=33$ nonuniform-weight exclusion

**Status: the unconditional $n\le33$ exclusion in `PROOF.md` is
withdrawn.** See `RETRACTIONS.md` §21.

The uniform scan and the 57 nonuniform shape classes used degree vectors of
length three, although the $x$-coordinate in $[6]\times[8]\times[12]$ has
six values. The six "exceptions" are therefore only the exceptions among
three-label degree pairs; with six-tuple degree vectors the uniform test
already has 30,750 negative pairs at $n=33$. The exact nonuniform weight
certificates in this directory verify those restricted shapes, not all
possible covers.

Accordingly $r_{11}^*(n)\ge6$ for $n\le33$ has no proof here. The explicit
$r=8,n=4$ cover, the bound $r^*_\infty(11)\le8$, and the SCAL-conditional
$n\le27$ scalar certificate are unaffected. The corrected six-tuple sweep
in `research/rstar11_six_tuple/` restores only the $n\le32$ and
$r=6,n=5$ statements, not any $n=33$ claim. The $n=33$ conclusion is now
established separately and validly by the $\kappa=2$ joint certificates in
`research/rstar11_n33_joint/`; the proof in this directory remains invalid.
