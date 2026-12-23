# ITR filing checklist

Use with `references/income-tax-return-filing.md`. Work in this order; each step needs the previous one.

## 1. Set up

- [ ] Year and Act: AY 2026-27 (FY 2025-26) under the 1961 Act, or Tax Year 2026-27 onwards under the 2025 Act.
- [ ] Residential status (resident, RNOR, non-resident) with days-in-India working. `JUDGMENT:` where close to the limits.
- [ ] Taxpayer category (individual, HUF, firm, LLP, company, trust) and age band for individuals.
- [ ] Tax audit needed? If yes, use `checklists/tax-audit-clause-map.md` first; the return follows the audit report.
- [ ] Due date for this taxpayer (check live; extensions are common).

## 2. Collect documents

- [ ] Form 16 / 16A / 16B / 16C
- [ ] Form 26AS, AIS and TIS (download from the portal; the taxpayer does this)
- [ ] Bank interest certificates, dividend statements
- [ ] Capital gains statements from brokers, mutual fund registrars; property sale deeds and cost records
- [ ] House property: rent received, municipal taxes, home loan interest certificate
- [ ] Business: financial statements, books, GST returns (turnover check)
- [ ] Deduction proofs (old regime: 80C, 80D, 80G, etc.; both regimes: employer NPS 80CCD(2))
- [ ] Foreign assets, foreign income and foreign tax paid
- [ ] Advance tax and self-assessment tax challans
- [ ] Previous year's return and losses carried forward

Topic references: `references/itr-capital-gains.md`, `references/itr-deductions-and-losses.md`, `references/itr-computation-and-interest.md`, `references/itr-foreign-assets.md`. For individuals with foreign assets, the public [ind-IT-fastds](https://github.com/apjha/ind-IT-fastds) tool can check past returns' Schedule FA and FAST-DS 2026 eligibility in the browser.

## 3. Reconcile

- [ ] Salary per Form 16 vs AIS
- [ ] Interest and dividends per AIS vs bank and registrar statements
- [ ] TDS and TCS per 26AS vs certificates and books; claim only credit shown in 26AS
- [ ] Turnover per books vs GST returns vs AIS (business cases)
- [ ] Capital gains per broker statements vs AIS (SFT data)
- [ ] List every difference with a reason; note AIS feedback the taxpayer submitted

## 4. Compute

- [ ] Income under each head
- [ ] Set-off and carry-forward of losses in the required order (same head, other heads, brought-forward, carry forward)
- [ ] Deductions allowed under the chosen regime
- [ ] Regime comparison: run `scripts/slab_tax.py` for both regimes on slab income; add special-rate income separately
- [ ] Interest under sections 234A, 234B, 234C; late fee under section 234F if belated
- [ ] Tax payable or refund

## 5. Prepare the return

- [ ] Choose the form using the question order in `references/income-tax-return-filing.md`; check AIS and 26AS for entries that rule out ITR-1 first
- [ ] Fill schedules, including Schedule AL (assets and liabilities) where income exceeds the limit, Schedule FA and FSI where relevant
- [ ] Regime choice: Form 10-IEA for business cases opting out of the new regime (before the due date) `JUDGMENT:`
- [ ] Form 67 filed before the return if claiming foreign tax credit
- [ ] Bank account pre-validated for refund

## 6. Hand over

- [ ] Summary for the taxpayer: income, tax, refund or payable, regime, form, open items
- [ ] The taxpayer (or authorised representative) files on incometax.gov.in and e-verifies within the time allowed
- [ ] Keep the computation, reconciliations and acknowledgement on file

The skill does not file returns, log in to the portal, or handle passwords or OTPs.
