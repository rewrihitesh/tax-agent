# Phase 1 Implementation Readiness

Date: 2026-06-21

Status: Ready for first implementation slice only

## Purpose

This note defines where research and architecture stop and implementation can begin.

## Ready To Implement First

The first implementation slice can be:

```text
AY 2026-27 ITR-1 eligibility gate
```

This slice should only decide:

- Is the Assessment Year supported?
- Is the taxpayer within Phase 1 ITR-1 eligibility?
- What information is missing?
- Which blocker applies if ITR-1 cannot be used?
- What review-ready validation results should be shown?

## Inputs For First Slice

Implementation can use these pre-code artifacts:

- `docs/DECISIONS/0001-start-with-phase-1-truth-layer.md`
- `docs/DECISIONS/0002-support-ay-2026-27-first.md`
- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md`
- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md`
- `docs/ARCHITECTURE/phase-1-canonical-taxpayer-data-model.md`
- `docs/ARCHITECTURE/source-lineage-and-review-model.md`
- `docs/ARCHITECTURE/validation-taxonomy-and-package-readiness.md`
- `tests/fixtures/ay_2026_27/itr1-eligibility-fixtures.md`

## Not Ready Yet

Do not implement these yet:

- Full old vs new regime comparison.
- Full tax liability calculation.
- Deduction optimization.
- Prefilled JSON parser.
- Form 16 extraction/OCR.
- AIS/Form 26AS reconciliation.
- Filing package generation.
- Agent workflow.
- Frontend workflow.

These require additional verified research and design.

## Implementation Stop Line

Stop research/planning here and begin implementation only after the user approves the first implementation slice.

Recommended first code task:

```text
Build a deterministic AY 2026-27 ITR-1 eligibility evaluator with fixture-backed tests.
```

The evaluator should accept normalized, source-aware input data. It should not parse raw PDFs or JSON in the first slice.

The first slice should implement only the eligibility-relevant subset of the canonical taxpayer model.

## Canonical Evaluator Outcomes

The first deterministic evaluator must return exactly one of these outcomes:

- `allow_itr1`: AY is supported and no ITR-1 eligibility blockers or missing required eligibility facts remain.
- `block_itr1`: AY is supported, but ITR-1 cannot be used for the taxpayer.
- `route_out_of_phase1`: AY is supported, but the taxpayer scenario is outside Phase 1 support and needs another form or later phase.
- `needs_more_information`: AY is supported, but required eligibility facts are missing.
- `unsupported_assessment_year`: the detected Assessment Year is not supported and eligibility evaluation must not run.

Warnings and review notes are not evaluator outcomes. They are validation results in a separate channel.

## Outcome Precedence

If multiple conditions are true, the evaluator must choose the highest-precedence outcome:

1. `unsupported_assessment_year`
2. `route_out_of_phase1`
3. `block_itr1`
4. `needs_more_information`
5. `allow_itr1`

Rationale:

- Unsupported Assessment Year stops before ITR-1 eligibility is evaluated.
- Out-of-Phase-1 cases, such as VDA income or transfer, should route out even if ordinary ITR-1 blockers are also present.
- Known ITR-1 blockers should stop the flow even if additional information is missing.
- Missing information is used only when no higher-precedence stop is already known.

## Missing-Information IDs

Missing facts use stable validation IDs and rule IDs in this shape:

```text
VAL-MISSING-<FIELD>
MISSING-<FIELD>
```

Missing-information IDs are not ITR-1 blocker IDs. Consumers should use `missing_field_paths` or missing-information validation results for user questions.

## First Slice Acceptance Criteria

The first implementation slice is complete when it can:

- Reject unsupported Assessment Years.
- Return one canonical evaluator outcome.
- Report every blocking reason with a stable rule ID.
- Report missing eligibility questions.
- Preserve source references on input values.
- Produce validation results using the taxonomy.
- Pass the initial golden fixture cases.