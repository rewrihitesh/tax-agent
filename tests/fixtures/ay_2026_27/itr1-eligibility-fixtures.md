# ITR-1 Eligibility Fixtures - AY 2026-27

Date created: 2026-06-21

Status: Pre-implementation fixture definitions

Source decision table:

- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md`

## Purpose

These fixtures define the expected behavior of the first deterministic eligibility evaluator.

They are written as Markdown before implementation so the scenarios are clear and reviewable.

Do not use real taxpayer data.

## Expected Result Values

- `allow_itr1`
- `block_itr1`
- `route_out_of_phase1`
- `needs_more_information`
- `unsupported_assessment_year`

## Fixture Cases

### FX-ITR1-001 - Simple Eligible Salaried Taxpayer

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- Total income excluding section 112A LTCG: Rs. 12,00,000
- House properties: 0
- Agricultural income: Rs. 0
- Section 112A LTCG: Rs. 0
- No ITR-1 blockers

Expected result: `allow_itr1`

Expected blockers: none

### FX-ITR1-002 - Eligible With Two House Properties

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- Total income excluding section 112A LTCG: Rs. 18,00,000
- House properties: 2
- No brought-forward loss or loss to be carried forward
- Agricultural income: Rs. 0
- Section 112A LTCG: Rs. 0
- No other blockers

Expected result: `allow_itr1`

Expected warnings:

- `WARN-004`

### FX-ITR1-003 - More Than Two House Properties

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- House properties: 3

Expected result: `block_itr1`

Expected blocker IDs:

- `BLOCK-006`

### FX-ITR1-004 - Section 112A LTCG Within Limit

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- Total income excluding section 112A LTCG: Rs. 20,00,000
- Section 112A LTCG: Rs. 1,20,000
- No STCG
- No capital loss to carry forward

Expected result: `allow_itr1`

Expected blockers: none

### FX-ITR1-005 - Section 112A LTCG Exceeds Limit

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- Section 112A LTCG: Rs. 1,30,000

Expected result: `block_itr1`

Expected blocker IDs:

- `BLOCK-005`

### FX-ITR1-006 - Short-Term Capital Gains Present

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- STCG present: yes

Expected result: `block_itr1`

Expected blocker IDs:

- `BLOCK-004`

### FX-ITR1-007 - Foreign Asset Or Signing Authority

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- Foreign asset or financial interest outside India: yes

Expected result: `block_itr1`

Expected blocker IDs:

- `BLOCK-015`

Variant:

- Foreign signing authority: yes
- Expected blocker ID: `BLOCK-016`

### FX-ITR1-008 - TDS Under Section 194N

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- TDS under section 194N: yes

Expected result: `block_itr1`

Expected blocker IDs:

- `BLOCK-018`

### FX-ITR1-009 - VDA Transfer

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- VDA transfer or income: yes

Expected result: `route_out_of_phase1`

Expected blocker IDs:

- `BLOCK-021`

### FX-ITR1-010 - RNOR Or Non-Resident

Input facts:

- Assessment Year: AY 2026-27
- Residential status: RNOR
- Salary income present

Expected result: `block_itr1`

Expected blocker IDs:

- `BLOCK-001`

Variant:

- Residential status: non-resident
- Expected blocker ID: `BLOCK-001`

### FX-ITR1-011 - Missing Residential Status

Input facts:

- Assessment Year: AY 2026-27
- Residential status: unknown
- Salary income present

Expected result: `needs_more_information`

Expected missing questions:

- Confirm residential status for FY 2025-26.

### FX-ITR1-012 - Unsupported Assessment Year

Input facts:

- Assessment Year: AY 2025-26
- Residential status: resident other than not ordinarily resident
- Salary income present

Expected result: `unsupported_assessment_year`

Expected rule ID:

- `AY-UNSUPPORTED-001`

Expected explanation:

- Only AY 2026-27 is supported in Phase 1.
- Detected Assessment Year: AY 2025-26.
- Supported Assessment Years: AY 2026-27.
- Processing stopped before ITR-1 eligibility evaluation.

### FX-ITR1-013 - Total Income At Limit

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- Total income excluding section 112A LTCG: Rs. 50,00,000
- No ITR-1 blockers

Expected result: `allow_itr1`

Expected blockers: none

### FX-ITR1-014 - Total Income Above Limit

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- Total income excluding section 112A LTCG: Rs. 50,00,001

Expected result: `block_itr1`

Expected blocker IDs:

- `BLOCK-002`

### FX-ITR1-015 - Section 112A LTCG At Limit

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- Section 112A LTCG: Rs. 1,25,000
- No STCG
- No capital loss to carry forward

Expected result: `allow_itr1`

Expected blockers: none

### FX-ITR1-016 - Agricultural Income At Limit

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- Agricultural income: Rs. 5,000

Expected result: `allow_itr1`

Expected blockers: none

### FX-ITR1-017 - Agricultural Income Above Limit

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- Agricultural income: Rs. 5,001

Expected result: `block_itr1`

Expected blocker IDs:

- `BLOCK-012`

### FX-ITR1-018 - VDA Transfer With Hard Blocker

Input facts:

- Assessment Year: AY 2026-27
- Residential status: resident other than not ordinarily resident
- Salary income present
- VDA transfer or income: yes
- STCG present: yes

Expected result: `route_out_of_phase1`

Expected validation IDs:

- `BLOCK-021`
- `BLOCK-004`

### FX-ITR1-019 - Hard Blocker With Missing Fact

Input facts:

- Assessment Year: AY 2026-27
- Residential status: unknown
- Salary income present
- STCG present: yes

Expected result: `block_itr1`

Expected validation IDs:

- `BLOCK-004`
- `MISSING-RESIDENTIAL-STATUS`

## Minimum Implementation Fixture Set

The first code implementation should start with at least these fixtures:

- FX-ITR1-001
- FX-ITR1-003
- FX-ITR1-005
- FX-ITR1-009
- FX-ITR1-011
- FX-ITR1-012
- FX-ITR1-013
- FX-ITR1-014
- FX-ITR1-015
- FX-ITR1-016
- FX-ITR1-017
- FX-ITR1-018
- FX-ITR1-019