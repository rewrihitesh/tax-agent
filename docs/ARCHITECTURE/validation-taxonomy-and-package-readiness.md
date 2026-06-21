# Validation Taxonomy And Package Readiness

Date: 2026-06-21

Status: Draft, ready for first implementation planning

Assessment Year focus: AY 2026-27 / FY 2025-26

## Purpose

This document defines the first validation taxonomy and package-readiness gate for Phase 1.

It is intentionally pre-code. It describes how deterministic validation should classify findings before any filing package is considered review-ready.

## Validation Principles

- Deterministic rules produce validation results.
- AI may explain validation results, but it must not decide severity.
- Eligibility blockers must stop package generation.
- Missing required information must stop package generation until resolved.
- Source conflicts must be visible and resolved before approval.
- Assumptions must be explicit and user-visible.
- Recommendations must never be mixed with errors.

## Validation Categories

This seven-category set is canonical for the first implementation slice.

| Category | Meaning | Blocks package generation? | Human-visible? | Example |
| --- | --- | --- | --- | --- |
| error | Deterministic blocker or invalid filing condition. | Yes | Yes | Taxpayer has STCG, so ITR-1 cannot be used. |
| warning | Possible issue requiring review. | No, unless unresolved by policy | Yes | Form 16 salary differs from prefilled JSON. |
| missing_information | Required value is absent. | Yes | Yes | Residential status unknown. |
| assumption | System-used assumption. | Depends on rule | Yes | User has not confirmed whether a house property is co-owned. |
| recommendation | Optional suggestion or optimization. | No | Yes | User may want to check eligible deductions. |
| information | Neutral context. | No | Optional | AY 2026-27 rules are being used. |
| unsupported | Outside Phase 1 support. | Yes | Yes | VDA transfer detected; route out of ITR-1 Phase 1. |

## Severity Levels

| Severity | Meaning |
| --- | --- |
| blocking | Stop package generation. |
| review_required | Human must review before approval. |
| advisory | Show to user but do not block. |
| trace | Keep for audit, not necessarily prominent in UI. |

## Validation Result Shape

Conceptual shape for implementation planning:

```text
validation_result
  validation_id
  assessment_year
  category
  severity
  field_path
  rule_id
  message
  source_refs
  remediation
  review_status
```

Required fields:

- `validation_id`: stable identifier.
- `assessment_year`: must be explicit.
- `category`: one of the validation categories above.
- `severity`: one of the severity levels above.
- `message`: user-visible explanation.
- `source_refs`: values and sources that produced the result.
- `remediation`: what must happen next.
- `review_status`: unresolved, accepted, resolved, overridden, or not_applicable.

## Initial Eligibility Errors

These are blocking for Phase 1 ITR-1 package generation after the Assessment Year is confirmed as supported:

- Taxpayer is RNOR or non-resident.
- Total income exceeds Rs. 50 lakh under the verified ITR-1 rule definition.
- Business or professional income exists.
- Short-term capital gains exist.
- Section 112A LTCG exceeds Rs. 1.25 lakh.
- More than two house properties exist.
- Lottery winnings exist.
- Racehorse activity income exists.
- Section 115BBDA or section 115BBE income exists.
- Retirement benefit account income or relief exists.
- Section 5A apportionment applies.
- Agricultural income exceeds Rs. 5,000.
- Taxpayer is a company director.
- Taxpayer held unlisted equity shares during the previous year.
- Taxpayer has foreign assets or financial interest outside India.
- Taxpayer has signing authority in an account outside India.
- Taxpayer has income from any source outside India.
- TDS under section 194N exists.
- ESOP tax payment/deduction is deferred.
- Brought-forward loss or loss to be carried forward exists.
- VDA income or transfer exists, for Phase 1 support.

## Initial Missing-Information Blockers

These stop package generation until answered or sourced:

- Assessment Year not known.
- Residential status not known.
- Total income cannot be computed.
- House-property count not known when property data is present.
- Section 112A LTCG amount not known when capital-gain data is present.
- Agricultural income amount not known when agricultural income is indicated.
- Directorship status not known.
- Unlisted-equity holding status not known.
- Foreign-asset/signing-authority/foreign-income status not known.
- Brought-forward or carry-forward loss status not known.
- VDA transfer status not known when broker/AIS data indicates possible transactions.

## Initial Review Warnings

These should be visible in human review:

- Low-confidence extraction from Form 16 or uploaded documents.
- Source mismatch between Form 16 and prefilled JSON.
- Source mismatch between AIS/Form 26AS and taxpayer-provided values.
- User override changed an eligibility-relevant value.
- Taxpayer has two house properties, because details are more complex and need review.
- House-property loss exists but does not require carry-forward/set-off.
- Section 112A LTCG is close to the Rs. 1.25 lakh limit.

## Package Readiness Gate

A Phase 1 package can become `review_ready` only if:

- Assessment Year is AY 2026-27.
- ITR-1 eligibility decision is `allow_itr1`.
- No blocking errors remain unresolved.
- No required information remains missing.
- No source conflict affecting eligibility, tax liability, refund, or tax due remains unresolved.
- All assumptions affecting eligibility or tax liability are reviewed.
- All manual overrides have reasons and source history.
- Regime comparison is complete when tax-calculation implementation begins.
- Review report can list findings, validations, assumptions, recommendations, and filing summary.

## Package Blocked Gate

A Phase 1 package must become `unsupported_assessment_year`, `block_itr1`, or `route_out_of_phase1` if:

- Unsupported Assessment Year is detected.
- ITR-1 eligibility fails.
- Another ITR form is required.
- Official sources required for a rule are missing or unresolved.
- The user refuses to answer a required eligibility question.
- The data is too conflicting to produce a reliable filing package.

## Review Report Requirements

The review report must include:

- Assessment Year and rule version.
- Selected or rejected ITR form.
- Eligibility result.
- Blocking errors.
- Missing information.
- Warnings.
- Assumptions.
- Source conflicts.
- Manual overrides.
- Recommendations.
- Next action.

## Implementation Boundary

This taxonomy is enough to implement the first deterministic ITR-1 eligibility gate.

It is not enough to implement full tax calculation, old vs new regime comparison, deduction optimization, or final filing-package generation. Those need separate verified research.