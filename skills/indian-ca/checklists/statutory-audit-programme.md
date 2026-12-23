# Statutory audit programme (company)

Adapt to the entity. Each step cites its standard or provision. Working paper columns: Area | Requirement (source) | Procedure | Evidence | Status | Open item / JUDGMENT.

## 1. Acceptance and planning

- [ ] Check eligibility and limits (Companies Act s.141; ICAI Code of Ethics) and communicate with the previous auditor (CA Act, First Schedule Part I clause 8).
- [ ] Check appointment (s.139, ADT-1) and rotation status (s.139(2)).
- [ ] Engagement letter (SA 210): `templates/engagement-letter.md`.
- [ ] Understand the entity and its environment; identify the framework (Ind AS / AS; `references/accounting-standards.md`).
- [ ] Materiality (SA 320): run `scripts/materiality.py`; document the benchmark choice. `JUDGMENT:`
- [ ] Risk assessment (SA 315), fraud risk (SA 240), laws and regulations (SA 250); planning memo (SA 300).
- [ ] Check NFRA coverage (`references/nfra.md`) and LODR obligations if listed.
- [ ] Decide reliance on internal audit (SA 610) and on component auditors (SA 600; note the pending revision).

## 2. Internal controls

- [ ] Walkthroughs of key processes (revenue, purchases, payroll, treasury, inventory, fixed assets, financial close).
- [ ] Test design and operating effectiveness where relying on controls (SA 330).
- [ ] Internal financial controls reporting under s.143(3)(i), unless exempt. Use the ICAI Guidance Note on IFC.
- [ ] Audit trail feature of accounting software (Rule 11(g); Companies (Accounts) Rules rule 3(1)).
- [ ] Communicate deficiencies (SA 265).

## 3. Substantive procedures by area

| Area | Core procedures |
|---|---|
| Revenue | Cut-off, analytical review, contract terms (Ind AS 115 / AS 9), GST turnover reconciliation |
| Receivables | Confirmations (SA 505); ageing (`scripts/ageing.py`); expected credit loss / provisioning |
| Inventory | Attend count (SA 501); valuation and NRV; CARO 3(ii) |
| PPE and intangibles | Additions, capitalisation, depreciation, impairment; title deeds; CARO 3(i) |
| Investments and loans | Valuation, ss.185/186, CARO 3(iii) and 3(iv) |
| Borrowings | Confirmations, covenants, end-use, CARO 3(ix); quarterly stock statements |
| Payables | Unrecorded liabilities search; MSME dues and disclosures; ageing |
| Payroll | Analytical review, PF/ESI deposits, managerial remuneration (s.197) |
| Taxes | Current and deferred tax; statutory dues (CARO 3(vii)); contingent liabilities |
| Related parties | Completeness (SA 550), approvals (ss.177, 188), disclosure |
| Equity | Share capital changes, filings (PAS-3, SH-7), dividends (s.123) |
| Cash and bank | Confirmations, reconciliations, cash count |
| Estimates | SA 540; provisions, ECL, impairment, fair values. `JUDGMENT:` |

Sample sizes and selection: `scripts/sampling.py` (SA 530).

## 4. Completion

- [ ] Subsequent events (SA 560); going concern (SA 570, `JUDGMENT:`).
- [ ] Evaluate misstatements against materiality (SA 450); summary of unadjusted differences.
- [ ] Written representations (SA 580): `templates/management-representation-letter.md`.
- [ ] Other information (SA 720), including the Board's report.
- [ ] CARO 2020 report (`checklists/caro-2020-clause-map.md`).
- [ ] Rule 11 matters and s.143(3) matters.
- [ ] Fraud reporting under s.143(12) where applicable. `JUDGMENT:`
- [ ] Key audit matters for listed entities (SA 701). `JUDGMENT:`
- [ ] Form the opinion (SA 700, 705, 706). `JUDGMENT:` (engagement partner only)
- [ ] Engagement quality review where required (SA 220, SQM 1/2).
- [ ] Communicate with those charged with governance (SA 260).
- [ ] Draft report: `templates/independent-auditors-report.md`. Signing and UDIN are the partner's.
- [ ] Assemble the file within the time set by SA 230 and firm policy.
