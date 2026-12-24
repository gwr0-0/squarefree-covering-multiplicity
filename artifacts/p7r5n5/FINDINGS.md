# p7r5n5: explicit 5-admissible cover at p1=7,n=5

All files in this directory; no commit.  See the top-level report
`erdos7-p7r5-cover-result.md` for the full write-up.

## Verdict

`[verified]` A 5-admissible cover exists for `p=(7,11,13,17,19)`.
Normalized free box `q=p-5=(2,6,8,12,14)`, `|F|=16128`.
Witness `best_p7r5_n5_84.init` (26 lines, 84 non-singleton boxes, 17 used
directions, sixteen with 5 boxes and one with 4).  Add the 5 singleton boxes
per coordinate: 109 boxes on full `B_5=323323`, 0 holes.

SHA-256 of witness:
`bf547594f49ec8cd51dde38f61e670ac7c00a1e2fe2148c49c26ba85c09ff68c`.

## Exact verification logs

* `./p7r5 verify best_p7r5_n5_84.init`:
  `N=16128 holes=0 boxes=84 dirs=17 maxPerDir=5 dup=0`,
  hist `1:7901 2:6432 3:1707 4:88`.
* `python3 verify_pure.py free best_p7r5_n5_84.init`: same holes/hist.
* `python3 verify_pure.py full best_p7r5_n5_84.init`:
  `N=323323 holes=0 boxes=109 max=5 min=1`,
  hist `1:43621 2:128362 3:113252 4:34948 5:3140`.

## Search

`p7r5.c` is the n=6,r=4 search engine generalized to NN=5, KK=5,
q=(2,6,8,12,14).  Runs use `./p7r5 greedy SEED OUT 1 -`.
Seed 101 produced the 84-box witness.  Seed 1 produced a 108-box witness.
Search is evidence only; the finite verification is the proof.

## Consequence

Lifting gives r*(n)<=5 for all n>=5.  The previous r=4 distortion certificate
(`../p7r4dist`) proves r*(n)>=5 for n<=10.  Therefore r*(n)=5 on 5..10 and
4 <= r*_infty(7) <= 5.  It remains to decide whether a 4-cover exists at some
n>=11.
