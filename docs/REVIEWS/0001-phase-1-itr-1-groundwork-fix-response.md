# Review 0001 Fix Response

Date: 2026-06-21

Review addressed: `docs/REVIEWS/0001-phase-1-itr-1-groundwork-review.md`

Original reviewed commit: `58d454b`

Status: Fixes applied, ready for re-review

## Summary

The review verdict was `APPROVE WITH FIXES`. This response records the documentation and fixture changes made before implementation.

No implementation code was written.

## High Findings

### H1 - Evaluator Output Enum Mismatch

Status: Fixed

Changes:

- Added canonical evaluator outcomes to `docs/ARCHITECTURE/phase-1-implementation-readiness.md`.
- Updated `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md` to use `needs_more_information` instead of `ask_user`.
- Kept review warnings separate from evaluator outcomes.
- Updated `docs/ARCHITECTURE/phase-1-canonical-taxpayer-data-model.md` to use the canonical outcome set.

Canonical outcomes:

- `allow_itr1`
- `block_itr1`
- `route_out_of_phase1`
- `needs_more_information`
- `unsupported_assessment_year`

### H2 - Unsupported AY Semantics

Status: Fixed

Changes:

- Added `unsupported_assessment_year` as a distinct pre-eligibility outcome.
- Added stable rule ID `AY-UNSUPPORTED-001`.
- Updated FX-ITR1-012 to expect `unsupported_assessment_year` and to state that processing stops before ITR-1 eligibility evaluation.
- Updated the validation taxonomy to distinguish unsupported AY from ITR-1 blockers.

### H3 - Validation Category Mismatch

Status: Fixed

Changes:

- Declared the seven-category taxonomy as canonical in `docs/ARCHITECTURE/validation-taxonomy-and-package-readiness.md`.
- Added `missing_information` and `unsupported` to the canonical model, source-lineage model, raw research README, verified research README, and prompt wording.

Canonical categories:

- `error`
- `warning`
- `missing_information`
- `assumption`
- `recommendation`
- `information`
- `unsupported`

### H4 - Official Evidence Auditability

Status: Fixed for first implementation slice

Changes:

- Added `docs/RESEARCH/sources/itr-1-ay-2026-27-official-evidence.md`.
- Recorded official source URLs, downloaded artifact sizes, SHA-256 hashes, page references, JSON paths, and exact excerpts for load-bearing claims.

### H5 - Two-House-Property Evidence

Status: Fixed

Changes:

- Added exact Rule 12 substitution text to the official evidence file.
- Added official ITR-1 heading and official downloads-page description confirming `two house properties`.
- Evidence file now captures the schedule note for up to two properties and house-property loss routing.

## Medium Findings

### M1 - 1961 Act Vs 2025 Act Transition

Status: Fixed

Changes:

- Added an explicit guardrail in verified research and reconciliation notes: AY 2026-27 ITR-1 sources checked here are framed under the Income-tax Act, 1961 and Income-tax Rules, 1962 amendments.
- Added a warning not to apply Income-tax Act, 2025 / `Tax Year 2026-27` section numbering or renamed forms to this implementation slice.

### M2 - Rs. 50 Lakh Threshold Input Contract

Status: Fixed

Changes:

- Added explicit normalized input contract: `total_income_excluding_112a_ltcg`.
- Defined it as the official total-income value excluding C3(a)(iii), not raw gross income.
- Added threshold fixtures at Rs. 50,00,000 and Rs. 50,00,001.

### M3 - Statutory Boundary Fixtures

Status: Fixed

Changes:

- Added LTCG section 112A boundary fixture at Rs. 1,25,000.
- Added agricultural income boundary fixtures at Rs. 5,000 and Rs. 5,001.

### M4 - Minimum Fixture Set Missing Route-Out Outcome

Status: Fixed

Changes:

- Added FX-ITR1-009 to the minimum implementation fixture set.

### M5 - Two-House Warning Without Stable ID

Status: Fixed

Changes:

- Added `WARN-004` to the decision table.
- Updated FX-ITR1-002 to expect `WARN-004`.

## Low Findings

### L1 - Deferred Raw Claims

Status: Fixed

Changes:

- Added a reconciliation section for raw claims deferred pending official ITR-1 instructions.
- Explicitly deferred TDS-in-another-person's-hands and clubbing/relief claims from the rejected Rule 164 framing.

### L2 - Retirement Benefit Wording

Status: Fixed

Changes:

- Clarified that income/relief from a retirement benefit account blocking ITR-1 is distinct from AY 2026-27 removal of a foreign-retirement-benefit reporting field.

### L3 - Canonical Model Breadth

Status: Fixed

Changes:

- Added readiness note that the first implementation slice should implement only the eligibility-relevant subset of the canonical taxpayer model.

### L4 - Real Taxpayer File In Working Tree

Status: Mitigated

Changes:

- Confirmed the `itr/` directory no longer exists under the repo root.
- Confirmed tracked project files do not contain real taxpayer artifacts, and the original reviewed path has been redacted in the review record.
- Added `docs/DATA_HANDLING.md`.
- Linked data-handling policy from the root `README.md`.

## Re-Review Recommendation

Re-review should focus on:

- The canonical evaluator outcome contract.
- The unsupported AY pre-eligibility behavior.
- The official evidence file and checksums.
- The expanded fixture set.
- Data-handling policy clarity.

If these fixes are accepted, the first deterministic AY 2026-27 ITR-1 eligibility evaluator can proceed after user approval.

## Post Re-Review Residuals

The follow-up re-review approved the first implementation slice and identified low-severity residuals. These were addressed before pushing:

- Redacted the real taxpayer path in the original review record.
- Clarified that `case_status` and `supported_scope_status` are derived workflow/scope fields, not evaluator outcomes.
- Mirrored the retirement-benefit-account clarification in the decision table.
- Re-ran privacy checks: no tracked reviewed private identifier strings, no `itr/` directory, no `data/` directory, and no tracked PDF/JSON/ZIP/CSV/XLSX artifacts.