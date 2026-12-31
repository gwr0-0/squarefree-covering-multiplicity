# Editorial scope-cleanup audit (2026-12-31)

This record documents an editorial cleanup of repeated scope disclaimers. The
project began as an attempt at the official Erdős–Selfridge / Erdős #7
odd-covering problem; the accepted checkpoint is the distinct squarefree
box-cover problem. The canonical statement now appears in `AGENTS.md` and
`README.md`, including that historical origin.

## What changed

- Redundant scope-disclaimer clauses were removed from current guidance and
  from 62 archived research reports under `research/`. The removed text only
  restated that the work is not the official problem, usually as a report
  header/footer or as the last item in a list of non-claims.
- No mathematical statement, evidence label, theorem scope, status, dependency,
  numerical value, link, or reproduction command was changed. Only prose
  disclaimers were removed or consolidated.
- Mentions were retained where the official problem is substantively
  discussed, for example in `research/horizon/review/REPORT.md`,
  `research/literature_github/REPORT.md`,
  `research/literature_squarefree/REPORT.md`,
  `research/referee_audit/`, `research/harmonic_referee/REFEREE_REPORT.md`,
  `artifacts/lns8/ref8zero/REFEREE.md`, and the literature data files.
- `docs/originals/` was not edited. Those files are historical source reports
  and keep their original wording.
- `research/INDEX.md` records the cleanup and links here.

## Current guidance edited

`AGENTS.md`, `README.md`, `START_HERE.md`, `STATUS.md`, `OPEN_PROBLEMS.md`,
`RETRACTIONS.md`, `NEW_SESSION_PROMPT.md`, `research/INDEX.md`.

## Archived research reports edited

- `research/blocker_tails/README.md`
- `research/harmonic_referee/REFEREE_REPORT.md`
- `research/literature_counts/REPORT.md`
- `research/literature_squarefree/REPORT.md`
- `research/literature_wide/REPORT.md`
- `research/next_directions/ROADMAP.md`
- `research/overlap_02815/REFEREE_TASK.md`
- `research/overlap_02815_referee/LITERATURE_AND_PUBLICATION.md`
- `research/overlap_02815_referee/REFEREE_REPORT.md`
- `research/p7_allslab_threshold/ALLSLAB_AUDIT.md`
- `research/p7_allslab_threshold/ALLSLAB_PROOF.md`
- `research/p7_allslab_threshold/AUDIT.md`
- `research/p7_allslab_threshold/BAD_TRIPLES.md`
- `research/p7_allslab_threshold/README.md`
- `research/p7_allslab_threshold/THRESHOLD_CODIM3.md`
- `research/p7_recent_structural/REPORT.md`
- `research/p7_recent_structural/evidence/p7_alln_round3_REPORT.md`
- `research/p7_recent_structural/evidence/p7_asymptotic_r3_REPORT.md`
- `research/p7_recent_structural/evidence/p7_cap3_construct_REPORT.md`
- `research/p7_recent_structural/evidence/p7_highh_round4_REPORT.md`
- `research/p7_recent_structural/evidence/p7_n13_higharity_REPORT.md`
- `research/p7_recent_structural/evidence/p7_obstruction_slice_REPORT.md`
- `research/p7_recent_structural/evidence/p7_obstruction_weight_REPORT.md`
- `research/p7_recent_structural/evidence/p7_relaxed_p12_REPORT.md`
- `research/p7_recent_structural/evidence/p7_relaxed_p12_round6_REPORT.md`
- `research/p7_recent_structural/evidence/p7_roof_audit_REPORT.md`
- `research/p7_structural_round2/REPORT.md`
- `research/p7_structural_round2/evidence/p12_exact_new_REPORT.md`
- `research/p7_structural_round2/evidence/polynomial_orientation_REPORT.md`
- `research/p7_structural_round2/evidence/residual_coupling_REPORT.md`
- `research/p7_structural_round2/evidence/residual_slack_REPORT.md`
- `research/p7_structural_round2/evidence/univariate_Hall_REPORT.md`
- `research/p7_structural_round3/REPORT.md`
- `research/pair_0272/README.md`
- `research/pair_0272_referee/REFEREE_REPORT.md`
- `research/rstar11_n33_joint/REPORT.md`
- `research/rstar11_n34_joint/REPORT.md`
- `research/rstar11_n35_n36/REPORT.md`
- `research/rstar11_n35_n36/evidence/g3_lambda_REPORT.md`
- `research/rstar11_n35_n36/evidence/prior_row87_REPORT.md`
- `research/rstar11_n35_n36/evidence/prior_rows_0_1_REPORT.md`
- `research/rstar11_n35_n36/evidence/prior_rows_43_183_5811_REPORT.md`
- `research/rstar11_n35_n36/evidence/row3152_REPORT.md`
- `research/rstar11_n35_n36/n36/REPORT.md`
- `research/rstar11_r6_base/REPORT.md`
- `research/rstar13_rstar17_finite/README.md`
- `research/rstar13_rstar17_finite/REPORT.md`
- `research/rstar7_p12_exclusion/REPORT.md`
- `research/rstar7_p12_exclusion/evidence/audit_p12_closure_REPORT.md`
- `research/rstar7_p12_exclusion/evidence/p12_shallow_TABLES_REPORT.md`
- `research/rstar7_p12_exclusion_repair/AUDIT.md`
- `research/rstar7_p12_exclusion_repair/REPORT.md`
- `research/second_order_referee/REFEREE_REPORT.md`
- `research/second_order_revision1/README.md`
- `research/strong_blockers_revision2/README.md`
- `research/strong_blockers_revision2_referee/REFEREE_REPORT.md`
- `research/strong_blockers_revision3/README.md`
- `research/strong_blockers_revision3_referee/PUBLIC_LITERATURE_REVIEW.md`
- `research/strong_blockers_revision3_referee/REFEREE_REPORT.md`
- `research/strong_blockers_revision4/README.md`
- `research/theorem_d_revision1/README.md`
- `research/theorem_d_revision1/RESPONSE.md`

## Checks

- `git diff --check` passes.
- `python3 scripts/verify_core.py` was rerun after the edits and ended with
  `CHECKPOINT VERIFICATION: PASS`.
- `MANIFEST.sha256` was regenerated for the edited tracked files.
- No commit, push, or publication was performed.
