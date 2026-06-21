# 0002 - Support AY 2026-27 First

Date: 2026-06-21

Status: Accepted

## Context

The project needs one Assessment Year as the first deterministic rule target. Supporting multiple years before the first rule engine exists would increase the risk of mixing tax-year rules, form schemas, validation behavior, and source mappings.

Phase 1 is intentionally narrow: resident individuals, salaried employees or basic investors, ITR-1 only, Prefilled JSON plus Form 16 as primary inputs, and human-reviewed filing package generation.

Official-source verification for ITR-1 eligibility has been completed for AY 2026-27 using:

- Notification No. 45/2026 / G.S.R. 226(E)
- Official ITR-1 downloads page
- Official ITR-1 JSON schema
- Official ITR-1 validation rules
- Official ITR-1 FAQ

The verified research confirms that AY 2026-27 ITR-1 uses section 112A for the limited LTCG allowance and allows up to two house properties.

## Decision

The first supported Assessment Year is AY 2026-27, corresponding to FY 2025-26.

All deterministic rules, schemas, fixtures, calculations, validation behavior, and generated review reports must be explicitly versioned for AY 2026-27.

No other Assessment Year is supported until a separate decision record and verified research note are created.

## Rule Versioning Convention

Use AY-first versioning in architecture, data, fixtures, and implementation planning.

Recommended naming pattern:

```text
ay_2026_27
```

Examples for future implementation planning:

```text
rules/ay_2026_27/...
schemas/ay_2026_27/...
fixtures/ay_2026_27/...
reports/ay_2026_27/...
```

The implementation structure may change once backend scaffolding begins, but the AY-first versioning principle should remain.

## Unsupported AY Behavior

If the user provides documents or data for an unsupported Assessment Year, the system must stop before eligibility, calculation, or filing-package generation.

The review output should state:

- Detected Assessment Year
- Supported Assessment Years
- Why processing stopped
- What user action is needed

The agent must not silently map unsupported years to AY 2026-27.

## Consequences

This keeps the first implementation slice deterministic and testable. It also avoids accidental reuse of AY 2025-26, AY 2026-27, or future-year rules across each other.

The tradeoff is that the project will initially reject otherwise simple users if their filing year is not AY 2026-27. That is acceptable until the rule engine and verification workflow are proven.

## Related Documents

- `docs/DECISIONS/0001-start-with-phase-1-truth-layer.md`
- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md`
- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md`
- `docs/ARCHITECTURE/phase-1-canonical-taxpayer-data-model.md`
- `docs/ARCHITECTURE/source-lineage-and-review-model.md`