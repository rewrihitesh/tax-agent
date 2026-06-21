# Source Lineage And Review Model

Date: 2026-06-21

Status: Draft

Assessment Year: AY 2026-27

## Purpose

This document defines how Phase 1 should track where values came from, how they were transformed, how conflicts are surfaced, and how human review decisions are preserved.

The goal is to prevent hidden assumptions and agent-generated mistakes from entering a filing package.

## Core Rule

No material value should enter a filing package unless it has:

- Source
- Confidence or quality status
- Rule, transform, or calculation path
- User-visible explanation
- Review status

## Source Types

| Source type | Meaning | Authority |
| --- | --- | --- |
| official_schema | Official form/schema/validation source | Rule and structure authority. |
| prefilled_json | Government-provided prefilled return data | High-value input, still reviewable. |
| form_16 | Employer-provided Form 16 | Primary salary/TDS input. |
| ais | Annual Information Statement | Cross-check and missing-info signal. |
| form_26as | TDS/tax-credit statement | Cross-check and tax-paid signal. |
| user_answer | Direct taxpayer answer | Must be reviewed and timestamped. |
| manual_override | Human override of another value | Must preserve original value and reason. |
| calculated | Deterministic calculation output | Must reference calculation rule/version. |
| agent_extraction | AI-extracted candidate value | Never authoritative by itself. |

## Source Reference

Each source reference should identify the source precisely enough to support audit and review.

Conceptual shape:

```text
SourceRef
  source_id
  source_type
  document_id
  location
  extracted_text
  source_value
  extracted_at
  extractor
```

Examples of `location`:

- JSON path
- Form field name
- Page number and bounding box
- AIS row identifier
- Form 26AS section and row
- User-interview question ID

## Confidence And Quality

| Status | Meaning | Use |
| --- | --- | --- |
| verified | Value is accepted after deterministic or human review. | Can be used. |
| high_confidence | Source is strong but review may still be needed. | Can be used if no conflicts. |
| low_confidence | Extraction or source quality is weak. | Needs review. |
| conflicting | Multiple sources disagree. | Must surface before package generation. |
| missing | Required value is absent. | Ask user or block. |
| unsupported | Value indicates unsupported Phase 1 scenario. | Route out or block. |
| overridden | Human replaced the source-derived value. | Use override, preserve original. |

## Transform Reference

Any normalized or calculated value must identify how it was produced.

Conceptual shape:

```text
TransformRef
  transform_id
  transform_type
  rule_version
  input_refs
  output_ref
  explanation
```

Transform types:

- parse
- normalize
- map_field
- aggregate
- calculate
- validate
- compare
- override

## Conflict Model

A conflict exists when two or more sources claim different values for the same material field.

Conceptual shape:

```text
Conflict
  conflict_id
  field_path
  source_values
  severity
  resolution_status
  selected_value_ref
  resolution_reason
```

Severity levels:

- error: blocks package generation.
- warning: requires review, but may not block.
- info: visible context only.

Resolution statuses:

- unresolved
- accepted_source
- manual_override
- ignored_as_irrelevant
- route_out_of_phase1

## Assumption Model

Assumptions must be explicit and user-visible.

Conceptual shape:

```text
Assumption
  assumption_id
  field_path
  assumed_value
  basis
  risk_level
  user_visible_text
  review_status
```

Do not use assumptions to bypass eligibility blockers.

## Manual Override Model

A manual override may change the value used by deterministic rules, but it must never delete the original value.

Conceptual shape:

```text
ManualOverride
  override_id
  field_path
  original_value_ref
  override_value
  reason
  created_by
  created_at
  review_status
```

Manual overrides should be visible in the review report.

## Review Status

| Status | Meaning |
| --- | --- |
| not_reviewed | Value has not been reviewed. |
| needs_review | Value requires human attention. |
| accepted | Human or deterministic review accepted the value. |
| rejected | Human rejected the value. |
| overridden | Human supplied a replacement value. |
| blocked | Value prevents Phase 1 package generation. |

## Validation Categories

| Category | Meaning | Package generation |
| --- | --- | --- |
| error | Deterministic blocker. | Stop. |
| warning | Review concern. | Continue only with visibility. |
| missing_information | Required value or answer is absent. | Stop until resolved. |
| assumption | Explicit assumption. | Continue only if allowed by rule. |
| recommendation | Optional suggestion. | Never block by itself. |
| information | Context. | Never block by itself. |
| unsupported | Outside supported AY, form, or Phase 1 scope. | Stop or route out. |

## Review Report Sections

The human review report should include:

- Filing scope and Assessment Year
- ITR eligibility result
- Blocking errors
- Warnings
- Source conflicts
- Assumptions
- Manual overrides
- Agent recommendations
- Calculation summary
- Tax-regime comparison
- Final approval status

## Agent Boundaries

The AI agent may:

- Extract candidate values.
- Summarize source documents.
- Ask targeted missing-information questions.
- Explain deterministic rule outcomes.
- Suggest deductions or review items.

The AI agent must not:

- Invent tax rules.
- Override deterministic eligibility.
- Hide conflicts.
- Convert warnings into errors or errors into warnings.
- Approve a filing package.
- Remove source lineage.

## Related Documents

- `docs/DECISIONS/0001-start-with-phase-1-truth-layer.md`
- `docs/DECISIONS/0002-support-ay-2026-27-first.md`
- `docs/ARCHITECTURE/phase-1-canonical-taxpayer-data-model.md`
- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md`