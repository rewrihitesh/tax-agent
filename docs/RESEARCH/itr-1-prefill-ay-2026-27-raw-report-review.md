# ITR-1 Prefilled JSON Raw Report Review - AY 2026-27

Date reviewed: 2026-06-21

Status: Raw report reviewed; not verified; parser still blocked

Raw input reviewed:

- `docs/RESEARCH/raw/AY 2026-27 ITR Prefill Research.md`

Related verified sources:

- `docs/RESEARCH/verified/itr-1-schema-to-eligibility-facts-ay-2026-27.md`
- `docs/RESEARCH/sources/itr-1-ay-2026-27-official-evidence.md`
- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md`

## Summary

The raw Deep Research report is useful for discovery, but it is not reliable enough to promote to `verified/` or to use for parser implementation.

The report's safest conclusion is that a production Prefilled JSON parser is not ready. That conclusion matches the project's current boundary: official ITR-1 return schema paths have been mapped, but the actual portal Prefilled JSON export envelope remains unverified.

## Useful Claims To Carry Forward

- Prefilled JSON should be treated as distinct from the official ITR-1 return schema until proven otherwise.
- Prior-year or last-filed return data must be treated as signal-only, not current-year proof.
- Parser implementation should remain blocked until actual Prefilled JSON envelope paths are confirmed.
- The open research list correctly focuses on assessment year, residential status, house property, section 112A LTCG, agricultural income, non-salary TDS, Schedule ESOP, section 5A, Schedule CFL, and source priority.
- A machine-readable mapping with 22 facts is useful as a draft shape after cleanup, but the values inside it remain raw hypotheses.

## Claims Not Accepted As Verified

These claims must not be used for implementation unless independently verified:

- `/PrefillData` as the official Prefilled JSON root envelope.
- `/PrefillData/assessmentYear` as an official assessment-year path.
- `/PrefillData/PersonalInfo/ResidentialStatus` as a confirmed AY 2026-27 ITR-1 prefill path.
- `/PrefillData/TDSDetails/TDSOtherThanSalary` as the confirmed non-salary TDS path.
- `/PrefillData/SalaryData/Relief89A` as an official prefill path for retirement-benefit account income or relief.
- Any `confirmed_from_sanitized_itr1_sample` claim, because no sanitized AY 2026-27 ITR-1-eligible Prefilled JSON sample has been verified in this repository.
- Any `absence_means_false: true` claim for Prefilled JSON fields. Absence semantics are not verified.
- Any `research_needed: false` claim attached to prior-year signals or user-question blockers.
- The claim that AY 2026-27 portal schemas or validations are structured around Income Tax Act, 2025 section references. This may be a secondary-source claim, but it is not part of the verified AY 2026-27 ITR-1 eligibility evidence.

## Direct Conflicts With Verified Evidence

### Section 194N

The raw report says that TDS under section 194N does not disqualify the taxpayer from ITR-1.

This conflicts with verified official evidence. The ITR-1 heading and FAQ say ITR-1 is not for a person in whose case TDS has been deducted under section 194N.

Implementation implication: `has_tds_194n` remains an ITR-1 blocker for AY 2026-27.

### Racehorse TDS Code

The raw report uses `94BB` for horse-race winnings.

The verified return schema mapping recorded `4BB` as the horse-race coded enum. This must be checked against any actual Prefilled JSON sample before parser logic is written.

Implementation implication: do not implement a `94BB` match for racehorse income unless verified from a source that actually uses that code.

### Absence Semantics

The raw report marks absence as false for fields including 194N, deferred ESOP tax, brought-forward/carry-forward loss, and VDA transfer.

The project has not verified Prefilled JSON absence semantics. Missing keys, null objects, empty arrays, or unpopulated source feeds must not be treated as `False` unless an official source or controlled sample proves that meaning.

Implementation implication: unverified missing facts should become `needs_more_information`, not `False`.

## Machine-Readable Section Status

The raw report's machine-readable section has been cleaned enough to preserve as raw research:

- The JSON is now in a fenced `json` block.
- Markdown escapes in JSON keys were normalized.
- It parses as JSON.
- It contains 22 facts.
- Embedded base64 image references were removed.

This cleanup does not verify the mapping values.

## Verification Tasks Before Parser Work

1. Obtain or construct a sanitized AY 2026-27 ITR-1-eligible Prefilled JSON sample with all real taxpayer values removed.
2. Verify the actual top-level envelope shape.
3. Verify the assessment-year path and normalization.
4. Verify residential-status path and enum values.
5. Verify current-year house-property path and count semantics.
6. Verify section 112A LTCG path, if present.
7. Verify agricultural-income path and discriminator.
8. Verify non-salary TDS path and section code values for 194N, 194S, lottery, and racehorse signals.
9. Verify section 5A, Schedule ESOP, and Schedule CFL populated shapes.
10. Define source priority between Prefilled JSON, Form 16, AIS, Form 26AS, user answers, and manual overrides.

## Parser Readiness

Current verdict: Do not implement a Prefilled JSON adapter yet.

Safe now:

- Keep raw and draft research artifacts.
- Create synthetic fixture plans.
- Build validation scripts for research JSON and privacy checks.

Blocked:

- Real Prefilled JSON parser implementation.
- Treating raw report paths as verified.
- Treating missing Prefilled JSON fields as false.
