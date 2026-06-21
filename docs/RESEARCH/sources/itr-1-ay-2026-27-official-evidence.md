# ITR-1 AY 2026-27 Official Evidence

Date created: 2026-06-21

Status: Evidence snippets for first implementation slice

Related inventory:

- `docs/RESEARCH/sources/itr-1-ay-2026-27-official-source-inventory.md`

## Purpose

This file preserves the minimum official-source evidence needed to independently review the first deterministic AY 2026-27 ITR-1 eligibility slice without relying only on local, uncommitted extraction files.

It records official URLs, file hashes for downloaded artifacts, and exact excerpts used by verified research.

## Downloaded Artifact Checksums

| Artifact | Official URL | Size | SHA-256 |
| --- | --- | --- | --- |
| Notification No. 45/2026 PDF | https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.45_2026.pdf | 920052 bytes | `B7CA15D6CA15C16AC8AD8C62CCE86BC4B50B9208BCC07370298BFF8515911964` |
| AY 2026-27 ITR-1 JSON schema | https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/ITR-1_2026_Main_V1.0_0.json | 149246 bytes | `373C0D0BD245950CBDDE0416E28FF6118D53CB466EDBBE5DC6E30A6E34EFC03E` |
| AY 2026-27 ITR-1 validation rules PDF | https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/CBDT_e-Filing_ITR%201_Validation%20Rules_AY%202026-27.pdf | 555796 bytes | `FD0E447AF6C0A6ED43C29697722C4D469F42D5E7A0BAD54E21BD4600803A100A` |
| AY 2026-27 ITR-2 JSON schema | https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-05/ITR-2_2026_Main_V1.0.json | 389422 bytes | `5DD62ECC80F0E0432799502A9BE99EE26973B35A88DB8AEFCAD233388EEE3BE2` |

## Evidence EV-001 - AY 2026-27 Applicability

Source: Notification No. 45/2026 PDF, PDF page 1.

```text
(1) These rules may be called the Income-tax (Second Amendment) Rules, 2026.
(2) They shall come into force with effect from the 31st day of march, 2026 and shall apply in respect of returns filed for A.Y. 2026-27.
```

Implementation use:

- Confirms AY 2026-27 is the first supported AY for this slice.
- Supports rejecting unsupported Assessment Years before eligibility evaluation.

## Evidence EV-002 - Rule 12 Two-House Amendment

Source: Notification No. 45/2026 PDF, PDF page 1.

```text
in clause (a), in sub-clause (ii), for the words "one house property", the words "two house properties" shall be substituted;
```

Implementation use:

- Confirms the load-bearing AY 2026-27 change from one house property to two house properties.
- Supports allowing up to two house properties and blocking more than two.

## Evidence EV-003 - ITR-1 Heading

Source: Notification No. 45/2026 PDF, PDF page 1 / Gazette page 16.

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
```

Implementation use:

- Confirms resident-individual scope.
- Confirms Rs. 50 lakh threshold text.
- Confirms section 112A, not section 198, for the AY 2026-27 ITR-1 LTCG allowance.
- Confirms director, unlisted equity, 194N, deferred ESOP tax, and foreign-asset blockers.

## Evidence EV-004 - ITR-1 House-Property Schedule Note

Source: Notification No. 45/2026 PDF, ITR-1 house-property schedule.

```text
(fill up details separately for each property for up to 2 properties)
```

```text
Maximum loss from House Property that can be set-off is INR 2, 00,000. To avail the benefit of carry forward and set of loss, please use ITR -2
```

Implementation use:

- Confirms the ITR-1 schedule supports up to two property entries.
- Confirms carry-forward/set-off-of-loss needs route out to ITR-2.

## Evidence EV-005 - Official Downloads Page ITR-1 Description

Source: Income Tax Department downloads page, accessed 2026-06-21.

URL: https://www.incometax.gov.in/iec/foportal/downloads

```text
For individuals being a resident (other than not ordinarily resident) having total income upto Rs.50 lakh and having Income from Salaries, two house properties, other sources (Interest etc.), long-term capital gains under section 112A up to Rs. 1.25 lakh, and agricultural income up to Rs.5 thousand
```

Implementation use:

- Cross-checks the ITR-1 heading and the two-house-property allowance from the official downloads page.

## Evidence EV-006 - ITR-1 Validation Rule 117

Source: AY 2026-27 ITR-1 validation rules PDF, page 11 in extracted text.

```text
117.
Total income excluding LTCG C3 (a)(iii) should not be greater than Rs 50 lakhs.
```

Implementation use:

- Defines the first-slice input contract for the Rs. 50 lakh threshold.
- The evaluator should consume `total_income_excluding_112a_ltcg` as the official total-income value excluding C3(a)(iii), not raw gross income.

## Evidence EV-007 - ITR-1 Validation Rule 29

Source: AY 2026-27 ITR-1 validation rules PDF, page 6 in extracted text.

```text
29.
Agriculture Income shown as exempt cannot be more than Rs 5000/-
```

Implementation use:

- Confirms Rs. 5,000 agricultural income boundary.

## Evidence EV-008 - Official ITR-1 FAQ Exclusion List

Source: ITR-1 official FAQ page, accessed 2026-06-21.

URL: https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-1-sahaj-online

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

Implementation use:

- Confirms explicit blockers not all present in the form heading.

## Evidence EV-009 - Official ITR-2 Schema VDA Cross-Check

Source: AY 2026-27 ITR-2 JSON schema.

Relevant paths:

```text
ITR2.ScheduleVDA
ITR2.ScheduleBPTI.VDAIncmInBPTI
ITR2.ScheduleCYLA.VDAIncmLossSetOff
ITR2.SchedulePartB_TI.IncmFromVDATrnsf
definitions.ScheduleVDA
```

Implementation use:

- ITR-1 checked sources do not provide Schedule VDA.
- ITR-2 schema contains Schedule VDA and section 115BBH-related fields.
- VDA income or transfer routes out of Phase 1 ITR-1 support.

## Evidence EV-010 - Income-tax Act 1961 Framing

Source: Notification No. 45/2026 PDF, PDF page 1.

```text
G.S.R. 226(E).- In exercise of the powers conferred by section 139 read with section 295 of the Income-tax Act, 1961 (43 of 1961), the Central Board of Direct Taxes hereby makes the following rules further to amend Income-tax Rules, 1962
```

Implementation use:

- Confirms this AY 2026-27 ITR-1 work is based on the Income-tax Act, 1961 and Income-tax Rules, 1962 amendments.
- Do not apply Income-tax Act, 2025 / new tax-year section numbering to this implementation slice.