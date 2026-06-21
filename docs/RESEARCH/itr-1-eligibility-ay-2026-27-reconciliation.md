# ITR-1 Eligibility AY 2026-27 - Raw Research Reconciliation

Date: 2026-06-21

Status: Reconciled for Phase 1 ITR-1 eligibility research

## Purpose

This note reconciles two raw AI-generated research reports before creating a verified research note.

Raw inputs:

- `docs/RESEARCH/raw/itr-1-eligibility-ay-2026-27-gemini-deep-research.md`
- `docs/RESEARCH/raw/itr-1-eligibility-ay-2026-27-chatgpt-deep-research.md`

This file is not authoritative. It exists to identify agreements, conflicts, and official-source checks needed before implementation.

## Initial Source Check

The official Income Tax India page for Notification No. 45/2026 confirms:

- Notification No. 45/2026
- F. No. 370142/5/2026-TPL
- G.S.R. 226(E)
- Notification date: 2026-03-30
- Upload date: 2026-03-31
- Title: Income-tax (Second Amendment) Rules, 2026
- Last reviewed and updated: 2026-06-16

The official PDF text still needs to be extracted and checked before any rule is treated as verified.

Update: The official e-filing portal PDF URL for Notification No. 45/2026 was downloaded and extracted locally. The verified first-pass note is available at `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md`.

The e-filing portal help pages for ITR applicability and ITR-1 filing were reachable and show last-reviewed dates on 2026-06-21, but the first fetch did not extract enough rule content to verify detailed eligibility clauses.

## High-Confidence Agreement Between Reports

Both reports broadly agree that Phase 1 ITR-1 eligibility likely depends on these conditions:

- Taxpayer must be an individual resident in India, excluding RNOR and non-resident individuals.
- Total income must not exceed Rs. 50 lakh.
- Salary or pension income is allowed.
- Income from house property is allowed only within a limited count of properties; both reports say AY 2026-27 allows up to two house properties.
- Ordinary income from other sources, such as interest and dividends, is allowed subject to exclusions.
- Agricultural income is allowed only up to Rs. 5,000.
- Some limited listed-equity LTCG appears to be allowed up to Rs. 1.25 lakh, but the exact section reference must be verified.
- Foreign assets, foreign signing authority, and foreign-sourced income are blocking disqualifications.
- Directorship in a company is a blocking disqualification.
- Holding unlisted equity shares is a blocking disqualification.
- TDS under section 194N is a blocking disqualification.
- Deferred ESOP tax is a blocking disqualification.
- Lottery, racehorse, gambling, or other special-rate income should not be treated as ordinary other-source income.
- Brought-forward losses or losses to be carried forward need explicit verification and likely block ITR-1.

These are candidate rules only. They must be checked against official form instructions, notification text, schema, and validation rules.

## Conflicts And Verification Risks

### 1. Governing Legal Frame

Gemini frames the AY 2026-27 rule changes through Notification No. 45/2026 / G.S.R. 226(E) under the Income-tax Act, 1961 form-rule structure.

ChatGPT frames several rules through Income-tax Rules, 2026, Rule 164, and newer Act-style section references such as sections 198, 93, 159, and 160.

Verification requirement:

- Confirm the governing law and rule references for AY 2026-27 before using any section or rule number.
- Do not implement section numbers from raw reports until official text is checked.

### 2. Notification Identifier Mismatch

Gemini cites Notification No. 45/2026 / G.S.R. 226(E), dated 2026-03-30.

ChatGPT cites Income-tax Rules, 2026 / G.S.R. 198(E), dated 2026-03-20, as containing Rule 164 for ITR-1 eligibility.

Official page fetch confirms Notification No. 45/2026 / G.S.R. 226(E) exists, and the notification PDF was extracted. The G.S.R. 198(E) / Rule 164 claim is not accepted for the first AY 2026-27 ITR-1 implementation slice.

Resolution for implementation:

- Use Notification No. 45/2026 / G.S.R. 226(E), Income-tax Act 1961, Income-tax Rules 1962, and Rule 12 amendments for AY 2026-27 ITR-1 eligibility research.
- Do not use the raw-report Rule 164 / G.S.R. 198(E) claim for implementation unless a later official source explicitly requires it.

Verification outcome:

- Notification No. 45/2026 / G.S.R. 226(E) was verified beyond source existence: the PDF was downloaded from the official e-filing portal and extracted locally.
- Verified AY 2026-27 ITR-1 sources use Income-tax Act 1961, Income-tax Rules 1962, Rule 12 amendments, and section 112A.
- The raw Rule 164 / section 198 framing must not be used for the first implementation slice.
- Do not apply Income-tax Act, 2025 / `Tax Year 2026-27` section numbering or renamed forms to this AY 2026-27 ITR-1 slice.

### 3. Capital Gains Section Reference

Gemini says limited LTCG under section 112A up to Rs. 1.25 lakh may be allowed in ITR-1.

ChatGPT says limited LTCG under section 198, described as the new Act equivalent of old section 112A, up to Rs. 1.25 lakh may be allowed.

Verification requirement:

- Confirm the exact section reference used in the official AY 2026-27 ITR-1 form/instructions.
- Confirm whether this allowance is limited to listed equity/equity-oriented fund/business trust LTCG, and whether losses or carry-forward losses disqualify the taxpayer.

Resolution so far:

- Verified AY 2026-27 sources checked in the first pass use section 112A, not section 198.
- The section 198 claim should not be used for AY 2026-27 implementation unless a later official source requires it.

### 4. House Property Expansion

Both reports say AY 2026-27 allows up to two house properties instead of one.

Verification requirement:

- Confirm exact official wording.
- Confirm whether the rule is based on ownership count, income from property count, or schedule entries.
- Confirm how co-owned properties, let-out properties, unrealized rent, and house-property losses affect eligibility.

Resolution for implementation:

- Official sources confirm ITR-1 allows income from up to two house properties for AY 2026-27.
- More than two house properties blocks ITR-1.
- Carry-forward or set-off of house-property loss routes to ITR-2.

### 5. Total Income Threshold

Both reports mention a Rs. 50 lakh limit, but wording differs between total income, net taxable income, and gross income concepts.

Verification requirement:

- Confirm the exact official expression and computation base for the Rs. 50 lakh threshold.
- Do not encode the threshold calculation until the official definition is clear.

Resolution for implementation:

- ITR-1 heading and FAQ confirm the Rs. 50 lakh limit.
- Official validation rule 117 states: `Total income excluding LTCG C3 (a)(iii) should not be greater than Rs 50 lakhs.`
- The first implementation slice should use this verified validation framing.

### 6. Business Or Professional Income

Both reports treat business or professional income as disqualifying.

ChatGPT explicitly marks the rule as inferred rather than directly quoted from its claimed Rule 164 source.

Verification requirement:

- Confirm from official ITR applicability instructions or form structure whether any PGBP income blocks ITR-1.
- Record whether the rule is explicit, implied by allowed income heads, or derived from ITR-3/ITR-4 applicability.

Resolution for implementation:

- The official ITR-1 FAQ explicitly lists `Profits and gains from business and professions` as income that shall not form part of ITR-1.

### 7. Crypto And VDA Income

Gemini treats VDA transactions as blocking.

ChatGPT marks VDA treatment as an open question because the exact official ITR-1 wording may not mention crypto directly.

Verification requirement:

- Verify from official form schedules, schema, and validation rules whether VDA income requires another ITR form.
- Until verified, mark VDA as a likely blocking question, not a finalized rule.

Resolution for Phase 1:

- ITR-1 official sources checked here do not provide Schedule VDA.
- ITR-2 official schema contains `ITR2.ScheduleVDA` and income fields referring to section 115BBH.
- Treat VDA income or transfer as outside Phase 1 ITR-1 support and route out. Do not describe this as an explicit ITR-1 FAQ rule because the checked ITR-1 FAQ did not name VDA/crypto directly.

### 8. Aadhaar, PAN-Aadhaar, And Portal Workflow Fields

Gemini includes Aadhaar and PAN-Aadhaar validation items.

The Phase 1 eligibility research prompt explicitly keeps PAN, Aadhaar, bank, contact, and portal workflow fields out of scope unless they affect ITR-1 eligibility.

Verification requirement:

- Keep identity and portal-completion validations separate from ITR-1 eligibility rules.
- Add them later under filing package validation if official sources require them.

### 9. Late Fee And Revised Return Rules

Gemini includes Section 234I late fee handling.

This is not ITR-1 eligibility.

Verification requirement:

- Defer late fee and revised-return logic to a later validation/calculation research note.

### 10. Agent Recommendations Beyond Eligibility

Both reports include implementation suggestions such as querying external registries, scanning AIS, or reconciling Form 16.

Verification requirement:

- Separate legal eligibility rules from product workflow suggestions.
- Do not require external lookups unless separately justified by product scope and privacy/security review.

### 11. Raw Claims Deferred Pending Official ITR-1 Instructions

The ChatGPT raw report included additional claims around tax deducted in another person's hands and clubbing/relief sections using the rejected Rule 164 framing.

Resolution for implementation:

- Do not implement those raw claims in the first slice.
- Revisit them only if later official ITR-1 instructions or validation sources explicitly require them.

## Verification Outcome

Completed for the first implementation slice:

1. Extracted and reviewed the official PDF for Notification No. 45/2026 / G.S.R. 226(E).
2. Located the official AY 2026-27 ITR-1 downloads page, JSON schema, and validation rules.
3. Resolved the raw Rule 164 / section 198 conflict for implementation by rejecting it for the first AY 2026-27 ITR-1 slice.
4. Created verified source-to-rule material in `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md`.
5. Classified deterministic decisions in `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md`.

## Verified Note Shape

The verified note contains:

- Scope and AY/FY
- Official source inventory
- Eligibility rules
- Disqualification rules
- Source-to-rule table
- Resolved questions and deferred non-eligibility topics
- Implementation implications
- Test fixture ideas

## Implementation Boundary

The first deterministic ITR-1 eligibility implementation slice may begin after user approval because these minimum items are verified:

- Governing source and rule numbering
- Rs. 50 lakh threshold definition
- House property limit and loss restrictions
- Capital gains section reference and allowed limit
- Foreign asset/income disqualification wording
- Directorship and unlisted equity wording
- TDS 194N and deferred ESOP wording
- Whether VDA is explicit or derived

Broader implementation remains out of scope until separate research is complete.