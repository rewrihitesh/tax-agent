# Review 0001 - Phase 1 ITR-1 Groundwork

Date: 2026-06-21

Reviewer role: Strict senior reviewer (pre-implementation)

Commit under review: `58d454b` - "chore: document phase 1 ITR-1 groundwork"

Verdict: **APPROVE WITH FIXES**

## Scope Of Review

This is a pre-implementation review of documentation only, not production code. It evaluates whether the commit is a safe foundation for the first deterministic implementation slice: an AY 2026-27 ITR-1 eligibility evaluator.

Reviewed all 26 changed files plus the working tree, git history, and the raw -> reconciled -> verified -> decision -> fixture chain.

Review standards applied: evidence-based; raw AI research not treated as authoritative unless reconciled into verified records; no inference of missing tax rules; contradictions surfaced rather than resolved silently; AY/FY handling, AI-as-source-of-truth, fixture gaps, and privacy treated as serious.

## Summary

The direction, scope discipline, and conflict-resolution are sound and safe. The section 112A vs 198, G.S.R. 226(E) vs 198(E), and VDA-routing resolutions are handled well. Several contract-defining inconsistencies and one auditability gap must be fixed before the evaluator is coded. No issue rises to BLOCKER: there is no place where AI is made the source of truth, and the guardrails against that are strong and repeated.

---

## Findings (ordered by severity)

## HIGH

### H1 - Evaluator output enum defined four different ways across implementation-input docs

- Severity: HIGH
- Files:
  - `docs/ARCHITECTURE/phase-1-implementation-readiness.md` (line 73): `allow_itr1, block_itr1, route_out_of_phase1, needs_more_information`
  - `tests/fixtures/ay_2026_27/itr1-eligibility-fixtures.md` (line 19): same four
  - `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md` (lines 22-23): `ask_user`, `review_warning` (no `needs_more_information`)
  - `docs/ARCHITECTURE/phase-1-canonical-taxpayer-data-model.md` (line 138): `eligible, blocked, needs_info`
- What is wrong: The "needs input" outcome is named `needs_more_information`, `ask_user`, `needs_info`, and (in the taxonomy) `missing_information`. "Allow" is `allow_itr1` vs `eligible`; "block" is `block_itr1` vs `blocked`. All four docs are listed as inputs to the first slice.
- Why it matters: The single deliverable of the first slice is a deterministic evaluator that emits one of these outcomes. An implementer reading the canonical model builds `eligible/blocked/needs_info`; one reading the fixtures builds `allow_itr1/.../needs_more_information`. The fixtures then will not match the model. This is the "errors/warnings/recommendations confused" risk.
- Exact fix: Declare one canonical outcome enum (recommend the readiness/fixtures set: `allow_itr1`, `block_itr1`, `route_out_of_phase1`, `needs_more_information`) in a single authoritative place, then update the decision table (`ask_user` -> `needs_more_information`) and canonical model `itr1_status`/`case_status` to use it verbatim. Keep `review_warning` as a separate warning channel, not an eligibility outcome.

### H2 - Unsupported Assessment Year modeled three incompatible ways; a fixture contradicts ADR-0002

- Severity: HIGH
- Files:
  - `tests/fixtures/ay_2026_27/itr1-eligibility-fixtures.md` (line 209, FX-ITR1-012): expects `block_itr1`
  - `docs/DECISIONS/0002-support-ay-2026-27-first.md` ("Unsupported AY Behavior"): requires the system to stop before eligibility and emit detected AY / supported AY / reason / action
  - `docs/ARCHITECTURE/validation-taxonomy-and-package-readiness.md` ("Initial Eligibility Errors" and "Package Blocked Gate"): lists unsupported AY as a blocking eligibility error and as `blocked`/`route_out_of_phase1`
- What is wrong: ADR-0002 treats unsupported AY as a pre-eligibility stop ("must not silently map unsupported years to AY 2026-27"), but the fixture encodes it as an ITR-1 eligibility result (`block_itr1`), conflating "not eligible for ITR-1" with "this tax year is unsupported." There is also no stable rule ID for it, yet `docs/ARCHITECTURE/phase-1-implementation-readiness.md` requires "every blocking reason with a stable rule ID."
- Why it matters: AY handling is the project's stated #1 risk. `block_itr1` implies "use a different ITR form," which is wrong; the correct behavior is "we don't support this year at all." A taxpayer on AY 2025-26 would be told their ITR-1 is invalid rather than that the tool doesn't cover their year.
- Exact fix: Make unsupported-AY a distinct outcome evaluated first (reuse `route_out_of_phase1` or add `unsupported_assessment_year`), give it a stable rule ID (e.g., `AY-UNSUPPORTED-001`), and update FX-ITR1-012's expected result to match ADR-0002. Align the taxonomy and decision table to the same outcome.

### H3 - Validation-category set inconsistent across the documents that define it

- Severity: HIGH
- Files:
  - `docs/ARCHITECTURE/validation-taxonomy-and-package-readiness.md` (line 27+): 7 categories incl. `missing_information` and `unsupported`
  - `docs/ARCHITECTURE/source-lineage-and-review-model.md` (line 186): 5 categories (no `missing_information`, no `unsupported`)
  - `docs/ARCHITECTURE/phase-1-canonical-taxpayer-data-model.md` (validations block): `errors/warnings/assumptions/recommendations/info`
  - `docs/RESEARCH/verified/README.md` and `docs/RESEARCH/raw/README.md`: "error, warning, assumption, recommendation, or information"
- What is wrong: The taxonomy (authoritative for the slice) has `missing_information` and `unsupported` as first-class categories; three other documents omit them. The canonical model has no `missing_information` bucket at all, even though `needs_more_information` is a required first-slice outcome.
- Why it matters: `missing_information` is blocking and central to the first slice (FX-ITR1-011). If the canonical model and review report have no place for it, the evaluator cannot represent its own most common non-terminal result, and "missing info" gets silently folded into `error` or `warning`.
- Exact fix: Pick the 7-category taxonomy as canonical, add `missing_information` (and `unsupported`) to the canonical model's `validations` block and to the source-lineage and README category lists, or explicitly state that the 5-category lists are a deliberate subset and why.

### H4 - Verified eligibility quotes rest on local extractions not in the repo (`data/` gitignored and empty)

- Severity: HIGH (auditability)
- Files:
  - `.gitignore` (lines 1-2): ignores `data/` and `itr/`
  - `docs/RESEARCH/sources/itr-1-ay-2026-27-official-source-inventory.md` (SRC-002 / SRC-007 / SRC-008): notification PDF, schema JSON, validation-rules PDF "downloaded and text extracted locally"
  - Verified evidence: `git ls-files data/` returns nothing; `data/` does not exist on disk
- What is wrong: Every "Official"/"Verified" quote in `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md` (the Rule 12 substitution, validation rule 117, the FAQ list, the ITR-2 Schedule VDA cross-check) traces to artifacts that are not committed and not reproducible. A reviewer cannot confirm the quoted text actually appears in the cited sources.
- Why it matters: The project's core principle is that research must be traceable to official documentation and auditable (`docs/PROJECT_SCOPE.md`). Right now the verification is an unverifiable assertion that an AI/tool extracted the text correctly - the same failure mode the project is built to prevent. Inferred to be a process gap, not proof the rules are wrong.
- Exact fix: Commit the evidence (extracted text snippets with page/section anchors, or a checksummed quote file under `docs/RESEARCH/sources/`), or add a per-quote citation (PDF page number / JSON path) sufficient for independent re-verification. At minimum record the SHA-256 of each downloaded artifact in the source inventory.

### H5 - The novel "two house properties" allowance is load-bearing but unverifiable here and diverges from the one-property norm

- Severity: HIGH
- Files: `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md` (line 207, ITR1-AY26-005; line 236, Rule 12 "one house property" -> "two house properties"; line 154, FAQ change note). Propagated to ELIG-005/BLOCK-006, FX-ITR1-002/003, and the canonical income model.
- What is wrong: ITR-1 has historically been limited to one house property; the two-property expansion is the single most material new rule in this slice, and it rests entirely on the un-committed notification/FAQ extraction from H4. This claim cannot be verified within this review and is a notable departure from prior norms.
- Why it matters: It is wired into eligibility, blocking logic, fixtures, and the data model (`house_properties: Up to two`). If the extraction is wrong, the most-touched rule in the slice is wrong in the permissive direction (lets in users who should be routed to ITR-2).
- Exact fix: Treat this as the priority claim for the H4 evidence commit - capture the exact Rule 12 amendment text with the gazette page reference and the official downloads-page ITR-1 description string. Until committed evidence exists, label ITR1-AY26-005 as "verified pending committed evidence."

## MEDIUM

### M1 - 1961-Act vs 2025-Act / "Tax Year 2026-27" transition was self-flagged as critical in raw research but dropped in reconciliation

- Severity: MEDIUM
- Files: `docs/RESEARCH/raw/itr-1-eligibility-ay-2026-27-gemini-deep-research.md` (line 322: "any return filed during the 2026 filing window for income earned in FY 2025-26 remains governed entirely by the old Income Tax Act, 1961"; Form 16 -> Form 130, Form 26AS -> Form 168 under the new Act). No occurrence of "Act, 2025" or "Tax Year" in any verified/decision/architecture doc.
- What is wrong: The reconciliation resolved the symptom (use section 112A, not 198) but never recorded the cause - two coexisting Acts/section-numbering schemes around 1 Apr 2026 - nor that AY 2026-27 ITR-1 is governed by the 1961 Act and must ignore renamed 2025-Act forms. This is a silent resolution of a raw-vs-verified divergence.
- Why it matters: This is the project's stated #1 risk (FY/AY/rule mixing) and it touches Phase 1's primary input (Form 16 vs the 2025-Act "Form 130"). It will resurface the moment a second AY is added.
- Exact fix: Add an explicit verified statement + guardrail: "AY 2026-27 returns are governed by the Income-tax Act, 1961; do not apply Income-tax Act, 2025 / 'Tax Year 2026-27' provisions or renamed forms." Note it as a deferred research item in the reconciliation's Verification Outcome.

### M2 - Rs. 50 lakh threshold base is acknowledged-but-unresolved, and no fixture exercises it

- Severity: MEDIUM
- Files: `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md` (line 205, ITR1-AY26-003 "Exact calculation treatment needs implementation care"; line 107, validation rule 117 quote). Raw reports disagree: Gemini defines it as GTI minus Chapter VI-A; rule 117 says "total income excluding LTCG C3(a)(iii)." No fixture tests > Rs. 50 lakh (BLOCK-002).
- What is wrong: The decision table/fixtures use "total income excluding section 112A LTCG" without stating whether Chapter VI-A deductions are applied first, and the most calculation-sensitive eligibility rule has zero fixtures.
- Why it matters: This rule mis-routes high earners if the base is wrong. Tolerable for the slice only if the evaluator consumes a pre-computed figure with a pinned definition.
- Exact fix: State the input contract explicitly (e.g., `total_income_excluding_112a_ltcg`, post-Chapter-VI-A) and add boundary fixtures at exactly Rs. 50,00,000 (allow) and Rs. 50,00,001 (block).

### M3 - Boundary fixtures missing at the exact statutory limits

- Severity: MEDIUM
- Files: `tests/fixtures/ay_2026_27/itr1-eligibility-fixtures.md` (FX-004 = 1.20 lakh; FX-005 = 1.30 lakh).
- What is wrong: ELIG-007 is "not more than Rs. 1.25 lakh" (<=, allow) and BLOCK-005 is "exceeds" (>, block), but no fixture pins the exact boundary Rs. 1,25,000, nor agricultural income exactly Rs. 5,000. For a deterministic evaluator the boundary case is the highest-value test.
- Why it matters: Off-by-one at the threshold is the most likely deterministic bug and the one the fixtures should lock down.
- Exact fix: Add fixtures at LTCG = Rs. 1,25,000 -> `allow_itr1` and agricultural income = Rs. 5,000 -> `allow_itr1` / Rs. 5,001 -> `block_itr1`.

### M4 - Minimum implementation fixture set does not exercise `route_out_of_phase1`

- Severity: MEDIUM
- Files: `tests/fixtures/ay_2026_27/itr1-eligibility-fixtures.md` ("Minimum Implementation Fixture Set" = FX-001, 003, 005, 011, 012).
- What is wrong: The evaluator must emit four outcomes, but the minimum set covers only `allow_itr1`, `block_itr1`, and `needs_more_information`. The VDA `route_out_of_phase1` case (FX-ITR1-009) is excluded, so the fourth outcome is untested in the first slice.
- Why it matters: VDA routing is a distinct outcome with distinct downstream meaning; leaving it out of the minimum gate means the slice can pass while that path is unimplemented.
- Exact fix: Add FX-ITR1-009 to the minimum implementation fixture set.

### M5 - A fixture expects a warning that maps to no defined warning ID/text

- Severity: MEDIUM
- Files: `tests/fixtures/ay_2026_27/itr1-eligibility-fixtures.md` (line 63, FX-002 expects warning "Review house-property details"). The decision table warnings WARN-001..003 are about confidence/conflict/override only; the two-house-property review note lives as prose in the taxonomy with no ID.
- What is wrong: The expected warning has no stable identifier in the taxonomy or decision table, so the fixture cannot be asserted deterministically.
- Exact fix: Add a `WARN-004` (two-house-property review) to the decision table and reference its ID in FX-002 instead of free text.

## LOW

### L1 - Some historically-standard ITR-1 disqualifiers from raw research were dropped without an explicit "excluded pending verification" note

- Severity: LOW
- Files: `docs/RESEARCH/raw/itr-1-eligibility-ay-2026-27-chatgpt-deep-research.md` (R13 "income on which tax has been deducted in the hands of a person other than the assessee"; R14 clubbing 159/160).
- What is wrong: These came only via the rejected Rule-164 framing and were correctly not adopted, but the reconciliation does not record that they were considered and intentionally deferred, so the verified list reads as exhaustive when it may not be. Inferred completeness risk, not a confirmed missing rule.
- Exact fix: Add a one-line "intentionally deferred pending official ITR-1 instructions" entry in the reconciliation for the TDS-in-another's-hands and clubbing cases.

### L2 - Confusing juxtaposition: retirement-benefit-account income blocks ITR-1, while "foreign retirement benefit reporting removed"

- Severity: LOW
- Files: `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md` (BLOCK-010 note); `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md` (ITR1-AY26-022).
- What is wrong: The two statements concern different things (section 89A relief income as an excluded income type vs. removal of a foreign-asset reporting field) but are placed together with no explanation.
- Exact fix: Add a clarifying clause distinguishing "income/relief under a retirement benefit account (blocks ITR-1)" from "removal of the foreign retirement-benefit reporting field."

### L3 - Canonical data model is far broader than the first slice

- Severity: LOW (residual)
- Files: `docs/ARCHITECTURE/phase-1-canonical-taxpayer-data-model.md` (regime_comparison, deductions, taxes_paid, etc.).
- What is wrong: Nothing incorrect, but an implementer told to "build the eligibility evaluator" could over-build. The boundary is well fenced by `docs/ARCHITECTURE/phase-1-implementation-readiness.md` and `docs/ARCHITECTURE/ai-agent-boundaries.md`.
- Exact fix: Add a one-line note in the readiness doc: "implement only the eligibility-relevant subset of the canonical model in slice 1."

### L4 - Real taxpayer PDF sits in the working tree (protected, but undocumented)

- Severity: LOW (privacy - currently mitigated)
- Files: `.gitignore` (line 2) ignores `itr/`; `itr/fy26-27/<redacted>/<redacted-tax-computation>.pdf` existed on disk.
- What is verified: `git ls-files` shows it is not tracked, `git log --all -- itr/` shows it was never committed, and no tracked file references the name. Privacy posture is currently sound.
- Residual risk: A real person's tax computation lives in the working tree relying solely on a single `.gitignore` line; any `git add -f`, a removed ignore rule, or a future tool that copies it would leak PII. There is no documented data-retention/handling policy, and the project's own rule is "Do not use real taxpayer data."
- Exact fix: Move real artifacts outside the repo root, and add a short data-handling note stating real taxpayer files must never live under the repo, even when gitignored.

---

## Answers To The Review Questions

1. Stopped at the implementation boundary? Yes. The stop line is consistent across ADR-0001, the readiness doc, ai-agent-boundaries, and the research checklist: first slice = AY 2026-27 ITR-1 eligibility evaluator only, no AI agent, no parsing, no tax calc, human-in-loop. Strongest part of the commit.
2. AY 2026-27 / FY 2025-26 consistent? Yes in all authoritative docs (no FY/AY swaps). But unsupported-AY semantics are contradictory (H2) and the 1961-vs-2025-Act transition is undocumented (M1).
3. ITR-1 eligibility backed by official sources, not raw AI? Mostly yes - the FAQ/heading/notification quotes are well-structured and raw reports are explicitly non-authoritative. Caveat: official artifacts are not committed/reproducible (H4) and the two-house claim is unverifiable here (H5).
4. Section 112A vs 198 resolved safely? Yes. 112A is used; 198 is quarantined to raw + reconciliation and never leaks into verified/decision docs.
5. Rule 164 / G.S.R. 198(E) handled safely? Yes. Correctly rejected and documented as an unverified raw-report claim; ADR-0002 uses G.S.R. 226(E). Consistent everywhere.
6. VDA/crypto appropriately route-out, not overclaimed? Yes - explicitly a cross-form derivation (ITR-2 has Schedule VDA/115BBH; ITR-1 does not), with repeated notes that the ITR-1 FAQ did not name VDA. Only gap: missing from the minimum fixture set (M4).
7. Validation taxonomy / package gates clear enough? Not yet - the category set and outcome enum are inconsistent across documents (H1, H3). The gate logic is sound; the vocabulary must be unified first.
8. Fixtures enough for the first evaluator? Almost. Fixture -> rule-ID references are valid, but: outcome vocabulary mismatch (H1), unsupported-AY contradiction (H2), no threshold/boundary cases (M2/M3), `route_out_of_phase1` missing from the minimum set (M4), and an unmapped warning (M5).
9. Any docs misleading/stale/overconfident/vague? "Verified"/"Official" is overconfident given H4 (no committed evidence). The dropped Act-transition (M1) makes the AY framing look more settled than it is. No broken internal references found; all cross-doc links resolve.
10. What must be fixed before code? H1 and H2 (they define the evaluator's output contract), H3 (so the evaluator can represent `missing_information`), and at least a committed-evidence plan for H4/H5. M1-M5 should follow closely.

---

## Verdict

**APPROVE WITH FIXES**

The direction, scope discipline, and conflict-resolution are sound and safe. Do not write the evaluator until the HIGH items are resolved, because H1-H3 define the evaluator's output contract and H2 contradicts a decision record on AY handling, and H4-H5 must at least have a committed-evidence plan so the load-bearing "two house properties" rule is auditable. These are documentation fixes, not a research redo. Once H1-H3 are unified and H4/H5 have committed evidence (or an explicit "pending evidence" label), the first deterministic AY 2026-27 ITR-1 eligibility slice is safe to implement.

## Related Documents

- `docs/PROJECT_SCOPE.md`
- `docs/DECISIONS/0001-start-with-phase-1-truth-layer.md`
- `docs/DECISIONS/0002-support-ay-2026-27-first.md`
- `docs/RESEARCH/itr-1-eligibility-ay-2026-27-reconciliation.md`
- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27.md`
- `docs/RESEARCH/verified/itr-1-eligibility-ay-2026-27-decision-table.md`
- `docs/ARCHITECTURE/validation-taxonomy-and-package-readiness.md`
- `docs/ARCHITECTURE/phase-1-implementation-readiness.md`
- `tests/fixtures/ay_2026_27/itr1-eligibility-fixtures.md`
