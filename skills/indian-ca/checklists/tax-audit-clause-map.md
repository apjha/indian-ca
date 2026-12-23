# Tax audit clause map

As of 2026-12-23. Status `[U]` for the clause list: confirm against the Form 3CD version notified for the assessment year (the form was amended several times, most recently for AY 2024-25 and later) and against Form 26 for Tax Year 2026-27 onwards.

Columns: Clause | Subject | Evidence to collect | Typical issues / JUDGMENT

## Part 1: Form 3CD (FY 2025-26 and earlier, section 44AB)

| Clause | Subject | Evidence | Typical issues |
|---|---|---|---|
| 1-7 | Name, address, PAN, indirect tax registrations, status, previous year, assessment year | PAN card, GST registrations, constitution documents | GSTIN list complete across states |
| 8 | Clause of 44AB under which audited | Turnover, receipts, cash ratio workings | `JUDGMENT:` turnover definition; cash ratio test |
| 8a | Option under 115BAA / 115BAB / 115BAC / 115BAD / 115BAE | Form 10-IC / 10-ID / 10-IE filings | Validity of option and lock-in |
| 9 | Partners or members and profit-sharing ratios, changes | Partnership deed, LLP agreement | Mid-year change in ratio |
| 10 | Nature of business or profession, changes | Management description | Codes per ITR |
| 11 | Books of account, where kept, list examined | Trial balance, ledgers, software | Computerised books, branch books |
| 12 | Presumptive income included in P&L | Computation | Section and amount |
| 13 | Method of accounting, changes, ICDS adjustments | Accounting policies | `JUDGMENT:` ICDS deviations |
| 14 | Valuation of closing stock, deviation from section 145A | Stock valuation sheets | Taxes and duties inclusion |
| 15 | Capital asset converted into stock in trade | Board resolution, valuation | Year of conversion |
| 16 | Amounts not credited to P&L | Subsidy, refunds, escalation claims | Accrual of income |
| 17 | Transfer of land or building below stamp duty value (43CA / 50C) | Sale deeds, stamp values | Tolerance band |
| 18 | Depreciation as per Income-tax Act | Fixed asset register, block-wise working | Additions after 30 Sept (half rate), Modvat/ITC adjustments |
| 19 | Amounts admissible under sections 32AC, 33AB, 35, 35AD, 35D and others | Computation | Conditions met |
| 20 | Bonus or commission (36(1)(ii)); employee contributions to PF/ESI (36(1)(va)) with due dates and payment dates | Payroll, challans | Late deposit of employee contribution is disallowed |
| 21 | Inadmissible amounts: capital, personal, penalties, 40(a) TDS defaults, 40(b) partner payments, 40A(3) cash payments, 40A(7), 40A(9), contingent liabilities, 14A exempt income | Ledgers, TDS returns, cash book | `JUDGMENT:` capital vs revenue |
| 22 | Interest inadmissible under section 23 of the MSMED Act | MSME supplier list, payment dates | Use `scripts/ageing.py` with `--overdue-days` |
| 23 | Payments to persons in 40A(2)(b) | Related party list | Reasonableness |
| 24 | Deemed profits (32AC, 33AB, 33ABA, 33AC) | Computation | |
| 25 | Profits chargeable under section 41 | Liabilities written back | |
| 26 | Sums under 43B: paid before due date, outstanding; includes 43B(h) payments to micro and small enterprises | Statutory dues, MSME payables | `JUDGMENT:` supplier MSME status and agreed credit period |
| 27 | ITC / CENVAT treatment; prior period items | GST ledgers | |
| 28-29B | Shares or property received without or for inadequate consideration (56(2)) | Allotment records, valuations | |
| 30 | Hundi borrowings or repayments | Cash book | |
| 30A-30C | Secondary adjustment (92CE), interest limitation (94B), GAAR (96) | TP report, interest on related debt | |
| 31 | Loans and deposits taken or repaid (269SS, 269T); cash receipts of ₹2 lakh or more (269ST) | Bank statements, cash book | Cash and non-account-payee modes |
| 32 | Brought forward losses and depreciation; change in shareholding (79) | Past returns and orders | |
| 33 | Deductions under Chapter VI-A and section 10A/10AA | Certificates | |
| 34 | TDS and TCS compliance, delays and interest | TDS returns, 26AS, challans | Short deduction, late filing |
| 35 | Quantitative details (trading and manufacturing) | Stock registers | |
| 36A | Deemed dividend under 2(22)(e) | Loans to shareholders | |
| 37-39 | Cost audit, excise audit, service tax audit reports | Reports | Usually "not applicable" now |
| 40 | Accounting ratios (turnover, GP, NP, stock turnover, material consumed) | Financial statements | Prior-year comparison |
| 41 | Demands raised or refunds issued under tax laws | Orders | |
| 42 | Forms 61, 61A, 61B filed | Filing acknowledgements | |
| 43 | Country-by-country reporting (286) | Group information | |
| 44 | Break-up of expenditure between GST-registered and other entities | Vendor master with GSTIN | Large effort; plan early |

## Part 2: Form 26 (Tax Year 2026-27 onwards, section 63)

Form 26 Part B has eleven heads that replace the 3CD clauses `[S 2026-12-23: Taxguru]`. Until the notified form text is checked and the heads are mapped here by the weekly update:

1. Download the notified Form 26 from incometaxindia.gov.in.
2. Map each 3CD clause above to its Form 26 head, translating section references with `references/income-tax-concordance.md`.
3. Flag any new reporting item that has no 3CD equivalent.
