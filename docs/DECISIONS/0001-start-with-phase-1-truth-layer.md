# 0001 - Start With Phase 1 Truth Layer

Date: 2026-06-21

Status: Accepted

## Context

The project goal is to build an AI-assisted Indian Income Tax Filing Agent that reduces manual filing effort while keeping the taxpayer in control.

Before implementation begins, the project needs a small, accurate, testable starting point. The biggest risk is allowing an AI agent to become the source of truth for tax rules, calculations, or filing decisions. That can cause hallucinated rules, outdated Assessment Year logic, hidden assumptions, silent data conflicts, and incorrect filing packages.

The project scope already states that tax calculations and validations must be deterministic, and that AI must not be the source of truth.

## Decision

Start with a narrow Phase 1 deterministic truth layer before building the agent workflow, frontend, or filing package automation.

The first supported slice is:

- Resident individual
- Salaried employee or basic investor
- ITR-1 only
- Prefilled JSON plus Form 16 as primary inputs
- Human-reviewed output package only
- No direct filing, browser automation, or login automation

The AI layer must remain advisory. It can help with extraction, explanations, missing-information interviews, recommendations, and review summaries. Deterministic rules must handle eligibility, tax calculations, validation, compliance checks, and filing-package readiness.

## First Focus Area

Build the truth layer first:

- Assessment Year versioning
- Canonical taxpayer data model
- Source lineage for every value
- Deterministic ITR-1 eligibility rules
- Deterministic old vs new regime comparison
- Missing-information detection
- Validation errors and warnings
- Review report generation
- Golden test fixtures

## Suggested Build Order

1. Create a Phase 1 research checklist using official sources wherever possible.
2. Choose the first supported Assessment Year and keep all rules versioned by that year.
3. Define the canonical taxpayer data model.
4. Define source lineage, assumptions, conflicts, and manual override handling.
5. Build deterministic eligibility, validation, and tax-summary rules.
6. Create sanitized golden fixtures before connecting any AI workflow.
7. Add the AI agent only after the deterministic core can reject bad or unsupported outputs.

## Agent Failure Modes To Design Against

- Hallucinating tax rules
- Using outdated FY or AY rules
- Mixing old and new tax regime logic
- Confusing Financial Year and Assessment Year
- Treating extracted document text as definitely correct
- Ignoring conflicts between Form 16, AIS, Form 26AS, and prefilled JSON
- Asking too many questions because missing fields are not modeled clearly
- Asking too few questions and silently assuming values
- Losing source lineage
- Overwriting user decisions or manual overrides
- Giving recommendations without explaining the basis
- Producing output for unsupported taxpayers
- Rounding tax amounts incorrectly
- Mixing errors, warnings, assumptions, and suggestions
- Producing confident answers when source data is weak

## Guardrails

No value should enter the filing package unless it has:

- Source
- Confidence or quality status
- Rule, transform, or calculation path
- User-visible explanation
- Review status

Additional guardrails:

- AI must not invent tax rules.
- Unknown rules must be marked as research needed.
- Conflicting source values must be surfaced for review.
- Assumptions must be explicit and user-visible.
- Manual overrides must preserve the original value and the reason for the override.
- Unsupported users must be stopped before package generation.
- Every rule must be bound to a supported Assessment Year.

## Consequences

This keeps the project small enough to build accurately while still producing a useful workflow. It also creates a stable foundation for later agent, backend, frontend, and filing-package work.

The tradeoff is slower visible progress at the beginning, because research, data modeling, and tests come before UI or agent conversation features. That tradeoff is intentional: correctness and auditability matter more than early demo polish for tax filing software.

## Immediate Next Step

Create the Phase 1 research checklist under `docs/RESEARCH/`, then fill it one topic at a time from official government documentation wherever possible.