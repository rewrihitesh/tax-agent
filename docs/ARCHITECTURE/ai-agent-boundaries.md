# AI Agent Boundaries

Date: 2026-06-21

Status: Draft

Assessment Year focus: AY 2026-27 / FY 2025-26

## Purpose

This document defines what the AI agent may and may not do in Phase 1.

The project uses AI as an assistant, not as the tax rule authority.

## Core Boundary

The AI agent may help the taxpayer understand, extract, and review information.

The AI agent must not be the source of truth for:

- ITR eligibility
- Tax calculations
- Validation severity
- Compliance checks
- Package readiness
- Final approval

## Allowed Agent Responsibilities

The AI agent may:

- Summarize uploaded documents.
- Extract candidate values from documents.
- Ask targeted missing-information questions.
- Explain deterministic eligibility results.
- Explain why a blocker applies.
- Explain source conflicts in plain language.
- Suggest review items for the taxpayer.
- Suggest possible deduction questions after deduction research is verified.
- Draft human-readable review summaries from deterministic results.

## Forbidden Agent Responsibilities

The AI agent must not:

- Invent tax rules.
- Apply rules for an unsupported Assessment Year.
- Override deterministic rule results.
- Change validation severity.
- Hide missing information.
- Hide source conflicts.
- Treat low-confidence extraction as verified.
- Silently assume eligibility facts.
- Select the tax regime without taxpayer approval.
- Approve a filing package.
- Produce direct filing automation.
- Automate Income Tax Portal login or submission.

## Required Escalations

The agent must escalate to deterministic rules or human review when:

- Assessment Year is missing or unsupported.
- Residential status is unclear.
- A document conflicts with another document.
- A value affects ITR eligibility.
- A value affects tax liability, refund, or tax due.
- A source has low extraction confidence.
- The taxpayer asks for a rule that is not in verified research.
- The taxpayer appears outside Phase 1 scope.

## Agent Output Categories

Agent output should be labeled as one of:

- explanation
- question
- recommendation
- summary
- extraction_candidate
- uncertainty
- escalation

Agent output should not be labeled as:

- final_rule
- final_calculation
- filing_approved
- compliance_verified

## Prompt Requirements

Future agent prompts should include:

- Supported Assessment Year: AY 2026-27 only.
- Supported form: ITR-1 only.
- AI is advisory only.
- Deterministic rules are authoritative.
- Unknown tax rules must be marked as research needed.
- Eligibility blockers must be surfaced, not bypassed.
- Source conflicts must be shown to the user.
- Assumptions must be explicit.

## Review Requirements

Any agent-generated explanation or recommendation that reaches the user should reference deterministic results or verified research.

The review report must separate:

- deterministic errors
- deterministic warnings
- assumptions
- source conflicts
- AI recommendations
- user decisions

## First Implementation Boundary

The first implementation slice should not implement an AI agent.

The first implementation slice should build the deterministic AY 2026-27 ITR-1 eligibility evaluator. The agent can be added later only after deterministic rules can reject unsupported or invalid cases.

## Related Documents

- `docs/DECISIONS/0001-start-with-phase-1-truth-layer.md`
- `docs/ARCHITECTURE/source-lineage-and-review-model.md`
- `docs/ARCHITECTURE/validation-taxonomy-and-package-readiness.md`
- `docs/ARCHITECTURE/phase-1-implementation-readiness.md`