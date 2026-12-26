# Analytic routes for r*_infty(11): new finite obstructions and a barrier

All work is in `research/rstar11_analytic/`; no tracked file is modified.  Labels:
`[proved]` = derivation below (no external input); `[verified]` = exact
integer/rational arithmetic in the listed script.

## A. Summary

**Theorem A1 [proved].** There is no 5-admissible squarefree box cover of
B_n for the primes starting at 11 when n <= 32.  Hence r_11(n) >= 6 for
1 <= n <= 32.  (Previously recorded only n <= 27, conditional on SCAL.)

**Theorem A2 [proved].** There is no 6-admissible cover at p_1 = 11, n = 5.
Consequently r_11(5) >= 7, and no cover with r <= 6 exists for n <= 5.
(The known values were r_11(4) = 8 and only r*_infty(11) >= 5.)

**Theorem B [proved].** For p_1=11, r=5, three retained coordinates
q=(6,8,12) and n >= 90, no fixed three-coordinate test of the LIMIT type
(arbitrary weights and per-prefix-point real schedules) can certify
noncoverage: some admissible tail placement has cost strictly larger than
the weight.  This is a barrier for the weighted-prefix/slice method, not a
cover and not a lower bound.

Both A1, A2 follow from the finite convex comparison already proved in
`artifacts/weighted_prefix/PROOF.md` Section 2 (no SCAL, no solver).
Linear programming / the scalar optimizer were used only to propose the
displayed integer schedules `[numerical]`; the certificates are the exact
checks.  `started from the scalar-optimal kink schedule of
research/rstar11/opt_r.py`.

The all-n statement r*_infty(11) >= 6 is **not** proved.  The bracket
5 <= r*_infty(11) <= 8 is unchanged.

## 1. The r=5 weighted-prefix inequality at three explicit coordinates

Take n<=32 at primes 11,13,17,19,...; let q_i=p_i-5.  After retaining
q_i values missed by the singleton boxes (at most five removed per
coordinate), a putative cover restricts to
G = [6] x [8] x [12] times [q_4] x ... x [q_32], with at most five boxes per
direction and no singleton direction.  Fill each of the four prefix-only
lists xy,xz,yz,xyz to exactly five distinct patterns; let R be the points of
G missed by all twenty filled boxes.  For w >= 0 supported on R put

    W = sum_G w,  M = max_G w,  s_v(u)=#{i:u_i=v_i},
    P_i = max_{plane u_i=a} sum_{u_i=a} w(u),  P=P_x+P_y+P_z,
    L_i = max_{line varying only i} sum w,      L=L_x+L_y+L_z,
    E = max_{v in G} sum_u w(u) (s_v(u)-1)_+ .

Let the tail q_4,...,q_n be the q-values of the remaining primes and choose
integers k_j >= 0; put

    t_j = 2^{k_j},   d_j = q_j - 5(t_j - 1),   D = prod_{j=4}^n d_j.

(All our schedules have d_j >= 1.)  For U a subset of {4,...,j-1} put
m=2^{|U|} and P(U)=prod_{i in U} 1/d_i prod_{i notin U}(1-1/d_i).  Define

    (H,A,B,C) = sum_{j=4}^n sum_U (5 D P(U)/d_j)
                ( (m-t_j)_+,  m 1_{m>=t_j},  m 1_{2m=t_j},  m 1_{4m=t_j} ).

**Lemma (weighted prefix, r=5).**  If the family covers, then for every
nonnegative w supported on R,

    (D-H) W <= A P + (A+B)(L+M) + B E + 4 C M.                       (1)

**Derivation.**  This is the proof of S6a Sections 2--3 with the factor 4
replaced by 5.  On a fibre u let F_S(u) be the fraction of the five padded
patterns of direction S (S a nonempty subset of {x,y,z}) matching u, and
F=sum_S F_S.  After the convex comparison on the earlier tail coordinates,
with U the set of successful Bernoulli(1/d_i) bits, the union bound gives

    1 <= sum_j E_U (5/d_j) ( m - t_j + m F(u) )_+ .                  (2)

Here the empty prefix part contributes at most 5(m-1) boxes (the singleton
{j} is absent); the threshold is 5(t_j-1).  For a fixed successful set:
  * m >= t_j: the summand is (m-t_j)+mF.  By linearity sum w mF <=
    m(P+L+M); the pair/triple parts cost at most (L+M) since each of their
    five-pattern averages is at most a line or a point maximum.  This gives
    the (H,A) terms.
  * 2m=t_j: summand m(F-1).  With a = sum of the three singleton parts and
    b = the remaining parts, (a+b-1)_+ <= (a-1)_+ + b.  Linearity controls
    b; convexity of (a-1)_+ controls the three independent singleton
    averages and gives E.  This yields (B) times (E+L+M).
  * 4m=t_j: summand m(F-3).  Replace the three averages by deterministic
    patterns (convexity, one pattern per direction).  The comparison of
    Section 2 of S6a, applied under independent uniform coordinates with
    atom bounds 1/q_x,1/q_y,1/q_z, bounds E[(F-3)_+] by
    E[(2^J-1-3)_+] where J is the number of successes in three independent
    Bernoulli(1/6), Bernoulli(1/8), Bernoulli(1/12) bits.  Only J=3
    contributes: |G| * P(J=3) * 4 = 4.  Hence sum w (F-3)_+ <= 4M.  This is
    the 4CM term.
  * 8m <= t_j: F<=7 because there are only seven nonempty prefix
    directions, so (m-t_j+mF)_+ = 0.
Summing against w, taking D times and collecting coefficients gives (1). QED

This proves Theorem A1 as follows.  Choose n=32 and w=1_R.  Let r_i be the
number of xy patterns with x=i and s_i the number of xz patterns with
x=i; both triples sum to 5.  Put

    e_0 = sum_i r_i s_i,     t = min_i (12 r_i + 8 s_i - r_i s_i).

Let e=130-|union of xy,xz,yz patterns|, so e_0 <= e <= 130.  Counting:

    W >= 6*8*12 - 130 + e - 5 = 441 + e,
    P_x <= 8*12 - 5 - max(0,t-e) = 91 - max(0,t-e),
    P_y <= 6*12 - 5 = 67,  P_z <= 6*8 - 5 = 43,
    L <= 6+8+12 = 26,      E <= (5+7+11)+2 = 25,   M=1.

For w=1_R the right side of (1) is therefore at most
A(91-max(0,t-e)+110)+(A+B)27+25B+4C, and the left side at least
(D-H)(441+e).  The exact integer coefficients at n=32 are

    D = 7035085742348110047253592559043018010443973946
    H = 597551273423973503560383151526318075024044890
    A = 8750291432405905206303016433532168613822419555
    B = 15153904064778057243684999742581231191551641915
    C = 13206913513651276226408672481570263138061748800

and the schedule (k_4,...,k_32) is

    0,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4 .

The exact checker scans all 21^2=441 ordered degree pairs and all integer
e in [e_0,130].  All gaps are positive; the minimum is
3055588783933747154362925329025153055744680376, i.e.
18861659160084858977548921784105883060152348 /
43426455199679691649713534315080358089160333 = 0.434335684857... > 0.
Hence (1) is violated: no cover at n=32.  A cover at dimension n<32 lifts
to n=32 by keeping the boxes and ignoring the new coordinate, so no cover
exists for any n<=32.

Reproduce: `python3 check_n32.py`.

## 2. A second finite obstruction: r=6 at n=5

Same lemma with r=6.  The free box has q=(5,7,11,13,17), the retained prefix
is (5,7,11), the tail is (13,17), and we take k_4=k_5=1, so D=7*11=77,
H=0, A=12, B=102, C=0.  For w=1_R, with r_i,s_i summing to 6,

    W >= 5*7*11 - 6*23 + e - 6 = 241 + e,
    P_x <= 7*11 - 6 - max(0,t-e) = 71 - max(0,t-e),
    P_y <= 5*11 - 6 = 49,  P_z <= 5*7 - 6 = 29,
    L <= 23, E <= 22,  t=min_i(11 r_i+7 s_i-r_i s_i), e>=e_0=sum r_i s_i.

The exact scan of all 28^2=784 degree pairs (e up to 138) gives positive
gap everywhere, minimum 11789 at ((0,0,6),(0,6,0),e=0).  So (1) is
violated.  Reproduce: `python3 check_r6_n5.py`.

Since no cover exists at n=5, lifting excludes r<=6 covers for n<=5:
r_11(5) >= 7.  (No 5-cover at n=5 already follows from the old union bound;
this is the first exclusion of r=6 at n=5.)

## 3. Boundary of this test

At n=33 the same schedule format and uniform weights no longer suffice.
For the schedule used at n=33, exactly six of the 441 degree pairs have a
negative worst-case gap: all common permutations of
((0,0,5),(0,5,0)) (all xy on one x-value, all xz on another).  The minimum
is -2413636502179467838689369871119710880849314796168 (gap/D
= -4.455656938...).  `python3 check_boundary_n33.py` verifies this exactly.
It is a boundary of the uniform-weight test only; it says nothing about
existence at n=33.  For r=7,n=5 all four admissible two-stage schedules
failed the uniform test (minimum gap/D negative); no conclusion.

## 4. A support-independent barrier for the fixed-test method

Let G=[6]x[8]x[12], q_j=p_j-5.  Fix a nonempty R subset G, weights w>=0
and, before the tail placement, real schedules 0<=theta_j(u)<=q_j-1,
d_j(u)=q_j-theta_j(u) for every u in R.  For a tail placement calF define
Z_j(u,B;calF) as the number of boxes with largest coordinate j whose
prefix values agree with u and whose earlier tail requirements are all
successful Bernoulli bits, and the uncapped cost

    C_u(calF)= sum_j E_B (Z_j(u,B;calF)-theta_j(u))_+ / d_j(u).

This is exactly the test class of `artifacts/joint_prefix/LIMIT.md`
(the convex-comparison expression before bounding by few patterns).  A
cover implies C_u >= 1 for all u, hence sum_u w(u) C_u >= W.

**Theorem B.**  If n>=90, then for every such fixed test there is a
placement with sum_u w(u) C_u(calF) > W.  Hence no test of this class
can certify a noncoverage uniformly.

**Proof (same as LIMIT, with the parameters below).**  For each v in G let
calF_v place, in every direction of size >=2 meeting the tail, five boxes:
prefix values from v, earlier tail values 0, and five distinct values
0,1,2,3,4 at the largest coordinate.  If u has i matching prefix
coordinates and s successful earlier tail bits, then after the bit
comparison Z=5(2^{s+i}-1).  For uniform v, the counts of i are the
coefficients of (5+x)(7+x)(11+x): (N_0,N_1,N_2,N_3)=(385,167,23,1),
summing to 576.  For a fixed schedule the backward value functions satisfy
V_{n+1}=0 and, going backwards for 0<=s<=j-4,

    V_j(s)=min_{0<=t<=q_j-1}
       [ V_{j+1}(s) + ( V_{j+1}(s+1)-V_{j+1}(s)
          + (1/576) sum_{i=0}^3 N_i (5(2^{s+i}-1)-t)_+ ) / (q_j-t) ].

The induction in LIMIT Section 3 (using the two continuations with
probabilities 1/(q_j-t) and 1-1/(q_j-t)) shows that the average remaining
cost given s earlier successes is at least V_j(s) for every fixed test.
The minimum over t needs only the endpoints 0,q_j-1 and the clipped
breakpoints 5(2^{s+i}-1).  Exact Fraction arithmetic for the tail
q_4,...,q_90 (from prime 19 to prime 487) gives V_90(0)=

  130413165908562056011060815288712394781189312327746444395684809682798660273987986522336450357023568356686803119629489689352643990042759845138078414596255259823190883878585595681478009695249630257578363609337001440201432265270877183390227637411807070541054942673956083385089161490433241285706461248245992351649153160067976604313577403064850361677175443099145710013490285377095558102835 /
  130348074843072652064584590215268669132461674519053670587174081889949369216765853532660540214287814405108474734865279561783500556267362613742729267524338354392392345509763801920639629156062532449446335698567364502668101253129613293536007199185044733576680295671527766123135105963503820447148498003850643081166333582597622305514543789770811833253153488166545909656522654533972547076096
  = 1.0004993634587067... > 1 .

At n=89 the same recurrence gives 0.998789421416... < 1.  Since later
coordinates have nonnegative cost, the n=90 lower bound applies to all
n>=90.  Reproduce: `python3 check_limit90.py`.

## 5. What remains open

* no 5-admissible cover is excluded only for n<=32; n>=33 is open.
* r*_infty(11)>=6 (all n) is open; r*_infty(11) in [5,8] is unchanged.
* The n=33 boundary must be attacked by non-uniform weights / joint or
  slice comparisons.  At n<=32 the uniform-weight test already suffices;
  the r=4 history suggests tables for the six exceptional degree pairs.
* The barrier is for fixed tests.  Adaptive weights (chosen after seeing a
  placement) and tests retaining more than three coordinates are outside
  its scope.

Scripts: `check_n32.py`, `check_r6_n5.py`, `check_boundary_n33.py`,
`check_limit90.py`; helper `coefficients_gen.py` (the recurrence for
(H,A,B,C)); exploratory only: `uniform_check_both.py` (validates the r=4
literature numbers), `extend_n.py`, `search_k.py`.
