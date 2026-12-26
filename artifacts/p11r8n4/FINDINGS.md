# p=11, r=8, n=4: an explicit cover gives $r^*_\infty(11)\le8$

**Status: `[verified]` for the finite cover, `[proved]` for its consequences.**
The canonical witness is [best_p11_r8_n4.json](best_p11_r8_n4.json), with
SHA-256 `9122a6e54e57014e5ebe63cd5ccc87daf7ca71635d4c3898a04d9de58c6dac9b`.
The independent checker [verify_pure.py](verify_pure.py) uses only exact
pure-Python enumeration; it does not use the search program.

## The witness

For primes $(11,13,17,19)$ and $r=8$, the normalized free box has sizes
$q=p-r=(3,5,9,11)$ and $|F|=3\cdot5\cdot9\cdot11=1485$ points. The witness
uses 61 non-singleton boxes in all 11 non-singleton directions, with at most
8 boxes per direction. Exact enumeration gives:

```
directions = 11 boxes = 61 max_per_direction = 8
free box: N=1485 holes=0 hist=[0, 804, 560, 105, 16]
full box: N=46189 holes=0 hist=[0, 4940, 18776, 18337, 4136]
union-bound capacities r=1..7: 1213/34560 698/8415 2679/17920 3004/12285 345/896 3018/5005 2779/2880
all capacities < 1; r=7 capacity = 2779/2880
PASS p=11 r=8 n=4 exact free- and full-box verification
```

The full-box check adds the eight singleton boxes for each coordinate and
enumerates the entire $11\cdot13\cdot17\cdot19=46{,}189$-point box.

## Consequences

1. By exact enumeration, a normalized 8-admissible cover of the free box
   exists. Adding the singleton boxes gives an 8-admissible cover of
   $B_4(11,13,17,19)$, and lifting gives $r^*_{11}(n)\le8$ for every $n\ge4$.
   Hence
   $$
   5\le r^*_\infty(11)\le8.
   $$
   The lower bound 5 is the previously audited shifted obstruction.

2. The value at $n=4$ is exactly 8. For $r\le7$ the union-bound capacity is
   at most its $r=7$ value
   $$
   7\left(\frac54\frac76\frac{11}{10}\frac{13}{12}-1
   -\frac14-\frac16-\frac1{10}-\frac1{12}\right)
   =\frac{2779}{2880}<1,
   $$
   so no 7-admissible cover exists at $n=4$. The exact capacities for
   $r=1,\ldots,7$ are respectively
   $1213/34560,\ 698/8415,\ 2679/17920,\ 3004/12285,\ 345/896,\ 3018/5005,\ 2779/2880$,
   all below 1.

3. This improves the previous upper bound $10$ obtained by slicing the
   $p=7$ witness. It makes no claim about $r=7$ for $n\ge5$.

## Evidence boundary

The witness was found by finite search (CP-SAT set-cover feasibility and an
HiGHS MILP formulation); solver status is **not** used as evidence. The only
existence input is the explicit 61-box witness and the exact enumeration by
[verify_pure.py](verify_pure.py). Heuristic local searches and incomplete
CP-SAT runs for $r=7$ at $n=5$ or $n=6$ are `[searched]` only: they neither
find a cover nor prove infeasibility.
