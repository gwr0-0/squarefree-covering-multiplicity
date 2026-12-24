"""All-n scalar-distortion certificates for the prime staircase.

Conditional only on the accepted scalar comparison (SCAL) recorded in
staircase_lib.py / REPORT.md.  Files written: certificates.json,
certificates.log (redirected by the caller).  No top-level file touched.
"""
from fractions import Fraction as F
import json
import sys
import time

sys.set_int_max_str_digits(2000000)

import staircase_lib as L

N = 50000
KMAX = 100
SBITS = 256

# (r, start prime p0, H); claim: no r-admissible cover with all primes >= p0,
# i.e. r*_infty(p) >= r+1 for every prime p >= p0.
CASES = [
    (5,  13, F(49, 5)),    # 9.8
    (6,  17, F(57, 5)),    # 11.4
    (7,  19, F(133, 10)),  # 13.3
    (8,  23, F(72, 5)),    # 14.4
    (9,  29, F(83, 5)),    # 16.6
    (10, 29, F(18, 1)),    # 18.0
    (11, 31, F(99, 5)),    # 19.8
    (12, 37, F(108, 5)),   # 21.6
    (13, 41, F(114, 5)),   # 22.8
    (14, 43, F(49, 2)),    # 24.5
    (15, 47, F(27, 1)),    # 27.0
    (16, 53, F(30, 1)),    # 30.0
    (17, 53, F(32, 1)),    # 32.0
    (18, 59, F(34, 1)),    # 34.0
    (19, 59, F(36, 1)),    # 36.0
    (20, 61, F(38, 1)),    # 38.0
    (21, 67, F(40, 1)),    # 40.0
]


def main():
    records = []
    for (r, start, H) in CASES:
        t0 = time.time()
        out = L.certify(r, start, H, N, KMAX, sbits=SBITS)
        assert out["total"] < 1, (r, start)
        rec = {
            "r": r,
            "start": start,
            "H": str(H),
            "N": N,
            "Kmax": KMAX,
            "sbits": SBITS,
            "P0": out["P0"],
            "C": str(out["C"]),
            "U_N_upper": str(out["Uupper"]),
            "P_N_upper": str(out["PN"]),
            "truncation_upper": str(out["trunc"]),
            "tail_upper": str(out["tail_upper"]),
            "total_upper": str(out["total"]),
            "total_upper_decimal": format(float(out["total"]), ".15f"),
            "claimed_bound": r + 1,
            "seconds": round(time.time() - t0, 2),
        }
        records.append(rec)
        print("r=%2d start=%2d H=%-6s P0=%d" % (r, start, str(H), out["P0"]))
        print("   U_N^+ = %s" % format(float(out["Uupper"]), ".12f"))
        print("   P_N^+ = %s" % format(float(out["PN"]), ".6g"))
        print("   trunc^+ = %s" % format(float(out["trunc"]), ".6g"))
        print("   tail^+  = %s" % format(float(out["tail_upper"]), ".12f"))
        print("   TOTAL^+ = %s  < 1 : %s   claimed r_inf(p)>=%d for p>=%d"
              % (format(float(out["total"]), ".15f"), out["total"] < 1,
                 r + 1, start))
        print("   seconds", rec["seconds"], flush=True)

    with open("certificates.json", "w") as f:
        json.dump({"N": N, "Kmax": KMAX, "sbits": SBITS,
                   "records": records}, f, indent=1)
    print("wrote certificates.json with", len(records), "records")


if __name__ == "__main__":
    main()
