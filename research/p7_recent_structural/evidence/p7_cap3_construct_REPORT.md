# p7-cap3-construct: the proposed cap-3 free-box route is SCAL-excluded through p_n=173 (n=37)

*Independent scratch subagent `p7-cap3-construct`, 2026-12-28. All new files
are in `.work/p7_cap3_construct/`. No Git-tracked file was modified, staged,
committed, or pushed. This is the squarefree box-cover checkpoint, not the
official Erdős–Selfridge / Erdős #7 problem.*

## 0. Bottom line

**No singleton-free 3-admissible cover of \(Q_n\) was constructed, and the
proposed \(n\ge13\) construction target is much further away than its
capacity test suggested.** The main exact conclusion is:

> **Conditional on the accepted SCAL external input**, for
> \[
>  Q_n=\prod_{i=1}^n[q_i],\qquad q_i=p_i-4=(3,7,9,13,15,19,25,27,33,37,39,43,49,55,\ldots),
> \]
> there is **no singleton-free 3-admissible box cover of \(Q_n\) for
> \(1\le n\le37\)**.
>
> Consequently the construction route of `.work/p7_higharity_construct/REPORT.md`
> cannot give a 4-admissible cover of \(B_n(7)\) through
> \(Q_n\) for \(n\le37\). The first dimension not excluded by this SCAL test
> is \(n=38\) (i.e. up to the prime \(p_{38}\)). This is a finite lower-bound
> statement only; it does not exclude \(n\ge38\) and does not decide
> \(r^*_\infty(7)\).

The accepted checkpoint is unchanged:
\[
r_7^*(n)=5\ (5\le n\le12),\qquad 4\le r_\infty^*(7)\le5,\qquad
r_\infty^*(7)\ \texttt{[open]}.
\]

The key observation is simple and was absent from the high-arity report:
SCAL is a statement about a box with arbitrary side lengths \(q_i\), not only
about the free-box normal form \(q_i=p_i-r\) of \(B_n\). Applying the \(r=3\)
SCAL inequality to the side lengths \(p_i-4\) (the proposed target \(Q_n\))
is legitimate and much stronger than the capacity test:

* for \(q=(p_i-4)_{i\le13}\), a rational schedule already gives
  \(U_{13}(c)=0.7650178282\ldots<1\);
* optimizing \(c\) numerically decreases this to about \(0.654\);
* a single rational schedule is below 1 through \(n=37\), with exact value
  \(U_{37}=0.999627083622075\ldots<1\);
* at \(n=38\) the best numerical value found is \(1.005117001\ldots>1\), so
  the scalar test is inconclusive there.

## 1. Why the capacity argument did not decide the route

The high-arity report correctly noted that the singleton-free cap-3 capacity
\[
3\sum_{\substack{S\subseteq[13]\\ |S|\ge2}}\frac1{q_S}
  =\frac34\cdot 2.059649\ldots=1.544737\ldots>1
\]
does not rule out a cover. But capacity is only one necessary condition.
SCAL gives another necessary condition:
\[
 1\le U_n^{(3)}(q,c):=\sum_{j=1}^n c_j\,
 \mathbb E\!\left[\left(\frac{3(2^{K_{j-1}}-1)}{q_j}
       -\left(1-\frac1{c_j}\right)\right)_+\right],
 \qquad 1\le c_i\le q_i,
\tag{1}
\]
with independent \(B_i\sim\mathrm{Bernoulli}(c_i/q_i)\) and
\(K_{j-1}=B_1+\cdots+B_{j-1}\). This is the \(r=3\) specialization of the same external SCAL comparison
recorded in general-\(r\) form in `STATUS.md` for the \(r=3,p=7\) theorem.
The \(r=4\) arbitrary-side-length instance is displayed in
`artifacts/smallprime_audit/REPORT_snapshot.md`; changing the cap parameter
to \(r=3\) is the same standing input, not a new theorem. Here \(q_i=p_i-4\),
not the \(p_i-3\) free-box sizes of the accepted S4 theorem. Thus S4 itself
does not directly exclude this target, and the calculation below is a new
application of SCAL to smaller box side lengths.

A schedule with \(U_n(c)<1\) contradicts (1), hence excludes a
singleton-free 3-cover of \(Q_n\). This can fail even when the capacity is
well above 1, because the distortion comparison accounts for the
one-pattern/one-box-at-a-time distortion that the raw volume union bound
does not.

## 2. Exact certificate through n=37

Let
\[
 p=(7,11,13,17,\ldots,173),\qquad q_i=p_i-4\quad(1\le i\le37).
\]
The file `certificate_n37.json` contains one rational vector
\(c=(c_1,\ldots,c_{37})\) with two decimal digits. Every entry satisfies
\[
1\le c_i\le q_i.
\]
Exact rational Poisson-binomial evaluation in `verify_certificate.py` gives
\[
U_{37}(c)=
\frac{8438118623184278008871412793724636319755967948519708091274283641080407129094088785697138247044980583}
{8441266509716181013436643801032872985304116900482177734375000000000000000000000000000000000000000000}
=0.999627083622075\ldots<1.
\]
The script also checks that the stored \(q_i\) are exactly \(p_i-4\), that
all \(c_i\) lie in the permitted interval, and that the stored rational
numerator and denominator reproduce \(U_{37}\). Output:

```text
range c_i in [1,q_i]: PASS
n = 37
exact U_n(c) = 8438118623184278008871412793724636319755967948519708091274283641080407129094088785697138247044980583 / 8441266509716181013436643801032872985304116900482177734375000000000000000000000000000000000000000000 = 0.999627083622075
U_n(c) < 1: PASS
prefix 13 U = 0.750258460352 < U_n < 1: PASS
prefix 20 U = 0.868551467590 < U_n < 1: PASS
prefix 33 U = 0.977635554969 < U_n < 1: PASS
prefix 36 U = 0.994095826896 < U_n < 1: PASS
CERTIFICATE PASS (conditional on SCAL)
```

Since every summand in (1) is nonnegative, for every \(m\le37\) the same
prefix of \(c\) gives
\[
U_m(c_1,\ldots,c_m)\le U_{37}(c)<1.
\]
A hypothetical singleton-free 3-admissible cover of \(Q_m\) would require
\(U_m\ge1\), contradiction. Therefore the negative conclusion holds for all
\(m\le37\). This is `[proved]` conditional on the accepted SCAL input and
`[verified]` for the exact rational arithmetic.

For comparison, the simple q-based schedule used in the accepted S4 style
already gives
\[
U_{13}(c)= \frac{14918326113977}{19500625428480}
          =0.7650178282071555\ldots<1,
\]
and at \(n=33\)
\[
U_{33}(c)=
\frac{8733942253163460942290650091376068126146343063083699}
{8738106924827341159186881844887602960793600000000000}
=0.9995233897113289\ldots<1.
\]
The exact n=13 and n=33 evaluations are in `exact_scalar.log`.

## 3. Boundary and search evidence

The numerical optimization of \(U_n^{(3)}\) gives the following best-found
values. The optimization is `[searched]` / `[numerical]`; the values below are
not independently certified lower bounds. The exact certificate of §2 uses
the rationalized n=37 point and is what proves the finite exclusion.

| \(n\) | best float \(U_n\) found | source |
|---:|---:|---|
| 13 | 0.6542490868 | 4 starts |
| 33 | 0.985708687 | 3 starts |
| 34 | 0.9824275821 | 120 starts |
| 35 | 0.9876945583 | 101 starts |
| 36 | 0.9916242504 | 51 starts |
| 37 | 0.9988532412 | 301 starts |
| 38 | 1.0051170010 | 301 starts |

At n=37, rounding the best vector to two decimals still leaves
\(U_{37}<1\), giving the certificate above. At n=38, the best of 301
multistarts is still above 1; this is evidence that SCAL does not exclude
\(n=38\), not a proof that no schedule at n=38 gives \(U<1\). The logs are
`opt_n34.log`, `opt_n35.log`, `opt_chain.log`, `opt_n37_300.log`, and
`opt_n38_300.log`.

## 4. Scope, failures, and next target

* **No cover witness was found.** No box family was claimed as a cover, and no
  B_n 4-admissible witness was constructed. The finite SCAL exclusion is the
  strongest result of this run.
* **The cap-3 route is not dead for larger n.** It is excluded only for
  \(n\le37\). If one still wants to use the lemma
  “3-admissible singleton-free cover of \(Q_n\) \(\Rightarrow\)
  4-admissible cover of \(B_n(7)\)”, the first remaining target is \(n=38\)
  (or larger), not \(n=13\). The capacity at n=38 is much larger, but no
  construction or CEGIS run was attempted there.
* **Do not re-use the n=13 capacity figure as an existence hint.** It only
  says one necessary condition passes. SCAL gives a strictly stronger failing
  necessary condition at n=13.
* **Do not apply S4 directly to \(Q_n\).** S4 concerns free-box side lengths
  \(q_i=p_i-3\), one larger in every coordinate. The present exclusion is a
  separate application of the same SCAL external input to side lengths
  \(q_i=p_i-4\), with \(r=3\).
* **No claim about all n.** The optimizer at n=38 is inconclusive; a cover at
  n≥38 remains `[open]`. The \(r=4\) question \(r^*_\infty(7)\in\{4,5\}\)
  is unchanged.
* **No tracked files / no commit.** All data are scratch under
  `.work/p7_cap3_construct/`.

## 5. Evidence labels

* `[proved]` (conditional on SCAL): no singleton-free 3-admissible cover of
  \(Q_n\) for \(n\le37\); consequently the lemma of the high-arity report
  cannot yield a 4-cover of \(B_n(7)\) through this route for \(n\le37\).
* `[verified]`: exact rational \(U_{37}<1\), all \(1\le c_i\le q_i\),
  q-sequence \(p_i-4\), and the exact n=13 and n=33 schedule evaluations.
* `[searched]` / `[numerical]`: multistart optimization of \(U_n\) and the
  n=38 boundary value; not a proof of global optimality.
* `[open]`: whether a singleton-free 3-cover of \(Q_n\) exists for \(n\ge38\);
  whether a 4-admissible cover of \(B_n(7)\) exists for \(n\ge13\);
  \(r^*_\infty(7)\in\{4,5\}\).

## 6. Files and reproduction

All paths are relative to the repository root.

| file | role |
|---|---|
| `scalar.py` | cap-3 U evaluation, analytic gradient, L-BFGS-B multistart optimizer, exact rational `U` for rational inputs |
| `check_scalar_exact.py` | exact rational evaluations of the q-based schedule at n=13,33,34 |
| `certificate_n37.json` | rational \(c\) vector and exact U numerator/denominator for the n=37 exclusion |
| `verify_certificate.py` | independent exact verifier for the n=37 certificate and its prefixes |
| `opt_warm.py` | warm-start multistart optimizer used for n=34–43 |
| `best_n35.json`, `best_n36.json`, `best_n37_300.json`, `best_n38_300.json` | saved numerical optima |
| `exact_scalar.log`, `opt_n34.log`, `opt_n35.log`, `opt_chain.log`, `opt_n37_300.log`, `opt_n38_300.log`, `verify_certificate.log` | exact and search logs |

Main reproduction:

```sh
python3 .work/p7_cap3_construct/verify_certificate.py
python3 .work/p7_cap3_construct/check_scalar_exact.py 13 33 34
```

The only external input is the accepted SCAL comparison as recorded in
`STATUS.md` (and its arbitrary-q form in `artifacts/smallprime_audit/`).
The official Erdős–Selfridge / Erdős #7 problem is unrelated and remains
open.
