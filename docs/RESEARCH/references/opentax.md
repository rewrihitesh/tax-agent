# OpenTax Reference Notes

Date reviewed: 2026-06-21

Reference URL: https://github.com/nootus/opentax

Status: Secondary reference only, not authoritative

License observed: Apache License 2.0

## Why Keep It

OpenTax is an Indian Income Tax project with a Python FastAPI backend and a TypeScript/React frontend. Its stated scope overlaps with later parts of this project: tax calculation, ITR JSON construction, validation, and a web filing experience.

Potentially useful later:

- Tax calculation and old/new regime comparison design
- ITR-1 JSON builder structure
- API and frontend architecture ideas
- Naming and model-shaping comparisons

## What Not To Use It For

Do not use OpenTax as a source of truth for this project's Phase 1 rules.

During review, it showed mismatches or gaps against this project's verified AY 2026-27 ITR-1 eligibility rules:

- Its ITR type selector routes more than one house property to ITR-2, while verified AY 2026-27 ITR-1 allows up to two house properties.
- It can log that ITR-2 is recommended while still building ITR-1 because ITR-2 is not supported there.
- It did not show useful support for the current Prefilled JSON research thread.
- Searches did not find useful hits for terms such as `prefill`, `prefilled`, `Form 16`, `AIS`, `26AS`, `lastFiledITR`, `ScheduleESOP`, `scheduleCFL`, `94N`, or `94S`.
- It did not appear to cover all current verified ITR-1 blockers, including TDS under section 194N, deferred ESOP tax, foreign assets/signing authority, company directorship, and unlisted equity shares.

## How To Use It Safely

Use OpenTax only as a comparison reference after this project has an official-source-backed rule or model.

Acceptable uses:

- Compare tax calculation architecture after official rules are verified.
- Compare ITR JSON builder layering after this project has its own schema-backed mapper.
- Compare validation categories and frontend/API boundaries.

Not acceptable:

- Copying eligibility rules without official verification.
- Treating OpenTax behavior as evidence of Income Tax Department rules.
- Using OpenTax to resolve this project's Prefilled JSON envelope mapping.

## Useful Terminal Commands

```powershell
rtk git clone --depth 1 https://github.com/nootus/opentax.git "$env:TEMP\tax-agent-opentax-review"
Set-Location "$env:TEMP\tax-agent-opentax-review"
rtk git log -1 --format="%h %cd %s"
rtk rg -n "prefill|prefilled|Form 16|form16|AIS|26AS|lastFiledITR|ScheduleESOP|scheduleCFL|94N|94S" api
rtk rg -n "determine_itr_type|ITR2|house propert|agricultural|112A|foreign|director|unlisted|ESOP|194N" api/filing
```

## Follow-Up Timing

Revisit this reference later, after the project completes the official-source-backed work for:

- Prefilled JSON envelope mapping
- Form 16 field mapping
- Source priority rules
- Tax calculation and old/new regime comparison
- ITR JSON construction