# Phase 1 Research Checklist

Date: 2026-06-21

Status: Draft

## Purpose

This checklist defines the research needed before Phase 1 implementation begins.

Phase 1 should stay narrow, deterministic, and auditable:

- Resident individual
- Salaried employee or basic investor
- ITR-1 only
- Prefilled JSON plus Form 16 as primary inputs
- Human-reviewed filing package
- No direct filing, browser automation, or login automation

The goal is to prevent the AI agent from becoming the source of truth. Research should produce clear rules, schemas, fixtures, and decision records that implementation can follow.

## Research Quality Bar

Each research note should record:

- Assessment Year and Financial Year covered
- Official source URL or document name
- Date accessed
- Exact rule or field meaning
- Implementation implication
- Open questions or ambiguous areas
- Whether the rule is an error, warning, assumption, recommendation, or informational note

Prefer official Income Tax Department sources whenever possible. If a non-official source is used, mark it as secondary and do not treat it as authoritative.

## Priority Order

1. Choose the first supported Assessment Year.
2. Research ITR-1 eligibility and disqualifications.
3. Research required Phase 1 inputs and source priority.
4. Define the canonical taxpayer data model.
5. Research old vs new regime comparison rules.
6. Define validation errors, warnings, assumptions, and recommendations.
7. Create golden fixtures before implementation.
8. Define AI guardrails for extraction, interviews, and explanations.

## Checklist

### 1. Assessment Year Selection

Status: Complete

Current supported target: AY 2026-27 / FY 2025-26.

Decision record: `docs/DECISIONS/0002-support-ay-2026-27-first.md`

Questions to answer:

- Which Assessment Year is Phase 1 targeting first?
- Which Financial Year maps to that Assessment Year?
- Where will AY-versioned rules live in the codebase?
- How will unsupported Assessment Years be rejected?

Outputs:

- Decision record for first supported Assessment Year
- Rule-versioning convention
- Unsupported-AY validation behavior

### 2. ITR-1 Eligibility

Status: Verified research complete for Phase 1 eligibility

Current raw research inputs:

- `docs/RESEARCH/raw/itr-1-eligibility-ay-2026-27-gemini-deep-research.md`
- `docs/RESEARCH/raw/itr-1-eligibility-ay-2026-27-chatgpt-deep-research.md`

Current reconciliation note: `docs/RESEARCH/itr-1-eligibility-ay-2026-27-reconciliation.md`

Current official source inventory: `docs/RESEARCH/sources/itr-1-ay-2026-27-official-source-inventory.md`

Current verified first-pass note: `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md`

Current eligibility decision table: `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md`

Questions to answer:

- Who is allowed to file ITR-1?
- Who is not allowed to file ITR-1?
- What income limits apply?
- Which income types force ITR-2 or ITR-3 instead?
- Which residential status rules matter?
- Which edge cases should stop Phase 1 package generation?

Outputs:

- ITR-1 eligibility rule list
- ITR-1 disqualification rule list
- Eligibility decision table
- Test cases for allowed and blocked users

Progress:

- First official-source-backed eligibility note drafted from Notification No. 45/2026, official downloads page, ITR-1 JSON schema, and ITR-1 validation rules.
- Official FAQ verification added for business/profession income, STCG, excess section 112A LTCG, more than two house properties, special-rate income exclusions, section 5A, foreign signing authority, foreign-source income, and brought-forward/carry-forward losses.
- VDA/crypto classified as outside Phase 1 ITR-1 support using official schema cross-check: ITR-2 has Schedule VDA and section 115BBH fields; ITR-1 does not.
- Raw-report Rule 164 / section 198 framing is not used for AY 2026-27 ITR-1 implementation because verified sources use Notification No. 45/2026, Income-tax Act 1961, Income-tax Rules 1962, Rule 12 amendments, and section 112A.
- Deterministic eligibility decision table and initial golden fixture ideas created.

### 3. Required Phase 1 Inputs

Status: In progress

Current schema mapping note: `docs/RESEARCH/verified/itr-1-schema-to-eligibility-facts-ay-2026-27.md`

Questions to answer:

- What fields can be obtained from Prefilled JSON?
- What fields can be obtained from Form 16?
- Which fields should be cross-checked against AIS or Form 26AS?
- Which fields must be asked from the user?
- Which fields are mandatory for a review-ready package?

Outputs:

- Input-source inventory
- Field-to-source mapping
- Source priority rules
- Missing-information rules

Progress:

- Official AY 2026-27 ITR-1 return schema was downloaded, hash-verified, and mapped to current eligibility facts.
- Source priority between Prefilled JSON, Form 16, AIS, Form 26AS, user answers, and manual overrides is still not researched.

### 4. Prefilled JSON Structure

Status: Not started for actual portal Prefilled JSON export

Related return-schema mapping note: `docs/RESEARCH/verified/itr-1-schema-to-eligibility-facts-ay-2026-27.md`

Raw research input: `docs/RESEARCH/raw/AY 2026-27 ITR Prefill Research.md`

Raw report review: `docs/RESEARCH/itr-1-prefill-ay-2026-27-raw-report-review.md`

Questions to answer:

- What is the official Prefilled JSON format for the selected AY?
- Which fields are relevant for Phase 1?
- Which fields are optional, repeated, or derived?
- Which values should be treated as user-editable during review?

Outputs:

- Prefilled JSON field map
- Sanitized sample fixture
- Parser requirements
- Validation requirements

Related progress:

- Official AY 2026-27 ITR-1 return schema was inspected for fields relevant to the existing deterministic eligibility evaluator.
- Deep Research output for Prefilled JSON was received, cleaned as raw research, and reviewed. It is useful for discovery but contains overclaims and direct conflicts with verified ITR-1 evidence.
- The exact portal-provided Prefilled JSON export structure has not yet been verified.
- Parser implementation is blocked until sanitized schema fixtures and prefilled-export structure are clarified.

### 5. Form 16 Structure

Status: Not started

Questions to answer:

- Which Form 16 fields are needed for Phase 1?
- Which fields belong to employer identity, employee identity, salary, deductions, exemptions, and TDS?
- What should happen if Form 16 conflicts with Prefilled JSON?
- Which fields need OCR or document extraction confidence?

Outputs:

- Form 16 field map
- Extraction confidence requirements
- Conflict-detection rules
- Sanitized sample fixture

### 6. AIS And Form 26AS Role

Status: Not started

Questions to answer:

- Which AIS values are relevant for Phase 1?
- Which Form 26AS values are relevant for Phase 1?
- Which values should be treated as cross-checks instead of primary inputs?
- What mismatches should become errors versus warnings?

Outputs:

- AIS field inventory for Phase 1
- Form 26AS field inventory for Phase 1
- Mismatch rules
- Review-report requirements

### 7. Canonical Taxpayer Data Model

Status: Drafted

Architecture drafts:

- `docs/ARCHITECTURE/phase-1-canonical-taxpayer-data-model.md`
- `docs/ARCHITECTURE/source-lineage-and-review-model.md`

Questions to answer:

- What internal model represents taxpayer identity, income, deductions, taxes paid, regime comparison, validation, and review status?
- How should source lineage be attached to each value?
- How should assumptions and manual overrides be represented?
- How should conflicts between sources be represented?

Outputs:

- Canonical model draft
- Source-lineage model
- Manual override model
- Conflict model

Progress:

- Initial canonical taxpayer case model drafted.
- Source lineage, conflict, assumption, manual override, review status, and validation category models drafted.

### 8. Old Vs New Regime Comparison

Status: Not started

Questions to answer:

- Which regime is default for the selected AY?
- Which deductions and exemptions are allowed or disallowed under each regime?
- What tax slabs, rebate rules, surcharge rules, and cess rules apply?
- What rounding rules apply?
- What output should be shown to the user before regime selection?

Outputs:

- Regime comparison rule list
- Calculation decision table
- Explanation requirements
- Golden fixtures where old regime is better and new regime is better

### 9. Deductions And Exemptions

Status: Not started

Questions to answer:

- Which deductions are in scope for Phase 1?
- Which deductions require user confirmation or proof?
- Which deductions are not supported yet?
- Which deduction opportunities can the agent recommend?

Outputs:

- Phase 1 deduction inventory
- Required proof or user-answer mapping
- Recommendation rules
- Unsupported-deduction behavior

### 10. Validation Rules

Status: Drafted for first implementation slice

Current architecture note: `docs/ARCHITECTURE/validation-taxonomy-and-package-readiness.md`

Questions to answer:

- Which conditions are hard errors?
- Which conditions are warnings?
- Which conditions are assumptions?
- Which conditions are recommendations?
- Which validation failures block package generation?

Outputs:

- Validation taxonomy
- Error and warning catalog
- Package-readiness checklist
- Review-report structure

Progress:

- Initial validation taxonomy drafted.
- Package readiness and blocked gates drafted.
- First eligibility error catalog drafted from verified ITR-1 decision table.

### 11. Golden Fixtures

Status: Drafted for first implementation slice

Current fixture definitions: `tests/fixtures/ay_2026_27/itr1-eligibility-fixtures.md`

Questions to answer:

- What sanitized examples are needed before implementation?
- Which cases prove ITR-1 eligibility works?
- Which cases prove unsupported users are blocked?
- Which cases prove mismatch and missing-information handling works?

Initial fixture set:

- Simple salaried user eligible for ITR-1
- Salaried user with missing deduction information
- User not eligible for ITR-1
- Old regime better than new regime
- New regime better than old regime
- Form 16 and Prefilled JSON mismatch
- Missing TDS or tax-paid information

Outputs:

- Sanitized fixture files
- Expected validation results
- Expected regime-comparison results
- Expected review-report summaries

Progress:

- Initial AY 2026-27 ITR-1 eligibility fixture definitions drafted.
- Minimum implementation fixture set identified.

Note:

- Regime-comparison fixtures are not ready until old vs new regime research is verified.

### 12. AI Agent Guardrails

Status: Drafted for first implementation boundary

Current architecture note: `docs/ARCHITECTURE/ai-agent-boundaries.md`

Questions to answer:

- What can the AI extract?
- What can the AI ask the user?
- What can the AI recommend?
- What must the AI never decide?
- When must the AI escalate to human review?

Outputs:

- Agent permission boundaries
- Agent refusal and escalation rules
- Prompt requirements
- Human-review requirements

Progress:

- AI advisory boundaries drafted.
- Forbidden responsibilities and escalation requirements drafted.
- First implementation slice explicitly excludes agent implementation.

## Implementation Gate

The first deterministic eligibility implementation slice may begin after user approval because these are available:

- First supported Assessment Year decision
- ITR-1 eligibility and disqualification rules
- Initial canonical taxpayer data model
- Source-lineage requirements
- Initial validation taxonomy
- At least three golden fixtures

Current readiness note: `docs/ARCHITECTURE/phase-1-implementation-readiness.md`

Broader implementation must still wait for additional research. Do not implement full tax calculation, old vs new regime comparison, deduction optimization, document parsing, filing package generation, agent workflow, or frontend workflow yet.

Agent workflow implementation should not begin until the deterministic core can:

- Reject unsupported users
- Detect missing required information
- Surface source conflicts
- Compare tax regimes deterministically
- Produce a review report without AI-generated tax rules

## Related Documents

- `docs/PROJECT_SCOPE.md`
- `docs/DECISIONS/0001-start-with-phase-1-truth-layer.md`
- `docs/DECISIONS/0002-support-ay-2026-27-first.md`
- `docs/ARCHITECTURE/phase-1-canonical-taxpayer-data-model.md`
- `docs/ARCHITECTURE/source-lineage-and-review-model.md`
- `docs/ARCHITECTURE/validation-taxonomy-and-package-readiness.md`
- `docs/ARCHITECTURE/phase-1-implementation-readiness.md`
- `docs/ARCHITECTURE/ai-agent-boundaries.md`
- `tests/fixtures/ay_2026_27/itr1-eligibility-fixtures.md`