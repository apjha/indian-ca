# Income tax return filing

As of 2026-12-23. Tags are defined in `sources-and-verification.md`. Pick the Act by year exactly as in `income-tax-tax-audit.md`: AY 2026-27 (FY 2025-26) and earlier under the Income-tax Act, 1961 (return under section 139); Tax Year 2026-27 onwards under the Income-tax Act, 2025 (return under section 263).

The skill prepares computations, schedules and reconciliations. Filing on the e-filing portal and e-verification are done by the taxpayer or their authorised representative, never by the skill.

## Due dates

### AY 2026-27 (FY 2025-26), Income-tax Act 1961

| Who | Due date | Status |
|---|---|---|
| Individuals and HUFs without business or professional income (ITR-1, ITR-2) | 31 July 2026 | `[S 2026-12-23: Business Today, 1 Aug 2026]` |
| Business or professional income not subject to audit (ITR-3, ITR-4), including presumptive cases not liable to audit | 31 August 2026 (moved from 31 July by the Finance Act, 2026, effective 1 March 2026) | `[S 2026-12-23: Taxguru, Business Today]` |
| Persons subject to audit (sl. no. 2 of the table in Explanation 2 to section 139(1)) | 21 November 2026, extended from 31 October 2026 | `[V 2026-12-23: CBDT Circular No. 07/2026, F. No. 225/128/2026/ITA-II, 28 Sept 2026, incometax.gov.in]` |
| Tax audit report (clause (ii) of the Explanation to section 44AB) | 21 October 2026 | `[V 2026-12-23: CBDT Circular No. 07/2026]` |
| Transfer pricing report cases | 30 November 2026 | `[S 2026-12-23: Business Today]` Circular 07/2026 does not mention these cases; check whether any extension applies |
| Belated return (section 139(4)) | 31 December 2026 | `[S 2026-12-23: Business Today]` |
| Revised return (section 139(5)) | 31 March 2027 (window extended to 12 months after the end of the year; a fee applies after 9 months) | `[S 2026-12-23: Taxguru, Business Today]` fee amount not confirmed |
| Updated return (section 139(8A), ITR-U) | 48 months from the end of the assessment year, with additional tax of 25%, 50%, 60% or 70% of tax and interest for years 1 to 4 | `[S 2026-12-23: Taxguru]` |

### Tax Year 2026-27 onwards, Income-tax Act 2025

Return under section 263; revised return under section 263(5); updated return under section 263(6). The Finance Act, 2026 carries the same 31 August date for non-audit business cases and the 12-month revised return window into the 2025 Act. `[S 2026-12-23: Taxguru]` Confirm each due date in the table in section 263 before quoting; returns for Tax Year 2026-27 fall due in 2027.

## Which return form (AY 2026-27) `[U]`

| Form | Typical filer |
|---|---|
| ITR-1 (Sahaj) | Resident individual (not RNOR) with total income up to ₹50 lakh from salary, house property, other sources, and limited long-term capital gains under section 112A; no business income |
| ITR-2 | Individuals and HUFs without business or professional income (capital gains, foreign assets, more than the ITR-1 limits) |
| ITR-3 | Individuals and HUFs with business or professional income |
| ITR-4 (Sugam) | Resident individuals, HUFs and firms (not LLPs) with presumptive income under 44AD, 44ADA or 44AE and total income up to ₹50 lakh |
| ITR-5 | Firms, LLPs, AOPs, BOIs and others |
| ITR-6 | Companies other than those claiming section 11 exemption |
| ITR-7 | Trusts, political parties, institutions filing under sections 139(4A) to 139(4D) |

Confirm eligibility rules in the CBDT notification of the ITR forms for the year; they change every year. The Income-tax Rules, 2026 renumber forms for Tax Year 2026-27 onwards: confirm the new form numbers before referring to them.

## Rates for individuals (resident, below 60), slab income only

New regime (default; section 115BAC of the 1961 Act), FY 2025-26 and FY 2026-27: up to ₹4 lakh nil; ₹4-8 lakh 5%; ₹8-12 lakh 10%; ₹12-16 lakh 15%; ₹16-20 lakh 20%; ₹20-24 lakh 25%; above ₹24 lakh 30%. Rebate makes tax nil up to ₹12 lakh of taxable income (₹12.75 lakh salary with the ₹75,000 standard deduction). Budget 2026 left these unchanged. `[S 2026-12-23: Moneylife, Taxguru]`

Old regime (opt-in), FY 2025-26: up to ₹2.5 lakh nil (₹3 lakh for 60-79, ₹5 lakh for 80+); ₹2.5-5 lakh 5%; ₹5-10 lakh 20%; above ₹10 lakh 30%; rebate up to ₹12,500 where total income does not exceed ₹5 lakh; standard deduction ₹50,000. `[U]`

Surcharge: 10% above ₹50 lakh, 15% above ₹1 crore, 25% above ₹2 crore, 37% above ₹5 crore (old regime only; capped at 25% in the new regime), with marginal relief; lower caps on certain capital gains and dividends. Health and education cess 4%. `[U]`

`scripts/slab_tax.py` computes tax on slab income for both regimes with rebate, surcharge, marginal relief and cess. It does not handle special-rate income (capital gains under 111A, 112, 112A; lottery; and similar); compute those separately and say so.

`JUDGMENT:` regime choice for taxpayers with business income (Form 10-IEA, limited switching) and its effect on deductions.

## Inputs and reconciliations

- **Form 16 / 16A / 16B / 16C:** salary and TDS certificates.
- **Form 26AS, AIS and TIS:** reconcile every income and TDS/TCS entry with the books or documents. Where AIS is wrong, the taxpayer can submit feedback on the portal; record what was submitted.
- **Capital gains:** broker statements and contract notes; grandfathering for listed equity acquired before 1 February 2018; holding periods and rates changed from 23 July 2024 `[U]`.
- **Foreign assets and income:** Schedule FA (calendar year basis) and FSI; foreign tax credit needs Form 67 filed before the return. `[U]`
- **Advance tax and interest:** sections 234A, 234B, 234C (1961 Act); check interest before filing.
- **Carry-forward losses:** need a return filed by the due date under section 139(1) (except house property loss). `[U]`

## Guardrails specific to filing

- Prepare, don't file. The return is filed and e-verified by the taxpayer (or their authorised signatory or representative) on incometax.gov.in. The skill never asks for portal passwords or OTPs.
- Every figure in the computation must trace to a document the user supplied or to a reconciliation line.
- Flag mismatches between AIS / 26AS and the return before filing; a mismatch is a common reason for notices under section 143(1).
- State the Act, assessment year or tax year, regime and form on the first line of every computation.
