# ITR-1 Eligibility Deep Research Prompt - AY 2026-27

Date prepared: 2026-06-21

Purpose: Generate raw research for ITR-1 Sahaj eligibility and disqualification rules. The output should be saved under `docs/RESEARCH/raw/` and must be verified against official sources before implementation.

```text
I am building an AI-assisted Indian Income Tax Filing Agent. The system must be deterministic, auditable, and source-backed. AI research is only for discovery; every rule must be verified against official sources before implementation.

Research ITR-1 Sahaj eligibility and disqualification rules for Indian resident individuals for Assessment Year 2026-27 (Financial Year 2025-26).

Use research as of 2026-06-21.

First determine whether official AY 2026-27 ITR-1 instructions, schema, utility, or notifications are available and final. If they are not available or not final, clearly say so. Do not fill gaps using older Assessment Years unless those older sources are clearly marked as previous-year reference and not final AY 2026-27 authority.

Scope for Phase 1 only:
- Resident individuals only
- Salaried employees
- Basic investors
- ITR-1 only
- No direct filing automation
- Human-reviewed filing package only
- PAN, Aadhaar, bank, contact, and filing portal workflow fields are out of scope unless they affect ITR-1 eligibility

Important instructions:
- Use official sources first and prioritize the latest applicable official instruction.
- If sources conflict, mention the conflict and identify the most authoritative/latest source.
- Do not invent rules.
- If a rule is not confirmed by an official source, mark it as unverified.
- Distinguish clearly between blocking errors, warnings, assumptions, recommendations, information, and user questions.
- Include exact or near-exact official wording wherever possible.
- Keep Financial Year and Assessment Year separate.

Produce a detailed Markdown report with the following sections:

1. Summary
   - What ITR-1 is used for
   - Who can generally use it
   - Who cannot use it
   - Whether AY 2026-27 official ITR-1 instructions are available/final
   - Important AY 2026-27 changes, if any

2. Official Sources
   - List every official source used
   - Prefer Income Tax Department, e-filing portal, CBDT notifications, ITR instructions, schema documents, and official utilities
   - Include URLs
   - Include date accessed
   - Mark non-official sources separately as secondary only
   - Mark previous-year sources separately if AY 2026-27 official sources are unavailable

3. ITR-1 Eligibility Rules
   For each rule, include:
   - Rule
   - Exact official wording or close quote
   - Official source URL/document
   - Assessment Year applicability
   - Implementation implication
   - Validation category: error, warning, missing_information, assumption, recommendation, information, unsupported, or user question

4. ITR-1 Disqualification Rules
   Cover at least:
   - Residential status restrictions
   - Total income limit
   - Capital gains
   - Business or professional income
   - More than one house property
   - Foreign assets
   - Foreign income
   - Agricultural income limit
   - Directorship in a company
   - Investment in unlisted equity shares
   - Crypto/virtual digital asset income, if applicable
   - Lottery, race horse, gambling, or special-rate income
   - Clubbing of income edge cases, if relevant
   - Any other condition where ITR-1 cannot be used

5. Allowed Income Types
   - Salary or pension
   - One house property
   - Other sources
   - Family pension, if applicable
   - Agricultural income up to allowed limit, if applicable
   - Interest income
   - Any special restrictions

6. Source-To-Rule Table
   Create a table with:
   - Rule ID
   - Rule summary
   - Official source
   - Exact quote/reference
   - Assessment Year applicability
   - Implementation implication
   - Blocks ITR-1? yes/no
   - Needs user question? yes/no
   - Verification status: official / previous-year reference / secondary / unverified

7. Agent Failure Risks
   Identify mistakes an AI tax agent could make while applying ITR-1 eligibility rules, especially:
   - Mixing Financial Year and Assessment Year
   - Using outdated rules
   - Treating unclear income as eligible
   - Missing disqualification conditions
   - Confusing warnings with blocking errors
   - Over-relying on extracted document text

8. Open Questions
   List anything ambiguous, hard to verify, or requiring official schema/instruction review.

9. Implementation Checklist
   Provide a checklist of deterministic rules we should implement later.
   Do not write code.
   Do not invent rules without sources.
   If something is not confirmed by an official source, clearly mark it as unverified.
```