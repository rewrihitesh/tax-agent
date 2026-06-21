# ITR-1 Schema To Eligibility Facts - AY 2026-27

Date created: 2026-06-21

Status: Verified schema mapping, not parser implementation

Assessment Year: AY 2026-27

Financial Year: FY 2025-26

## Purpose

This note maps the official AY 2026-27 ITR-1 JSON schema to the normalized `EligibilityFacts` consumed by the deterministic eligibility evaluator.

This is a research artifact. It does not implement parsing.

## Important Scope Distinction

The source inspected here is the official ITR-1 return JSON schema downloaded from the Income Tax Department downloads page.

It is not yet proof of the exact portal-provided Prefilled JSON export shape.

Use this note to understand official ITR-1 field paths and parser targets. Do not assume every field listed here is automatically prefilled for every taxpayer.

## Official Source

URL:

```text
https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/ITR-1_2026_Main_V1.0_0.json
```

Downloaded artifact is kept outside the repository. Reproduce from the official URL and verify with the hash below.

Verification:

```text
HTTP status: 200
Size: 149246 bytes
SHA-256: 373C0D0BD245950CBDDE0416E28FF6118D53CB466EDBBE5DC6E30A6E34EFC03E
Top-level keys: $schema, type, additionalProperties, properties, definitions
```

The hash matches `docs/RESEARCH/sources/itr-1-ay-2026-27-official-evidence.md`.

## Relevant Schema Anchors

### Form Identity

```text
definitions.Form_ITR1.properties.FormName.pattern = ITR-1
definitions.Form_ITR1.properties.AssessmentYear.pattern = 2026
definitions.Form_ITR1.properties.SchemaVer.pattern = Ver1.0
definitions.Form_ITR1.properties.FormVer.pattern = Ver1.0
```

### Main ITR-1 Sections

`definitions.ITR1.properties` includes references to:

```text
Form_ITR1
PersonalInfo
FilingStatus
ITR1_IncomeDeductions
ITR1_TaxComputation
TaxPaid
Refund
TDSonSalaries
TDSonOthThanSals
ScheduleTDS3Dtls
ScheduleTCS
TaxPayments
LTCG112A
Verification
```

### Income And Deduction Fields

`definitions.ITR1_IncomeDeductions.properties` includes:

```text
GrossSalary
Salary
PerquisitesValue
ProfitsInSalary
AllwncExemptUs10
NetSalary
DeductionUs16
IncomeFromSal
PropertyDetails
TotalIncomeChargeableUnHP
IncomeOthSrc
OthersInc
GrossTotIncome
GrossTotIncomeIncLTCG112A
TotalIncome
ExemptIncAgriOthUs10
```

Important descriptions:

```text
GrossTotIncome: Gross Total Income without LTCG u/s 112A
GrossTotIncomeIncLTCG112A: Gross Total Income including LTCG u/s 112A
TotalIncome: integer, maximum 5125000
PropertyDetails: array, maxItems 2
```

### Section 112A LTCG

`definitions.LTCG112A` is described as:

```text
Long Term capital gains u/s 112A
```

It includes:

```text
TotSaleCnsdrn
TotCstAcqisn
LongCap112A
```

`LongCap112A` has:

```text
maximum: 125000
minimum: 0
default: 0
```

### House Property

`definitions.ITR1_IncomeDeductions.properties.PropertyDetails`:

```text
type: array
maxItems: 2
items: #/definitions/PropertyDetails
```

`definitions.PropertyDetails` includes:

```text
HPSNo
AddressDetailWithZipCode
PropertyOwner
PropCoOwnedFlg
AsseseeShareProperty
CoOwners
ifLetOut
TenantDetails
Rentdetails
```

### Employment Category

`definitions.PersonalInfo.properties.EmployerCategory` includes:

```text
CGOV: Central Government
SGOV: State Government
PSU: Public Sector Undertaking
PE: Pensioners - Central Government
PESG: Pensioners - State Government
PEPS: Pensioners - Public sector undertaking
PEO: Pensioners - Others
OTH: Others
NA: Not Applicable
```

### TDS Section Signals

Relevant TDS paths:

```text
definitions.TDSonOthThanSals.properties.TDSonOthThanSal[].TDSSection
definitions.ScheduleTDS3Dtls.properties.TDS3Details[].TDSSection
```

Eligibility-relevant `TDSSection` enum codes include:

```text
94N
94N-F
94N-C
94N-FT
94S
94S-P
```

These are coded enum values, not literal Income-tax Act section strings. The schema descriptions expand the codes to their corresponding sections.

Relevant code mappings for eligibility signals:

| Signal | `TDSSection` enum code(s) | Schema description meaning |
| --- | --- | --- |
| Section 194N | `94N`, `94N-F`, `94N-C`, `94N-FT` | Cash withdrawal TDS, including first/third proviso variants. |
| Section 194S | `94S`, `94S-P` | Transfer of virtual digital assets, including proviso where consideration is in kind or exchanged for another VDA. |
| Lottery/crossword winnings | `94B`, `94B-P` | Lottery or crossword winnings, including proviso where consideration is in kind or cash is insufficient for tax. |
| Lottery-ticket commission signal | `4G` | Commission, price, etc. on sale of lottery tickets. This is related to lottery activity but is not itself proof of lottery winnings. |
| Online-game winnings signal | `94BA`, `94BA-P` | Net winnings from online games. Treat as a separate special-rate/other-source route-out signal if supported later. |
| Horse-race winnings | `4BB` | Winnings from horse race. |

## Mapping To EligibilityFacts

| EligibilityFacts field | Schema mapping | Mapping status | Notes |
| --- | --- | --- | --- |
| `assessment_year` | `definitions.Form_ITR1.properties.AssessmentYear.pattern = 2026` | Direct, normalized | Normalize schema value `2026` to `AY 2026-27`. |
| `residential_status` | No direct schema field found | Must ask or infer from trusted source | ITR-1 form scope implies resident other than NOR, but the schema alone does not prove taxpayer residency. |
| `total_income_excluding_112a_ltcg` | Derived from `ITR1_IncomeDeductions.TotalIncome` and `LTCG112A.LongCap112A` | Derived | Use official validation framing: total income excluding C3(a)(iii). Do not use raw `GrossTotIncome` as a substitute for total income. |
| `house_property_count` | Length of `ITR1_IncomeDeductions.PropertyDetails` | Direct when schema data exists | Schema limits this array to `maxItems: 2`; more than two cannot appear in valid ITR-1 schema and must be detected before/around form selection. |
| `section_112a_ltcg` | `LTCG112A.LongCap112A` | Direct | Maximum 125000 in schema. |
| `agricultural_income` | `ITR1_IncomeDeductions.ExemptIncAgriOthUs10.ExemptIncAgriOthUs10Dtls[]` entries where `Category = AGRI` and `SubCategory = 10(1)`; amount from `OthAmount` | Direct when schema data exists | Do not use `ExemptIncAgriOthUs10Total`; it can include non-agricultural exempt income. |
| `has_tds_194n` | TDS section fields in `TDSonOthThanSals` and `ScheduleTDS3Dtls` | Direct signal if TDS rows exist | Match coded enum values `94N`, `94N-F`, `94N-C`, or `94N-FT`. Do not match literal string `194N`. |
| `has_vda_income_or_transfer` | TDS section fields include coded values for section 194S; no Schedule VDA in ITR-1 | Partial route-out signal | `94S`/`94S-P` virtual-digital-asset TDS is a strong route-out signal, but absence of those codes does not prove no VDA transfer. |
| `has_business_or_profession_income` | No business/profession schedule in ITR-1 | Must ask or use other source | TDS descriptions may contain business/profession words, but those are not income-head proof. |
| `has_short_term_capital_gains` | No direct STCG field found | Must ask or use AIS/broker data | ITR-1 schema only has section 112A LTCG support. |
| `has_lottery_winnings` | TDS section enum includes lottery-related coded values | Partial signal | Codes `94B` and `94B-P` indicate lottery/crossword winnings; code `4G` indicates lottery-ticket commission and should not be treated as lottery winnings without policy support. Absence does not prove none. |
| `has_racehorse_income` | TDS section enum includes horse-race-related coded value | Partial signal | Code `4BB` may indicate racehorse winnings, but absence does not prove none. |
| `has_special_rate_115bbda_or_115bbe_income` | No direct field found | Must ask or use other source | Needs AIS/Form 26AS or user answer. |
| `has_retirement_benefit_account_income_or_relief` | No direct field found | Must ask or use other source | ITR-1 FAQ says this shall not form part of ITR-1. |
| `has_section_5a_apportionment` | No direct field found | Must ask | ITR-1 FAQ says section 5A apportionment shall not form part of ITR-1. |
| `is_company_director` | No direct field found | Must ask or use external trusted source | ITR-1 schema does not prove this eligibility blocker. |
| `held_unlisted_equity_shares` | No direct field found | Must ask or use external trusted source | ITR-1 schema does not prove this eligibility blocker. |
| `has_foreign_assets_or_financial_interest` | No Schedule FA/direct blocker field found | Must ask or use ITR-2/other source | `foreign` appears in address/TDS descriptions, not as Schedule FA proof. |
| `has_foreign_signing_authority` | No direct field found | Must ask | Not represented in ITR-1 schema. |
| `has_foreign_source_income` | No direct field found | Must ask or use other source | TDS descriptions may mention foreign entities, but this does not prove foreign-source income. |
| `has_deferred_esop_tax` | No direct field found | Must ask or use employer/source data | ITR-1 heading blocks deferred ESOP tax, but schema does not expose the fact. |
| `has_brought_forward_or_carry_forward_loss` | No direct field found | Must ask or use prior-return/source data | ITR-1 schema cannot carry forward losses; absence from schema is not proof that none exist. |

## Parser Input Contract Implications

A future ITR-1 schema adapter should produce normalized facts, not raw schema-shaped data.

Recommended normalized outputs from schema data:

```text
assessment_year
total_income_excluding_112a_ltcg
house_property_count
section_112a_ltcg
agricultural_income, only after identifying the agricultural exempt-income entry
has_tds_194n, if TDS rows include 94N, 94N-F, 94N-C, or 94N-FT
has_vda_income_or_transfer, if TDS rows include 94S, 94S-P, or another verified virtual-digital-asset signal
```

Recommended required user/source questions after schema parsing:

```text
residential_status
has_business_or_profession_income
has_short_term_capital_gains
has_special_rate_115bbda_or_115bbe_income
has_retirement_benefit_account_income_or_relief
has_section_5a_apportionment
is_company_director
held_unlisted_equity_shares
has_foreign_assets_or_financial_interest
has_foreign_signing_authority
has_foreign_source_income
has_deferred_esop_tax
has_brought_forward_or_carry_forward_loss
```

## Blockers And Non-Blockers

No blocker was found for creating this mapping note.

There is a blocker for implementing a real Prefilled JSON adapter: the exact portal-provided Prefilled JSON export structure has not been verified yet. The official ITR-1 return schema is necessary, but it is not sufficient to prove what the portal pre-populates.

Before implementing a parser, create or verify:

- A sanitized synthetic ITR-1 return-schema fixture.
- A confirmed Prefilled JSON export structure, if different from the return schema.
- A TDS section code table that maps schema enum codes to Income-tax Act section signals.
- Agricultural exempt-income extraction using `Category = AGRI`, `SubCategory = 10(1)`, and `OthAmount`.
- Field-level source priority rules between Prefilled JSON, Form 16, AIS, Form 26AS, user answers, and manual overrides.

## Related Documents

- `docs/RESEARCH/sources/itr-1-ay-2026-27-official-evidence.md`
- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md`
- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md`
- `docs/ARCHITECTURE/phase-1-canonical-taxpayer-data-model.md`
- `backend/tax_agent/itr1_eligibility.py`