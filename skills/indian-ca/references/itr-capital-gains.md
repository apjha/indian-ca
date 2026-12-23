# ITR: capital gains, mutual funds, crypto

As of 2026-12-23. Covers FY 2025-26 (1961 Act) and Tax Year 2026-27 (2025 Act). Status of this file: `[S 2026-12-23: adapted from itr-wala and itr-prep-skill, both MIT; see ACKNOWLEDGEMENTS.md]` unless a line says otherwise. Those projects cite the official Acts; confirm each rate in the bare Act before relying on it.

## Rates and section references

| Bucket | 1961 Act | 2025 Act (reported) | Rate |
|---|---|---|---|
| STCG on STT-paid listed equity, equity-oriented fund units, business trust units (held up to 12 months) | 111A | 196 | 20% |
| LTCG on the same assets (held over 12 months) | 112A | 198 | 12.5% on gains above ₹1.25 lakh |
| Other LTCG (property held over 24 months, gold, unlisted shares, qualifying fund units) | 112 | 197 | 12.5% without indexation |
| Other short-term gains | slab | slab | slab rates |
| Virtual digital assets (crypto, NFTs) | 115BBH | reported in the 194 tables | 30% flat |

- The 20% and 12.5% equity rates apply to transfers from 23 July 2024; older 15% / 10% figures do not apply to these years. `[U]`
- Surcharge on these capital gains is capped at 15%; cess 4%.
- The ₹1.25 lakh section 112A exemption is one amount per PAN per year, not per broker. Add LTCG across all brokers and fund platforms first, then apply it once.
- Chapter VI-A deductions do not reduce special-rate income.
- Unused basic exemption of a resident can absorb special-rate gains where slab income is below the exemption limit.

## Classifying equity vs non-equity

Use evidence, not fund names.

- AIS codes: SFT-17-LES (sale of listed equity) and SFT-18-EMF (sale of equity-oriented fund units, with STT on the row) point to 111A / 112A. SFT-18-OTU (other units, no STT) needs the fund's tax classification, acquisition date and holding period.
- Arbitrage funds are equity-oriented despite debt-like returns.
- "Balanced advantage" or "dynamic asset allocation" in a name does not settle tax status. Use the fund house's tax statement and the STT evidence.
- Switches between schemes count as redemptions.
- **Specified mutual funds (section 50AA):** units acquired on or after 1 April 2023 in funds that invest more than 65% in debt or money market instruments (or at least 65% in such funds) are short-term at slab rates whatever the holding period. Do not apply this to every non-equity fund; gold, silver, international and 35-65% hybrid funds follow the listed (12 months) or unlisted (24 months) holding periods. Use the fund house's or AMFI's classification.
- Common errors in third-party computations: equity fund LTCG reported as "other than 112A" (losing the ₹1.25 lakh exemption), and equity STCG taxed at slab rates instead of under 111A.

## Situations to flag every time

- **Land or building acquired on or before 22 July 2024** sold by a resident individual or HUF: the taxpayer may choose the lower of 12.5% without indexation or 20% with indexation. `JUDGMENT:` compute both.
- **Grandfathering:** listed equity bought before 1 February 2018 uses the 31 January 2018 fair market value as cost (subject to the statutory formula). Broker tax P&L reports usually apply it already; confirm rather than re-apply.
- **Buybacks from 1 October 2024 to 31 March 2026:** the whole buyback consideration is deemed dividend under section 2(22)(f), taxed at slab rates with no cost deduction, and the cost of the shares becomes a capital loss. That capital loss alone rules out ITR-1.
- **Crypto (VDA):** only cost of acquisition is deductible; no set-off of any loss, not even one VDA against another, and no carry-forward. Schedule VDA needs one line per transfer. Reconcile the 1% TDS under section 194S between exchange statements and Form 26AS.
- **Advance tax relief:** for capital gains and dividends that arise during the year, the section 234C shortfall counts only from the instalment after the income arose, which is why the return asks for quarter-wise figures.

## Sources of figures

- Broker tax P&L reports for the STCG / LTCG split (grandfathering applied).
- Fund registrar consolidated statements (CAS) for fund units; ind-IT-fastds can read CAS PDFs in the browser (see `income-tax-return-filing.md`).
- Reconcile broker and registrar totals with AIS SFT rows and bank credits before filing.
