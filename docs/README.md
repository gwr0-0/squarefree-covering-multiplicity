# Original reports and provenance

`docs/originals/` contains selected historical reports copied verbatim from the source workspace `open-math-agents` (top-level `erdos7-*.md` files). They are preserved for proof detail and chronology. Several contain status statements that were true when written and are now superseded. The current authority is always `../STATUS.md`.

Do not edit files in `originals/` to make them look current. Add a new dated report and update `STATUS.md`.

## Included reports and their role

| File | Role / caveat |
|---|---|
| `erdos7-distortion-alln-result.md` | Main all-n no-2 proof; updated header points to the later exact value \(r^*_\infty(5)=3\). |
| `erdos7-rstar3-equals3.md` | Discovery and audit summary for the explicit p=5,n=8 3-cover; establishes \(r^*_\infty(5)=3\). |
| `erdos7-p7alln-result.md` | All-n no-3 theorem at p=7; its header was updated to the sharper upper bound 5. |
| `erdos7-p7r5-cover-result.md` | Explicit p=7,n=5 5-cover and resulting \(r^*(n)=5\) for \(5\le n\le10\). |
| `erdos7-p7r4-result.md` | Earlier overview that records the exact U_10^(4)<1 certificate; see `artifacts/p7r4dist/FINDINGS.md` for the full state and numerical caveats. |
| `erdos7-shifted-prime-corollary.md` | Corollary \(r^*_\infty(p)\ge5\) for p>=11 and slicing upper bound at p=11; relies on the repaired audit. |
| `erdos7-round71-followup-result.md` | Earlier staircase milestone; later envelope is in `staircase_more`. |
| `erdos7-round72-forgoing-excluded-result.md` | Computer-assisted exclusion of forgoing trees through n<=12; some earlier intermediate claims were later retracted. |
| `erdos7-round73-forgoing-n14-result.md` | Rebuilt forgoing-tree exclusion through n<=14. |
| `erdos7-round74-forgoing-n15-result.md` | Consolidated computer-assisted exclusion through n<=15. |
| `erdos7-round75-n16-partial-result.md` | Partial n=16 status and all-n LP observation. |

Additional authoritative material lives inside artifact directories rather than `docs/originals/`:

- `../artifacts/p7cert/FINDINGS.md`: detailed no-3 certificate at p=7;
- `../artifacts/p7r4dist/FINDINGS.md`: r=4 scalar method, exact values and numerical warning;
- `../artifacts/smallprime_audit/AUDIT.md`: repair of the shifted r=4 certificate;
- `../artifacts/prime_staircase/REPORT.md`: older staircase, retained for dependency/audit;
- `../artifacts/staircase_more/REPORT.md`: current 35-record staircase and independent audit;
- `../artifacts/p7r5n5/FINDINGS.md`: p=7,n=5 construction/search record;
- `../artifacts/lns8/ref8zero/REFEREE.md`: independent p=5,n=8 coverage audit;
- `../research/*/REPORT.md`, `../research/rstar11/FINDINGS.md`: frontier details.

## Evidence status reminder

The presence of a file here does not mean every sentence in it is current or proved. Check `../STATUS.md` and `../RETRACTIONS.md` before quoting any result.
