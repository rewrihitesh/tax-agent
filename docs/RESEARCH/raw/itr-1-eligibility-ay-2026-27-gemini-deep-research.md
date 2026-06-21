# **Technical Evaluation of ITR-1 Sahaj Eligibility and Disqualification Framework for Assessment Year 2026-27**

## **Summary**

The Income Tax Return Form 1, historically designated as "Sahaj," is the simplified reporting instrument designed to facilitate annual tax compliance for individual Indian residents with straightforward financial profiles1. Under the statutory framework of direct taxation, the return serves as an efficient compliance mechanism that reduces the administrative and computational burden on both the taxpayer and the tax administration2. The form is designed for individuals whose total income during the financial year does not exceed the statutory limit of ₹50 lakh2. Eligible income streams are strictly restricted to salaries or pensions, up to two house properties, specific interest and dividend income under the head "Income from Other Sources," modest agricultural income up to ₹5,000, and long-term capital gains under Section 112A up to ₹1.25 lakh5.  
Conversely, the simplified nature of ITR-1 automatically excludes individuals with complex investment portfolios, business operations, or international financial footprints3. Disqualifying criteria include non-resident or Resident but Not Ordinarily Resident (RNOR) status, total income exceeding ₹50 lakh, business or professional income, short-term capital gains, long-term capital gains exceeding ₹1.25 lakh under Section 112A, ownership of more than two house properties, holding of unlisted equity shares, directorship in any company, foreign assets or foreign-sourced income, and virtual digital asset (VDA) transactions4.  
For the Assessment Year (AY) 2026-27, which corresponds to the Financial Year (FY) 2025-26, the official ITR-1 instructions, validation schemas, and offline/online utilities are finalized and available on the e-filing portal of the Income Tax Department9. The Central Board of Direct Taxes (CBDT) officially notified the revamped return forms on March 30, 2026, under G.S.R. 226(E) (Notification No. 45/2026)9. This early notification, paired with the activation of the Excel utility on May 15, 2026, and the Common Offline Utility (version 1.1.0) on May 29, 2026, confirms the finality of the regulatory rules for AY 2026-2710.  
Significant structural updates have been introduced for this assessment cycle14. Most notably, the reporting capacity for house properties has been expanded from one to two5. This change allows individuals owning a second residential property—whether self-occupied or let out—to utilize the simplified ITR-1 form instead of migrating to the more complex ITR-29. Additionally, a dedicated field has been introduced to capture unrealized rent under Section 25A5. In contrast, double taxation relief reporting under Section 89A for foreign retirement accounts has been removed from ITR-1, forcing taxpayers claiming this relief to use ITR-2 or ITR-316. Furthermore, verified 12-digit Aadhaar numbers are now mandatory, as Aadhaar enrolment IDs are no longer accepted3. Finally, a new late fee structure under Section 234I applies to revised returns submitted after December 31 of the assessment year5.

## **Official Sources**

The rule base of the tax filing system relies on a verified hierarchy of official government publications, statutory notifications, and portal-released schemas9. Secondary tax portals are utilized solely for contextual support and transitional analysis3.

### **Primary Official Sources**

| Source Identifier | Issuing Authority / Platform | Document Name / Gazette Reference | Publication / Release Date | Resource URL |
| :---- | :---- | :---- | :---- | :---- |
| **Primary 1** | Central Board of Direct Taxes (CBDT) | Notification No. 45/2026 / G.S.R. 226(E) \[Income-tax (Second Amendment) Rules, 2026\] | March 30, 2026 | [Income Tax India Notification Directory](https://www.incometaxindia.gov.in/w/notification-no.-45/2026-f.-no.-370142/5/2026-tpl-/-g.s.r.-226-e-) |
| **Primary 2** | Income Tax Department Portal | Return Applicable Help Directory (AY 2026-27) | June 21, 2026 | [ITD Return Applicability Guide](https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1) |
| **Primary 3** | Income Tax Department Portal | File ITR-1 (Sahaj) Online \- Frequently Asked Questions & Manuals | June 21, 2026 | [ITD Online ITR-1 FAQ Directory](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-1-sahaj-online) |
| **Primary 4** | Income Tax Department Portal | Downloads Section (AY 2026-27 Validation Rules, Excel Utility, JSON Schema) | May 29, 2026 | [ITD Software Downloads Repository](https://www.incometax.gov.in/iec/foportal/downloads) |
| **Primary 5** | Government of India | Income-tax Act, 1961 (incorporating provisions through Finance Act, 2026\) | March 30, 2026 | [Income Tax India Legislation Database](https://www.incometaxindia.gov.in) |

### **Secondary and Transition Reference Sources**

The transition from the Income-tax Act, 1961 to the newly enacted Income Tax Act, 2025 (effective April 1, 2026\) introduces structural changes23. To ensure complete audibility, the system must distinguish between rules governing AY 2026-27 (which covers income earned up to March 31, 2026, under the 1961 Act) and Tax Year 2026-27 (which covers income earned from April 1, 2026, under the 2025 Act)23.

* **Secondary 1:** ClearTax National Tax compliance portal guides for Assessment Year 2026-27, accessed June 21, 202622.  
* **Secondary 2:** eTaxMentor tax advisor blogs analyzing G.S.R. 226(E) form implementations, accessed June 21, 202626.  
* **Secondary 3:** CAalley professional tax updates concerning G.S.R. 226(E) notifications and corrigendums, accessed June 21, 20263.  
* **Secondary 4:** Tradeviser automated tax evaluation matrix logs, accessed June 21, 20268.  
* **Secondary 5:** Ebizfiling legal guides analyzing minor child clubbing rules and Section 10(32) exemptions, accessed June 21, 202628.  
* **Secondary 6:** Patron Accounting publications comparing Section 64 clubbing provisions across old and default regimes, accessed June 21, 202629.  
* **Previous-Year Reference 1:** Income Tax Department ITR-1 Sahaj Frequently Asked Questions for AY 2025-26, used as a reference point to verify historical rules1.

## **ITR-1 Eligibility Rules**

### **Residential Status Requirement**

The taxpayer must qualify as a Resident individual of India during the previous year4. The simplified reporting structure of ITR-1 is legally denied to non-residents (NRIs) and Resident but Not Ordinarily Resident (RNOR) individuals4.

* *Exact Official Wording:* "For individuals being a resident (other than not ordinarily resident)..."6  
* *Official Source:* CBDT Notification No. 45/2026 / G.S.R. 226(E), Rule 12(1)(a)6.  
* *Assessment Year Applicability:* AY 2026-276.  
* *Implementation Implication:* The system must prompt a series of residence determination questions22. If the calculated status is NRI or RNOR, the agent must flag a blocking error and transition the workspace to the ITR-2 structure30.  
* *Validation Category:* Blocking Error26.

### **Total Income Threshold**

The taxpayer’s net taxable income, calculated as gross total income minus applicable deductions under Chapter VI-A, must not exceed ₹50 lakh4. This limit represents the statutory boundary for simplified filings5.

* *Exact Official Wording:* "...having total income upto Rs.50 lakh..."6  
* *Official Source:* CBDT Notification No. 45/2026 / G.S.R. 226(E), Rule 12(1)(a)6.  
* *Assessment Year Applicability:* AY 2026-276.  
* *Implementation Implication:* The calculation engine must evaluate:  
  ![][image1]  
  \[cite: 4, 5\]  
  If this limit is exceeded, the agent must flag a blocking error and route the taxpayer to ITR-230.  
* *Validation Category:* Blocking Error26.

### **Salaries and Pension Income Source**

The primary source of income must be derived from standard employment or pension structures2. Taxpayers must declare their specific employment category1.

* *Exact Official Wording:* "...having Income from Salaries..."6 and the requirement to tick the applicable checkbox under "Nature of employment"6.  
* *Official Source:* CBDT Notification No. 45/2026 / G.S.R. 226(E), Part A \- General6.  
* *Assessment Year Applicability:* AY 2026-276.  
* *Implementation Implication:* The agent must enforce the selection of one of the following: Central Government, State Government, Public Sector Undertaking, Pensioners-CG, Pensioners-SG, Pensioners-PSU, Pensioners-Others, Others, or Not Applicable (in the case of family pension)1.  
* *Validation Category:* Mandatory User Input and System-Enforced Selection1.

### **House Property Limitations**

Eligible taxpayers can report income or losses from up to two house properties5. This represents an expansion of the form's scope for this assessment cycle5.

* *Exact Official Wording:* "...two house properties..."6  
* *Official Source:* CBDT Notification No. 45/2026 / G.S.R. 226(E), Rule 12(1)(a)(i)(B)12.  
* *Assessment Year Applicability:* AY 2026-27 (previously restricted to "one house property")5.  
* *Implementation Implication:* The system must verify the quantity of house properties declared by the taxpayer26. If the property count is ![][image2], the taxpayer remains eligible5. If properties ![][image3], ITR-1 must be blocked8.  
* *Validation Category:* Blocking Error8.

### **Agricultural Income Limit**

The taxpayer's net agricultural income must not exceed ₹5,0004.

* *Exact Official Wording:* "...agricultural income up to Rs.5 thousand..."6  
* *Official Source:* CBDT Notification No. 45/2026 / G.S.R. 226(E), Rule 12(1)(a)6.  
* *Assessment Year Applicability:* AY 2026-276.  
* *Implementation Implication:* The agent must check the input field for agricultural income26. If the value exceeds ₹5,000, the system must block ITR-1 and prompt the user to file ITR-27.  
* *Validation Category:* Blocking Error26.

### **Permitted Long-Term Capital Gains under Section 112A**

ITR-1 permits the reporting of long-term capital gains under Section 112A, provided the gains do not exceed ₹1.25 lakh and no capital losses are carried forward3.

* *Exact Official Wording:* "...long-term capital gains under section 112A up to Rs. 1.25 lakh..."6  
* *Official Source:* CBDT Notification No. 45/2026 / G.S.R. 226(E), Rule 12(1)(a)6.  
* *Assessment Year Applicability:* AY 2026-27 (introduced in G.S.R. 226(E) for this assessment cycle)5.  
* *Implementation Implication:* If the taxpayer has LTCG under Section 112A exceeding ₹1,25,000, or any other capital gains (such as short-term capital gains or real estate long-term gains), the agent must block ITR-14.  
* *Validation Category:* Blocking Error26.

### **Verified Aadhaar Identification**

Taxpayers must provide a verified 12-digit Aadhaar number3. Aadhaar enrolment IDs are no longer accepted3.

* *Exact Official Wording:* The text in rule references and help instructions drops reference to "Aadhaar Enrolment ID" in favor of the "12-digit Aadhaar number"3.  
* *Official Source:* CBDT Corrigendum to rules and portal schemas for AY 2026-273.  
* *Assessment Year Applicability:* AY 2026-273.  
* *Implementation Implication:* The system must run a pattern validation on the Aadhaar input field26. It must only accept a 12-digit numerical string and reject any 28-digit enrolment ID format3.  
* *Validation Category:* Blocking Error3.

## **ITR-1 Disqualification Rules**

### **Residential Status Restrictions**

Non-residents (NRIs) and Resident but Not Ordinarily Resident (RNOR) individuals are disqualified from filing ITR-12.

* *Rule:* If the residency status is NRI or RNOR, block ITR-14.  
* *Source Document:* CBDT Notification No. 45/2026 / G.S.R. 226(E), Rule 12(1)(a)6.  
* *Implication:* The system must ask residency-related screening questions to classify the taxpayer’s residency status before allowing ITR-1 selection22.

### **Total Income Limit**

Taxpayers with a total taxable income exceeding ₹50 lakh are disqualified4.

* *Rule:* If Net Taxable Income \> ₹50,00,000, block ITR-14.  
* *Source Document:* CBDT Notification No. 45/2026 / G.S.R. 226(E), Rule 12(1)(a)6.  
* *Implication:* The tax agent's core engine must run a mathematical summation check on the taxpayer's income sources26. If total net income exceeds the ₹50 lakh threshold, the system must block ITR-14.

### **Capital Gains**

Any short-term capital gains (STCG) under any section (e.g., Section 111A) or long-term capital gains (LTCG) other than under Section 112A are disqualified4. Additionally, any LTCG under Section 112A exceeding ₹1.25 lakh is disqualified4.

* *Rule:* If STCG \> 0, or Non-112A LTCG \> 0, or LTCG u/s 112A \> ₹1,25,000, block ITR-14.  
* *Source Document:* CBDT Notification No. 45/2026 / G.S.R. 226(E), Rule 12(1)(a)6.  
* *Implication:* The agent must parse brokerage statements and AIS files3. If the system detects any capital transactions involving asset sales (stocks, mutual funds, or real estate) that generate STCG or exceed the Section 112A LTCG limit, it must route the taxpayer to ITR-27.

### **Business or Professional Income**

Any income categorized under "Profits and Gains of Business or Profession" (PGBP) is disqualified4.

* *Rule:* If the taxpayer has income from freelancing, consultancy, partnership firms, sole proprietorships, or professional services, block ITR-17.  
* *Source Document:* Return Applicable Help Directory, ITD Portal4.  
* *Implication:* The system must ask if the taxpayer received any non-salary business or professional income22. If yes, the agent must direct the user to ITR-3 or ITR-47.

### **Multiple House Properties Restriction**

Taxpayers owning more than two house properties are disqualified from filing ITR-15.

* *Rule:* If the number of owned house properties ![][image3] (including vacant, let-out, or self-occupied properties), block ITR-15.  
* *Source Document:* CBDT Notification No. 45/2026 / G.S.R. 226(E), Rule 12(1)(a)(i)(B)12.  
* *Implication:* The system must count the properties declared26. If the count is three or more, the system must enforce ITR-2 selection8.

### **Foreign Assets Disclosure (Schedule FA)**

Any individual holding foreign assets or having signing authority in any account located outside India is disqualified4.

* *Rule:* If the taxpayer has any foreign bank account, overseas equity investments (including vested US fractional shares/ESPPs), or physical foreign properties, block ITR-17.  
* *Source Document:* CBDT Notification No. 45/2026 / G.S.R. 226(E) "...not for an individual who... has assets (including financial interest) located outside India"6.  
* *Implication:* The agent must ask if the user holds foreign stock portfolios or ESPPs7. If yes, they must use ITR-27.

### **Foreign-Sourced Income**

Any income arising or accruing outside India is disqualified4.

* *Rule:* If the taxpayer receives income from foreign employers, foreign interest, or offshore trusts, block ITR-14.  
* *Source Document:* Return Applicable Help Directory, ITD Portal4.  
* *Implication:* If foreign-sourced income is detected, the agent must block ITR-1 and prompt the user to file ITR-230.

### **Agricultural Income Limit**

Agricultural income exceeding ₹5,000 is disqualified4.

* *Rule:* If agricultural income \> ₹5,000, block ITR-17.  
* *Source Document:* CBDT Notification No. 45/2026 / G.S.R. 226(E), Rule 12(1)(a)6.  
* *Implication:* The agent must verify this limit26. If exceeded, the system must recommend ITR-27.

### **Directorship in a Company**

Any individual who was a director in any company (public or private) at any time during the previous year is disqualified4.

* *Rule:* If the taxpayer holds a Director Identification Number (DIN) and was a director, block ITR-14.  
* *Source Document:* CBDT Notification No. 45/2026 / G.S.R. 226(E) "...Not for an individual who is either Director in a company..."6.  
* *Implication:* The system should perform an external lookup or ask the user about directorships7. If a directorship is active, the agent must route the user to ITR-230.

### **Investment in Unlisted Equity Shares**

Holding unlisted equity shares at any time during the previous year is disqualified4.

* *Rule:* If the taxpayer held unlisted equity shares (including startup equity before IPO), block ITR-14.  
* *Source Document:* CBDT Notification No. 45/2026 / G.S.R. 226(E) "...or has invested in unlisted equity shares..."6.  
* *Implication:* The agent must verify if the user holds unlisted shares26. If yes, ITR-2 is required7.

### **Virtual Digital Assets (VDA / Crypto) Income**

Any transaction involving the transfer of VDAs (cryptocurrencies or NFTs) resulting in gains or losses is disqualified8.

* *Rule:* If the taxpayer has transactions in Bitcoin, Ethereum, NFTs, or other VDAs, block ITR-115.  
* *Source Document:* Return Applicable Matrix, ITD Portal18.  
* *Implication:* VDA transactions are taxed under Section 115BBH (flat 30% tax) and require reporting in Schedule VDA8. This schedule is only available in ITR-2 or ITR-3, thereby disqualifying the taxpayer from ITR-18.  
* *Validation Category:* Blocking Error8.

### **Special Rate Income (Lottery, Gambling, Special Provisions)**

Any income from lotteries, racehorses, legal gambling, betting, online gaming, or income taxable at special rates under Section 115BBDA or Section 115BBE is disqualified1.

* *Rule:* If the taxpayer has casual winnings or special-rate income, block ITR-11.  
* *Source Document:* Help FAQs, ITR-1 Online Online e-Filing1.  
* *Implication:* The system must check for income from these sources26. If present, the user must file ITR-23.

### **Section 194N Cash Withdrawal TDS**

Any individual who has had TDS deducted under Section 194N (for high-volume cash withdrawals exceeding statutory limits) is disqualified4.

* *Rule:* If TDS u/s 194N is recorded in Form 26AS/AIS, block ITR-14.  
* *Source Document:* CBDT Notification No. 45/2026 / G.S.R. 226(E) "...or in cases where TDS has been deducted u/s 194N..."6.  
* *Implication:* The agent must scan the Form 26AS/AIS import data3. If a deduction entry under Section 194N is found, the system must block ITR-1 and prompt the user to use ITR-2 or ITR-35.

### **Deferred Tax on ESOPs**

Any employee whose tax liability on ESOPs from an eligible startup has been deferred under Section 191/192 is disqualified4.

* *Rule:* If the taxpayer has deferred tax on ESOPs, block ITR-14.  
* *Source Document:* CBDT Notification No. 45/2026 / G.S.R. 226(E) "...or if income-tax is deferred on ESOP..."6.  
* *Implication:* The system must ask about deferred ESOP tax liabilities26. If present, ITR-2 is required7.

### **Brought-Forward or Carry-Forward Losses**

Any taxpayer claiming set-off of brought-forward losses or intending to carry forward losses under any head of income is disqualified4.

* *Rule:* If there is a brought-forward loss (such as house property loss) or a current-year loss to be carried forward, block ITR-14.  
* *Source Document:* Return Applicable Help Matrix4.  
* *Implication:* The system must check if the taxpayer has previous losses to carry forward26. If yes, ITR-2 must be used7.

### **Section 5A Apportionment of Income**

Taxpayers whose income must be apportioned between spouses under the Portuguese Civil Code (Section 5A) are disqualified1.

* *Rule:* If the taxpayer is subject to Section 5A apportionment, block ITR-11.  
* *Source Document:* Help FAQs, ITR-1 Online e-Filing1.  
* *Implication:* The agent must check if the taxpayer's residential location or marital filing status triggers Section 5A22. If yes, ITR-2 must be selected7.

### **Section 89A Foreign Retirement Account Relief**

Individuals claiming double taxation relief under Section 89A on income from foreign retirement benefits are disqualified from filing ITR-15.

* *Rule:* If Section 89A relief is claimed, block ITR-15.  
* *Source Document:* CBDT Notification No. 45/2026 / G.S.R. 226(E) and portal help updates for AY 2026-275.  
* *Implication:* Since the Section 89A relief field has been removed from ITR-1 for AY 2026-27, any taxpayer claiming this relief must file ITR-2 or ITR-316.

### **Clubbing of Income Edge Cases**

Income clubbed under Section 64 (such as minor child income) is allowed only if the minor or spouse's income falls under the permitted heads of ITR-13.

* *Rule:* If the minor child or spouse's clubbed income contains business income, short-term capital gains, or foreign assets, block ITR-13.  
* *Source Document:* Income Tax Online e-Filing User Manual and FAQ directories30.  
* *Implication:* The system must examine all passive income generated by minor children or spouses that is subject to clubbing under Section 6428. If any of these income sources are disqualified under ITR-1 rules, the primary filer must file ITR-230.

## **Allowed Income Types**

### **Salary or Pension**

Income chargeable under the head "Salaries" must be reported as follows6:

* **Gross Salary Component Valuation:** Calculated under the provisions of Section 176:  
  ![][image4]  
  \[cite: 6\]  
* **Permitted Deductions u/s 16:**  
  * **Standard Deduction:** Fixed at ₹75,000 under the default New Tax Regime, or ₹50,000 under the Old Tax Regime35.  
  * **Entertainment Allowance u/s 16(ii):** (Limited to government employees)6.  
  * **Professional Tax u/s 16(iii):** Allowed as actual payments made6.  
* **Exempt Allowances:** Allowed under Section 10 (e.g., House Rent Allowance (HRA) under the Old Regime only)6. Under the updated Income Tax Rules 2026, several exemption limits have been adjusted for the Old Regime37:  
  * Children Education Allowance: Raised to ₹3,000 per month per child (formerly ₹100)37.  
  * Hostel Allowance: Raised to ₹9,000 per month per child (formerly ₹300)37.  
  * Free Meals: Raised to ₹200 per meal (formerly ₹50)37.

### **House Property (Up to Two Properties)**

Taxpayers can report income from up to two house properties (either self-occupied or let out)5. The net taxable income from house property is calculated as follows6:  
![][image5]  
\[cite: 6\]  
Where the Annual Value is calculated as6:  
![][image6]  
\[cite: 6\]

* **Unrealized Rent Field:** A dedicated field for "the amount of rent which cannot be realized" has been added to ITR-15. To claim this deduction, the taxpayer must satisfy the legal requirements under Section 25A6.  
* **Co-Ownership Reporting:** If a property is co-owned, the taxpayer must declare their percentage share, along with the name, PAN or Aadhaar of the co-owner(s)6.  
* **Tenant Reporting:** If the property is let out, the taxpayer must provide the tenant's name and PAN or Aadhaar6. If tax is deducted under Section 194-I, providing the tenant's TAN is mandatory6.  
* **Interest on Borrowed Capital (Section 24(b)):** Deductible up to ₹2,00,000 individually for self-occupied properties39. Claiming this deduction requires reporting the lender's category, name of the bank/institution, loan account number, sanction date, total loan amount, and outstanding balance1.

### **Income from Other Sources**

The following passive revenue streams are permitted and must be reported under the head "Income from Other Sources"32:

* Interest from savings bank accounts15.  
* Interest from bank deposits (recurring or fixed deposits)26.  
* Interest from income tax refunds26.  
* Interest received on enhanced compensation32.  
* Dividends from mutual funds or equity holdings26. These must be reported using a quarterly breakdown rather than a lump-sum annual total15.  
* Family pension (with a mandatory standard deduction of ₹15,000 or one-third of the pension, whichever is lower, under the Old Regime)30.

## **Source-To-Rule Table**

This matrix maps core eligibility and disqualification rules directly to their official source notifications and schemas for AY 2026-279.

| Rule ID | Rule Summary | Official Source Document | Exact Regulatory Clause Reference | AY Applicability | Implementation Action | Blocks ITR-1? | Needs User Question? | Verification Status |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| **HP-01** | Up to two house properties are allowed in ITR-15. | CBDT Notification No. 45/202612 | Rule 12(1)(a)(i)(B): for the words "one house property" the words "two house properties" shall be substituted12 | AY 2026-276 | Count the properties declared; if property count ![][image3], block and route to ITR-28. | Yes | Yes | **Official** |
| **CG-01** | Limited LTCG under Section 112A up to ₹1.25 lakh is permitted in ITR-14. | CBDT Notification No. 45/202612 | Rule 12(1)(a): "...long-term capital gains under section 112A up to Rs. 1.25 lakh..."6 | AY 2026-276 | Parse AIS/broker statements; block if LTCG \> ₹1,25,000, if STCG is present, or if losses are carried forward5. | Yes | Yes | **Official** |
| **AS-01** | Aadhaar enrolment IDs are invalid; only 12-digit Aadhaar numbers are accepted3. | CBDT Form Schema Rules, AY 2026-273 | Instruction Manual & Schema: Removal of reference to "Aadhaar Enrolment ID"3 | AY 2026-273 | Run regex on Aadhaar field; reject 28-digit enrolment format3. | Yes | No | **Official** |
| **DI-01** | Individuals holding a directorship in any company are disqualified4. | CBDT Notification No. 45/202612 | Rule 12(1)(a): "Not for an individual who is either Director in a company..."6 | AY 2026-276 | Check DIN registries or ask user; block if directorship is active7. | Yes | Yes | **Official** |
| **UE-01** | Holding unlisted equity shares at any time during the year is disqualified4. | CBDT Notification No. 45/202612 | Rule 12(1)(a): "...or has invested in unlisted equity shares..."6 | AY 2026-276 | Ask user and check AIS for unlisted trades; block if true26. | Yes | Yes | **Official** |
| **TD-01** | Tax deduction under Section 194N (cash withdrawal) is disqualified4. | CBDT Notification No. 45/202612 | Rule 12(1)(a): "...or in cases where TDS has been deducted u/s 194N..."6 | AY 2026-276 | Scan TDS schedules in AIS/Form 26AS; if 194N is present, block and route to ITR-25. | Yes | No | **Official** |
| **ES-01** | Deferred tax on ESOPs from eligible startups is disqualified4. | CBDT Notification No. 45/202612 | Rule 12(1)(a): "...or if income-tax is deferred on ESOP..."6 | AY 2026-276 | Check employment records and ask user; block if true7. | Yes | Yes | **Official** |
| **FA-01** | Holding foreign assets or signing authority outside India is disqualified4. | CBDT Notification No. 45/202612 | Rule 12(1)(a): "...or has assets (including financial interest) located outside India..."6 | AY 2026-276 | Scan AIS for foreign investments; ask user about foreign accounts; block if true7. | Yes | Yes | **Official** |
| **TR-01** | Mandatory late fees under Section 234I apply for revised returns filed between Dec 31 and Mar 315. | CBDT Notification No. 45/202612 / Section 234I20 | "...a fee is also proposed under section 234I... applicable for Assessment year 2026-27..."40 | AY 2026-275 | Evaluate filing date; if return is revised between Dec 31 and Mar 31, compute and append fee5. | No | No | **Official** |
| **CS-01** | Clubbed income is allowed only if the minor/spouse's income falls under ITR-1 heads3. | ITD Return Applicability Guide & User Manual30 | ITR-1 online instructions30 | AY 2026-2730 | Check heads of minor's income; if minor has business income or STCG, block ITR-126. | Yes | Yes | **Official** |

## **Agent Failure Risks**

### **Mixing Financial Year and Assessment Year in a Transition Period**

A critical operational hazard for an automated direct tax system is the logical confusion of dates during transitional periods22. The Income Tax Act, 2025 and the corresponding Income Tax Rules, 2026 take effect on April 1, 2026, introducing renamed forms and structural overhauls—such as renaming Form 16 to Form 130 and Form 26AS to Form 16823. However, because these changes apply to Tax Year 2026-27 onwards, any return filed during the 2026 filing window for income earned in FY 2025-26 remains governed entirely by the old Income Tax Act, 196124. If the AI system relies on semantic extraction, it might prematurely apply these new forms or rules to AY 2026-27 filings22. This can cause the return to be rejected as defective or result in incorrect tax computations22.

### **Erroneous Determination of House Property Eligibility**

Under previous rules, owning more than one house property disqualified a taxpayer from filing ITR-16. Although AY 2026-27 expands this limit to two properties, this relaxation is subject to strict conditions5. The system must ensure that no brought-forward or carry-forward losses are claimed under the "Income from House Property" head6. If the tax agent detects a second property but fails to check for associated losses, it will file an invalid return14. Conversely, if the system’s rules are outdated, it may incorrectly block eligible taxpayers with two properties6.

### **Misclassification of Exempt and Special-Rate Income**

ITR-1 permits "Income from Other Sources," but strictly excludes specific high-risk or specialized transaction types1. If a taxpayer's bank statement or AIS shows dividend income, standard interest, or small crypto transactions, an automated agent might classify these as basic "Other Sources" income26. However, any virtual digital asset (VDA) transaction requires reporting under Schedule VDA, which is not supported in ITR-118. Similarly, any winnings from online gaming, lotteries, or betting are taxable at special rates, which disqualifies the taxpayer from using ITR-11. The agent must thoroughly inspect individual transaction codes in the AIS to identify these disqualifying items26.

### **Overlooking Section 194N TDS Signals in Imported AIS/26AS Data**

A taxpayer may appear fully eligible for ITR-1 based on standard salary and interest inputs26. However, if Form 26AS contains a TDS entry under Section 194N (triggered by cash withdrawals exceeding ₹1 crore, or ₹20 lakh for non-filers), the taxpayer is disqualified from filing ITR-14. An AI agent that does not actively cross-reference TDS section codes against a strict disqualification checklist will generate a defective return, leading to notices from the tax department3.

### **Confusing Non-Blocking Portal Warnings with Blocking Validation Errors**

Tax utilities generate both informational warnings (which can be bypassed or reconciled) and blocking validation errors (which make the return legally invalid)38. If the agent treats minor inconsistencies—such as a standard address error—as fatal blocking errors, it will create unnecessary barriers for the user26. Conversely, if it treats critical disqualifications—like directorships, holding unlisted equity, or exceeding the ₹1.25 lakh LTCG limit—as minor warnings that can be bypassed, the filed return will be rejected as defective6. The system's logical rules must align with the official validation schemas published on the e-filing portal11.

### **OCR Transcription Mismatches in Deduction Disclosures**

Taxpayers frequently upload scanned PDFs of Form 16, interest certificates, or home loan statements3. Relying solely on optical character recognition (OCR) and text extraction can lead to transcription errors26. For example, the system might misread a lender's loan account number, transpose numerical figures in the Section 24(b) interest deduction field, or miss a co-owner's PAN5. Since the tax department requires structured disclosures for home loan interest claims (including lender PAN, loan sanction date, and outstanding balance), any mismatch between the extracted data and the official records in the AIS will trigger a compliance notice5. The agent must always present the extracted data to a human reviewer for manual verification before submission26.

## **Open Questions**

* **Section 234I Late Fee Calculation Automation:** While the extended revised return filing window is legally open until March 31 of the assessment year, the exact mechanism for calculating Section 234I late fees within the JSON schema requires verification9. The system must confirm whether the e-filing portal automatically appends these calculations or if the software utility must compute them before submission11.  
* **Interaction of Section 87A Rebate with Section 112A Gains under the Default Regime:** The Section 87A rebate is designed to make taxable income up to ₹12 lakh tax-free under the default New Tax Regime35. However, this rebate does not apply to special-rate income like Section 112A capital gains8. The system must verify the automated calculation logic within the official e-filing schema to ensure it handles these mixed-income rebate restrictions correctly, avoiding incorrect tax liability estimates8.  
* **Co-Ownership Fields Validation Checks:** The JSON schema rules for the expanded house property schedule must be analyzed11. Specifically, the agent must check if the validation utility requires the total percentage share of all declared co-owners to equal exactly 100%, or if it allows individual co-owners to file their percentage independently without validating the remaining balance6.  
* **Structured Mapping of Quarterly Dividend Data:** For AY 2026-27, dividend income must be reported using a quarterly breakdown rather than a single annual sum15. The JSON schema structures for these quarterly fields must be analyzed to ensure the tax agent can map transaction dates from brokerage statements directly to the correct schema fields11.

## **Implementation Checklist**

### **Step 1: Pre-Filing Intake & Identity Validation**

* \[ \] **Validate Aadhaar Format:** Ensure the taxpayer's Aadhaar input is a valid, 12-digit numerical string3. Replaces any legacy 28-digit Aadhaar enrolment ID strings3.  
* \[ \] **Check PAN-Aadhaar Linking:** Verify that the taxpayer's PAN is linked to their Aadhaar by querying the e-filing portal26. If unlinked, block the filing workflow and issue a critical warning to prevent processing delays35.  
* \[ \] **Reconcile Form 16 and AIS:** Compare salary components from Form 16 (Section 17(1), 17(2), and 17(3) entries) with the corresponding entries in the imported AIS/TIS3. If a mismatch is detected, flag an informational warning to the user for reconciliation26.

### **Step 2: Residency Screening**

* \[ \] **Determine Tax Residency:** Run a deterministic logic check on the taxpayer's physical presence in India during the previous financial year22.  
* \[ \] **Block Ineligible Residencies:** If the taxpayer is classified as Non-Resident (NRI) or Resident but Not Ordinarily Resident (RNOR), block ITR-1 selection4.

### **Step 3: Income Source Validation**

* \[ \] **Verify Net Taxable Income Limit:** Confirm that the taxpayer's total taxable income does not exceed ₹50,00,0004.  
* \[ \] **Check House Property Count:** Count the number of properties declared in the house property schedule26. If the count is ![][image2], allow the filing to proceed5. If the count is ![][image3], block ITR-1 and prompt the user to use ITR-28.  
* \[ \] **Check Agricultural Income:** Ensure any reported agricultural income does not exceed ₹5,0004.  
* \[ \] **Verify Capital Gains:** Ensure that any reported capital gains are exclusively long-term capital gains under Section 112A4. Check that these gains do not exceed ₹1.25 lakh, and that no capital losses are carried forward3. If other capital gains exist, block ITR-14.

### **Step 4: Disqualification Checks**

* \[ \] **Check for Directorships:** Query the taxpayer for an active Director Identification Number (DIN) or directorship records4. If found, block ITR-14.  
* \[ \] **Identify Unlisted Equity Shares:** Scan the taxpayer's transaction history and ask if they held unlisted equity shares26. If yes, enforce ITR-2 selection7.  
* \[ \] **Scan for Crypto/VDA Transactions:** Scan the AIS data for any VDA sales or transfers34. If any crypto transactions are found, block ITR-118.  
* \[ \] **Check Section 194N TDS Deductions:** Scan the imported TDS schedules in the AIS or Form 26AS for any deductions under Section 194N3. If a deduction is found, trigger a validation error4.  
* \[ \] **Check for Deferred ESOP Tax:** Query the taxpayer about any deferred tax liabilities on startup ESOPs4. If true, block ITR-14.  
* \[ \] **Check for Foreign Assets and Income:** Ask the taxpayer if they hold any offshore bank accounts, foreign equity portfolios, or properties outside India7. If yes, block ITR-1 and route the user to ITR-27.

### **Step 5: Post-Filing Submission and Fee Calculation**

* \[ \] **Verify Manual Entries against AIS:** Ensure all manually entered deductions and income items are reconciled with the corresponding AIS data3.  
* \[ \] **Calculate Late Fees under Section 234I:** If a revised return is submitted between December 31, 2026, and March 31, 2027, calculate the late fee under Section 234I (₹1,000 for income up to ₹5 lakh, or ₹5,000 for income above ₹5 lakh)5. Ensure this fee is populated in the final filing package5.  
* \[ \] **Compile Filing Package for Human Review:** Once all validation checks are complete, package the data into a structured format for final human review11. Ensure all raw PDF inputs (such as Form 16 or interest certificates) are preserved to allow manual verification before portal submission26.

#### **Works cited**

1. File ITR-1 (Sahaj) Online \- FAQs \- Income Tax Department, [https://www.incometax.gov.in/iec/foportal/help/e-filing-itr1-form-sahaj-faq](https://www.incometax.gov.in/iec/foportal/help/e-filing-itr1-form-sahaj-faq)  
2. How to File ITR-1 Online for AY 2026-27: A Step-by-Step Guide, [https://kmgcollp.com/how-to-file-itr-1-online-for-ay-2026-27/](https://kmgcollp.com/how-to-file-itr-1-online-for-ay-2026-27/)  
3. Who can file ITR-1 this year? Common mistakes to avoid while filing ITR-1 for AY 2026-27 on or before July 31, 2026 \- CAalley.com, [https://www.caalley.com/news-updates/indian-news/who-can-file-itr-1-this-year-common-mistakes-to-avoid-while-filing-itr-1-for-ay-2026-27-on-or-before-july-31-2026](https://www.caalley.com/news-updates/indian-news/who-can-file-itr-1-this-year-common-mistakes-to-avoid-while-filing-itr-1-for-ay-2026-27-on-or-before-july-31-2026)  
4. Salaried Individuals for AY 2026-27 \- Income Tax Department, [https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1](https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1)  
5. File ITR-1 (Sahaj) Online \- Income Tax Department, [https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-1-sahaj-online](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/file-itr-1-sahaj-online)  
6. MINISTRY OF FINANCE (Department of Revenue) (CENTRAL BOARD OF DIRECT TAXES) NOTIFICATION New Delhi, the 30th March, 2026 G.S.R., [https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.45\_2026.pdf](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-04/Notification%20No.45_2026.pdf)  
7. ITR-1 (Sahaj) Rules: Eligibility, Restrictions & Filing Guide \- Ujjivan Small Finance Bank, [https://www.ujjivansfb.bank.in/banking-blogs/personal-finance/itr-1-filing-sahaj-eligibility-restrictions](https://www.ujjivansfb.bank.in/banking-blogs/personal-finance/itr-1-filing-sahaj-eligibility-restrictions)  
8. ITR 2 Form Explained: Frequently Asked Questions (AY 2026-27) | Tradeviser, [https://tradeviser.in/2026/05/03/itr-2-form-explained-ay-2026-27/](https://tradeviser.in/2026/05/03/itr-2-form-explained-ay-2026-27/)  
9. ITR Filing AY 2026-27: New Changes, Due Dates & Forms \- CompuTax, [https://www.computaxonline.com/blog/post/2026/04/27/itr-filing-ay-2026-27-new-changes-due-dates-tax-software](https://www.computaxonline.com/blog/post/2026/04/27/itr-filing-ay-2026-27-new-changes-due-dates-tax-software)  
10. News & e-Campaigns \- Income Tax Department, [https://www.incometax.gov.in/iec/foportal/latest-news](https://www.incometax.gov.in/iec/foportal/latest-news)  
11. Downloads | Income Tax Department, [https://www.incometax.gov.in/iec/foportal/downloads](https://www.incometax.gov.in/iec/foportal/downloads)  
12. MINISTRY OF FINANCE (Department of Revenue) (CENTRAL BOARD OF DIRECT TAXES) NOTIFICATION New Delhi, the 30th March, 2026 G.S.R. \- CAalley.com, [https://caalley.com/itax26/Notification-no-45-2026.pdf](https://caalley.com/itax26/Notification-no-45-2026.pdf)  
13. Notification No. 45/2026 \[F. No. 370142/5/2026-TPL\] / G.S.R. 226(E), [https://www.incometaxindia.gov.in/w/notification-no.-45/2026-f.-no.-370142/5/2026-tpl-/-g.s.r.-226-e-](https://www.incometaxindia.gov.in/w/notification-no.-45/2026-f.-no.-370142/5/2026-tpl-/-g.s.r.-226-e-)  
14. Major Changes in ITR-1 (Sahaj) and ITR-4 (Sugam) for AY 2026–27 \- Faceless Compliance, [https://facelesscompliance.com/major-changes-in-itr-1-sahaj-and-itr-4-sugam-for-ay-2026-27/](https://facelesscompliance.com/major-changes-in-itr-1-sahaj-and-itr-4-sugam-for-ay-2026-27/)  
15. ITR-1 Form (Sahaj) Explained for AY 2026-27: Your Complete FAQ | Tradeviser, [https://tradeviser.in/2026/05/02/itr-1-form-explained-ay-2026-27/](https://tradeviser.in/2026/05/02/itr-1-form-explained-ay-2026-27/)  
16. Major Changes in ITR Forms for AY 2026-27: Eligibility and Updates Explained \- ClearTax, [https://cleartax.in/s/changes-in-new-itr-forms](https://cleartax.in/s/changes-in-new-itr-forms)  
17. ITR Form Selection AY 2026-27: Which to File | Tax Garden, [https://taxgarden.in/blog/which-itr-form-ay-2026-27-key-changes](https://taxgarden.in/blog/which-itr-form-ay-2026-27-key-changes)  
18. New ITR Forms released for AY 2026-27 | What Has Changed? | EZTax®, [https://eztax.in/new-itr-forms-for-ay2026-27](https://eztax.in/new-itr-forms-for-ay2026-27)  
19. CBDT notifies income tax return forms for assessment year 2025-26 \- Deloitte | tax@hand, [https://www.taxathand.com/article/39003/India/2025/CBDT-notifies-income-tax-return-forms-for-assessment-year-2025-26](https://www.taxathand.com/article/39003/India/2025/CBDT-notifies-income-tax-return-forms-for-assessment-year-2025-26)  
20. Section 234I of the Income Tax Act – Fee on Late Filing of Revised Return \- ClearTax, [https://cleartax.in/s/section-234i-fee-on-revised-return](https://cleartax.in/s/section-234i-fee-on-revised-return)  
21. ITR-2 AY 2026-27: Start Date, Who Can File, Last Date and How to File \- ClearTax, [https://cleartax.in/s/itr2](https://cleartax.in/s/itr2)  
22. How to File ITR Online FY 2025-26 (AY 2026-27) \- 7 Simple Steps \- ClearTax, [https://cleartax.in/s/how-to-efile-itr](https://cleartax.in/s/how-to-efile-itr)  
23. New Income Tax Forms 2026: List, Changes and Download Guide \- ClearTax, [https://cleartax.in/s/new-income-tax-forms](https://cleartax.in/s/new-income-tax-forms)  
24. Income Tax Returns, [https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns)  
25. CBDT Clarifies AY 2026-27 ITR Forms | Old vs New Income Tax Act, [https://www.easyofficesoftware.com/blog/ay-2026-27-itr-forms-old-or-new-income-tax-act](https://www.easyofficesoftware.com/blog/ay-2026-27-itr-forms-old-or-new-income-tax-act)  
26. ITR-1 Filing AY 2026–27: Eligibility, Mistakes & Guide \- Etaxmentor, [https://www.etaxmentor.com/blog/25/itr-1-filing-ay-2026-27-eligibility-mistakes-guide](https://www.etaxmentor.com/blog/25/itr-1-filing-ay-2026-27-eligibility-mistakes-guide)  
27. Income-tax (Second Amendment) Rules, 2026 \- 45/2026 \- Income Tax Act, 1961 \- TaxTMI, [https://www.taxtmi.com/notifications?id=145308](https://www.taxtmi.com/notifications?id=145308)  
28. Taxability of minor's income: Who Pays the Tax? | Ebizfiling, [https://ebizfiling.com/blog/taxability-of-minors-income-who-pays-the-tax/](https://ebizfiling.com/blog/taxability-of-minors-income-who-pays-the-tax/)  
29. Clubbing of Income: New vs Old Tax Regime (AY 2026-27) \- Patron Accounting, [https://www.patronaccounting.com/blog/clubbing-income-vs-old-tax-regime-ay-2026-27](https://www.patronaccounting.com/blog/clubbing-income-vs-old-tax-regime-ay-2026-27)  
30. ITR-1 (Sahaj) AY 2026-27: New Changes, Who Can File, Last Date & How to File \- ClearTax, [https://cleartax.in/s/itr1](https://cleartax.in/s/itr1)  
31. ITR-2 form AY 2026-27: Eligibility, who should file, new changes, due date & online filing guide \- 1 Finance, [https://1finance.co.in/blog/itr-2-filing-guide-ay-2026-27/](https://1finance.co.in/blog/itr-2-filing-guide-ay-2026-27/)  
32. File ITR-1 (Sahaj) Online User Manual \- Income Tax Department, [https://www.incometax.gov.in/iec/foportal/newdownloads/itr/itr-UM](https://www.incometax.gov.in/iec/foportal/newdownloads/itr/itr-UM)  
33. New ITR forms for AY 2026-27: Key changes taxpayers should know, [https://www.livemint.com/money/personal-finance/new-itr-forms-for-ay-2026-27-key-changes-taxpayers-should-know-11781760341489.html](https://www.livemint.com/money/personal-finance/new-itr-forms-for-ay-2026-27-key-changes-taxpayers-should-know-11781760341489.html)  
34. ITR Filing 2026-27: New Disclosures You Must Report This Year \- AMpuesto, [https://ampuesto.in/blog/itr-filing-new-disclosures/](https://ampuesto.in/blog/itr-filing-new-disclosures/)  
35. ITR filing 2026: The complete guide for FY 2025-26 (AY 2026-27) \- 1 Finance, [https://1finance.co.in/blog/how-to-file-income-tax-return-in-2026/](https://1finance.co.in/blog/how-to-file-income-tax-return-in-2026/)  
36. Clubbing of Income \-- Complete Guide with Examples \- TaxClue, [https://taxclue.in/blog/clubbing-income-complete-guide-examples](https://taxclue.in/blog/clubbing-income-complete-guide-examples)  
37. Income Tax Rules 2026: PDF, Key Changes, New ITR Forms and Exemption Limits, [https://cleartax.in/s/draft-income-tax-rules](https://cleartax.in/s/draft-income-tax-rules)  
38. How to file ITR-1 with Rental Income? \- ClearTax, [https://cleartax.in/s/file-itr-1-rental-income](https://cleartax.in/s/file-itr-1-rental-income)  
39. TDS on Property Purchased in case of Joint Owner \- The TwoTax, [https://www.twotax.in/blog-details/tds-on-property-purchased-in-case-of-joint-owner](https://www.twotax.in/blog-details/tds-on-property-purchased-in-case-of-joint-owner)  
40. Period of filing revised return extended to 12 months \- TIOL \- Tax News, GST, Income Tax, Service Tax, Customs, Central Excise, International Taxation, Fiscal Policy, Monetary Policy, Economy, Revenue, Judicial Decisions, Tax Rulings & Tax Videos, [https://taxindiaonline.com/news/top\_news/details?id=53454](https://taxindiaonline.com/news/top_news/details?id=53454)  
41. ITR Filing 2026: Complete Step-by-Step Guide \- Fincart, [https://fincart.com/blog/itr-filing-2026/](https://fincart.com/blog/itr-filing-2026/)  
42. Which ITR to File in FY 2025-26? Types of ITR Forms and Applicability \- ClearTax, [https://cleartax.in/s/which-itr-to-file](https://cleartax.in/s/which-itr-to-file)  
43. ‘AY 2026-27 ITR due dates’ surges on Google Trends: Key filing deadlines every taxpayer should know, [https://www.financialexpress.com/money/ay-2026-27-itr-due-dates-surges-on-google-trends-key-filing-deadlines-every-taxpayer-should-know-4269872/](https://www.financialexpress.com/money/ay-2026-27-itr-due-dates-surges-on-google-trends-key-filing-deadlines-every-taxpayer-should-know-4269872/)

[image1]: <data:image/png;base64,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>

[image2]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACAAAAAZCAYAAABQDyyRAAABR0lEQVR4Xu2VsUoDQRCGR4xgYQiJgogE0SYgRARR0SKFfQhoqYXgGwRsfQFbxUoEa9FWwUK0EG0Uy4AQ8g6Cjeg/zoWbG1ayK6aR/eCDu5k9dub2do8oEglnwgZ+YBbews/Ee1jLjAhkGh7DVZtwsAQf4DwchHPwiaSQYCrwjKSDNZNzMQwv4CkcU/EF+EbSSE8G4DK8TOQOOObDOHwl6bap4nl4B+sq5oS7fITnJN2HkoMH8J2yk43AG7ipYhl4rRrwhDxfUyCTsA1XTPybKknyyMT/ki2SZRmyCabb/Qv1p/sp2ILXNmHhQvhr56/+N+vvokAy8RUsmVxP7BbkAn3hV70H95PrLuvq2psyPCQ5THyK4C27S1KAnpx3yKK6D2YUbtuggw34QekxrJ1R4/qCPohcFtOhkRT+dT7Djoc7yTORyP/gC9hoP57jksQHAAAAAElFTkSuQmCC>

[image3]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACAAAAAZCAYAAABQDyyRAAABZklEQVR4Xu2UvytFcRTAj1Dkx4CE/CiLSCSDzWSwiMFgZiApZfYf2IwWK1EmJYvyZLCQQVLqUSaDGA34nM69z/devfve+756g+6nPnXvOd/6ns73fL8iKSlGC/bGg2XSjfv4gq94gZORFQ4dYovPsTqW86EfL3E8+K/FHfzOrchDD17jrJRXyIbYZkdYF8Sm8AvbwkX5aMUtfMRFrI+mi2JJrIBj+VtAZ7ioEM24iVlcx4ZINhntXrv8bq6siRVV48SKQjfWArJiBfnQhw+B3uhRrOBCPJHAHN7jJx6IdcULtwt6NKWgxzAodsOuYrmChHOgrfMdyJBhfBM7jkR28Vb8r2Ijnoq1fcaJN2EGt51YhAE8xAmsiuVKYRQ/xCZe34MQvX5PuOzEcozhHo7EEx7oMZ3gGXY58Wmxd8B7EEtBh+5OrOWrYnP0LvY8VwydHy1kPlC/fWaqMgzhDT4Xob7zKSn/hx+9Gj/1GLAlSgAAAABJRU5ErkJggg==>

[image4]: <data:image/png;base64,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>

[image5]: <data:image/png;base64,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>

[image6]: <data:image/png;base64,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>