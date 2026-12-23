# ITR: computation order, interest, payment and after filing

As of 2026-12-23. Status: `[S 2026-12-23: adapted from itr-prep-skill and itr-wala, both MIT; see ACKNOWLEDGEMENTS.md]` unless marked otherwise. Confirm rates and thresholds before quoting.

## Computation order

1. Income under each head, after set-off of losses (`itr-deductions-and-losses.md`).
2. Deductions allowed under the chosen regime.
3. Round total income to the nearest ₹10 (section 288A).
4. Slab tax on normal income (`scripts/slab_tax.py`).
5. Add special-rate tax: 111A, 112, 112A, VDA (115BBH), lottery (115BB) (`itr-capital-gains.md`). The regime does not change these.
6. Rebate under section 87A where the income test is met. The rebate offsets slab tax; check the current position on special-rate income (see the `JUDGMENT:` note in `income-tax-return-filing.md`).
7. Surcharge by total income band, with marginal relief; capped at 15% on equity capital gains and dividends.
8. Cess at 4% on tax plus surcharge.
9. Less TDS, TCS, advance tax and self-assessment tax already paid (only what Form 26AS shows).
10. Interest and fee below; round the final tax or refund to the nearest ₹10 (section 288B).

## Interest and fee (1961 Act section numbers)

Base: assessed tax (total tax less TDS and TCS), rounded down to the nearest ₹100. A part of a month counts as a full month.

- **234A, late return:** 1% a month on unpaid tax from the day after the due date until filing. Nil if filed on time or nothing is unpaid.
- **234B, advance tax shortfall:** where advance tax paid is less than 90% of assessed tax, 1% a month on the shortfall from 1 April of the assessment year until payment.
- **234C, deferment of instalments:** 1% a month on shortfalls against cumulative instalments of 15% by 15 June, 45% by 15 September, 75% by 15 December and 100% by 15 March (three months each for the first three, one month for the last). Presumptive taxpayers under 44AD / 44ADA pay one instalment by 15 March.
- **234F, late fee:** ₹5,000, or ₹1,000 where total income is up to ₹5 lakh. `[U]`
- **234-I, late revised return fee:** ₹1,000 (income up to ₹5 lakh) or ₹5,000. `[V 2026-12-23: Finance Act 2026, s.16]`
- Advance tax is not needed where the tax for the year after TDS is below ₹10,000, or for resident senior citizens (60+) with no business income. `[U]`

## Payment

- Pay on the portal through e-Pay Tax: minor head 300 for self-assessment tax at filing time; minor head 100 for advance tax.
- Enter each challan (BSR code, date, serial number) in the return so that the balance payable is nil when filed.
- Refunds go to a pre-validated bank account nominated for refund. Earlier outstanding demands may be adjusted against refunds after notice (section 245).

## After filing

- **E-verify within 30 days** of filing; an unverified return is treated as not filed. `[U]` (the taxpayer does this, not the skill)
- **143(1) intimation:** an automated comparison of the return with department data. A demand usually means a TDS or AIS mismatch that should have been caught before filing.
- **139(9) defective return notice:** respond within the time given (usually 15 days).
- **154 rectification:** for arithmetic errors or missed credits in the processing.
- Interest on refunds (section 244A) is taxable in the year received.
