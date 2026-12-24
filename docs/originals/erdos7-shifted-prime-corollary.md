# Corollary of the shifted 4-cover barrier: r*_infty(p) >= 5 for every prime p >= 11

*2026-12-23. One-step consequence of the audited shifted scalar certificate
in `.oma/scratch/n7-r1/smallprime_audit/`; no new computation.*

## Statement

Let `r*_infty(p)` be the limiting maximum direction multiplicity for
squarefree box covers over the consecutive primes starting at p.  Then

```
r*_infty(p) >= 5      for every prime p >= 11.
```

In particular, at p=11,

```
5 <= r*_infty(11) <= 10,
```

where the upper bound is the slice lemma applied to the explicit
p1=7 5-admissible cover.

## Proof

The shifted certificate (`smallprime_audit/AUDIT.md`, repaired total
0.7770965548313518905 < 1) proves that no 4-admissible squarefree box cover
exists on `B_n(q_1,...,q_n)` when all coordinate primes are at least 11.
For any prime p>=11, the consecutive primes p,p_next,... are all >=11, so
the same exclusion applies to every n.  Hence `r*_p(n) >= 5` for every n,
and passing to the limit gives `r*_infty(p)>=5`.  QED.

For p=7, by contrast, the existing bracket is only
`4 <= r*_infty(7) <= 5`; the explicit 5-admissible cover gives
`r*_infty(7)<=5`.  Slicing that cover at one coordinate value gives at most
`2*5=10` boxes per projected direction, hence `r*_infty(11)<=10`.

## Interpretation

The first-prime threshold is now tight in a precise sense:

* `p=5`: `r*_infty(5)=3`;
* `p=7`: `4 <= r*_infty(7) <= 5`;
* every `p>=11`: `r*_infty(p)>=5`.

If `r*_infty(7)=4`, then the critical value jumps from 4 at p=7 to at least
5 at p=11; if `r*_infty(7)=5`, there is no jump.  The shifted theorem does
not distinguish these two cases, because any hypothetical 4-cover at p1=7
necessarily uses the prime 7 itself.
