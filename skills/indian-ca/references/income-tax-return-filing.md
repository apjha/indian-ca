# Income tax return filing (hub)

As of 2026-12-23. Tags are defined in `sources-and-verification.md`. Pick the Act by year exactly as in `income-tax-tax-audit.md`: AY 2026-27 (FY 2025-26) and earlier under the Income-tax Act, 1961 (return under section 139); Tax Year 2026-27 onwards under the Income-tax Act, 2025 (return under section 263).

The skill prepares computations, schedules and reconciliations. Filing on the e-filing portal and e-verification are done by the taxpayer or their authorised representative, never by the skill.

## Topic files (load what the return needs)

| Topic | File |
|---|---|
| Which form, in what order to ask | this file, "Form selection" |
| Capital gains, mutual funds, crypto, buybacks | `itr-capital-gains.md` |
| Deductions by regime, loss set-off and carry-forward | `itr-deductions-and-losses.md` |
| Computation order, interest 234A/B/C/F, payment, after filing | `itr-computation-and-interest.md` |
| Foreign assets and income, Form 67, FAST-DS 2026 | `itr-foreign-assets.md` |
| Step-by-step working | `checklists/itr-filing-checklist.md` |
| Slab tax on normal income, both regimes | `scripts/slab_tax.py` |

## Due dates

### AY 2026-27 (FY 2025-26), Income-tax Act 1961

The Finance Act, 2026 (No. 4 of 2026, assent 30 March 2026) replaced Explanation 2 to section 139(1) from 1 March 2026. `[V 2026-12-23: Finance Act 2026, s.5, egazette.gov.in]`

| Who | Due date | Status |
|---|---|---|
| Any assessee not listed below (mainly salary, house property, capital gains, other sources) | 31 July 2026 | `[V 2026-12-23: Finance Act 2026, s.5(a)]` |
| Business or professional income, no audit required, no transfer pricing report | 31 August 2026 | `[V 2026-12-23: Finance Act 2026, s.5(a)]` |
| Companies and persons subject to audit, no transfer pricing report | 31 October 2026 in the Act; extended to **21 November 2026** | `[V 2026-12-23: CBDT Circular No. 07/2026, 28 Sept 2026]` |
| Tax audit report (Explanation to section 44AB) | 21 October 2026 (extended) | `[V 2026-12-23: CBDT Circular No. 07/2026]` |
| Persons required to furnish a transfer pricing report (section 92E) | 30 November 2026 | `[V 2026-12-23: Finance Act 2026, s.5(a)]` |
| Belated return (section 139(4)) | 31 December 2026 | `[S 2026-12-23: Business Today]` |
| Revised return (section 139(5)) | Before the end of the assessment year (31 March 2027) or completion of assessment, whichever is earlier. A fee under new section 234-I applies to late revisions: ₹1,000 where total income is up to ₹5 lakh, ₹5,000 otherwise | `[V 2026-12-23: Finance Act 2026, ss.5(b), 16]` confirm the exact window that attracts the fee in the section text |
| Updated return (section 139(8A), ITR-U) | 48 months from the end of the assessment year, with additional tax of 25%, 50%, 60% or 70% of tax and interest for years 1 to 4 | `[S 2026-12-23: Taxguru]` |

The non-audit business date is decided by business income and audit status, not by the form number: an ITR-3 filer with no business income is not entitled to 31 August.

### Tax Year 2026-27 onwards, Income-tax Act 2025

Return under section 263; revised return under section 263(5); updated return under section 263(6). The same date pattern is reported to carry into the 2025 Act. `[S 2026-12-23: Taxguru]` Returns for Tax Year 2026-27 fall due in 2027: confirm the section 263 table before quoting.

## Form selection (AY 2026-27)

Ask in this order and stop at the first answer that decides the form. When unsure between two forms, choose the higher-numbered one: it can always carry more detail, while the wrong lower form leads to a defective-return notice under section 139(9), and an uncured defect means the return is treated as not filed. `[S 2026-12-23: adapted from itr-wala, MIT; see ACKNOWLEDGEMENTS.md]`

1. **Residential status.** Non-resident or RNOR: at least ITR-2 (ITR-3 with business income). ITR-1 and ITR-4 are for residents only.
2. **Any business or professional income?** This includes freelancing, consulting, creator income, F&O trading (non-speculative business) and intraday equity trading (speculative business), even for a salaried person.
   - Presumptive under 44AD or 44ADA, total income up to ₹50 lakh, and nothing that ITR-4 disallows (below): **ITR-4**.
   - Anything else with business income (books of account, partner in a firm, F&O or intraday, presumptive plus short-term capital gains, foreign assets, directorship, unlisted shares, income above ₹50 lakh): **ITR-3**.
3. **No business income, but anything ITR-1 disallows:** **ITR-2**.
4. **Otherwise:** **ITR-1**.

**ITR-1 is allowed only if all hold:** resident (not RNOR); total income up to ₹50 lakh; income only from salary or pension, one house property, other sources (interest, dividends) and agricultural income up to ₹5,000; long-term capital gains under section 112A up to ₹1.25 lakh are allowed only where there is no capital loss to set off or carry forward.

**Any one of these rules out ITR-1 and ITR-4:**
- any short-term capital gain under 111A, any capital gain other than the small 112A amount, or any capital loss;
- any crypto or other virtual digital asset transaction (these forms have no Schedule VDA);
- lottery or online game winnings taxed at special rates;
- more than one house property (ITR-1), or brought-forward or carry-forward losses;
- foreign assets or foreign income, including vested foreign employer RSUs or ESPP shares that were only held, not sold (Schedule FA is needed);
- director in a company, or unlisted equity shares held at any time in the year;
- TDS under section 194N (cash withdrawals) in Form 26AS.

Check AIS and Form 26AS before choosing the form: a 194N TDS entry, an equity sale reported in SFT data, or an unlisted-share dividend can quietly rule out ITR-1.

Status: the eligibility rules above are `[S 2026-12-23: itr-wala, itr-prep-skill]`. Confirm them against the CBDT notification of the AY 2026-27 ITR forms. The Income-tax Rules, 2026 renumber forms for Tax Year 2026-27 onwards; confirm the new numbers before referring to them.

## Rates for individuals (resident), slab income

New regime (default), FY 2025-26 and FY 2026-27: up to ₹4 lakh nil; ₹4-8 lakh 5%; ₹8-12 lakh 10%; ₹12-16 lakh 15%; ₹16-20 lakh 20%; ₹20-24 lakh 25%; above ₹24 lakh 30%. Rebate makes tax nil up to ₹12 lakh of taxable income (₹12.75 lakh salary with the ₹75,000 standard deduction). Budget 2026 left these unchanged. `[S 2026-12-23: Moneylife, Taxguru]`

Old regime (opt-in): up to ₹2.5 lakh nil (₹3 lakh for 60-79, ₹5 lakh for 80+); ₹2.5-5 lakh 5%; ₹5-10 lakh 20%; above ₹10 lakh 30%; rebate up to ₹12,500 where total income does not exceed ₹5 lakh; standard deduction ₹50,000. `[U]`

Surcharge: 10% above ₹50 lakh, 15% above ₹1 crore, 25% above ₹2 crore, 37% above ₹5 crore (old regime only; capped at 25% in the new regime), with marginal relief; capped at 15% on equity capital gains and dividends. Health and education cess 4%. `[U]`

`JUDGMENT:` whether special-rate capital gains count towards the ₹12 lakh rebate test is read differently by the return utility (FY 2025-26) and by the wording of the 2025 Act (Tax Year 2026-27). Where it matters, show both results. `[S 2026-12-23: itr-wala rebate note]`

`scripts/slab_tax.py` handles slab income only; add special-rate income separately (see `itr-computation-and-interest.md`).

## Related tool for individuals

[ind-IT-fastds](https://github.com/apjha/ind-IT-fastds) (public, MIT) is a browser-only helper for individual taxpayers: a FAST-DS 2026 guide with a past-ITR Schedule FA checker, an FY 2026-27 income tax calculator (old vs new regime, Form 16 pre-fill, advance tax planner) and a CAS holdings viewer. It runs offline in the browser and uploads nothing. Use it alongside this skill for individual returns and foreign asset questions; check its figures against official sources like any other tool.

## Guardrails specific to filing

- Prepare, don't file. The return is filed and e-verified by the taxpayer (or their authorised signatory or representative) on incometax.gov.in. The skill never asks for portal passwords or OTPs.
- Never invent or inflate a deduction. Each claim needs a document the taxpayer actually has.
- Every figure in the computation must trace to a document the user supplied or to a reconciliation line.
- Flag mismatches between AIS / 26AS and the return before filing; a mismatch is a common reason for adjustments under section 143(1).
- State the Act, assessment year or tax year, regime and form on the first line of every computation.
