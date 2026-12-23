# ITR: foreign assets and income

As of 2026-12-23. Status: `[S 2026-12-23: adapted from itr-prep-skill, MIT; see ACKNOWLEDGEMENTS.md]` unless marked otherwise.

Related tool: [ind-IT-fastds](https://github.com/apjha/ind-IT-fastds) (public, MIT) has a FAST-DS 2026 eligibility guide and a past-ITR checker that reads ITR JSON files and shows, year by year, whether each foreign asset was declared in Schedule FA. It runs in the browser and uploads nothing.

## Schedule FA (foreign assets)

- Applies to residents who are ordinarily resident (not RNOR or non-residents). Confirm residential status first.
- Report assets held **at any time** in the reporting period, not only those sold. The period is the calendar year ending in the financial year (for FY 2025-26, calendar year 2025); confirm the instruction for the year.
- Covers foreign bank and custodial accounts, foreign equity and debt (including vested employer RSUs and ESPP shares and shares bought through overseas investing apps), insurance and annuities, financial interests, immovable property, other assets, and accounts with signing authority.
- Each row needs country, entity name and address, dates, peak value, closing value and income, converted to rupees at the prescribed rate. Take the entity's registered address from its own filings, not from memory.
- Unvested RSUs are not reported; vested but unsold shares are.
- Choice to record: one row per vest or purchase tranche (more precise) or one row per company (common practice). Record which was used and why. Do not report the same shares under both the custodial account table and the equity table.
- Non-disclosure carries penalties under the Black Money Act, 2015. Never skip Schedule FA because the amount is small. `JUDGMENT:` exposure for past years.
- Holding foreign assets alone rules out ITR-1 and ITR-4.

## Foreign income and tax credit

- Foreign dividends are taxable at slab rates in India; a treaty rate may apply abroad.
- On sale of RSU shares, only the gain above the vest-date value (already taxed as salary perquisite) is capital gain in India. The cost is the vest-date fair market value, not zero.
- Claim foreign tax credit country by country in Schedule FSI and Schedule TR, and file **Form 67** before or with the return; credit is often refused without it. Credit is the lower of foreign tax paid and Indian tax on that income.

## FAST-DS 2026 (Foreign Assets of Small Taxpayers Disclosure Scheme) `[V 2026-12-23: CBDT FAST-DS FAQs, incometaxindia.gov.in]`

- One-time voluntary scheme under Chapter IV (sections 130 to 144) of the Finance Act, 2026, with the FAST-DS Rules, 2026.
- Declarations in Form 1 from **16 August 2026 to 31 December 2026**. Assets valued as on 31 March 2026.
- Undisclosed foreign asset or income not offered to tax, combined value up to ₹1 crore: 30% tax plus an equal additional amount.
- Asset already taxed (or acquired while non-resident) but not shown in the return, aggregate foreign assets up to ₹5 crore: flat fee of ₹1 lakh.
- Payment order in Form 2, payment intimation in Form 3, certificate in Form 4. Immunity from further tax, penalty and prosecution under the Black Money Act for the declared items.
- Excludes proceeds of crime under PMLA proceedings and years already assessed under the Black Money Act.
- `JUDGMENT:` whether declaring is better than revising or updating returns for the years concerned.
