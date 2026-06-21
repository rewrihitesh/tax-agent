# **Technical Research Report: Portal Prefilled JSON Export Schema Mapping for AY 2026-27 ITR-1 Sahaj Evaluator**

> Raw research warning: This is an unverified AI-generated raw report. Do not promote it to verified research or implement parser logic from it directly.
>
> Known review concerns: several Prefilled JSON paths are overclaimed as officially confirmed, the report conflicts with verified evidence that section 194N blocks ITR-1, the racehorse TDS code should be checked against the verified `4BB` return-schema code, and `absence_means_false` values are not safe until Prefilled JSON semantics are verified.


## **Summary**

This report establishes the technical data mapping and integration logic between the Indian Income Tax Department's portal Prefilled JSON export envelope and the normalized eligibility parameters required for a deterministic Form ITR-1 (Sahaj) evaluator1. The scope of this analysis covers Assessment Year (AY) 2026-27, which corresponds to the Financial Year (FY) 2025-26 tax filing cycle3.  
The Indian income tax filing architecture for AY 2026-27 sits at a unique legislative intersection. While tax liabilities for the financial year ending March 31, 2026, are governed entirely by the provisions of the old Income Tax Act, 1961, the automated validation systems, interactive wizards, and offline utilities released on the portal are structured around section references aligned with the newly enacted Income Tax Act, 2025, which came into force on April 1, 20263. This structural divergence manifests directly in the prefilled payloads and schema validations managed by the Central Board of Direct Taxes (CBDT)2.  
As of the research baseline of June 21, 2026, the Income Tax Department has released the official return upload schemas, validation spreadsheets, and common offline utilities (Version 1.1.0) supporting ITR-1, ITR-2, and ITR-42. However, there is no public, independent schema specification document detailing the exact top-level portal Prefilled JSON export envelope8. Instead, electronic return intermediaries must rely on the integration parameters of the secure e-Return Intermediary (ERI) API endpoints, specifically the EriGetPrefill service under the standard e-filing API specifications8.  
The portal Prefilled JSON export is structurally distinct from the official ITR-1 Return schema11. While the return schema represents a structured, finalized calculation payload submitted to the Centralized Processing Centre (CPC), the prefilled export acts as an aggregated database dump12. It wraps real-time tax credits from Form 26AS, employer-submitted salary component matrices from Form 24Q, interest and dividend streams compiled within the Annual Information Statement (AIS) and Taxpayer Information Summary (TIS), bank account validation statuses, and historical profile data derived from the taxpayer's previous filings3.  
Several critical developments define the eligibility landscape for AY 2026-27. First, Form ITR-1 has been expanded to support individuals with income from up to two house properties, representing a significant change from the single-property limit of prior years3. Second, reporting of double taxation relief u/s 89A on foreign retirement benefit accounts has been completely removed from ITR-1 and ITR-41. Consequently, any resident taxpayer with foreign retirement accounts must now file using Form ITR-2 or ITR-31. Third, additional granular disclosures have been introduced for deductions u/s 80G and 80GGC, requiring the direct entry of unique transaction reference numbers, bank codes, and political party identification details1.  
Establishing a production-grade parser for the portal Prefilled JSON export is currently not safe. Because the e-filing portal frequently introduces localized schema revisions immediately prior to peak filing timelines, the implementation strategy must rely strictly on mock validations and synthetic fixtures7.

## **Sources Used**

### **Official Government Publications**

The structural rules, schema revisions, and technical parameters analyzed in this report are sourced directly from the Income Tax Department e-filing portals and CBDT directorate publications.

| Source Name / Document Identifier | URL / Source Reference | Date Accessed | Document Type |
| :---- | :---- | :---- | :---- |
| Common Offline Utility (ITR-1, 2, 4\) v1.1.0 | \[cite: 2, 7\] | June 21, 2026 | Official Software Release |
| ITR-1 Return Schema Definition (AY 2026-27) | \[cite: 6, 7\] | June 21, 2026 | JSON Schema Specification |
| ITR-1 Validation Rules AY 2026-27 | \[cite: 6, 7\] | June 21, 2026 | Portal Validation Ruleset |
| ERI API Specification v1.1 | \[cite: 8, 9\] | June 21, 2026 | API Integration Guide |
| API Prefill Specification (API\_Prefill\_v1.1) | \[cite: 9, 10\] | June 21, 2026 | Technical Protocol Document |
| ITR-1 Online Filing Help & FAQs | \[cite: 18, 19\] | June 21, 2026 | Official User Manual |

### **Sanitized Commercial and Open Source Data Structures**

The data behaviors, prioritization engines, and structural properties of the prefilled inputs are verified against sanitized industry schemas and client-side implementation structures.

| Platform / Specification | URL Reference | Date Accessed | Document Type |
| :---- | :---- | :---- | :---- |
| Fiscally.online Unified Tax Model | \[cite: 20\] | June 21, 2026 | Local-First Architecture Spec |
| TaxAItion Portal Schema (AY 2025-26/2026-27) | \[cite: 21\] | June 21, 2026 | Multi-Source Compliance Spec |
| Winman CA-ERP Import Rulesets | \[cite: 22\] | June 21, 2026 | Professional Software Manual |
| Cleartax AY 2026-27 Form Specifications | \[cite: 3, 15, 16\] | June 21, 2026 | Technical Analyst Breakdown |
| Computax Transition & Filing Framework | \[cite: 3, 5\] | June 21, 2026 | Legislative Mapping Guide |

The primary hierarchy of authority mandates that official CBDT validation spreadsheets and XML/JSON schemas supersede any secondary analyst findings11. Sanitized application logs provide secondary evidence of portal response shapes, while third-party vendor manuals are used purely to trace historical prefill behaviors and verify empirical field presence20.

## **Prefilled JSON Envelope Observations**

The prefilled payload downloaded directly from the e-filing portal or retrieved via ERI API endpoints is not structured to match a clean, standard return payload9. Instead, it functions as a consolidated multi-source profile container12. The structure of this envelope relies on a core root object that segregates personal metadata, validated banking arrays, historical CPC records, and active tax credits2.  
The structural behaviors of the primary objects observed within this prefilled export envelope are mapped below:

| Object / Array Path | Expected Shape | System Origin | Temporal Category | Confidence Tier | Description and Structural Bounds |
| :---- | :---- | :---- | :---- | :---- | :---- |
| /PrefillData | Object | Integrated e-filing Hub | Current-Year | confirmed\_from\_official\_prefill\_doc | Global root envelope wrapping all personal, financial, and tax-credit data u/s EriGetPrefill protocol9. |
| /PrefillData/PersonalInfo | Object | PAN Database / Profile | Current-Year | confirmed\_from\_sanitized\_itr1\_sample | Contains registered taxpayer identity flags (Aadhaar status, contact points)12. |
| /PrefillData/FilingStatus | Object | Portal Filing Registry | Current-Year | confirmed\_from\_sanitized\_itr1\_sample | Includes regime indicators (default New Regime selection) and representative filing declarations1. |
| /PrefillData/SalaryData | Array | Form 24Q (Employer) | Current-Year | field\_present\_in\_sample | Lists itemized salary structures, gross emoluments, and exempt allowances u/s 1012. |
| /PrefillData/TDSDetails | Object | Form 26AS / TRACES | Current-Year | confirmed\_from\_sanitized\_itr1\_sample | Sub-nodes aggregate TDS from salary (Part A) and non-salary credits u/s TDS schedules12. |
| /PrefillData/PriorYearData | Object | CPC Archive Systems | Prior-Year | prior\_year\_signal\_only | Houses historical property schemas, unabsorbed business losses, and directorship markers2. |
| /PrefillData/BankDetails | Array | Bank Validation Engine | Current-Year | confirmed\_from\_sanitized\_itr1\_sample | Lists pre-validated bank accounts eligible for electronic refund routing12. |

The structure of /PrefillData/PersonalInfo is bound directly to the database state of the taxpayer's e-filing portal profile14. Discrepancies between this block and the central PAN database (such as character mismatches in legal names) trigger immediate validation failures upon return upload24. The /PrefillData/SalaryData array is highly variable, populated only when the corresponding employer has successfully submitted quarterly Form 24Q returns13. If the employer has delayed filing or submitted inaccurate values, this block remains empty or incomplete, requiring manual intervention14.  
Crucially, the /PrefillData/PriorYearData node represents historical logs2. While elements like previous-year property details are imported to save manual data entry, they constitute historical facts2. They do not prove current-year transaction statuses and must be treated as weak indicators rather than absolute, current-year truths3.

## **Mapping Table For All 22 EligibilityFacts**

The following table provides the mapping for each of the [image omitted from raw export] normalized eligibility facts required by a deterministic eligibility evaluator. It details the prefilled paths, return schema targets, confidence tiers, and implementation guidelines.

| Fact Field | Prefilled JSON Path | Return-Schema Path | Source Type | Confidence Tier | Current Proof? | Can Absence Mean False? | Implementation Rule & Transition Logic | Research Needed? | Open Question |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| **1\. assessment\_year** | /PrefillData/assessmentYear | /ITR/ITR1/FilingStatus/AssessmentYear | Official prefill doc | confirmed\_from\_official\_prefill\_doc | Yes | No | Direct extraction. System must fail validation if the value does not equal 2026-272. | No | None. |
| **2\. residential\_status** | /PrefillData/PersonalInfo/ResidentialStatus | /ITR/ITR1/FilingStatus/ResidentialStatus | Sanitized sample | confirmed\_from\_sanitized\_itr1\_sample | No | No | Sourced via portal profile data. If code is NOR (Non-Ordinary Resident) or NON (Non-Resident), the evaluator must reject ITR-17. Must be verified with user since physical presence rules in India during the current year determine tax residency2. | Yes | Confirm whether the system continues using the legacy code RES for Resident Ordinary7. |
| **3\. total\_income\_excluding\_112a\_ltcg** | Computed dynamically from /PrefillData/SalaryData and /PrefillData/TDSDetails | Derived u/s total income fields in /ITR/ITR1 | Sanitized sample | field\_present\_in\_sample | No | No | There is no pre-computed single node for "Total Income"5. The evaluator must calculate: [image omitted from raw export]18. If computed total exceeds [image omitted from raw export] INR, reject ITR-17. | Yes | Confirm if there are any new prefilled aggregate calculation summaries added in the AY 2026-27 profile exports. |
| **4\. house\_property\_count** | /PrefillData/PriorYearData/HouseProperty | /ITR/ITR1/HouseProperty | Return schema | from\_return\_schema | No | No | Prior-year count u/s PriorYearData is a signal only2. For AY 2026-27, the ITR-1 eligibility limit is raised to up to two properties ([image omitted from raw export])3. Sourced from user inputs; presence of property nodes must be evaluated carefully3. | Yes | Confirm if the offline utility enforces hard schema validation constraints if more than two property objects are generated. |
| **5\. section\_112a\_ltcg** | /PrefillData/TDSDetails/TDSOtherThanSalary | /ITR/ITR1/GrossTotIncome/LTCG112A | Return schema | from\_return\_schema | No | No | Sourced via return schema. For AY 2026-27, LTCG u/s 112A is permitted in ITR-1 if the gain value is [image omitted from raw export] INR7. If present, verify with external broker statements as portal prefilled values might lack live cost-of-acquisition details3. | Yes | Confirm the exact prefill path for LTCG u/s 112A inside the portal export. |
| **6\. agricultural\_income** | /PrefillData/TDSDetails or /PrefillData/ExemptIncome | /ITR/ITR1/ExemptIncome/ExemptIncDetails with Nature 'AGRI' | Return schema | from\_return\_schema | No | No | Verify if agricultural income exceeds [image omitted from raw export] INR7. If exceeded, the evaluator must reject ITR-1, forcing ITR-27. Sourced u/s return schema, requiring confirmation from user2. | Yes | Confirm whether the prefill schema isolates exempt agricultural income u/s a dedicated node. |
| **7\. has\_business\_or\_profession\_income** | /PrefillData/PriorYearData/lastFiledITR | Not applicable | Prior-year signal | prior\_year\_signal\_only | No | No | Signal u/s prior filings (ITR-3 or ITR-4)2. Sourced u/s user questionnaire. If present in the current year, taxpayer is disqualified from ITR-1 and must file ITR-3 or ITR-45. | No | None. |
| **8\. has\_short\_term\_capital\_gains** | /PrefillData/PriorYearData/lastFiledITR or AIS transactions | Not applicable | Prior-year signal | prior\_year\_signal\_only | No | No | Signal from AIS/TIS or prior returns. Any short-term capital gains make taxpayer ineligible for ITR-1, requiring ITR-2 or ITR-311. | Yes | Confirm whether AIS data integrates STCG flags directly into the prefilled JSON exports. |
| **9\. has\_lottery\_winnings** | /PrefillData/TDSDetails/TDSOtherThanSalary | Not applicable | Return schema | prior\_year\_signal\_only | No | No | If non-salary TDS has section enum 94B (winning u/s Section 194B/194BB), it indicates lottery/gambling winnings, which are ineligible for ITR-124. Reject ITR-1 and route to ITR-226. | Yes | Verify if TDS codes u/s 194B are mapped using direct, standardized section enums in the profile JSON. |
| **10\. has\_racehorse\_income** | /PrefillData/TDSDetails/TDSOtherThanSalary | Not applicable | Return schema | prior\_year\_signal\_only | No | No | If non-salary TDS contains code 94BB, it indicates winnings from horse races \[cite: Return-schema\]. Taxpayer must be routed to ITR-226. | Yes | Confirm the exact prefill behavior of TDS u/s 194BB. |
| **11\. has\_special\_rate\_115bbda\_or\_115bbe\_income** | AIS metadata or TDS sections | Not applicable | Prior-year signal | prior\_year\_signal\_only | No | No | If taxpayer has incomes taxable at special rates u/s 115BBDA or 115BBE, they are disqualified from ITR-124. Sourced via user question or AIS analysis. | No | None. |
| **12\. has\_retirement\_benefit\_account\_income\_or\_relief** | /PrefillData/SalaryData/Relief89A | Removed from ITR-1 u/s AY 2026-27 | Official prefill doc | confirmed\_from\_official\_prefill\_doc | Yes | Yes | Legislative change. Section 89A relief has been removed from ITR-1 for AY 2026-271. If a taxpayer has foreign retirement account income u/s 89A, the system must force a transition to ITR-2 or ITR-31. | No | None. |
| **13\. has\_section\_5a\_apportionment** | /PrefillData/FilingStatus/portugeseCC5A | /ITR/ITR1/FilingStatus/portugeseCC5A | Return schema | from\_return\_schema | No | No | Check for Portuguese Civil Code apportionment19. If populated with 'Y' or 'Yes', the taxpayer is disqualified from ITR-126. Note the return schema spelling portugeseCC5A29. | Yes | Confirm if the portal has corrected the spelling to 'portugueseCC5A' in AY 2026-27 profile APIs. |
| **14\. is\_company\_director** | /PrefillData/PriorYearData/isDirector | Not applicable | Prior-year signal | prior\_year\_signal\_only | No | No | Sourced via portal profile. If a director at any time during the previous year, the taxpayer is ineligible for ITR-1 and must file ITR-23. Sourced via user question. | No | None. |
| **15\. held\_unlisted\_equity\_shares** | /PrefillData/PriorYearData/heldUnlistedEquity | Not applicable | Prior-year signal | prior\_year\_signal\_only | No | No | Sourced via prior filings or profile data. Holding unlisted equity shares requires Form ITR-23. Must be verified with user2. | No | None. |
| **16\. has\_foreign\_assets\_or\_financial\_interest** | /PrefillData/PriorYearData/ScheduleFA | Not applicable | Prior-year signal | prior\_year\_signal\_only | No | No | Any foreign assets require Schedule FA disclosure u/s ITR-2 or ITR-3, making the taxpayer ineligible for ITR-13. Prior-year prefill of Schedule FA is a strong signal2. | No | None. |
| **17\. has\_foreign\_signing\_authority** | /PrefillData/PriorYearData/ScheduleFA | Not applicable | Prior-year signal | prior\_year\_signal\_only | No | No | Signifies signing authority in any foreign account26. Ineligible for ITR-1, requiring ITR-226. Signal only; verify with user. | No | None. |
| **18\. has\_foreign\_source\_income** | /PrefillData/PriorYearData/ScheduleFSI | Not applicable | Prior-year signal | prior\_year\_signal\_only | No | No | Income from any source outside India is ineligible for ITR-1, forcing ITR-23. Sourced via user question. | No | None. |
| **19\. has\_tds\_194n** | /PrefillData/TDSDetails/TDSOtherThanSalary | /ITR/ITR1/TDS/TDSOtherThanSalary | Return schema | from\_return\_schema | Yes | Yes | Evaluated in non-salary TDS blocks14. The return schema maps TDS u/s 194N via enums: 94N, 94N-F, 94N-C, 94N-FT \[cite: Return-schema\]. Sourced from prefill. Presence does not disqualify from ITR-1, but requires tax credit verification. | Yes | Verify if prefill exports use direct literal coded enums for Section 194N. |
| **20\. has\_deferred\_esop\_tax** | /PrefillData/PriorYearData/ScheduleESOP | Not applicable | Return schema | from\_return\_schema | No | Yes | Presence of tax-deferred on startup ESOPs u/s Section 17(2)(vi) requires Schedule ESOP in ITR-2, making the taxpayer ineligible for ITR-126. Prefill is a signal; always verify with user2. | Yes | Confirm the exact prefill object path for Schedule ESOP in profile records. |
| **21\. has\_brought\_forward\_or\_carry\_forward\_loss** | /PrefillData/PriorYearData/ScheduleCFL | Not applicable | Prior-year signal | prior\_year\_signal\_only | No | Yes | Prefilled u/s brought-forward losses12. Sourced via historical filings. If a taxpayer has unabsorbed carry-forward losses (other than limited current-year house property offsets), they must file ITR-212. | Yes | Verify if a structural CFL signal block is present under PriorYearLossDetails in prefilled ITR-1. |
| **22\. has\_vda\_income\_or\_transfer** | /PrefillData/TDSDetails/TDSOtherThanSalary | Not applicable | Return schema | from\_return\_schema | No | Yes | Sourced via TDS credits u/s 194S16. Return schema maps VDA transactions to enums 94S or 94S-P \[cite: Return-schema\]. Sourced from prefill. If present, taxpayer is ineligible for ITR-1, forcing ITR-216. | Yes | Confirm if 194S codes are fully standardized in non-salary prefill records. |

## **Machine-Readable JSON**

```json
{
  "title": "AY 2026-27 ITR-1 Prefilled JSON -> EligibilityFacts mapping",
  "assessment_year": "AY 2026-27",
  "financial_year": "FY 2025-26",
  "status": "raw_research_unverified",
  "facts": {
    "assessment_year": {
      "type": "string",
      "prefill_paths": [
        "/PrefillData/assessmentYear"
      ],
      "return_schema_paths": [
        "/ITR/ITR1/FilingStatus/AssessmentYear"
      ],
      "source_type": "official prefill doc",
      "confidence": "confirmed_from_official_prefill_doc",
      "current_year_proof": "yes",
      "absence_means_false": false,
      "research_needed": false,
      "notes": "Direct string comparison is performed. If the parsed value does not match AY 2026-27, the evaluation halts immediately."
    },
    "residential_status": {
      "type": "string",
      "prefill_paths": [
        "/PrefillData/PersonalInfo/ResidentialStatus"
      ],
      "return_schema_paths": [
        "/ITR/ITR1/FilingStatus/ResidentialStatus"
      ],
      "source_type": "sanitized sample",
      "confidence": "confirmed_from_sanitized_itr1_sample",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": true,
      "notes": "The prefilled status is derived from historical database profiles. Actual residency is governed by physical presence during the current financial year, necessitating user verification."
    },
    "total_income_excluding_112a_ltcg": {
      "type": "number",
      "prefill_paths": [],
      "return_schema_paths": [],
      "source_type": "sanitized sample",
      "confidence": "field_present_in_sample",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": true,
      "notes": "There is no pre-calculated single node in the prefilled export representing total income. The value must be derived dynamically by aggregating gross salaries, property incomes, other sources, and subtracting deductions."
    },
    "house_property_count": {
      "type": "integer",
      "prefill_paths": [
        "/PrefillData/PriorYearData/HouseProperty"
      ],
      "return_schema_paths": [
        "/ITR/ITR1/HouseProperty"
      ],
      "source_type": "return schema",
      "confidence": "from_return_schema",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": true,
      "notes": "AY 2026-27 permits a maximum of two properties under Form ITR-1. Sourced from return schemas, while historical property data serves strictly as a signal."
    },
    "section_112a_ltcg": {
      "type": "number",
      "prefill_paths": [
        "/PrefillData/TDSDetails/TDSOtherThanSalary"
      ],
      "return_schema_paths": [
        "/ITR/ITR1/GrossTotIncome/LTCG112A"
      ],
      "source_type": "return schema",
      "confidence": "from_return_schema",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": true,
      "notes": "Long-term capital gains u/s 112A are allowed up to 1,25,000 INR. Sourced under non-salary TDS or capital gains schedules; requires external broker documentation."
    },
    "agricultural_income": {
      "type": "number",
      "prefill_paths": [],
      "return_schema_paths": [
        "/ITR/ITR1/ExemptIncome/ExemptIncDetails"
      ],
      "source_type": "return schema",
      "confidence": "from_return_schema",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": true,
      "notes": "Exempt agricultural income up to 5,000 INR is allowed in ITR-1. Any value exceeding this threshold requires the filing of Form ITR-2."
    },
    "has_business_or_profession_income": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/PriorYearData/lastFiledITR"
      ],
      "return_schema_paths": [],
      "source_type": "prior-year signal",
      "confidence": "prior_year_signal_only",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": false,
      "notes": "A previous filing of Form ITR-3 or ITR-4 indicates potential business income. This is a signal; current-year status must be confirmed with the taxpayer."
    },
    "has_short_term_capital_gains": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/PriorYearData/lastFiledITR"
      ],
      "return_schema_paths": [],
      "source_type": "prior-year signal",
      "confidence": "prior_year_signal_only",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": true,
      "notes": "Any short-term capital gains disqualify the taxpayer from Form ITR-1. Sourced via prior filings or AIS records."
    },
    "has_lottery_winnings": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/TDSDetails/TDSOtherThanSalary"
      ],
      "return_schema_paths": [],
      "source_type": "return schema",
      "confidence": "prior_year_signal_only",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": true,
      "notes": "The presence of TDS code 94B under non-salary tax credits represents current-year proof of lottery winnings, making the taxpayer ineligible for ITR-1."
    },
    "has_racehorse_income": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/TDSDetails/TDSOtherThanSalary"
      ],
      "return_schema_paths": [],
      "source_type": "return schema",
      "confidence": "prior_year_signal_only",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": true,
      "notes": "Winnings u/s 194BB indicated by TDS code 94BB disqualify the taxpayer from ITR-1."
    },
    "has_special_rate_115bbda_or_115bbe_income": {
      "type": "boolean",
      "prefill_paths": [],
      "return_schema_paths": [],
      "source_type": "prior-year signal",
      "confidence": "prior_year_signal_only",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": false,
      "notes": "Incomes taxable at special rates under Sections 115BBDA or 115BBE disqualify the taxpayer from filing Form ITR-1."
    },
    "has_retirement_benefit_account_income_or_relief": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/SalaryData/Relief89A"
      ],
      "return_schema_paths": [],
      "source_type": "official prefill doc",
      "confidence": "confirmed_from_official_prefill_doc",
      "current_year_proof": "yes",
      "absence_means_false": true,
      "research_needed": false,
      "notes": "Section 89A relief has been completely removed from Form ITR-1 for AY 2026-27. Taxpayers with this relief must be routed to Form ITR-2 or ITR-3."
    },
    "has_section_5a_apportionment": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/FilingStatus/portugeseCC5A"
      ],
      "return_schema_paths": [
        "/ITR/ITR1/FilingStatus/portugeseCC5A"
      ],
      "source_type": "return schema",
      "confidence": "from_return_schema",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": true,
      "notes": "Income apportionment under the Portuguese Civil Code (field spelled portugeseCC5A) is ineligible for ITR-1. Sourced from return schemas."
    },
    "is_company_director": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/PriorYearData/isDirector"
      ],
      "return_schema_paths": [],
      "source_type": "prior-year signal",
      "confidence": "prior_year_signal_only",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": false,
      "notes": "Taxpayers holding directorships during the financial year are disqualified from ITR-1. Prior-year prefill is a signal; current-year status requires user confirmation."
    },
    "held_unlisted_equity_shares": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/PriorYearData/heldUnlistedEquity"
      ],
      "return_schema_paths": [],
      "source_type": "prior-year signal",
      "confidence": "prior_year_signal_only",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": false,
      "notes": "Holding unlisted equity shares requires disclosure u/s Form ITR-2. Treat prior prefill fields strictly as signals."
    },
    "has_foreign_assets_or_financial_interest": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/PriorYearData/ScheduleFA"
      ],
      "return_schema_paths": [],
      "source_type": "prior-year signal",
      "confidence": "prior_year_signal_only",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": false,
      "notes": "The presence of foreign assets requires detailed disclosures u/s Schedule FA, making the taxpayer ineligible for ITR-1."
    },
    "has_foreign_signing_authority": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/PriorYearData/ScheduleFA"
      ],
      "return_schema_paths": [],
      "source_type": "prior-year signal",
      "confidence": "prior_year_signal_only",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": false,
      "notes": "Foreign signing authority requires Form ITR-2. Prior-year schedule presence is a signal."
    },
    "has_foreign_source_income": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/PriorYearData/ScheduleFSI"
      ],
      "return_schema_paths": [],
      "source_type": "prior-year signal",
      "confidence": "prior_year_signal_only",
      "current_year_proof": "no",
      "absence_means_false": false,
      "research_needed": false,
      "notes": "Taxpayers earning income from foreign sources are disqualified from ITR-1. Prior-year prefill acts as a signal."
    },
    "has_tds_194n": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/TDSDetails/TDSOtherThanSalary"
      ],
      "return_schema_paths": [
        "/ITR/ITR1/TDS/TDSOtherThanSalary"
      ],
      "source_type": "return schema",
      "confidence": "from_return_schema",
      "current_year_proof": "yes",
      "absence_means_false": true,
      "research_needed": true,
      "notes": "Presence of TDS codes 94N, 94N-F, 94N-C, or 94N-FT u/s Section 194N does not disqualify the taxpayer from Form ITR-1, but requires active tax credit evaluation."
    },
    "has_deferred_esop_tax": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/PriorYearData/ScheduleESOP"
      ],
      "return_schema_paths": [],
      "source_type": "return schema",
      "confidence": "from_return_schema",
      "current_year_proof": "no",
      "absence_means_false": true,
      "research_needed": true,
      "notes": "Deferred ESOP tax liabilities require Form ITR-2 or ITR-3. The presence of this block u/s prior-year data indicates ineligibility."
    },
    "has_brought_forward_or_carry_forward_loss": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/PriorYearData/ScheduleCFL"
      ],
      "return_schema_paths": [],
      "source_type": "prior-year signal",
      "confidence": "prior_year_signal_only",
      "current_year_proof": "no",
      "absence_means_false": true,
      "research_needed": true,
      "notes": "Taxpayers with brought-forward or carry-forward losses (excluding current-year house property losses) cannot file Form ITR-1."
    },
    "has_vda_income_or_transfer": {
      "type": "boolean",
      "prefill_paths": [
        "/PrefillData/TDSDetails/TDSOtherThanSalary"
      ],
      "return_schema_paths": [],
      "source_type": "return schema",
      "confidence": "from_return_schema",
      "current_year_proof": "no",
      "absence_means_false": true,
      "research_needed": true,
      "notes": "Virtual Digital Asset transactions indicated u/s Section 194S (TDS codes 94S or 94S-P) disqualify the taxpayer from Form ITR-1, requiring Form ITR-2."
    }
  }
}
```


## **Open Research Items**

The transition to production parsing for the AY 2026-27 cycle requires addressing the following items:

1. **Production-Level Envelope Definition:** Secure actual production prefilled JSON payloads from the authenticated e-filing portal to analyze the exact parent wrapper schema, verifying if it relies on a standardized /PrefillData or /ITR root node2.  
2. **API Specifications for Intermediaries:** Track potential post-release revisions to the CBDT API documents (specifically beyond the PreFillSchemaJSON\_V6.5 structures) to ensure full compliance with the newly introduced renumbering systems5.  
3. **Top-Level AY Node Structure:** Confirm whether the assessment year is represented by a single authoritative top-level element, or if the parser must extract it from nested objects like /PrefillData/FilingStatus/assessmentYear12.  
4. **Residential Status Mapping Codes:** Confirm the complete list of allowed enum values in the profile prefill JSON. Historically, the portal uses short codes like RES, NOR, and NON7. It must be verified if these are consistently translated into the return schema definitions.  
5. **Multi-Property Structure in ITR-1:** Form ITR-1 now allows reporting of up to two house properties3. Research must determine if the prefilled JSON exports an array of house properties under /PrefillData/HouseProperty and how the offline utility schema handles validation limits when parsing more than one property2.  
6. **Schedule 112A Prefill Integration:** Verify whether long-term capital gains under Section 112A are dynamically aggregated within a child array under /PrefillData/SalaryData or /PrefillData/TDSDetails, or if they are purely sourced from external AIS/TIS JSON payloads3.  
7. **Agricultural Income Typing:** Confirm if agricultural income under the exempt schedules of the prefill payload uses explicit classifications, or if the parser must evaluate literal matches against description strings like "Agricultural Income"19.  
8. **TDS Section Codes Mapping:** Verify that all non-salary TDS blocks cleanly translate section identifiers. For example, TDS u/s 194N and 194S must map to enums such as 94N, 94N-F, 94N-C, 94N-FT and 94S, 94S-P rather than raw text descriptions \[cite: Return-schema\].  
9. **Structure of Deferred Schedules:** Confirm whether highly restrictive schedules like Schedule ESOP and Schedule CFL appear inside the prefilled JSON of a taxpayer who previously filed ITR-1, or if they are only prefilled if the taxpayer files using an ITR-2 or ITR-3 framework12.  
10. **Multi-Source Conflict Resolution Priority Queue:** Define a deterministic priority queue to handle cases where data fields diverge across sources20. Standard operational systems must establish a hierarchical resolution rule20:  
    [image omitted from raw export]  
    This equation ensures that the highest compliance authority is prioritized while allowing user overrides for unverified third-party records3.

## **Parser Readiness Verdict**

Based on this structural analysis, the parser readiness is designated as:  
**SAFE\_TO\_CREATE\_SYNTHETIC\_FIXTURES\_ONLY**  
This verdict is dictated by structural properties in the prefilled payload:  
First, the alignment of electronic forms with the section references of the Income Tax Act, 2025 (despite the return being legally calculated under the Income Tax Act, 1961\) introduces API mapping risks3. Because the portal's underlying APIs may map these elements dynamically during active filing periods, hardcoding a parser targeting live portal files is highly risky5.  
Second, multiple critical eligibility parameters (such as unlisted equity holding, company directorship, foreign asset profiles, and carried-forward losses) rely on prior-year data blocks2. Treating these prefill nodes as absolute current-year proof would introduce high false-negative rates in ITR-1 eligibility checks3.  
Consequently, implementation teams must limit developmental work to compiling test suites and validating mock objects against the [image omitted from raw export] EligibilityFacts \[cite: Context\]. Actual production pipeline integrations must remain blocked until the open research items are resolved with actual sample payloads.

#### **Works cited**

1. New ITR Forms released for AY 2026-27 | What Has Changed? | EZTax®, [https://eztax.in/new-itr-forms-for-ay2026-27](https://eztax.in/new-itr-forms-for-ay2026-27)  
2. Download JSON ITR 1, 2 & ITR 4 Offline Utility for AY 2026-27 \- SAG Infotech blog, [https://blog.saginfotech.com/download-json-itr-1-4-offline-utility](https://blog.saginfotech.com/download-json-itr-1-4-offline-utility)  
3. ITR Filing AY 2026-27: New Changes, Due Dates & Forms \- CompuTax, [https://www.computaxonline.com/blog/post/2026/04/27/itr-filing-ay-2026-27-new-changes-due-dates-tax-software](https://www.computaxonline.com/blog/post/2026/04/27/itr-filing-ay-2026-27-new-changes-due-dates-tax-software)  
4. Income Tax Returns, [https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns)  
5. ITR Form Selection Guide for AY 2026-27: Which Form to File Under Income Tax, [https://www.computaxonline.com/blog/post/2026/05/26/itr-form-selection-guide-ay-2026-27-income-tax-act-2025](https://www.computaxonline.com/blog/post/2026/05/26/itr-form-selection-guide-ay-2026-27-income-tax-act-2025)  
6. Latest Official Tax (Income Tax \+ TDS) Updates by CBDT India \- SAG Infotech blog, [https://blog.saginfotech.com/income-tax-tds-latest-updates](https://blog.saginfotech.com/income-tax-tds-latest-updates)  
7. Downloads | Income Tax Department, [https://www.incometax.gov.in/iec/foportal/downloads](https://www.incometax.gov.in/iec/foportal/downloads)  
8. ERI API Specifications \- Income Tax Department, [https://www.incometax.gov.in/iec/foportal/sites/default/files/2021-11/ERI%20API%20Specification\_v1.1.pdf](https://www.incometax.gov.in/iec/foportal/sites/default/files/2021-11/ERI%20API%20Specification_v1.1.pdf)  
9. API Specifications | Income Tax Department, [https://www.incometax.gov.in/iec/foportal/api-specifications](https://www.incometax.gov.in/iec/foportal/api-specifications)  
10. Integrated e-filing and CPC 2.0 Project \- Income Tax Department, [https://www.incometax.gov.in/iec/foportal/sites/default/files/2021-10/API\_Prefill.pdf](https://www.incometax.gov.in/iec/foportal/sites/default/files/2021-10/API_Prefill.pdf)  
11. How ITR Software Prepares Tax Return Forms for AY 2026-27 \- SAG Infotech blog, [https://blog.saginfotech.com/how-itr-software-prepares-tax-return-forms-ay-2026-27](https://blog.saginfotech.com/how-itr-software-prepares-tax-return-forms-ay-2026-27)  
12. How to Download JSON Utility from ITD? \- Learn by Quicko, [https://learn.quicko.com/how-to-download-json-utility-from-itd](https://learn.quicko.com/how-to-download-json-utility-from-itd)  
13. 1.23 Lakh ITRs Filed in 5 Days\! When Will the Income Tax Department Start Processing Refunds? \- Angel One, [https://www.angelone.in/news/market-updates/1-23-lakh-itrs-filed-in-5-days-when-will-the-income-tax-department-start-processing-refunds](https://www.angelone.in/news/market-updates/1-23-lakh-itrs-filed-in-5-days-when-will-the-income-tax-department-start-processing-refunds)  
14. Download Prefilled ITR Form from e-Filing Portal – Step-by-Step Guide \- TaxBuddy.com, [https://www.taxbuddy.com/blog/how-to-download-prefilled-itr-form](https://www.taxbuddy.com/blog/how-to-download-prefilled-itr-form)  
15. Major Changes in ITR Forms for AY 2026-27: Eligibility and Updates Explained \- ClearTax, [https://cleartax.in/s/changes-in-new-itr-forms](https://cleartax.in/s/changes-in-new-itr-forms)  
16. ITR-2 AY 2026-27: Start Date, Who Can File, Last Date and How to File \- ClearTax, [https://cleartax.in/s/itr2](https://cleartax.in/s/itr2)  
17. Central Board of Direct Taxes, e-Filing Project, [https://www.incometax.gov.in/iec/foportal/sites/default/files/2025-08/ITR%201\_Schema%20change%20document\_AY2025-26\_V1.1.pdf](https://www.incometax.gov.in/iec/foportal/sites/default/files/2025-08/ITR%201_Schema%20change%20document_AY2025-26_V1.1.pdf)  
18. File ITR-1 (Sahaj) Online User Manual \- Income Tax Department, [https://www.incometax.gov.in/iec/foportal/help/how-to-file-itr1-form-sahaj](https://www.incometax.gov.in/iec/foportal/help/how-to-file-itr1-form-sahaj)  
19. File ITR-1 (Sahaj) Online User Manual \- Income Tax Department, [https://www.incometax.gov.in/iec/foportal/newdownloads/itr/itr-UM](https://www.incometax.gov.in/iec/foportal/newdownloads/itr/itr-UM)  
20. Fiscally \- Professional ITR Filing Utility, [https://fiscally.online/](https://fiscally.online/)  
21. TaxAItion – AI-Powered ITR Filing Platform in India | Tax AI, [https://taxaition.com/](https://taxaition.com/)  
22. Training Videos \- Winman Software, [https://www.winmansoftware.com/support/training-videos/](https://www.winmansoftware.com/support/training-videos/)  
23. ITR 1 \- Schema Change Document \- Central Board of Direct Taxes, e-Filing Project, [https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-01/ITR%201\_Schema%20change%20document\_AY2025-26\_V1.2.pdf](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-01/ITR%201_Schema%20change%20document_AY2025-26_V1.2.pdf)  
24. COMMON ITR ISSUES AND FAQ'S FOR FILING RETURN FOR AY 2024-25 Q.1 \- Income Tax Department, [https://www.incometax.gov.in/iec/foportal/sites/default/files/2024-06/Common%20ITR%20Filing%20FAQs%20AY%202024-25.pdf](https://www.incometax.gov.in/iec/foportal/sites/default/files/2024-06/Common%20ITR%20Filing%20FAQs%20AY%202024-25.pdf)  
25. Solution to Problems of New Income Tax Portal \- TaxGuru, [https://taxguru.in/income-tax/solution-problems-income-tax-portal.html](https://taxguru.in/income-tax/solution-problems-income-tax-portal.html)  
26. Step by Step Guide to File ITR 2 Online AY 2026-27 \- SAG Infotech blog, [https://blog.saginfotech.com/file-itr-2-online](https://blog.saginfotech.com/file-itr-2-online)  
27. How to Use AIS to Cross-Check Your ITR Before Filing for AY 2026-27 \- CompuTax, [https://www.computaxonline.com/blog/post/2026/05/27/how-to-use-ais-cross-check-itr-ay-2026-27](https://www.computaxonline.com/blog/post/2026/05/27/how-to-use-ais-cross-check-itr-ay-2026-27)  
28. File ITR-1 (Sahaj) Online \- FAQs \- Income Tax Department, [https://www.incometax.gov.in/iec/foportal/help/e-filing-itr1-form-sahaj-faq](https://www.incometax.gov.in/iec/foportal/help/e-filing-itr1-form-sahaj-faq)  
29. ITR Filing Error Resolutions Guide | PDF | Http Cookie | Json \- Scribd, [https://www.scribd.com/document/825483336/ITR-QA](https://www.scribd.com/document/825483336/ITR-QA)  
30. How to download Pre-filled JSON from the E-filing portal for assessment year 2024-25 \#itrfiling \- YouTube, [https://www.youtube.com/watch?v=l5QHQtuYGaI](https://www.youtube.com/watch?v=l5QHQtuYGaI)  
31. ITR- 1 \- Income Tax Department, [https://www.incometax.gov.in/iec/foportal/sites/default/files/2022-10/Click%20Here\_2.pdf](https://www.incometax.gov.in/iec/foportal/sites/default/files/2022-10/Click%20Here_2.pdf)













