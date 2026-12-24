"""Exact-rational verification of certificates2.json + print the monotone envelope."""
import json
import sys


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
    sys.set_int_max_str_digits(2000000)
    from fractions import Fraction as F
    d = json.load(open("certificates2.json"))
    recs = d["records"]
    for rec in recs:
        u = F(rec["U_N_upper"])
        tr = F(rec["truncation_upper"])
        ta = F(rec["tail_upper"])
        tot = F(rec["total_upper"])
        assert u + tr + ta == tot, rec["r"]
        assert tot < 1, rec["r"]
        assert rec["claimed_bound"] == rec["r"] + 1
        assert isprime(rec["start"])
    print("all", len(recs), "records: exact sum equality and TOTAL < 1 : PASS")

    # envelope over the primes up to the largest recorded start, plus a
    # statement about all larger primes via the final row.
    pmax = max(rec["start"] for rec in recs)
    env = {}
    for p in range(13, pmax + 1):
        if isprime(p):
            vals = [rec["claimed_bound"] for rec in recs if rec["start"] <= p]
            env[p] = max(vals)
    print("envelope [conditional on SCAL]:")
    for p in sorted(env):
        print("%4d : r*_infty(p) >= %d" % (p, env[p]))
    print("and r*_infty(p) >= %d for every prime p >= %d"
          % (max(rec["claimed_bound"] for rec in recs), pmax))

    # record rows with strict envelope increase
    print("\nstrict records (start prime, r, new bound):")
    cur = 0
    for rec in sorted(recs, key=lambda z: (z["start"], -z["claimed_bound"])):
        if rec["claimed_bound"] > cur:
            cur = rec["claimed_bound"]
            print("  start=%3d r=%2d bound=%2d" % (rec["start"], rec["r"], cur))


if __name__ == "__main__":
    main()
