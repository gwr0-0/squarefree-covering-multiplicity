#!/usr/bin/env python3
"""Verify the curated checkpoint without rerunning heavy certificate generation."""

from __future__ import annotations

import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def check_manifest() -> None:
    manifest = ROOT / "MANIFEST.sha256"
    if not manifest.exists():
        raise AssertionError("MANIFEST.sha256 is missing")
    lines = manifest.read_text(encoding="utf-8").splitlines()
    for line in lines:
        if not line.strip():
            continue
        digest, rel = line.split("  ", 1)
        path = ROOT / rel
        if not path.is_file():
            raise AssertionError(f"manifest file missing: {rel}")
        got = sha256(path)
        if got != digest:
            raise AssertionError(f"manifest hash mismatch: {rel}\n got {got}\n exp {digest}")
    print(f"[PASS] manifest integrity: {len(lines)} files")


def check_witness_hashes() -> None:
    expected = {
        "artifacts/lns8/best_family8.json":
            "ee653a3552581b1eef0c154146479e6b0585161d4007948c641d4b54781a7a5c",
        "artifacts/lns8/best_family8.init8":
            "d1f005bdb2c8b7d32f7e4311704140060841d1d1001f4792a941f35aed0cd085",
        "artifacts/p7r5n5/best_p7r5_n5_84.init":
            "bf547594f49ec8cd51dde38f61e670ac7c00a1e2fe2148c49c26ba85c09ff68c",
        "artifacts/p11r8n4/best_p11_r8_n4.json":
            "9122a6e54e57014e5ebe63cd5ccc87daf7ca71635d4c3898a04d9de58c6dac9b",
        "artifacts/p11r7n9/best_p11_r7_n9.json":
            "304ef9dba922a5d2bf4ee87255d10fba7b846e1a5120ea29d7b2926bcb806f9c",
    }
    for rel, want in expected.items():
        got = sha256(ROOT / rel)
        if got != want:
            raise AssertionError(f"witness hash mismatch for {rel}: {got} != {want}")
        print(f"[PASS] witness hash: {rel}")


def run(label: str, cmd: list[str], *, cwd: Path = ROOT) -> str:
    print(f"[RUN ] {label}")
    cp = subprocess.run(
        cmd,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    if cp.returncode != 0:
        print(cp.stdout)
        raise AssertionError(f"{label} exited with status {cp.returncode}")
    print(f"[PASS] {label}")
    return cp.stdout


def need(text: str, fragments: list[str], label: str) -> None:
    for fragment in fragments:
        if fragment not in text:
            print(text)
            raise AssertionError(f"{label}: expected output fragment not found: {fragment!r}")


def main() -> None:
    try:
        import numpy as np
    except Exception as exc:
        raise SystemExit(
            "NumPy is required. Activate the virtual environment and run "
            "`python3 -m pip install -r requirements.txt`.\n"
            f"Import error: {exc}"
        )

    print(f"repository = {ROOT}")
    print(f"python = {sys.version.split()[0]}")
    print(f"numpy = {np.__version__}")
    check_manifest()
    check_witness_hashes()

    out = run(
        "p=5 n=8 structural/CRT JSON verifier",
        [
            sys.executable,
            "artifacts/lns8/verify_json8_structural.py",
            "artifacts/lns8/best_family8.json",
            "artifacts/lns8/best_family8.init8",
        ],
    )
    need(out, [
        "JSON rows=255",
        "total non-singleton boxes=741",
        "OK structural/CRT JSON verification",
    ], "p5 structural")

    out = run(
        "p=5 n=8 free-box independent exact verifier",
        [sys.executable, "artifacts/lns8/ref8zero/check_free.py"],
    )
    need(out, [
        "PASS independent NumPy exact free-box coverage check",
        "holes = 0 / 74547200",
        "maximum coverage = 7",
    ], "p5 free")

    out = run(
        "p=5 n=8 full-box independent exact verifier",
        [sys.executable, "artifacts/lns8/ref8zero/check_full_slab.py"],
    )
    need(out, [
        "PASS independent NumPy exact full-B slab coverage check",
        "holes full = 0 / 1078282205",
        "maximum coverage on B = 8",
    ], "p5 full")

    out = run(
        "p=7 n=5 free-box exact verifier",
        [
            sys.executable,
            "artifacts/p7r5n5/verify_pure.py",
            "free",
            "artifacts/p7r5n5/best_p7r5_n5_84.init",
        ],
    )
    need(out, ["N=16128 holes=0 boxes=84 max=4 min=1"], "p7 free")

    out = run(
        "p=7 n=5 full-box exact verifier",
        [
            sys.executable,
            "artifacts/p7r5n5/verify_pure.py",
            "full",
            "artifacts/p7r5n5/best_p7r5_n5_84.init",
        ],
    )
    need(out, ["N=323323 holes=0 boxes=109 max=5 min=1"], "p7 full")

    out = run(
        "p=11 n=4 r=8 free- and full-box exact verifier",
        [sys.executable, "artifacts/p11r8n4/verify_pure.py"],
    )
    need(out, [
        "directions = 11 boxes = 61 max_per_direction = 8",
        "free box: N=1485 holes=0 hist=[0, 804, 560, 105, 16]",
        "full box: N=46189 holes=0 hist=[0, 4940, 18776, 18337, 4136]",
        "union-bound capacities r=1..7: "
        "1213/34560 698/8415 2679/17920 3004/12285 345/896 3018/5005 2779/2880",
        "all capacities < 1; r=7 capacity = 2779/2880",
        "PASS p=11 r=8 n=4 exact free- and full-box verification",
    ], "p11 r8 n4")

    out = run(
        "p=11 r=7 n=9 layered exact cover verification",
        [sys.executable, "artifacts/p11r7n9/verify_layered.py"],
    )
    need(out, [
        "layer1: N7 24330240 old boxes 840 old dirs 120 holes 29661",
        "layer2: target points 30254220 uncovered 0 new boxes 1008 new dirs 220 max per dir 7",
        "PASS exact layered enumeration: n=9 free box q=(4,6,10,12,16,22,24,30,34), r=7",
    ], "p11 r7 n9")

    # Exact integer checks of the finite r=6 bounds and their scope.
    for script, label, expected in (
        ("check_n9.py", "general n=9 obstruction", "gap 47099867"),
        ("check_n10.py", "general n=10 obstruction", "uncovered points >= 101630015"),
        ("check_limit.py", "three-coordinate limitation", "minimum = 4506625895/4460795053"),
        ("check_frozen.py", "fixed 720-box base through n=14",
         "PASS no completion through n=14 for the specified 720 boxes"),
    ):
        out = run(
            f"p=11 r=6 {label}",
            [sys.executable, "-B", f"research/rstar11_r6_boundary/{script}"],
        )
        need(out, [expected, "PASS"], f"p11 r6 {label}")

    out = run(
        "exact rational U_10^(4) value",
        [sys.executable, "artifacts/p7r4dist/exact_n10.py"],
    )
    need(out, [
        "U_10 exact = 928138856/940355325",
        "U_10 < 1 : True",
    ], "exact n=10")

    out = run(
        "exact rational U_11^(4) value at best-found schedule",
        [sys.executable, "artifacts/p7r4dist/exact_n11.py"],
    )
    need(out, [
        "U_11 = 110644325768/105354624375",
        "U_11 > 1 : True",
    ], "exact n=11")

    out = run(
        "weighted prefix obstruction p=7 r=4 n=11",
        [sys.executable, "artifacts/weighted_prefix/check_n11.py"],
    )
    need(out, [
        "uniform cases=213/225 min gap=547191557",
        "PASS weighted prefix p=7 r=4 n=11",
    ], "weighted prefix n=11")

    out = run(
        "joint prefix restriction p=7 r=4 n=12",
        [sys.executable, "artifacts/joint_prefix/check.py"],
    )
    need(out, [
        "D H A B C overlap: 25084434375 599983000 10768117160 42200018620 26594870400 26242974100",
        "tables by yz count: [309, 62, 213, 500, 159]",
        "checked 1243 positive gaps, minimum 5*gap = 9376375",
        "PASS n=12 remaining shape 11112222 out of 326",
    ], "joint prefix n=12")

    out = run(
        "remaining yz and xyz restrictions p=7 r=4 n=12",
        [sys.executable, "artifacts/joint_prefix/remaining.py"],
    )
    need(out, [
        "yz = 0 bounds 2,3,4,5: [0, 0, 0, 1]",
        "yz = 1 bounds 2,3,4,5: [0, 0, 0, 4]",
        "yz = 2 bounds 2,3,4,5: [0, 0, 5, 17]",
        "yz = 3 bounds 2,3,4,5: [0, 11, 44, 45]",
        "yz = 4 bounds 2,3,4,5: [29, 116, 200, 113]",
        "minimum 5*gap for xyz bounds = 294979277375",
        "PASS n=12 b+c>=6 and at least two yz lines outside the 4 by 4 block",
    ], "remaining prefix n=12")

    out = run(
        "fixed three-coordinate test limitation p=7 r=4 n>=23",
        [sys.executable, "artifacts/joint_prefix/barrier.py"],
    )
    need(out, [
        "1823208032222651581470379545179217963235549343588/"
        "1822662365149260067455691230970759606715225390625",
        "PASS method limitation n>=23 in increasing tail order",
    ], "fixed test limitation")

    out = run(
        "slice line intersection bounds",
        [sys.executable, "artifacts/slice_n12/geometry.py"],
    )
    need(out, ["PASS line intersection bounds: 35721 triples"], "line intersections")

    out = run(
        "general slice obstruction p=7 r=4 n=12",
        [sys.executable, "artifacts/slice_n12/check.py"],
    )
    need(out, [
        "Roots: 345 tables by depth: [325, 569, 79, 6, 15]",
        "Final labelled cases before allocation: "
        "[('1111222244454647', ((0, 4, 0), (0, 4, 1), (0, 4, 2), (0, 4, 3)))]",
        "Strict integer margins: 994 minimum: 317387115305",
        "PASS slice obstruction p=7 r=4 n=12",
        "PASS n=13 append-only limitation: 18604230933359/887625152238825 "
        "< 49322514848/948191619375",
    ], "general slice obstruction")

    frontier = "research/rstar7_n13"
    for script, label, expected in [
        ("check_shapes.py", "p=7 n=13 prefix restrictions", [
            "All roots 1085 rows 13339 tables 12214 minimum 746647845131073728020500",
            "Remaining unfilled 01112222 01130222 01130444 11110023 11110026 "
            "11110122 11110222 11110224 11120222",
            "PASS Q13: excluded 244/326 full shapes, at least 7 distinct xy,xz patterns",
        ]),
        ("check12.py", "p=7 n=12 fixed test on the last prefix", [
            "PASS n=12: 62 rays x 19683 configurations, upper bound 50601552688958/50675594594625",
        ]),
        ("check13.py", "p=7 n>=13 fixed test limitation with arbitrary tail orders", [
            "PASS n>=13: 17 orbits x 326876 schedules, minimum "
            "2206557041089781248/2197971578952820125",
        ]),
    ]:
        out = run(label, [sys.executable, "-B", f"{frontier}/{script}"])
        need(out, expected, label)

    out = run(
        "p=7 dimension-13 alphabet obstructions",
        [sys.executable, "-B", "research/rstar7_alphabets/check.py"],
    )
    need(out, [
        "Last prefix 13 simple allocations, direct checks 40 special gap 11304268360098667",
        "Last prefix 15 allocations, upper bound 5867492363106114886/5871342502569009375",
        "Last prefix 15 allocations, upper bound 3228489796877499983/3232470136698928125",
        "Verified 9798 weight tables",
        "PASS Q13: first eleven primes required, at least 27 of 28 classes",
    ], "p=7 alphabet obstructions")

    out = run(
        "p=7 dimension-13 seven-pattern reduction",
        [sys.executable, "-B", "research/rstar7_seven/check.py"],
    )
    need(out, [
        "01112222 maximum block cost 4308266911784446537/4309961044257618750",
        "Split quadruples 480 labelled, 29 orbits",
        "11110026 maximum block cost 497235134114645998/497303794178296875",
        "11110224 maximum block cost 369349627243492552/369424973767224375",
        "Joint allocations 225 maximum cost 198903274063455503/198920702093911875",
        "Remaining split orbits 28",
        "Verified 14449 integer weight tables",
        "Remaining seven-pattern roots 11110026 11110222",
        "PASS Q13: four effective xy patterns required",
    ], "p=7 seven-pattern reduction")

    out = run(
        "projected integer budget limitations",
        [sys.executable, "artifacts/slice_n12/budget.py"],
    )
    need(out, [
        "fixed n=11 millionths rounded down: [1053545, 1012080, 1019563]",
        "all fixed schedules n>=20 millionths rounded down: [1001295, 1007151, 1005968]",
        "PASS projected integer budget examples",
    ], "projected budget examples")

    # The archived generator always writes beside its source. Recreate the
    # certificate in isolation so verification cannot overwrite the original.
    source = ROOT / "research/rstar11"
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for filename in ("exact_scalar_n27.py", "distort_r.py"):
            shutil.copyfile(source / filename, folder / filename)
        out = run(
            "exact p=11 r=5 scalar value at n=27",
            [sys.executable, "-B", "exact_scalar_n27.py"],
            cwd=folder,
        )
        certificate = "scalar_n27_exact.json"
        if (folder / certificate).read_bytes() != (source / certificate).read_bytes():
            raise AssertionError(f"Generated certificate differs from {source / certificate}")
    need(out, [
        "U_27 exact = 9224808540600476000032135714485240785/9241270098272022648973448437524848448",
        "sign LESS",
    ], "exact p=11 n=27")

    out = run(
        "current staircase certificate identities",
        [sys.executable, "verify_certificates2.py"],
        cwd=ROOT / "artifacts/staircase_more",
    )
    need(out, [
        "all 35 records: exact sum equality and TOTAL < 1 : PASS",
        "r*_infty(p) >= 46 for every prime p >= 167",
    ], "current staircase")

    out = run(
        "parent staircase JSON readability (audit dependency; old envelope not used)",
        [sys.executable, "verify_certificates.py"],
        cwd=ROOT / "artifacts/prime_staircase",
    )
    need(out, ["all 17 records: exact sum equality and TOTAL < 1 : PASS"], "parent staircase")

    out = run(
        "corrected six-tuple weighted-prefix sweep p=11 r=5",
        [sys.executable, "research/rstar11_six_tuple/scan_uniform.py"],
    )
    need(out, [
        "n32_published neg 0 sigs 0 worst/D "
        "18861659160084858977548921784105883060152348/"
        "43426455199679691649713534315080358089160333",
        "n33_published neg 30750 sigs 101",
        "n34_KSTAR neg 59832 sigs 255",
        "r6 n5 {'D': 77, 'neg': 0, 'worst_gapD': Fraction(11789, 77)",
    ], "six-tuple sweep")

    out = run(
        "kappa=2 joint threshold and certificate verification at n=33",
        [sys.executable, "research/rstar11_n33_joint/threshold_n33.py"],
    )
    need(out, [
        "F(2) numerator 605054665801234917961743453152841647583321563640 "
        "denom 541701602160804473638526627046312386804185993842",
        "F(2)-D= 63353063640430444323216826106529260779135569798",
    ], "kappa2 threshold")

    out = run(
        "exact kappa=2 joint certificates for all 5,721 shape classes",
        [sys.executable, "research/rstar11_n33_joint/verify_certificates.py"],
    )
    need(out, [
        "verified 5721 shape classes; failures 0",
        "min robust gap/D = 7.76800366566727",
        "PASS exact kappa=2 joint certificates for all 5721 shape classes",
    ], "kappa2 certificates")

    out = run(
        "n=34 kappa=2 joint threshold",
        [sys.executable, "research/rstar11_n34_joint/threshold_n34.py"],
    )
    need(out, [
        "kappa 2 F/D 1.130164751287094 F>=D True",
        "F2/D 1739005599576715476417843279792327190858048265/"
        "1538718666987481004126399441023812220246914957",
    ], "n34 kappa2 threshold")

    out = run(
        "exact kappa=2 joint certificates for all 34,085 shape classes at n=34",
        [sys.executable, "research/rstar11_n34_joint/verify_certificates.py"],
    )
    need(out, [
        "checked shape classes: 34085 failures: 0",
        "min robust gap / (D*den) = 0.08898893030073493",
        "PASS: exact kappa=2 joint certificates for all 34085 shape classes (n=34)",
    ], "n34 kappa2 certificates")

    out = run(
        "P(12,4) repair: refined S6d tables cover all count pairs",
        [sys.executable, "research/rstar7_p12_exclusion_repair/verify_refined_tables.py"],
    )
    need(out, [
        "valid refined tables 20",
        "PASS refined S6d tables: 20 q-robust integer tables cover all 103950 (b,c) pairs",
    ], "P(12,4) refined tables")

    out = run(
        "P(12,4) repair: strict all-fifteen allocation census",
        [sys.executable, "research/rstar7_p12_exclusion_repair/verify_census.py"],
    )
    need(out, [
        "baseline strict all-15 perq: {'empty': 50779, 'singletons': 1946, "
        "'deeper': 795, 'missing_all15': 106} missing_all15 106",
        "refined strict all-15 perq: {'empty': 50779, 'singletons': 1946, "
        "'deeper': 901} missing_all15 0",
        "refined strict all-15 robust: {'empty': 50743, 'singletons': 1965, "
        "'deeper': 918} missing_all15 0",
        "PASS strict all-15 P(12,4) repair census",
    ], "P(12,4) repair census")

    out = run(
        "independent codimension-three slab audit",
        ["bash", "research/p7_allslab_threshold/run_audit.sh"],
    )
    need(out, ["run_all complete"], "codimension-three slab audit")

    out = run(
        "p=13 and p=17 finite upper bounds",
        [sys.executable, "research/rstar13_rstar17_finite/verify.py"],
    )
    need(
        out,
        [
            "p=13 n=4 r=10: free N=2457 holes=0 max=3",
            "p=13 n=4 r=10: full N=96577 holes=0 max=4",
            "p=13 n=3 r=11: full N=4199 holes=0 max=3",
            "p=13 n=3 r=10 obstruction: min guaranteed uncovered",
            "p=17 n=3 r=13: full N=7429 holes=0 max=3",
            "p=17 n=3 r=12 capacity 288/385 < 1",
            "PASS rstar13_rstar17_finite",
        ],
        "rstar13 rstar17 finite bounds",
    )

    out = run(
        "p=11 r=6 n=7 construction base",
        [sys.executable, "research/rstar11_r6_base/verify_base.py"],
    )
    need(
        out,
        [
            "N 48923875 marks 58224708 holes 6481571",
            "PASS independent exact enumeration of r=6,n=7 base",
        ],
        "rstar11 r6 base",
    )

    out = run(
        "second-round all-n structural arithmetic and boundaries",
        [sys.executable, "research/p7_structural_round2/verify_structural.py"],
    )
    need(out, [
        "residual-slack / support-propagation vectors: PASS",
        "univariate Hall exact optima: PASS",
        "292-box Hall-negative family (all-used, containment, hole, H13, no low-load 2-orientation, roof failure, capacity): PASS",
        "PASS all-n structural round-2 arithmetic and boundary checks",
    ], "round-2 structural bounds")

    out = run(
        "isolated-hole lower bound: optimized S6b certificates and nodes",
        [sys.executable, "research/p7_structural_round3/verify_isoholes.py"],
    )
    need(out, [
        "all 1243 integer certificates verified",
        "nodes 1380",
        "PASS S6b integer certificates; new lower bound 485406225",
    ], "isolated-hole lower bound")

    out = run(
        "full-R6 toy roof pair: structure, TLD, private points and TI",
        [sys.executable, "research/p7_structural_round3/verify_fullr6_toy.py"],
    )
    need(out, [
        "F-private: top boxes 86 /86; A boxes 104 /104  => R6 OK",
        "PASS full-R6 toy structure, TLD, F-private and TI checks",
    ], "full-R6 toy")

    out = run(
        "full-R6 toy roof pair: the PG obstruction to M1",
        [sys.executable, "research/p7_structural_round3/pg_fullr6.py"],
    )
    need(out, [
        "H-covering subsets 260993 PG failure mask None",
        "PASS full-R6 toy PG0 certificate: no H-covering S is patchable",
    ], "full-R6 toy PG")

    print()
    print("Not rerun here: full p7 no-3 and shifted no-4 analytic-tail generators.")
    print("They are preserved with their logs under artifacts/p7cert and artifacts/smallprime_audit.")
    print("CHECKPOINT VERIFICATION: PASS")


if __name__ == "__main__":
    main()
