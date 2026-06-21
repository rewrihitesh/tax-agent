# ITR-1 Eligibility AY 2026-27 - Decision Table

Date created: 2026-06-21

Status: Research artifact, ready for implementation planning

Source note:

- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md`

## Purpose

This table converts verified ITR-1 eligibility research into deterministic decisions for Phase 1 planning.

This is not implementation code.

## Decision Outcomes

The canonical evaluator outcomes are defined in `docs/ARCHITECTURE/phase-1-implementation-readiness.md`.

- `allow_itr1`: The condition is compatible with Phase 1 ITR-1 support.
- `block_itr1`: ITR-1 must not be generated for this taxpayer.
- `route_out_of_phase1`: The taxpayer may need another ITR form or a later project phase.
- `needs_more_information`: The system must ask a targeted question because documents do not prove a required eligibility fact.
- `unsupported_assessment_year`: The detected Assessment Year is not supported, so ITR-1 eligibility evaluation must not run.

Review warnings are validation results, not evaluator outcomes.

## Outcome Precedence

When multiple conditions are present, use this precedence:

1. `unsupported_assessment_year`
2. `route_out_of_phase1`
3. `block_itr1`
4. `needs_more_information`
5. `allow_itr1`

Examples:

- VDA income or transfer plus STCG should return `route_out_of_phase1`, while still reporting both `BLOCK-021` and `BLOCK-004` validation results.
- STCG plus missing residential status should return `block_itr1`, while still reporting the missing residential-status validation.

Missing-information validation IDs use `MISSING-<FIELD>` and are separate from ITR-1 blocker IDs.

## Pre-Eligibility Checks

| Check ID | Condition | Decision | Evidence source | User question needed? | Notes |
| --- | --- | --- | --- | --- | --- |
| AY-UNSUPPORTED-001 | Assessment Year is not AY 2026-27. | unsupported_assessment_year | ADR-0002; Notification No. 45/2026 | No | Stop before ITR-1 eligibility. Report detected AY, supported AYs, reason, and next action. |

## Eligibility Checks

| Check ID | Condition | Decision | Evidence source | User question needed? | Notes |
| --- | --- | --- | --- | --- | --- |
| ELIG-001 | Assessment Year is AY 2026-27. | allow_itr1 | Notification No. 45/2026 | No | Reject unsupported AYs until versioned rules exist. |
| ELIG-002 | Taxpayer is an individual resident other than not ordinarily resident. | allow_itr1 | ITR-1 heading | Yes, unless already known | RNOR and non-resident taxpayers are blocked. |
| ELIG-003 | Total income excluding LTCG C3(a)(iii) is not greater than Rs. 50 lakh. | allow_itr1 | ITR-1 heading; validation rule 117 | No, calculated | Calculation must follow schema/validation definitions. |
| ELIG-004 | Income includes salary or pension. | allow_itr1 | ITR-1 heading | No, from Form 16/profile | Family pension can be handled under other-source/family-pension fields as modeled later. |
| ELIG-005 | Income from up to two house properties. | allow_itr1 | Notification No. 45/2026; ITR-1 FAQ | Yes, if not clear | More than two house properties blocks ITR-1. |
| ELIG-006 | Ordinary income from other sources, such as interest. | allow_itr1 | ITR-1 heading | No, from source data | Excluded other-source categories are separate blocking checks. |
| ELIG-007 | LTCG under section 112A is not more than Rs. 1.25 lakh. | allow_itr1 | ITR-1 heading; schema; FAQ | No, calculated/source data | Any excess section 112A LTCG blocks ITR-1. |
| ELIG-008 | Agricultural income is not more than Rs. 5,000. | allow_itr1 | ITR-1 heading; validation rule 29; FAQ | Yes, if not clear | More than Rs. 5,000 blocks ITR-1. |

## Blocking Checks

| Check ID | Blocking condition | Decision | Evidence source | User question needed? | Notes |
| --- | --- | --- | --- | --- | --- |
| BLOCK-001 | Taxpayer is RNOR or non-resident. | block_itr1 | ITR-1 heading | Yes | Route to later ITR-2 flow. |
| BLOCK-002 | Total income exceeds Rs. 50 lakh. | block_itr1 | ITR-1 heading; validation rule 117; FAQ | No, calculated | Use validated total-income definition. |
| BLOCK-003 | Profits and gains from business or profession. | block_itr1 | ITR-1 FAQ | Yes | Route to ITR-3/ITR-4 research later. |
| BLOCK-004 | Short-term capital gains. | block_itr1 | ITR-1 FAQ | Yes/source data | Includes STCG detected from broker/AIS data. |
| BLOCK-005 | LTCG under section 112A exceeds Rs. 1.25 lakh. | block_itr1 | ITR-1 FAQ | No, calculated/source data | Section 112A is the verified AY 2026-27 reference. |
| BLOCK-006 | More than two house properties. | block_itr1 | ITR-1 FAQ | Yes | Co-ownership counting needs data model care. |
| BLOCK-007 | Winnings from lottery. | block_itr1 | ITR-1 FAQ | Yes/source data | Excluded other-source income. |
| BLOCK-008 | Activity of owning and maintaining racehorses. | block_itr1 | ITR-1 FAQ | Yes | Excluded other-source income. |
| BLOCK-009 | Income taxable at special rates under section 115BBDA or 115BBE. | block_itr1 | ITR-1 FAQ | Yes/source data | Treat as hard blocker for ITR-1. |
| BLOCK-010 | Income or relief from retirement benefit account. | block_itr1 | ITR-1 FAQ | Yes | This blocker is distinct from the AY 2026-27 removal of a foreign-retirement-benefit reporting field. |
| BLOCK-011 | Income apportioned under section 5A. | block_itr1 | ITR-1 FAQ | Yes | Important for Portuguese Civil Code cases. |
| BLOCK-012 | Agricultural income more than Rs. 5,000. | block_itr1 | ITR-1 heading; FAQ; validation rule 29 | Yes/source data | Hard blocker. |
| BLOCK-013 | Director in a company. | block_itr1 | ITR-1 heading; FAQ | Yes | Ask directly. External lookup is not Phase 1 requirement. |
| BLOCK-014 | Held unlisted equity shares at any time during the previous year. | block_itr1 | ITR-1 heading; FAQ | Yes | FAQ says held at any time during previous year. |
| BLOCK-015 | Assets, including financial interest in any entity, located outside India. | block_itr1 | ITR-1 heading; FAQ | Yes | Also catches foreign financial interest. |
| BLOCK-016 | Signing authority in any account located outside India. | block_itr1 | ITR-1 FAQ | Yes | Explicit FAQ blocker. |
| BLOCK-017 | Income from any source outside India. | block_itr1 | ITR-1 FAQ | Yes/source data | Explicit FAQ blocker. |
| BLOCK-018 | TDS deducted under section 194N. | block_itr1 | ITR-1 heading; FAQ | No, from AIS/Form 26AS if available | Ask only if source data unavailable. |
| BLOCK-019 | Payment or deduction of tax deferred on ESOP. | block_itr1 | ITR-1 heading; FAQ | Yes | Ask directly. |
| BLOCK-020 | Any brought-forward loss or loss to be carried forward under any head of income. | block_itr1 | ITR-1 FAQ; house-property note | Yes/source data | House-property note routes carry-forward/set-off benefit to ITR-2. |
| BLOCK-021 | VDA income or transfer. | route_out_of_phase1 | ITR-2 schema cross-check; ITR-1 schema absence | Yes/source data | Cross-form derived: ITR-2 has Schedule VDA and 115BBH fields; ITR-1 does not. |

## Review Warnings

| Warning ID | Condition | Decision | Evidence source | Notes |
| --- | --- | --- | --- | --- |
| WARN-001 | ITR-1 eligibility depends on values extracted from uploaded documents with low confidence. | review_warning | Project guardrail | Human review must see weak sources. |
| WARN-002 | Form 16, AIS, Form 26AS, or prefilled JSON disagree on income or TDS. | review_warning | Project guardrail | Conflict rules will be researched later. |
| WARN-003 | User manually overrides a source-derived eligibility value. | review_warning | Project guardrail | Preserve original value and reason. |
| WARN-004 | Taxpayer has two house properties. | review_warning | ITR-1 FAQ; project guardrail | Two properties are allowed for AY 2026-27, but details are more complex and should be reviewed. |

## Initial Golden Fixture Ideas

| Fixture ID | Scenario | Expected result |
| --- | --- | --- |
| FX-ITR1-001 | Resident salaried individual, total income below Rs. 50 lakh, one employer, no blockers. | allow_itr1 |
| FX-ITR1-002 | Resident salaried individual with two house properties and no carry-forward loss. | allow_itr1 |
| FX-ITR1-003 | Resident salaried individual with three house properties. | block_itr1 |
| FX-ITR1-004 | Resident salaried individual with section 112A LTCG of Rs. 1.20 lakh. | allow_itr1 |
| FX-ITR1-005 | Resident salaried individual with section 112A LTCG of Rs. 1.30 lakh. | block_itr1 |
| FX-ITR1-006 | Resident salaried individual with STCG. | block_itr1 |
| FX-ITR1-007 | Resident salaried individual with foreign shares or foreign bank signing authority. | block_itr1 |
| FX-ITR1-008 | Resident salaried individual with TDS under section 194N. | block_itr1 |
| FX-ITR1-009 | Resident salaried individual with VDA transfer. | route_out_of_phase1 |
| FX-ITR1-010 | RNOR or non-resident salaried individual. | block_itr1 |
| FX-ITR1-011 | Missing residential status. | needs_more_information |
| FX-ITR1-012 | Unsupported Assessment Year. | unsupported_assessment_year |
| FX-ITR1-013 | Total income excluding section 112A LTCG is exactly Rs. 50,00,000. | allow_itr1 |
| FX-ITR1-014 | Total income excluding section 112A LTCG is Rs. 50,00,001. | block_itr1 |
| FX-ITR1-015 | Section 112A LTCG is exactly Rs. 1,25,000. | allow_itr1 |
| FX-ITR1-016 | Agricultural income is exactly Rs. 5,000. | allow_itr1 |
| FX-ITR1-017 | Agricultural income is Rs. 5,001. | block_itr1 |
| FX-ITR1-018 | VDA transfer plus STCG. | route_out_of_phase1 |
| FX-ITR1-019 | STCG plus missing residential status. | block_itr1 |

## Implementation Gate

Before implementation, create:

- A first supported Assessment Year decision record.
- A canonical taxpayer data model draft.
- A source-lineage model.
- Test fixtures based on the decision table above.