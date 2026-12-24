"""Re-verify certificates.json with exact Fraction arithmetic only.

Checks:
  * U_N^+ + trunc^+ + tail^+ == TOTAL^+   (exact rational equality)
  * TOTAL^+ < 1
  * claimed_bound == r+1
  * the stated monotone envelope: for a prime p, max bound over starts <= p.
"""
import json
import sys
from fractions import Fraction as F

sys.set_int_max_str_digits(2000000)


def isprime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def main():
    d = json.load(open("certificates.json"))
    recs = d["records"]
    for rec in recs:
        u = F(rec["U_N_upper"])
        t = F(rec["truncation_upper"])
        a = F(rec["tail_upper"])
        tot = F(rec["total_upper"])
        assert u + t + a == tot, rec["r"]
        assert tot < 1, rec["r"]
        assert rec["claimed_bound"] == rec["r"] + 1
        assert isprime(rec["start"])
        for key in ("H", "C"):
            F(rec[key])
    print("all", len(recs), "records: exact sum equality and TOTAL < 1 : PASS")

    # monotone envelope over the primes up to the largest recorded start
    bound = {}
    for p in range(13, 68):
        if isprime(p):
            vals = [rec["claimed_bound"] for rec in recs if rec["start"] <= p]
            bound[p] = max(vals) if vals else None
    print("prime p : r*_infty(p) >= bound (conditional)")
    for p in sorted(bound):
        print("%3d : %s" % (p, bound[p]))


if __name__ == "__main__":
    main()
