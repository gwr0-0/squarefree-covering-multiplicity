# p=11, r=7, n=9: an explicit cover gives $r^*_\infty(11)\le7$

**Status: `[verified]` for the finite cover, `[proved]` for the lifting
consequence.** The canonical witness is
[best_p11_r7_n9.json](best_p11_r7_n9.json), SHA-256
`304ef9dba922a5d2bf4ee87255d10fba7b846e1a5120ea29d7b2926bcb806f9c`.
The checker [verify_layered.py](verify_layered.py) uses only exact
point enumeration (no sampling, no search output).

## Witness

For primes $(11,13,17,19,23,29,31,37,41)$ and $r=7$, the normalized free
box has sizes

$$
q=p-7=(4,6,10,12,16,22,24,30,34),\qquad |F|=24{,}816{,}844{,}800.
$$

The witness has **1,848 boxes in 340 directions**, at most **7 boxes per
direction**. Of these, 840 boxes use only the first seven coordinates and
leave exactly $|H|=29{,}661$ residual points there; the other 1,008 boxes
cover

$$
H\times[30]\times[34]
$$

(30,254,220 points). The layered verifier gives:

```
layer1: N7 24330240 old boxes 840 old dirs 120 holes 29661
layer2: target points 30254220 uncovered 0 new boxes 1008 new dirs 220 max per dir 7
box counts old/new/total 840 1008 1848 total dirs 340
PASS exact layered enumeration: n=9 free box q=(4,6,10,12,16,22,24,30,34), r=7
```

## Consequence

Adding the seven singleton boxes per coordinate gives a full-box cover.
Lifting gives $r_{11}^*(n)\le7$ for every $n\ge9$, hence

$$
\boxed{r^*_\infty(11)\le7}.
$$

Together with the existing lower bound $5$:

$$
\boxed{5\le r^*_\infty(11)\le7}.
$$

This supersedes the earlier explicit $r=8,n=4$ upper bound $8$ (that
witness remains valid and archived under `artifacts/p11r8n4/`).
The new witness is a 7-admissible cover at $n=9$; it does not imply a
7-admissible cover at $n=5$ (where $r_{11}^*(5)\in\{7,8\}$ remains).
