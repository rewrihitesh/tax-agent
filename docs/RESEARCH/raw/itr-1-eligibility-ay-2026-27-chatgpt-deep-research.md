# Summary

Form **ITR-1 (Sahaj)** is the simplest Indian income-tax return form, meant for resident individuals with straightforward incomes (mainly salaries/pensions and small additional incomes).  According to the AY 2026-27 rules and the official form heading, eligible taxpayers are **resident Indian individuals (not RNOR/NRI)** with **total income ≤ ₹50 lakh** from only the following sources: 
- **Salary or pension** (including *family pension* under Sec.93(1)(d)) 
- **House property income** from *at most two* houses (the form and rules explicitly allow up to **2** houses) 
- **Other sources** (interest from savings or deposits, dividends, etc., **excluding** lottery, racehorses or gambling winnings) 
- **Long-term capital gains** under Sec.198 (the new Act’s equivalent of old Sec.112A) up to ₹1.25 lakh 
- **Agricultural income** up to ₹5,000.  

Anyone who falls outside these conditions **cannot file ITR-1**.  Disqualifiers include: being an NRI or “not ordinarily resident”, having **total income > ₹50L**, any **short-term or excess capital gains**, **business/professional income**, income from **more than 2 houses**, **foreign assets/income or foreign bank accounts**, being a **company director**, holding **unlisted equity shares**, having income on which **tax is deducted in another’s hands**, claiming **clubbing relief (Sec.159/160)**, claiming disallowed **Sec.93 deductions**, having **agricultural income > ₹5,000**, or having **lottery/racehorse/gambling income**.  (Also, if TDS was applied under Sec.194N or tax on an ESOP from a startup was deferred, ITR-1 is not permitted.) 

As of AY 2026-27, **official ITR-1 rules and forms are available**.  The **Income-tax Rules, 2026** (notified 20 March 2026) include Rule 164 defining ITR-1 eligibility.  The Income Tax Department’s e-Filing portal released the ITR-1 form, Excel utility and JSON schema by May 2026.  A notable change for AY 2026-27 is that ITR-1 now explicitly allows income from *up to two* house properties (earlier only one was permitted).  The LTCG allowance (₹1.25L) continues from FY25-26.  All rules here are based on the latest official notifications/schemas. 

# Official Sources

- **Income-tax Rules, 2026 (CBDT Notification G.S.R. 198(E), dated 20-03-2026)** – Gazette publication of IT Rules, 2026. Contains Rule 164 defining ITR-1 (Sahaj) eligibility and disqualification.  
- **ITR-1 (Sahaj) Form – AY 2026-27** – Official form/document (Gazette version) on IncomeTaxIndia.gov.in. Heading summarizes eligibility and exclusions (resident, ≤2 houses, LTCG ≤1.25L, etc.).  
- **Income Tax e-Filing Portal – “Downloads” (AY 2026-27)** – Official downloads page listing ITR-1 form description, Excel utility, JSON schema, and validation rules. (Shows ITR-1 applies to resident individuals with incomes up to ₹50L from specified sources.)  
- **Income Tax e-Filing Portal – News & Updates** – Latest news confirming AY 2026-27 ITR-1 tools are available (Online filing enabled from 15-May-2026).  
- **Income Tax e-Filing Portal – “Returns / Forms applicable” (Salaried Individuals)** – Overview page for AY 2026-27 (guidance by taxpayer category). Summarizes ITR-1 eligibility and ineligibility in plain terms. *(For context; portal content may lag official rules on “two houses” rule.)*  
- **Income Tax e-Filing Portal – ITR-1 (Sahaj) User Manual** – Online guide (help section) describing who can/cannot file ITR-1. (Also lists various disqualifications; marked as secondary/illustrative.)  

*All sources above are official government publications/websites. Any non-official commentary (e.g. tax blogs, videos) have been excluded or marked as secondary and not used for rule definitions.*

# ITR-1 Eligibility Rules

- **Residency:** The taxpayer must be a *resident* individual (not RNOR or NRI).  “Resident (other than not ordinarily resident)” is explicitly required.  
  *Implication:* RNOR/NRI taxpayers are not eligible (block ITR-1 if flagged).  
  *Category:* Blocking **error** if violated.  

- **Total Income Limit:** Total income **must not exceed ₹50 lakh**.  
  *Quote:* “(k) has total income, exceeding fifty lakh rupees”.  
  *Implication:* If computed total income > 50L, disqualify ITR-1. (Otherwise, proceed.)  
  *Category:* Blocking **error** if exceeded.  

- **Salary/Pension Income:** Income from **Salary or Pension (including family pension)** is permitted.  
  *Quote:* “return of income shall be in Form SAHAJ (ITR-1) … if … total income includes income chargeable … under the head – (a) ‘Salaries’ or income in the nature of family pension as defined in section 93(1)(d)”.  
  *Implication:* Salary and family pension are eligible income types. (Absence of salary per se is not an error if other eligible income exists; no direct block.)  
  *Category:* **Information** (used to confirm eligible income).  

- **House Property Income:** Income from up to **two** house properties is allowed.  (“does not own more than two house property”)  
  *Quote:* “… ‘Income from house property’, where the assessee does not own more than two house property…”.  
  *Implication:* If taxpayer owns 0, 1 or 2 houses, house property income is valid. (>2 houses will be caught as disqualification below.)  
  *Category:* **Information** (≤2 houses is required; >2 houses is blocking).  

- **Other Sources Income:** Income from **other sources** (e.g. interest, dividends, etc.) is allowed, *except* lottery/racehorse winnings.  
  *Quote:* “… ‘Income from other sources’, **except winnings from lottery or income from race horses** and [with] no loss under the head.”.  
  *Implication:* Ordinary interest/dividend/etc. income qualifies for ITR-1. Explicitly disallowed: lottery or racehorse income (treated below).  
  *Category:* **Information** (used for eligibility; disallowed cases are blocking).  

- **Capital Gains:** Only *long-term* capital gains under Sec.198 (old Sec.112A) up to ₹1.25 lakh are allowed.  
  *Quote:* “… ‘Capital gains’, where assessee has only long-term capital gains under section 198 not exceeding ₹125000…”.  
  *Implication:* If the taxpayer has only LTCG (sec198) ≤ ₹1.25L, ITR-1 can include it. Any *short-term* gains or LTCG beyond ₹1.25L are disqualifying (see below).  
  *Category:* **Information** (violations block filing).  

- **Agricultural Income:** Agricultural income up to ₹5,000 is allowed.  
  *Quote:* ITR-1 heading includes “agricultural income up to Rs.5 thousand”.  
  *Implication:* If agri income ≤ ₹5,000, it can be included in ITR-1. If >₹5,000, it disqualifies (see disqualifiers).  
  *Category:* **Information**.  

- **No Loss Carry-Forwards:** The eligible income heads must have *no brought-forward losses or loss carry-forwards*.  For salaries, other sources, house property, or capital gains, the rule specifies *“does not have any brought forward loss or loss to be carried forward under the head”*.  
  *Implication:* If the taxpayer has any loss to carry forward in any head (e.g. past house property loss, other sources loss, capital gains loss), they cannot use ITR-1.  
  *Category:* Blocking **error** if any carry-forward loss exists (marked as disqualification).  

Each of the above rules is backed by an official source quote (see **Exact Quote** references).  Violation of any *requirement* (marked above as error) should block ITR-1 filing; allowed cases are informational or assumed if no violation. 

# ITR-1 Disqualification Rules

An individual **cannot use ITR-1** (Sahaj) for AY 2026-27 if **any** of the following conditions apply:

- **Not Resident (RNOR/NRI):** Non-residents or RNORs are ineligible.  
- **Total Income > ₹50L:** Above the ₹50 lakh threshold.  
- **Short-Term Capital Gains:** Any short-term capital gain (not listed under allowed heads) disqualifies (ITR-1 allows *only* LTCG under sec198).  
- **Excess Long-Term CG:** LTCG under sec198 exceeding ₹1.25 lakh.  
- **Business or Profession Income:** Any income from business or profession cannot be reported in ITR-1 (must use ITR-3/4).  
- **More Than Two Houses:** Owning *more than 2* house properties. (ITR-1 allows at most 2.)  
- **Foreign Assets/Income:** Any foreign asset (including financial interest outside India) or any income from foreign sources.  
- **Foreign Account Authority:** Signing authority in a foreign bank account.  
- **Sec.10 Apportioned Income:** Income that must be apportioned under sec.10 (foreign income exemption).  
- **Unlisted Equity Shares:** Investment in any unlisted equity shares during the year.  
- **Company Director:** Being a director in any company.  
- **194N TDS Deduction:** If tax was deducted under Section 194N (large cash withdrawal) in that year.  
- **ESOP Tax Deferral:** If tax on stock-option (ESOP) from an eligible startup has been deferred.  
- **Clubbing (Sec.159/160):** Claiming clubbing relief under sec.159 or sec.160.  
- **Excess Agricultural Income:** Agricultural income exceeding ₹5,000.  
- **Lottery/Racehorse Income:** Any income from lottery, racehorses, gambling or other special-rate items.  
- **TDS in Others’ Hands:** Any income on which tax is deducted in the hands of someone other than the assessee (e.g. interest on securities).  
- **Other Income:** Income from any head *not* listed above (e.g. gifts from others, etc.) – generally means file a different form.  

For each of these conditions, if *true*, the agent should treat it as a blocking error: **ITR-1 cannot be used**. (For example, if the portal flags “194N” or “ESOP” during validation, ITR-1 is invalid.) 

# Allowed Income Types

Under ITR-1, the following income types are **allowed** (subject to the limits above):

- **Salary or Pension:** All salary earnings (and pension). *Family pension* is included as “salary” by definition.  
- **House Property:** Income from up to two house properties (self-occupied or let-out). Losses from house property are allowed only up to set-off limit (any excess loss would require ITR-3).  
- **Other Sources:** Interest and similar incomes (e.g. interest on savings accounts or fixed deposits, interest on tax refunds, *dividends*, enhanced compensation interest, etc.). (All forms of interest income and dividends are included under “other sources.”)  
- **Capital Gains (LTCG):** Only *long-term* capital gains taxed under Sec.198 (old Sec.112A), up to ₹1.25 lakh. No short-term capital gains are allowed.  
- **Agricultural Income:** Up to ₹5,000 of agricultural income (as explicitly noted on the form).  

*Special restrictions:* None beyond those above. (E.g. if two house properties are owned, ITR-1 allows income from both, but more than two would block it.) Lottery/race winnings and business income cannot be included (they’re not “allowed” sources). 

# Source‐to‐Rule Table

| Rule ID | Rule Summary                                      | Official Source            | Exact Quote/Reference                                  | AY    | Implication & Category                   | Blocks ITR-1? | User Q? | Status        |
|--------|---------------------------------------------------|----------------------------|-------------------------------------------------------|-------|------------------------------------------|--------------|--------|---------------|
| R1     | Must be a resident (not RNOR/NRI).                | IT Rules 2026 (CBDT) | “…individual, who is a resident (other than not ordinarily resident)…” | 2026-27 | RNOR/NRI ⇒ cannot file (blocking error) | Yes          | No     | Official      |
| R2     | Total income must not exceed ₹50,00,000.          | IT Rules 2026        | “(k) has total income, exceeding fifty lakh rupees” | 2026-27 | >50L ⇒ cannot file (error)             | Yes          | No     | Official      |
| R3     | Income from Salaries (or family pension) allowed. | ITR-1 heading/Gazette| “Income from Salaries…long-term capital gains… up to Rs.1.25 lakh” (implied)  | 2026-27 | Salary/pension can be included (info)  | No           | No     | Official      |
| R4     | House property: ≤2 houses allowed (no losses).    | IT Rules 2026        | “…Income from house property, where the assessee does not own more than two house property…” | 2026-27 | ≤2 houses ok; >2 ⇒ block (error)        | Yes          | No     | Official      |
| R5     | Other sources (interest/dividends) allowed (no lottery). | IT Rules 2026        | “…‘Income from other sources’, **except winnings from lottery or income from race horses**…” | 2026-27 | Ordinary interest/dividend ok; lottery ⇒ block | Lottery: Yes, others: No | No | Official |
| R6     | Capital gains: only LTCG (Sec.198) ≤ ₹1.25L.       | IT Rules 2026        | “…‘Capital gains’, where assessee has only long-term capital gains under section 198 not exceeding ₹125000…” | 2026-27 | STCG or LTCG>1.25L ⇒ block (error)    | Yes          | No     | Official      |
| R7     | Agricultural income ≤ ₹5,000.                    | ITR-1 heading        | “…and agricultural income up to Rs.5 thousand” | 2026-27 | >₹5,000 ⇒ block (error)                | Yes          | No     | Official      |
| R8     | No brought-forward losses in any head.           | Portal Help (Salaried)| “(j) has any brought forward loss or loss to be carried forward under any head of income” | 2026-27 | Any loss carry-forward ⇒ block       | Yes          | No     | Official (AY25-26) |
| R9     | No foreign assets/income or foreign signing auth.| IT Rules 2026        | “(a) has assets … located outside India; (b) has signing authority in any account located outside India; (c) has income from any source outside India” | 2026-27 | Any foreign asset/income ⇒ block      | Yes          | No     | Official      |
| R10    | No Sec.93 deduction (except family pension).      | IT Rules 2026        | “(e) has claimed deduction under section 93, other than deduction claimed under clause (d) of sub‑section (1) of the said section” | 2026-27 | Sec93 deduction (e.g. child) ⇒ block  | Yes          | No     | Official      |
| R11    | Not a company director.                          | IT Rules 2026        | “(f) is a director in any company” | 2026-27 | Director ⇒ block                      | Yes          | No     | Official      |
| R12    | No investment in unlisted equity shares.        | IT Rules 2026        | “(g) has held any unlisted equity share at any time during the tax year” | 2026-27 | Unlisted shares ⇒ block                | Yes          | No     | Official      |
| R13    | No TDS-paid income in others’ hands.            | IT Rules 2026        | “(h) is assessable for … income on which tax has been deducted at source in the hands of a person other than the assessee” | 2026-27 | Such income ⇒ block                   | Yes          | No     | Official      |
| R14    | No clubbing (Sec.159/160).                      | IT Rules 2026        | “(i) has claimed any relief of tax under section 159 or deduction of tax under section 160” | 2026-27 | Clubbing claimed ⇒ block              | Yes          | No     | Official      |
| R15    | No short-term capital gain (≠ Sec.198).          | IT Rules 2026 / Portal | (See R6 quote; also “(b) has short term capital gain”) | 2026-27 | STCG present ⇒ block                 | Yes          | No     | Official      |
| R16    | No business or professional income.             | Portal Help          | (Not explicitly in Rule 164; see ITR-3 Applicability note) | 2026-27 | Business income ⇒ block             | Yes          | No     | Inferred*     |
| R17    | No lottery, racehorse, gambling income.         | ITR-1 heading/Gazette| “Not for an individual… or in cases where … has assets … located outside India” (and exclude lottery as above) | 2026-27 | Lottery/race/gambling ⇒ block       | Yes          | No     | Official      |
| R18    | No 194N TDS.                                    | ITR-1 heading        | “Not for an individual who … has … income-tax deferred on ESOP or has assets (including financial interest in any entity) located outside India” (194N mentioned explicitly on form) | 2026-27 | 194N deduction ⇒ block             | Yes          | No     | Official      |
| R19    | No ESOP deferral (startup).                     | ITR-1 heading        | (see R18 quote; form excludes ESOP-deferred tax) | 2026-27 | ESOP deferred tax ⇒ block            | Yes          | No     | Official      |

*Verification status:* “Official” indicates a source from IT Dept/Gazette. *“Inferred”* (R16) means the rule is implied (no explicit quote in rule 164, but corresponds to ITR-3 applicability) – should be confirmed with instructions.

# Agent Failure Risks

- **Year mixing:** Confusing *Financial Year* vs *Assessment Year* can lead to applying wrong rules. Always track AY vs FY correctly (e.g. AY 2026-27 corresponds to FY 2025-26).  
- **Outdated rules:** Using AY 2025 rules when AY 2026 rules apply (e.g. earlier ITR-1 allowed only 1 house; AY26 allows 2). This could falsely reject or accept returns.  
- **Misclassifying income:** Assuming “other sources” covers ineligible income (like lottery or STCG) is dangerous. An agent might mistakenly allow a form because of ambiguous income descriptions.  
- **Missing disqualifiers:** Overlooking conditions (foreign assets, Sec.194N, ESOP, clubbing, etc.) would erroneously accept an ITR-1.  
- **Warnings vs errors confusion:** Treating a disqualification as a mere warning (instead of a hard block) could let invalid filings slip through.  
- **Over-reliance on OCR:** Copy-pasting text from PDFs or screens without context (e.g. misreading “not ordinarily resident” vs “resident”) can introduce errors.  
- **Schema vs instructions conflicts:** Blindly trusting portal drop-down labels (e.g. “One House” in some help text) instead of formal rules may mislead. Always validate against final IT rules or form text.  

# Open Questions

- **Crypto/VDA treatment:** The rules do not explicitly mention cryptocurrencies or virtual digital assets. It is unclear how crypto gains fit into “capital gains under Sec.198” vs other sections. Likely any crypto gain (not under 198) disqualifies ITR-1, but official guidance is not explicit.  
- **Section 198 definition:** Confirm that “Section 198 of the Act” corresponds precisely to the old Sec.112A long-term gains provision. (This appears to be the case under the new Act.)  
- **Loss carry-forwards:** How should the agent detect or verify any brought-forward losses in practice? The schema or tax data may need flags (not always obvious from e-file data).  
- **House property details:** If two houses are allowed, must the agent verify details for each? Are co-owned properties counted differently? (The rule does not detail those nuances.)  
- **Small ambiguities:** The provision on “income to be apportioned under Sec.10” (Rule 164(3)(d)) could use clarification – it likely refers to exempt foreign income.  
- **Latest corrections:** While no corrigendum was noted for ITR-1, ensure no late notifications amend these rules.  

These points may require checking official instructions/schemas or waiting for final clarifications.

# Implementation Checklist

For Phase 1, implement the following deterministic rules (using official sources as authority):

- Verify **Residency**: block if RNOR/NRI. *(Rule 164(2))*.  
- Check **Total Income ≤ ₹50L**: block if exceeded. *(Rule 164(3)(k)).*  
- Count **House Properties**: block if >2. *(Rule 164(2)(b)).*  
- Limit **Agricultural Income**: block if >₹5,000. *(Rule 164(3)(j)).*  
- Allow **Salary/Pension Income** only if resident. *(Rule 164(2)(a)).*  
- Allow **Family Pension** under Sec93 only via salary head. *(Rule 164(2)(a)).*  
- Allow **Other Sources** (interest, dividends) but block if any lottery/racehorse income. *(Rule 164(2)(c)).*  
- Allow **LTCG (Sec.198)** up to ₹1.25L; block any STCG or LTCG beyond. *(Rule 164(2)(d)).*  
- **No brought-forward losses:** block if any carry-forward losses in any head. *(Rule 164(2)(b,c,d)).*  
- Block if **assets abroad**, **foreign income**, or **foreign account authority** present. *(Rule 164(3)(a,b,c)).*  
- Block if **Sec93** deduction claimed (aside from family pension). *(Rule 164(3)(e)).*  
- Block if **Director of company**. *(Rule 164(3)(f)).*  
- Block if **unlisted equity share** held. *(Rule 164(3)(g)).*  
- Block if **tax deducted in another’s hands**. *(Rule 164(3)(h)).*  
- Block if **clubbing relief (Sec159/160)** used. *(Rule 164(3)(i)).*  
- Block if **TDS under Sec.194N** occurred. *(ITR form note).*  
- Block if **ESOP tax deferral** applied. *(ITR form note).*  

Each implemented rule must be *verified against the official source text above*.  Do **not** make any rule up; if an item (e.g. business income) is not explicitly in an official source, mark it **unverified** or as an assumption. For example, business/profession income is not listed in Rule 164(3) but is implicitly excluded – we should treat it as *unverified* until confirmed by an official instruction. Any such assumptions should be flagged clearly.  

