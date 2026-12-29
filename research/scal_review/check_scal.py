#!/usr/bin/env python3
"""Small independent checks for the SCAL review.

These are sanity checks on the normalization and on two displayed repository
certificates, not a substitute for the analytic proof in REPORT.md.
Only the Python standard library is used.
"""

from fractions import Fraction as F
import json
from pathlib import Path


def scalar_value(q, r, c):
    """Exact U_n^(r)(c) for a rational schedule c."""
    n = len(q)
    law = [F(0)] * (n + 1)
    law[0] = F(1)
    total = F(0)
    for j in range(n):
        p = c[j] / q[j]
        delta = 1 - 1 / c[j]
        term = F(0)
        for k, probability in enumerate(law):
            weight = F(r) * (2**k - 1) / q[j] - delta
            if weight > 0:
                term += c[j] * probability * weight
        total += term
        if j + 1 < n:
            nxt = [F(0)] * (n + 1)
            for k, probability in enumerate(law):
                if probability:
                    nxt[k] += probability * (1 - p)
                    nxt[k + 1] += probability * p
            law = nxt
    return total


def main():
    # S6: the r=4, n=10 rational value recorded in STATUS.md.
    q6 = [3, 7, 9, 13, 15, 19, 25, 27, 33, 37]
    c6 = [F(x) for x in
          "1 1 1 13/9 15/11 19/15 25/13 9/5 11/7 37/9".split()]
    u6 = scalar_value(q6, 4, c6)
    assert u6 == F(928138856, 940355325)
    assert max(c6) > 2

    # r=5, n=27 shifted-prime certificate.  Read its exact rational schedule.
    root = Path(__file__).resolve().parents[2]
    cert = json.loads((root / "research/rstar11/scalar_n27_exact.json").read_text())
    c27 = [F(x) for x in cert["c"]]
    u27 = scalar_value(cert["q"], 5, c27)
    assert u27 == F(cert["U"])
    assert max(c27) > 2

    # A tight abstract boundary case for the generalized side-length statement:
    # q=(2,2), r=4, all four boxes of direction {1,2}.  At c=(1,1), U=1.
    assert scalar_value([2, 2], 4, [F(1), F(1)]) == 1
    # The q=1 degeneration is also harmless: q=(1,2), r=2, two boxes of
    # direction {1,2} cover the box and again give U=1 at c=(1,1).
    assert scalar_value([1, 2], 2, [F(1), F(1)]) == 1

    print("S6 U_10 exact:", u6)
    print("r=5 U_27 exact:", u27)
    print("max c in S6:", max(c6), "=", float(max(c6)))
    print("max c in r=5 n=27:", max(c27), "=", float(max(c27)))
    print("tight boundary values: U(2,2; r=4,c=1)=1, U(1,2; r=2,c=1)=1")
    print("ALL SCAL REVIEW CHECKS PASS")


if __name__ == "__main__":
    main()
