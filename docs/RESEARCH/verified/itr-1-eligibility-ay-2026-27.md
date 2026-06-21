# ITR-1 Eligibility AY 2026-27

Date created: 2026-06-21

Status: Verified first pass

Assessment Year: 2026-27

Financial Year: 2025-26

## Scope

This note records official-source-backed ITR-1 Sahaj eligibility and disqualification rules for the Phase 1 project slice.

It is limited to ITR-1 eligibility. It does not fully cover tax calculation, filing portal workflow, identity validation, bank validation, or revised-return fee handling.

## Official Sources Checked

### SRC-001 / SRC-002: Notification No. 45/2026 / G.S.R. 226(E)

Source page:

https://www.incometaxindia.gov.in/w/notification-no.-45/2026-f.-no.-370142/5/2026-tpl-/-g.s.r.-226-e-

PDF used for extraction:

https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.45_2026.pdf

Verified facts:

- Notification No. 45/2026 / G.S.R. 226(E)
- Notification date: 2026-03-30
- Upload date: 2026-03-31
- Applies in respect of returns filed for AY 2026-27
- Amends Income-tax Rules, 1962
- Substitutes AY 2026-27 forms including ITR-1 Sahaj

Evidence file:

- `docs/RESEARCH/sources/itr-1-ay-2026-27-official-evidence.md`

Relevant official wording:

```text
G.S.R. 226(E).- In exercise of the powers conferred by section 139 read with section 295 of the Income-tax Act, 1961 (43 of 1961), the Central Board of Direct Taxes hereby makes the following rules further to amend Income-tax Rules, 1962
```

```text
(1) These rules may be called the Income-tax (Second Amendment) Rules, 2026.
(2) They shall come into force with effect from the 31st day of march, 2026 and shall apply in respect of returns filed for A.Y. 2026-27.
```

### SRC-005: Official Downloads Page

URL:

https://www.incometax.gov.in/iec/foportal/downloads

Verified facts from browser snapshot:

- ITR-1 section exists for AY 2026-27.
- Excel utility: `ITR1_AY_26-27_V1.0.zip`, version 1.0, released 2026-05-15.
- JSON schema: `ITR-1_2026_Main_V1.0_0.json`, released 2026-05-15.
- Validation rules: `CBDT_e-Filing_ITR 1_Validation Rules_AY 2026-27.pdf`, released 2026-05-15.

Official ITR-1 description on downloads page:

```text
For individuals being a resident (other than not ordinarily resident) having total income upto Rs.50 lakh and having Income from Salaries, two house properties, other sources (Interest etc.), long-term capital gains under section 112A up to Rs. 1.25 lakh, and agricultural income up to Rs.5 thousand
```

### SRC-007: Official JSON Schema

URL:

https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/ITR-1_2026_Main_V1.0_0.json

Verified facts:

- Downloaded as valid JSON.
- Contains `definitions.Form_ITR1.properties.FormName.pattern` with `ITR-1`.
- Contains `definitions.LTCG112A.description` with `Long Term capital gains u/s 112A`.
- Contains house-property income fields.

### SRC-008: Official Validation Rules

URL:

https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/CBDT_e-Filing_ITR%201_Validation%20Rules_AY%202026-27.pdf

Verified facts:

- Downloaded as valid PDF.
- Title: `ITR 1 - Validation Rules for AY 2026-27`.
- Version: 1.0.
- Date: 2026-05-15.
- Category A defects block upload.

Relevant official wording:

```text
Category of defect: A
Action to be Taken: Return will not be allowed to be uploaded. Error message will be displayed.
```

```text
Agriculture Income shown as exempt cannot be more than Rs 5000/-
```

```text
Total income excluding LTCG C3 (a)(iii) should not be greater than Rs 50 lakhs.
```

```text
If New Tax Regime is selected Then in case of house property loss, Gross Total Income should be equal to the Total of Incomes from Salary and Other Sources.
```

```text
If New Tax Regime is selected and Income from house property is positive then Gross Total Income is not equal to the Total of Incomes from Salary, House Property & Other Sources & LTCG u/s 112A.
```

### SRC-010: Official ITR-1 FAQ

URL:

https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-1-sahaj-online

Relevant official FAQ answer:

```text
Following are the types of income that shall not form part of ITR-1 form:
(a) Profits and gains from business and professions.
(b) Short term Capital gains.
(c) Long-term capital gain u/s 112A exceeding Rs. 1.25 lakhs
(d) Income from more than two house properties.
(e) Income under the head other sources which are of following nature:
(i) winnings from lottery.
(ii) Activity of owning and maintaining racehorses.
(iii) Income taxable at special rates u/s 115BBDA or section 115BBE.
(iv) Income/Relief from Retirement Benefit Account.
(f) Income to be apportioned in accordance with provisions of section 5A
(g) Agriculture Income more than 5 thousand
Also, ITR-1 cannot be used by a person who:
(h) is a director in a company
(i) has held any unlisted equity shares at any time during the previous year
(j) has any asset (including financial interest in any entity) located outside India
(k) has signing authority in any account located outside India
(l) has income from any source outside India
(m) is a person in whose case tax has been deducted u/s 194N (Income Tax Act,1961)
(n) is a person in whose case payment or deduction of tax has been deferred on ESOP
(o) has any brought forward loss or loss to be carried forward under any head of income
(p) has total income exceeding Rs. 50 lakhs.
```

Relevant AY 2026-27 change note:

```text
Two House Properties: Taxpayers can now report income from up to two house properties in ITR-1, rather than just one house property.
Unrealized Rent Field: A new, specific field for "rent which cannot be realized" has been added, aiding taxpayers with rented properties.
Foreign Asset Reporting: Requirements for reporting foreign retirement benefits have been removed.
```

### SRC-011: Official ITR-2 Schema Cross-Check For VDA

URL:

https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/ITR-2_2026_Main_V1.0.json

Verified facts:

- Downloaded as valid JSON.
- Contains `ITR2.ScheduleVDA` for `Income from transfer of virtual digital assets`.
- Contains `ITR2.SchedulePartB_TI.IncmFromVDATrnsf`, referring to income taxable under section 115BBH.
- Contains detailed Schedule VDA reporting fields.

Implementation implication:

- ITR-1 verified sources checked here do not provide Schedule VDA.
- VDA income or transfer is outside Phase 1 ITR-1 support and should route the taxpayer out of ITR-1.
- This is a cross-form routing conclusion, not an explicit ITR-1 FAQ quote naming crypto or VDA.

## Verified ITR-1 Heading

Notification No. 45/2026 substitutes the ITR-1 form for AY 2026-27. The official heading states:

```text
FORM
ITR-1
SAHAJ
INDIAN INCOME TAX RETURN
[For individuals being a resident (other than not ordinarily resident) having total income
upto Rs.50 lakh and having Income from Salaries, two house properties, other sources
(Interest etc.), long-term capital gains under section 112A up to Rs. 1.25 lakh, and
agricultural income up to Rs.5 thousand]
[Not for an individual who is either Director in a company or has invested in unlisted equity
shares or in cases where TDS has been deducted u/s 194N or if income-tax is deferred on
ESOP or has assets (including financial interest in any entity) located outside India]
(Refer rules for eligibility)
Assessment Year
2 0 2 6 - 2 7
```

## Verified Rule Matrix

| Rule ID | Rule | Source | Verification status | Implementation category | Notes |
| --- | --- | --- | --- | --- | --- |
| ITR1-AY26-001 | ITR-1 applies to AY 2026-27. | Notification No. 45/2026 | Official | Information | Notification states the rules apply in respect of returns filed for AY 2026-27. |
| ITR1-AY26-002 | Taxpayer must be an individual resident other than not ordinarily resident. | ITR-1 heading in Notification No. 45/2026 | Official | Blocking eligibility rule | Non-resident and RNOR taxpayers are outside this verified ITR-1 scope. |
| ITR1-AY26-003 | Total income threshold is up to Rs. 50 lakh. | ITR-1 heading; validation rule 117 | Official | Blocking eligibility rule | Validation rule checks total income excluding LTCG C3(a)(iii) should not exceed Rs. 50 lakh. Exact calculation treatment needs implementation care. |
| ITR1-AY26-004 | Income from salaries is allowed. | ITR-1 heading | Official | Allowed income type | Includes salary schedule in form. |
| ITR1-AY26-005 | Income from two house properties is allowed. | Rule 12 amendment and ITR-1 heading | Official | Allowed income type with limits | Notification substitutes `two house properties` for earlier `one house property`. |
| ITR1-AY26-006 | Carry-forward or set-off of house-property loss requires ITR-2. | ITR-1 house-property note | Official | Blocking or routing rule | Exact note: `To avail the benefit of carry forward and set of loss, please use ITR -2`. |
| ITR1-AY26-007 | Income from other sources such as interest is allowed. | ITR-1 heading | Official | Allowed income type | Exact exclusions need additional official instruction/schema review. |
| ITR1-AY26-008 | LTCG under section 112A up to Rs. 1.25 lakh is allowed. | ITR-1 heading; schema; validation rules | Official | Allowed income type with limit | Verified sources use section 112A, not section 198. |
| ITR1-AY26-009 | Agricultural income is allowed only up to Rs. 5,000. | ITR-1 heading; validation rule 29 | Official | Blocking eligibility rule | Validation says agriculture income shown as exempt cannot be more than Rs. 5000. |
| ITR1-AY26-010 | Director in a company cannot use ITR-1. | ITR-1 heading | Official | Blocking eligibility rule | The heading says ITR-1 is not for such an individual. |
| ITR1-AY26-011 | Investor in unlisted equity shares cannot use ITR-1. | ITR-1 heading | Official | Blocking eligibility rule | The heading uses `has invested in unlisted equity shares`. |
| ITR1-AY26-012 | TDS deducted under section 194N blocks ITR-1. | ITR-1 heading | Official | Blocking eligibility rule | Needs AIS/Form 26AS detection later. |
| ITR1-AY26-013 | Deferred income-tax on ESOP blocks ITR-1. | ITR-1 heading | Official | Blocking eligibility rule | Needs user question and/or document detection later. |
| ITR1-AY26-014 | Assets, including financial interest in any entity, located outside India block ITR-1. | ITR-1 heading | Official | Blocking eligibility rule | Foreign income/signing authority still needs separate official quote from rules/help/schema if required. |
| ITR1-AY26-015 | Profits and gains from business and professions shall not form part of ITR-1. | Official ITR-1 FAQ | Official | Blocking eligibility rule | Explicit in FAQ. |
| ITR1-AY26-016 | Short-term capital gains shall not form part of ITR-1. | Official ITR-1 FAQ | Official | Blocking eligibility rule | Explicit in FAQ. |
| ITR1-AY26-017 | LTCG under section 112A exceeding Rs. 1.25 lakh shall not form part of ITR-1. | Official ITR-1 FAQ | Official | Blocking eligibility rule | Matches ITR-1 heading allowance up to Rs. 1.25 lakh. |
| ITR1-AY26-018 | Income from more than two house properties shall not form part of ITR-1. | Official ITR-1 FAQ | Official | Blocking eligibility rule | Matches two-house-property change. |
| ITR1-AY26-019 | Winnings from lottery shall not form part of ITR-1. | Official ITR-1 FAQ | Official | Blocking eligibility rule | Listed under excluded other-source income. |
| ITR1-AY26-020 | Activity of owning and maintaining racehorses shall not form part of ITR-1. | Official ITR-1 FAQ | Official | Blocking eligibility rule | Listed under excluded other-source income. |
| ITR1-AY26-021 | Income taxable at special rates under section 115BBDA or section 115BBE shall not form part of ITR-1. | Official ITR-1 FAQ | Official | Blocking eligibility rule | Explicit sections named by FAQ. |
| ITR1-AY26-022 | Income/relief from retirement benefit account shall not form part of ITR-1. | Official ITR-1 FAQ | Official | Blocking eligibility rule | Distinct from the AY 2026-27 removal of a foreign-retirement-benefit reporting field. |
| ITR1-AY26-023 | Income apportioned under section 5A shall not form part of ITR-1. | Official ITR-1 FAQ | Official | Blocking eligibility rule | Explicit in FAQ. |
| ITR1-AY26-024 | Foreign signing authority blocks ITR-1. | Official ITR-1 FAQ | Official | Blocking eligibility rule | Explicit in FAQ. |
| ITR1-AY26-025 | Income from any source outside India blocks ITR-1. | Official ITR-1 FAQ | Official | Blocking eligibility rule | Explicit in FAQ. |
| ITR1-AY26-026 | Any brought-forward loss or loss to be carried forward under any head of income blocks ITR-1. | Official ITR-1 FAQ | Official | Blocking eligibility rule | Matches ITR-1 house-property note routing carry-forward/set-off to ITR-2. |
| ITR1-AY26-027 | VDA income or transfer is outside Phase 1 ITR-1 support and should route out of ITR-1. | ITR-1 schema by absence; ITR-2 schema by presence of Schedule VDA and 115BBH fields | Cross-form derived from official schemas | Blocking Phase 1 support rule | ITR-1 FAQ checked here did not explicitly name VDA/crypto. Do not describe this as a direct FAQ rule. |

## Verified House Property Details

Notification No. 45/2026 amends Rule 12 text:

```text
in clause (a), in sub-clause (ii), for the words "one house property", the words "two house properties" shall be substituted;
```

The ITR-1 form also states:

```text
(fill up details separately for each property for up to 2 properties)
```

The ITR-1 house-property schedule includes this note:

```text
Maximum loss from House Property that can be set-off is INR 2, 00,000. To avail the benefit of carry forward and set of loss, please use ITR -2
```

Implementation implication:

- Allow up to two house-property entries for AY 2026-27.
- Treat more than two house properties as outside ITR-1 scope.
- Treat carry-forward/set-off-of-loss requirements as routing to ITR-2.
- Model house-property loss carefully because validation behavior differs by tax regime.

## Resolved Raw-Report Conflict

The raw reports disagreed on the capital-gains section reference:

- Gemini used section 112A.
- ChatGPT used section 198 as a newer equivalent.

Verified AY 2026-27 sources checked here use section 112A:

- Notification No. 45/2026 ITR-1 heading: `long-term capital gains under section 112A up to Rs. 1.25 lakh`
- JSON schema: `Long Term capital gains u/s 112A`
- Validation rules: `LTCG u/s 112A`

Implementation must use section 112A for AY 2026-27 unless a later official correction says otherwise.

## Resolved Verification Questions

- AY 2026-27 ITR-1 sources checked here are framed under the Income-tax Act, 1961 and Income-tax Rules, 1962 amendments. Do not apply Income-tax Act, 2025 / `Tax Year 2026-27` section numbering or renamed forms to this implementation slice.
- The raw-report claim about section 198 is not supported by the verified AY 2026-27 ITR-1 sources checked here. Use section 112A for AY 2026-27 ITR-1.
- The raw-report claim about Income-tax Rules, 2026 / G.S.R. 198(E) / Rule 164 is not supported by the verified AY 2026-27 ITR-1 sources checked here. Use Notification No. 45/2026 / G.S.R. 226(E), Income-tax Act, 1961, Income-tax Rules, 1962, and Rule 12 amendments for this verified note.
- Foreign signing authority and foreign-source income are explicitly listed in the official ITR-1 FAQ as conditions where ITR-1 cannot be used.
- Lottery winnings, racehorse activity, section 115BBDA income, section 115BBE income, retirement benefit account income/relief, and section 5A apportionment are explicitly listed in the official ITR-1 FAQ as income types that shall not form part of ITR-1.
- Business/professional income is explicitly listed in the official ITR-1 FAQ as income that shall not form part of ITR-1.
- VDA/crypto is not explicitly named in the ITR-1 FAQ checked here, but official schemas show ITR-2 has Schedule VDA and 115BBH fields while ITR-1 does not. Treat VDA income or transfer as outside Phase 1 ITR-1 support and route out.

## Explicit Input Contract For Rs. 50 Lakh Threshold

The first implementation slice should consume a normalized field named:

```text
total_income_excluding_112a_ltcg
```

Definition:

```text
Official total income value excluding C3(a)(iii), the section 112A LTCG component.
```

This field is not raw gross income. The first eligibility evaluator should not compute it from raw documents until the broader income/deduction model is implemented.

## Deferred Non-Eligibility Topics

These topics are real filing validations, but they are not ITR-1 eligibility rules and should be researched separately:

- Aadhaar number validation
- PAN-name match
- PAN-Aadhaar linkage
- Bank-account reporting and refund account validation
- Revised-return fee handling
- Portal upload-level checks

## Implementation Guidance

Implementation should use this note together with the decision table, architecture drafts, and fixture definitions. This note is sufficient to establish the first official-source-backed rule skeleton:

- AY version: AY 2026-27 / FY 2025-26
- Governing verified notification: Notification No. 45/2026 / G.S.R. 226(E)
- Legal/source framing: Income-tax Act, 1961 and Income-tax Rules, 1962 amendments for returns filed for AY 2026-27
- Capital-gains reference: section 112A
- House-property allowance: up to two properties
- Core blocking questions: residency, total income, business/profession income, short-term capital gains, excess section 112A LTCG, more than two house properties, lottery/racehorse/special-rate income, section 5A apportionment, director status, unlisted equity, TDS 194N, deferred ESOP tax, foreign assets, foreign signing authority, foreign-source income, agricultural income above Rs. 5,000, VDA income/transfer for Phase 1 support, and any brought-forward or carry-forward loss