# ITR-1 Prefilled JSON Deep Research Prompt - AY 2026-27

Date prepared: 2026-06-21

Purpose: Generate raw research for the AY 2026-27 portal Prefilled JSON export structure and its mapping to the deterministic `EligibilityFacts` model. The output should be saved under `docs/RESEARCH/raw/` and must be verified before parser implementation.

```text
I am building an AI-assisted Indian Income Tax Filing Agent. The system must be deterministic, auditable, source-backed, and privacy-safe. AI research is only for discovery; implementation may rely only on verified official sources, sanitized samples, and explicitly documented assumptions.

Research the Income Tax e-filing portal Prefilled JSON export structure for ITR-1 Sahaj for Assessment Year 2026-27 (Financial Year 2025-26), and map it to the following normalized eligibility facts used by a deterministic ITR-1 eligibility evaluator.

Use research as of 2026-06-21.

Important privacy boundary:
- Do not request, process, reproduce, or include real taxpayer personal data.
- Do not include PAN, Aadhaar, names, dates of birth, addresses, emails, mobiles, employer names, TANs, bank details, exact salary/tax amounts, portal IDs, or timestamps from any real person.
- If a sample is supplied, treat it as sanitized structure only. Use keys, shapes, enum codes, and field presence; ignore or generalize values.
- Do not browse behind login, automate the filing portal, bypass authentication, or describe steps that would expose private taxpayer data.

Current project context:
- Phase 1 supports AY 2026-27 / FY 2025-26.
- Phase 1 target is resident individuals eligible for ITR-1.
- A verified official ITR-1 return-schema mapping already exists, but the portal Prefilled JSON export envelope is not yet verified.
- A draft scaffold may exist, but it is not verified truth. Treat it as a hypothesis list only.
- Do not implement a parser.

EligibilityFacts fields to map, exactly 22:
1. assessment_year
2. residential_status
3. total_income_excluding_112a_ltcg
4. house_property_count
5. section_112a_ltcg
6. agricultural_income
7. has_business_or_profession_income
8. has_short_term_capital_gains
9. has_lottery_winnings
10. has_racehorse_income
11. has_special_rate_115bbda_or_115bbe_income
12. has_retirement_benefit_account_income_or_relief
13. has_section_5a_apportionment
14. is_company_director
15. held_unlisted_equity_shares
16. has_foreign_assets_or_financial_interest
17. has_foreign_signing_authority
18. has_foreign_source_income
19. has_tds_194n
20. has_deferred_esop_tax
21. has_brought_forward_or_carry_forward_loss
22. has_vda_income_or_transfer

Confidence tiers to use for every field:
- confirmed_from_official_prefill_doc: official documentation explicitly confirms the Prefilled JSON path and meaning.
- confirmed_from_sanitized_itr1_sample: a sanitized AY 2026-27 ITR-1-eligible Prefilled JSON export contains the path with a value whose meaning is clear.
- field_present_in_sample: a sanitized sample contains the key, but it is empty/null or the populated meaning is not confirmed.
- from_return_schema: field is confirmed in the official ITR-1 return schema, but the Prefilled JSON path is not confirmed.
- prior_year_signal_only: field appears only under prior-year or last-filed return data and must not be treated as current-year proof.
- best_guess: inferred from naming or adjacent structures; unverified.
- ask_user: not reliably available from Prefilled JSON and must be asked or sourced elsewhere.

Research goals:
1. Determine whether any official Income Tax Department documentation describes the AY 2026-27 portal Prefilled JSON export envelope.
2. Distinguish the portal Prefilled JSON export from the official ITR-1 return JSON schema.
3. If a sanitized AY 2026-27 ITR-1-eligible prefill sample is available, mine only keys, shapes, arrays, enums, and field presence.
4. Compare observed prefill paths against the verified official ITR-1 return schema paths.
5. For every EligibilityFacts field, identify whether the value can be confirmed from prefill, derived from prefill, only hinted by prior-year data, or must be asked from the user / checked against AIS, Form 26AS, Form 16, broker statements, or other sources.
6. Identify any field where absence from prefill must NOT be treated as false.
7. Identify all parser blockers before implementation.

Special points to verify carefully:
- Assessment year: whether there is a top-level authoritative AY field or only repeated fields such as income/deduction rows.
- Residential status: exact prefill path and enum codes, including resident, non-resident, and resident but not ordinarily resident.
- Total income excluding section 112A LTCG: whether prefill exposes a ready total or whether it must be computed from salary, other sources, deductions, and 112A fields.
- House property count: current-year house-property block path, if any; do not use prior-year property count as current-year proof.
- Section 112A LTCG: exact prefill path, if any.
- Agricultural income: exact exempt-income block, category/subcategory discriminator, and amount field.
- Section 194N and 194S TDS: exact non-salary TDS block path and enum codes. In the official return schema these are coded values such as 94N / 94N-F / 94N-C / 94N-FT and 94S / 94S-P, not literal strings 194N or 194S.
- Lottery and racehorse signals: exact TDS codes and whether they are current-year proof or only weak signals.
- Section 5A: whether a field such as portugeseCC5A exists, its spelling, and what non-empty values mean.
- ScheduleESOP: whether it appears in prefill, and whether non-null data proves deferred ESOP tax.
- scheduleCFL: whether it appears in prefill, and whether it proves brought-forward/carry-forward loss.
- Prior-year / last-filed data: treat director status, unlisted equity, foreign assets, business/profession, and carried-forward loss under lastFiledITR or prior-year blocks only as signals, never current-year proof.

Produce a detailed Markdown report with these sections:

1. Summary
   - Whether official Prefilled JSON documentation exists for AY 2026-27.
   - Whether the Prefilled JSON envelope is confirmed to match, wrap, or differ from the official ITR-1 return schema.
   - What can be confirmed now and what remains unknown.
   - Whether parser implementation is safe yet. Default to no unless every required mapping is verified.

2. Sources Used
   - List official sources first: Income Tax Department / e-filing portal docs, schema files, utilities, FAQs, validation rules, instructions, notifications.
   - List sanitized sample observations separately from official sources.
   - List secondary sources separately and do not treat them as authoritative.
   - Include URLs, document names, date accessed, and source type.

3. Prefilled JSON Envelope Observations
   For each observed top-level object or important nested object, include:
   - Path
   - Shape: object / array / scalar / nullable
   - Whether it is current-year, prior-year, CPC, Form 26AS, Form 24Q, AIS-like, or unknown
   - Sample-derived confidence
   - Privacy note: no taxpayer values included

4. Mapping Table For All 22 EligibilityFacts
   For every field include:
   - EligibilityFacts field
   - Prefilled JSON path(s), if known
   - Return-schema path, if relevant
   - Source type: official prefill doc / sanitized sample / return schema / prior-year signal / other source / user question
   - Confidence tier
   - Current-year proof? yes/no/unknown
   - Can absence be treated as false? yes/no
   - Implementation implication: direct, derived, partial signal, ask user, or unsupported
   - Research needed: yes/no
   - Exact open question

5. Machine-Readable JSON
   Provide a JSON object with exactly 22 keys under `facts`. The JSON must parse. Use this shape:

   {
     "title": "AY 2026-27 ITR-1 Prefilled JSON -> EligibilityFacts mapping",
     "assessment_year": "AY 2026-27",
     "financial_year": "FY 2025-26",
     "status": "raw_research_unverified",
     "facts": {
       "assessment_year": {
         "type": "string",
         "prefill_paths": [],
         "return_schema_paths": [],
         "source_type": "",
         "confidence": "",
         "current_year_proof": "unknown",
         "absence_means_false": false,
         "research_needed": true,
         "notes": ""
       }
     }
   }

   Repeat the fact object for all 22 fields. Do not omit any field.

6. Open Research Items
   Provide a concrete numbered list. At minimum cover:
   - Actual AY 2026-27 ITR-1-eligible Prefilled JSON envelope shape.
   - Official documentation for prefill export, if any.
   - Top-level assessment-year field.
   - Residential-status enum codes.
   - Current-year house-property block.
   - Section 112A LTCG path.
   - Agricultural-income discriminator.
   - Non-salary TDS block and 94N/94S codes.
   - ScheduleESOP, section 5A, scheduleCFL populated shapes.
   - Source priority against Form 16, AIS, Form 26AS, user answers, and manual overrides.

7. Parser Readiness Verdict
   Choose one:
   - SAFE_TO_IMPLEMENT_ADAPTER
   - SAFE_TO_CREATE_SYNTHETIC_FIXTURES_ONLY
   - DO_NOT_IMPLEMENT_YET

   Explain why. If any field is best_guess, prior_year_signal_only, ask_user, or field_present_in_sample with unclear semantics, do not claim full parser readiness.

Rules:
- Do not invent official sources.
- Do not infer current-year truth from prior-year data.
- Do not treat missing Prefilled JSON fields as false unless an official source proves that absence has that meaning.
- Do not confuse the official return schema with the portal Prefilled JSON export envelope.
- Do not include real taxpayer values.
- Do not write code.
```