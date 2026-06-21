# ITR-1 AY 2026-27 Official Source Inventory

Date created: 2026-06-21

Status: Complete for first implementation slice

Related raw research:

- `docs/RESEARCH/raw/itr-1-eligibility-ay-2026-27-gemini-deep-research.md`
- `docs/RESEARCH/raw/itr-1-eligibility-ay-2026-27-chatgpt-deep-research.md`

Related working note:

- `docs/RESEARCH/itr-1-eligibility-ay-2026-27-reconciliation.md`

Evidence snippets and artifact hashes:

- `docs/RESEARCH/sources/itr-1-ay-2026-27-official-evidence.md`

## Purpose

This inventory tracks official sources used to verify ITR-1 Sahaj eligibility and disqualification rules for AY 2026-27 / FY 2025-26.

This is not a verified rule note. It records source evidence and conflict resolution behind `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md`.

## Verification Questions For First Slice

The source review answered these questions for the first deterministic ITR-1 eligibility implementation slice:

- Which legal framework and rule numbering governs AY 2026-27 ITR-1 filing?
- Is Notification No. 45/2026 / G.S.R. 226(E) the main authority for AY 2026-27 ITR-1 form changes?
- Does any Income-tax Rules, 2026 / G.S.R. 198(E) / Rule 164 source apply to AY 2026-27 ITR-1 eligibility for this implementation slice?
- What is the exact official wording for the Rs. 50 lakh total income threshold?
- Does AY 2026-27 ITR-1 allow up to two house properties, and under what restrictions?
- What is the exact official section reference for the limited LTCG allowance: section 112A, section 198, or something else?
- Are business/professional income, VDA/crypto income, and loss carry-forward disqualifications explicit or derived?
- Which identity and portal validations are eligibility rules versus filing-package validations?

## Source Inventory

| ID | Source | Type | URL | Date accessed | Status | Claims to verify | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SRC-001 | Notification No. 45/2026 / G.S.R. 226(E), Income-tax (Second Amendment) Rules, 2026 | Gazette notification / statutory rules | https://www.incometaxindia.gov.in/w/notification-no.-45/2026-f.-no.-370142/5/2026-tpl-/-g.s.r.-226-e- | 2026-06-21 | Verified source metadata | Main AY 2026-27 ITR-1 form changes; two house properties; limited LTCG; disqualification wording | Official page confirms notification number, date 2026-03-30, upload date 2026-03-31, and G.S.R. 226(E). |
| SRC-002 | Notification No. 45/2026 PDF | Gazette notification PDF | https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.45_2026.pdf | 2026-06-21 | Downloaded and text extracted | Exact official wording and clauses | Official e-filing portal PDF downloaded as a valid PDF. Text extracted locally with PyMuPDF. The Income Tax India direct PDF link was blocked from terminal access. |
| SRC-003 | Income Tax e-filing portal: Salaried Individuals for AY 2026-27 | Portal help / applicability guide | https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1 | 2026-06-21 | Page reachable; not relied on for first slice | Plain-language ITR-1 applicability and ineligibility | Lower priority than Gazette/form/schema/FAQ if wording conflicts. |
| SRC-004 | Income Tax e-filing portal: File ITR-1 Sahaj Online | Portal help / user manual landing page | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-1-sahaj-online | 2026-06-21 | Page reachable | Online filing guidance and FAQ access | Base help page. Detailed FAQ disqualification wording is captured separately in SRC-010. |
| SRC-005 | Income Tax Department downloads page for AY 2026-27 | Official downloads index | https://www.incometax.gov.in/iec/foportal/downloads | 2026-06-21 | Reviewed | ITR-1 form, JSON schema, validation rules, utilities | Browser page confirms ITR-1 text, Excel utility, JSON schema, validation PDF, and release dates. |
| SRC-006 | AY 2026-27 ITR-1 form and instructions | Official form/instructions | Included in Notification No. 45/2026 PDF | 2026-06-21 | Verified from notification PDF | Who can file; who cannot file; form headings; schedules | ITR-1 form text is embedded in Notification No. 45/2026. |
| SRC-007 | AY 2026-27 ITR-1 JSON schema | Official schema | https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/ITR-1_2026_Main_V1.0_0.json | 2026-06-21 | Downloaded and parsed | Field existence; schedule structure; eligibility flags | Downloaded as valid JSON. Confirmed schema references FormName pattern ITR-1, LTCG112A, and house property fields. |
| SRC-008 | AY 2026-27 ITR-1 validation rules | Official validation rules | https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/CBDT_e-Filing_ITR%201_Validation%20Rules_AY%202026-27.pdf | 2026-06-21 | Downloaded and text extracted | Blocking validations; warnings; utility behavior | Downloaded as valid PDF. Text extracted locally with PyMuPDF. |
| SRC-009 | Income-tax Rules, 2026 / G.S.R. 198(E) / Rule 164 claim | Raw-report claimed statutory source | Not used | 2026-06-21 | Not accepted for implementation | Whether new Rule 164 and section references apply to AY 2026-27 ITR-1 | Official AY 2026-27 ITR-1 sources checked for this implementation slice use Notification No. 45/2026 / G.S.R. 226(E), Income-tax Act 1961, Income-tax Rules 1962, Rule 12 amendments, and section 112A. Do not use the raw Rule 164 / section 198 framing. |
| SRC-010 | Income Tax e-filing portal: File ITR-1 Sahaj Online FAQ | Official portal FAQ | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-1-sahaj-online | 2026-06-21 | Reviewed in browser | Income types that shall not form part of ITR-1; AY 2026-27 key changes | FAQ gives explicit disqualification wording for business/profession, STCG, excess 112A LTCG, more than two house properties, lottery, racehorses, special-rate income, section 5A, foreign signing authority, foreign income, brought-forward/carry-forward losses, and total income above Rs. 50 lakh. |
| SRC-011 | AY 2026-27 ITR-2 JSON schema | Official schema | https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/ITR-2_2026_Main_V1.0.json | 2026-06-21 | Downloaded and parsed | VDA cross-form routing | ITR-2 schema contains `ITR2.ScheduleVDA`, VDA income fields, and section 115BBH references. Used only to classify VDA as outside ITR-1 support; ITR-2 implementation is out of scope. |

## Claims Requiring Exact Official Quotes

### Eligibility Claims

- Resident individual, excluding resident but not ordinarily resident and non-resident individuals.
- Total income limit of Rs. 50 lakh.
- Salary or pension income allowed.
- Income from house property allowed only within the official property-count and loss restrictions.
- Income from other sources allowed, excluding specified special categories.
- Agricultural income allowed only up to Rs. 5,000.
- Limited LTCG allowed only under the exact official section and amount limit.

### Disqualification Claims

- More than the allowed number of house properties.
- Total income above Rs. 50 lakh.
- Business or professional income.
- Short-term capital gains.
- LTCG outside the allowed section or above the allowed amount.
- Capital loss, brought-forward loss, or loss to be carried forward.
- Foreign assets, foreign signing authority, or foreign-sourced income.
- Directorship in any company.
- Holding unlisted equity shares.
- TDS under section 194N.
- Deferred ESOP tax.
- Lottery, racehorse, gambling, online gaming, or other special-rate income.
- VDA/crypto income or transfer, if officially disqualifying.
- Section 5A or clubbing/apportionment edge cases, if relevant.

## Conflict Log

| Conflict ID | Topic | Raw report difference | Verification action | Resolution |
| --- | --- | --- | --- | --- |
| CON-001 | Governing source/rule numbering | Gemini cites Notification No. 45/2026 / G.S.R. 226(E); ChatGPT cites Income-tax Rules, 2026 / G.S.R. 198(E) / Rule 164 | Locate and inspect official sources | Resolved for implementation: verified AY 2026-27 ITR-1 sources checked here use Income-tax Act, 1961, Income-tax Rules, 1962, Rule 12 amendments, and Notification No. 45/2026 / G.S.R. 226(E). Rule 164/G.S.R. 198(E) remains an unverified raw-report claim and must not be used. |
| CON-002 | LTCG section reference | Gemini uses section 112A; ChatGPT uses section 198 as newer equivalent | Check official ITR-1 form/instructions and notification text | Resolved for verified AY 2026-27 sources: Notification No. 45/2026 and schema/validation use section 112A. Section 198 remains unverified for this AY. |
| CON-003 | VDA/crypto | Gemini treats as blocking; ChatGPT marks as open question | Check official schedules/schema/validation rules | Resolved for Phase 1: ITR-1 verified sources do not provide Schedule VDA; ITR-2 official schema contains Schedule VDA and 115BBH fields. Treat VDA income/transfer as outside ITR-1 Phase 1 support and route out, while recording that the ITR-1 FAQ did not name VDA explicitly. |
| CON-004 | Identity fields | Gemini includes Aadhaar/PAN-Aadhaar validations; prompt scoped them out unless eligibility-related | Separate eligibility from filing-package validation | Deferred from eligibility. Identity and portal validations will be handled in filing-package validation research. |
| CON-005 | Late fee/revised return | Gemini includes Section 234I handling; not eligibility | Defer to filing/fee validation research | Deferred |

## Deferred Verification Tasks

These are not blockers for the first deterministic ITR-1 eligibility implementation slice:

1. Investigate the raw-report G.S.R. 198(E) / Rule 164 claim only if future-year research needs it.
2. Research identity and portal-completion validations such as Aadhaar, bank details, and late fees separately from ITR-1 eligibility.
3. Extend source inventories for Prefilled JSON, Form 16, AIS, and Form 26AS when those topics enter scope.

## First Implementation Slice Gate

The verified note and decision table resolve the following for the first deterministic ITR-1 eligibility implementation slice:

- Governing source and rule numbering
- Total income threshold definition
- House property limit and loss restrictions
- Capital gains section reference and amount limit
- Foreign asset/income disqualification wording
- Directorship and unlisted equity wording
- TDS 194N and deferred ESOP wording
- Explicit versus derived treatment of business/professional income and VDA/crypto