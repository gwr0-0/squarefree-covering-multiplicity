"""Exact all-n staircase certificates with the sharper tail bound (tail2).

All proofs are conditional on the accepted scalar comparison (SCAL).  Writes
certificates2.json / certificates2.log in this directory only.
"""
import sys
import json
import time

sys.set_int_max_str_digits(2000000)

from fractions import Fraction as F
import stair_lib2 as L

N = 50000
KMAX = 100
SBITS = 256

# Record rows of the resulting envelope:
#   (r, start prime p0, H); claim r*_infty(p) >= r+1 for every prime p >= p0.
CASES = [
    (5, 13, "49/5"),
    (6, 17, "57/5"),
    (7, 19, "133/10"),
    (9, 23, "37/2"),
    (10, 29, "18"),
    (11, 31, "99/5"),
    (13, 37, "27"),
    (14, 41, "141/5"),
    (15, 43, "29"),
    (17, 47, "36"),
    (18, 53, "71/2"),
    (19, 59, "36"),
    (21, 61, "43"),
    (22, 67, "85/2"),
    (23, 71, "497/10"),
    (25, 73, "101/2"),
    (26, 79, "262/5"),
    (27, 83, "549/10"),
    (28, 89, "60"),
    (29, 89, "599/10"),
    (30, 97, "297/5"),
    (31, 101, "629/10"),
    (32, 103, "326/5"),
    (33, 107, "669/10"),
    (34, 109, "346/5"),
    (35, 113, "719/10"),
    (37, 127, "769/10"),
    (38, 131, "382/5"),
    (39, 137, "789/10"),
    (40, 139, "427/5"),
    (41, 149, "169/2"),
    (42, 151, "448/5"),
    (43, 157, "179/2"),
    (44, 163, "456/5"),
    (45, 167, "909/10"),
]


def main():
    recs = []
    for (r, start, Hs) in CASES:
        H = F(Hs)
        t0 = time.time()
        out = L.certify2(r, start, H, N, KMAX, sbits=SBITS)
        assert out["total"] < 1, (r, start, H)
        rec = {
            "r": r, "start": start, "H": str(H), "N": N, "Kmax": KMAX,
            "sbits": SBITS, "P0": out["P0"], "C": str(out["C"]),
            "U_N_upper": str(out["Uupper"]),
            "P_N_upper": str(out["PN"]),
            "truncation_upper": str(out["trunc"]),
            "tail_upper": str(out["tail_upper"]),
            "total_upper": str(out["total"]),
            "total_upper_decimal": format(float(out["total"]), ".15f"),
            "claimed_bound": r + 1,
            "seconds": round(time.time() - t0, 2),
        }
        recs.append(rec)
        print("r=%2d start=%3d H=%-8s U=%.9f trunc=%.2e tail=%.9f"
              " TOTAL=%.12f  %s"
              % (r, start, H, float(out["Uupper"]), float(out["trunc"]),
                 float(out["tail_upper"]), float(out["total"]),
                 "OK" if out["total"] < 1 else "FAIL"), flush=True)

    with open("certificates2.json", "w") as f:
        json.dump({"N": N, "Kmax": KMAX, "sbits": SBITS,
                   "tail": "tail2 (see REPORT.md section 2)",
                   "records": recs}, f, indent=1)
    print("wrote certificates2.json with", len(recs), "records")


if __name__ == "__main__":
    main()
