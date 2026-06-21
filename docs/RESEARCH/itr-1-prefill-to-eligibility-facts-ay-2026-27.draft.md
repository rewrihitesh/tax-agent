# ITR-1 Prefill To Eligibility Facts - AY 2026-27 (DRAFT, best-guess)

Date created: 2026-06-21

Status: DRAFT - contains best-guess prefill paths that are NOT yet verified

Assessment Year: AY 2026-27

Financial Year: FY 2025-26

## Read This First

This note is a best-guess mapping from the portal **Prefilled JSON export** envelope to the evaluator's `EligibilityFacts`.

It is NOT verified research. Some paths are confirmed from one real (sanitized) prefill sample; others are inferred from the official ITR-1 return schema or guessed from naming. Every guess is flagged `research_needed: true`. Do not promote this to `verified/` or wire it into a parser until the flagged items are confirmed against a real ITR-1-eligible prefill export.

Authoritative companions:

- `docs/RESEARCH/verified/itr-1-schema-to-eligibility-facts-ay-2026-27.md` (return schema - verified)
- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md` (eligibility rules - verified)
- `backend/tax_agent/itr1_eligibility.py` (`EligibilityFacts` - the target)

Sample basis: one sanitized prefill export (an ITR-2/3 profile), so several ITR-1-only paths were never observed and are guesses.

## Confidence Legend

- `confirmed_from_sample` - the path was seen in the real sanitized prefill sample.
- `field_present_in_sample` - the key exists in the sample but was empty/null, so the semantics are unconfirmed.
- `from_return_schema` - the field is authoritative in the official ITR-1 return schema, but its prefill path is a guess.
- `best_guess` - inferred path, not observed anywhere; must be verified.
- `ask_user` - not expected in prefill; collect from the user. Prior-year `lastFiledITR.*` values are signals only, never current-year proof.

## Mapping Summary

| EligibilityFacts | Best-guess prefill path(s) | Confidence | research_needed |
| --- | --- | --- | --- |
| `assessment_year` | `incDeductionsOthIncCPC[].itrAy` | confirmed_from_sample | yes (find a more authoritative top-level AY field) |
| `residential_status` | `personalInfo.filingStatus.residentialStatus` | confirmed_from_sample | yes (map all codes: RES/NRI/RNOR) |
| `total_income_excluding_112a_ltcg` | derived from salary + other-sources - Chapter VI-A, excluding 112A | best_guess (components confirmed) | yes (exact computation) |
| `house_property_count` | current-year HP block (guess); prior: `lastFiledITR.scheduleHP.propertyDetails[]` | best_guess | yes |
| `section_112a_ltcg` | capital-gains/112A block (guess); return schema: `LTCG112A.LongCap112A` | from_return_schema | yes |
| `agricultural_income` | exempt-income block + agri nature code (guess); return schema: `ExemptIncAgriOthUs10` | from_return_schema | yes (discriminator) |
| `has_business_or_profession_income` | signal: `lastFiledITR.incFrmBusOrProf`, `lastFiledITR.natOfBus` | ask_user | yes |
| `has_short_term_capital_gains` | not in prefill (AIS/broker) | ask_user | yes |
| `has_lottery_winnings` | non-salary TDS section `94B` (guess) | ask_user | yes |
| `has_racehorse_income` | non-salary TDS section `4BB` (guess) | ask_user | yes |
| `has_special_rate_115bbda_or_115bbe_income` | not in prefill | ask_user | yes |
| `has_retirement_benefit_account_income_or_relief` | not in prefill | ask_user | yes |
| `has_section_5a_apportionment` | `personalInfo.portugeseCC5A` (present, empty in sample) | field_present_in_sample | yes (confirm non-empty meaning) |
| `is_company_director` | signal: `lastFiledITR.compDirectorPrvYrFlg` | ask_user | yes |
| `held_unlisted_equity_shares` | signal: `lastFiledITR.heldUnlistedEqShrPrYrFlg` | ask_user | yes |
| `has_foreign_assets_or_financial_interest` | signal: `lastFiledITR.scheduleFA.*`, `lastFiledITR.assetOutIndiaFlag` | ask_user | yes |
| `has_foreign_signing_authority` | signal: `lastFiledITR.scheduleFA.detailsOfAccntsHvngSigningAuth[]` | ask_user | yes |
| `has_foreign_source_income` | signal: `lastFiledITR.scheduleFA.detailsOfOthSourcesIncOutsideIndia[]` | ask_user | yes |
| `has_tds_194n` | non-salary TDS block + section `94N`/`94N-F`/`94N-C`/`94N-FT` (guess) | best_guess | yes (sample had only `form26as.tdsOnSalaries`) |
| `has_deferred_esop_tax` | `ScheduleESOP` (present, null in sample) | field_present_in_sample | yes |
| `has_brought_forward_or_carry_forward_loss` | `scheduleCFL` (present, null in sample); prior: `lastFiledITR.scheduleCFL` | field_present_in_sample | yes |
| `has_vda_income_or_transfer` | non-salary TDS section `94S`/`94S-P` (guess) | best_guess | yes |

## Machine-Readable Schema (best-guess)

```json
{
  "title": "AY 2026-27 ITR-1 Prefill -> EligibilityFacts mapping (DRAFT, best-guess)",
  "assessment_year": "AY 2026-27",
  "financial_year": "FY 2025-26",
  "status": "draft_unverified",
  "sample_basis": "one sanitized prefill export (ITR-2/3 profile); ITR-1-only paths are guesses",
  "facts": {
    "assessment_year": {
      "type": "string",
      "prefill_paths": ["incDeductionsOthIncCPC[].itrAy"],
      "normalize": "'2026' -> 'AY 2026-27'",
      "confidence": "confirmed_from_sample",
      "research_needed": true,
      "notes": "Confirm a more authoritative top-level AY field exists in prefill."
    },
    "residential_status": {
      "type": "string",
      "prefill_paths": ["personalInfo.filingStatus.residentialStatus", "lastFiledITR.filingStatus.ResidentialStatus"],
      "normalize": "RES -> resident; confirm NRI/RNOR codes",
      "confidence": "confirmed_from_sample",
      "research_needed": true,
      "notes": "Only 'RES' observed."
    },
    "total_income_excluding_112a_ltcg": {
      "type": "integer",
      "prefill_paths": [
        "insights.cumulativeSalary.salary",
        "form26as.tdsOnSalaries.tdsOnSalary[].incChrgSal",
        "form26as.incomeDeductionsOthersInc[].othSrcOthAmount",
        "insights.intrstFrmSavingBank",
        "form24q.usrDeductUndChapVIAType.*"
      ],
      "confidence": "best_guess",
      "research_needed": true,
      "notes": "Derived: salary + other sources - Chapter VI-A, excluding section 112A LTCG. Components confirmed; exact computation unverified. Do not use a single raw field."
    },
    "house_property_count": {
      "type": "integer",
      "prefill_paths": ["<current-year HP block: guess>", "lastFiledITR.scheduleHP.propertyDetails[] (prior-year only)"],
      "confidence": "best_guess",
      "research_needed": true,
      "notes": "Not in this sample's current-year income. Schema caps ITR-1 at 2; >2 must be detected before form selection."
    },
    "section_112a_ltcg": {
      "type": "integer",
      "prefill_paths": ["<capital-gains/112A block: guess>"],
      "return_schema_path": "LTCG112A.LongCap112A",
      "confidence": "from_return_schema",
      "research_needed": true,
      "notes": "Not in sample. Allowed in ITR-1 only up to 125000."
    },
    "agricultural_income": {
      "type": "integer",
      "prefill_paths": ["<exempt-income block + agri nature code: guess>"],
      "return_schema_path": "ExemptIncAgriOthUs10.ExemptIncAgriOthUs10Dtls[]",
      "confidence": "from_return_schema",
      "research_needed": true,
      "notes": "Identify the agriculture nature/code entry; do not use the exempt-income total."
    },
    "has_business_or_profession_income": {
      "type": "boolean",
      "prefill_paths": ["lastFiledITR.incFrmBusOrProf (prior-year signal)", "lastFiledITR.natOfBus (prior-year signal)"],
      "confidence": "ask_user",
      "research_needed": true,
      "notes": "Prior-year only; confirm current-year prefill never carries PGBP for ITR-1."
    },
    "has_short_term_capital_gains": {
      "type": "boolean",
      "prefill_paths": [],
      "confidence": "ask_user",
      "research_needed": true,
      "notes": "Cross-check AIS/broker, not the ITR-1 prefill."
    },
    "has_lottery_winnings": {
      "type": "boolean",
      "prefill_paths": ["<non-salary TDS section 94B: guess>"],
      "confidence": "ask_user",
      "research_needed": true,
      "notes": "TDS code is a weak signal; absence does not prove none."
    },
    "has_racehorse_income": {
      "type": "boolean",
      "prefill_paths": ["<non-salary TDS section 4BB: guess>"],
      "confidence": "ask_user",
      "research_needed": true,
      "notes": "TDS code is a weak signal; absence does not prove none."
    },
    "has_special_rate_115bbda_or_115bbe_income": {
      "type": "boolean",
      "prefill_paths": [],
      "confidence": "ask_user",
      "research_needed": true,
      "notes": "Not represented in prefill."
    },
    "has_retirement_benefit_account_income_or_relief": {
      "type": "boolean",
      "prefill_paths": [],
      "confidence": "ask_user",
      "research_needed": true,
      "notes": "Not represented in prefill."
    },
    "has_section_5a_apportionment": {
      "type": "boolean",
      "prefill_paths": ["personalInfo.portugeseCC5A"],
      "confidence": "field_present_in_sample",
      "research_needed": true,
      "notes": "Key present but empty in sample; confirm what a non-empty value means."
    },
    "is_company_director": {
      "type": "boolean",
      "prefill_paths": ["lastFiledITR.compDirectorPrvYrFlg (prior-year signal)"],
      "confidence": "ask_user",
      "research_needed": true,
      "notes": "Prior-year flag only."
    },
    "held_unlisted_equity_shares": {
      "type": "boolean",
      "prefill_paths": ["lastFiledITR.heldUnlistedEqShrPrYrFlg (prior-year signal)"],
      "confidence": "ask_user",
      "research_needed": true,
      "notes": "Prior-year flag only."
    },
    "has_foreign_assets_or_financial_interest": {
      "type": "boolean",
      "prefill_paths": ["lastFiledITR.scheduleFA.* (prior-year signal)", "lastFiledITR.assetOutIndiaFlag (prior-year signal)"],
      "confidence": "ask_user",
      "research_needed": true,
      "notes": "Prior-year Schedule FA only."
    },
    "has_foreign_signing_authority": {
      "type": "boolean",
      "prefill_paths": ["lastFiledITR.scheduleFA.detailsOfAccntsHvngSigningAuth[] (prior-year signal)"],
      "confidence": "ask_user",
      "research_needed": true,
      "notes": "Prior-year only."
    },
    "has_foreign_source_income": {
      "type": "boolean",
      "prefill_paths": ["lastFiledITR.scheduleFA.detailsOfOthSourcesIncOutsideIndia[] (prior-year signal)"],
      "confidence": "ask_user",
      "research_needed": true,
      "notes": "Prior-year only."
    },
    "has_tds_194n": {
      "type": "boolean",
      "prefill_paths": ["<non-salary TDS block>.TDSSection in [94N, 94N-F, 94N-C, 94N-FT] (guess)"],
      "confidence": "best_guess",
      "research_needed": true,
      "notes": "Sample only had form26as.tdsOnSalaries; the non-salary TDS block name is unknown."
    },
    "has_deferred_esop_tax": {
      "type": "boolean",
      "prefill_paths": ["ScheduleESOP"],
      "confidence": "field_present_in_sample",
      "research_needed": true,
      "notes": "Key present but null in sample; confirm populated shape."
    },
    "has_brought_forward_or_carry_forward_loss": {
      "type": "boolean",
      "prefill_paths": ["scheduleCFL", "lastFiledITR.scheduleCFL (prior-year signal)"],
      "confidence": "field_present_in_sample",
      "research_needed": true,
      "notes": "Top-level scheduleCFL present but null in sample."
    },
    "has_vda_income_or_transfer": {
      "type": "boolean",
      "prefill_paths": ["<non-salary TDS block>.TDSSection in [94S, 94S-P] (guess)"],
      "confidence": "best_guess",
      "research_needed": true,
      "notes": "194S TDS is a signal; ITR-1 has no VDA schedule. Absence does not prove none."
    }
  }
}
```

## Open Research Items (the "missing information")

Get a prefill export from an actual ITR-1-eligible taxpayer and confirm the real paths for:

1. `section_112a_ltcg` - where 112A LTCG appears in the prefill envelope.
2. `agricultural_income` - the exempt-income block and the agriculture nature/code discriminator.
3. `house_property_count` - the current-year house-property block.
4. Non-salary TDS block - its key name and `TDSSection` codes (to confirm `94N` for 194N and `94S`/`94S-P` for VDA).
5. `has_section_5a_apportionment` - meaning of a non-empty `personalInfo.portugeseCC5A`.
6. `has_deferred_esop_tax` - populated `ScheduleESOP` shape.
7. `has_brought_forward_or_carry_forward_loss` - populated `scheduleCFL` shape.
8. `total_income_excluding_112a_ltcg` - confirm the exact computation and whether prefill exposes a ready total.
9. Whether any current-year prefill block ever carries business/STCG/foreign data for an ITR-1 candidate (it should not).

Until these are confirmed, an adapter should treat every `best_guess` / `ask_user` field as `needs_more_information` rather than assuming `False`.
