# Changelog

Each weekly update adds a dated section at the top, with a citation for every change. Older sections stay as a record of what changed and when.

## 2026-12-28: weekly reference update

Run in a task thread because the scheduled run could not push to the repository.

Changes:
- `income-tax-tax-audit.md`, `income-tax-concordance.md`: the 2025 Act fee for failing to get accounts audited and furnish the section 63 report is section 428(c): ₹75,000 for a delay up to one month, ₹1,50,000 after that. Source: section 428 text, Income Tax Department (incometaxindia.gov.in/w/section-428-6), read 2026-12-28. This corrects the earlier note that sources disagreed between 428(c) and 446; section 446 is the crypto-asset statement penalty.
- `income-tax-tax-audit.md`: section 271B (1961 Act) penalty confirmed: 0.5% of turnover or gross receipts, up to ₹1,50,000, none with reasonable cause. Source: Income Tax Department FAQ on the section 44AB penalty (incometaxindia.gov.in), read 2026-12-28.
- `gst.md`: CBIC Circular No. 246/03/2025-GST dated 30 January 2025 confirmed and summarised (one late fee for the complete annual return). Source: cbic-gst.gov.in/pdf/cir-cgst-246-03-2025.pdf.
- `gst.md`: GSTR-9 due date rule (31 December after the year, unless extended) confirmed; no extension for FY 2025-26 found. Source: GSTN GSTR-9 FAQ (tutorial.gst.gov.in).
- `nfra.md`: Form NFRA-2 due date of 30 November 2025 for the 2025 return. Source: NFRA filing alert, nfra.gov.in, published 12 September 2025.

Checked, no change needed in the reference files:
- CBDT notifications of December 2026 (Nos. 162, 165, 166, 167): removal-of-difficulties order on residence certificates (Form 10F), rescission of S.O. 96(E) of 2009, a Form 180A corrigendum, and new Forms 173C and 173D for foreign companies and specified data centres. None touch tax audit, return due dates or the forms in this skill.
- e-filing portal latest news to 16 December 2026: no due-date extension.

Leads not confirmed (official document not read):
- MCA extension of AOC-4 to 31 December 2026 and MGT-7 / MGT-7A to 31 January 2027 for FY 2025-26 (reported by Taxguru and others; mca.gov.in could not be reached). Outside the current reference files.
- Reports that revised Standards on Auditing, including SA 600, may be notified soon (CAalley). No notification found.

Not checked: the full text of section 263 of the 2025 Act (the amended Act PDF could not be fetched), MCA pages, and the ICAI announcements page.

## 2026-12-23: income tax return filing, maturity index and due-date corrections

- Added income tax return preparation: hub `references/income-tax-return-filing.md` plus `itr-capital-gains.md`, `itr-deductions-and-losses.md`, `itr-computation-and-interest.md`, `itr-foreign-assets.md`; `checklists/itr-filing-checklist.md`; `scripts/slab_tax.py` (13 tests).
- Adapted, in this repository's own words, ideas from itr-wala and itr-prep-skill (both MIT): form selection order and disqualifiers, capital gains classification, deductions by regime, loss set-off order, interest computation, foreign assets. Credits and licence notices in `ACKNOWLEDGEMENTS.md`. Facts taken from them are tagged `[S]` until confirmed officially.
- Added the maturity index: `tools/maturity.py`, `tools/maturity-areas.json` (6 tests) and the generated `MATURITY.md`.
- Linked the public ind-IT-fastds tool from the individual return and foreign asset material.
- Confirmed against official sources on 2026-12-23:
  - AY 2026-27 return due dates in the replaced Explanation 2 to section 139(1): 31 July (others), 31 August (business or profession without audit), 31 October (audit cases and companies), 30 November (transfer pricing). Source: Finance Act, 2026 (No. 4 of 2026, assent 30 March 2026), s.5, egazette.gov.in.
  - Revised return under section 139(5) up to the end of the assessment year, with a fee under new section 234-I of ₹1,000 or ₹5,000. Source: Finance Act, 2026, ss.5(b) and 16.
  - FAST-DS 2026: declarations 16 August to 31 December 2026; ₹1 crore and ₹5 crore limits; 30% tax plus equal amount, or ₹1 lakh fee. Source: CBDT FAST-DS FAQs, incometaxindia.gov.in.
- **Correction:** the FY 2025-26 (AY 2026-27) tax audit report due date was extended from 30 September 2026 to 21 October 2026, and the return due date for audited persons from 31 October 2026 to 21 November 2026. Source: CBDT Circular No. 07/2026, F. No. 225/128/2026/ITA-II, 28 September 2026 (incometax.gov.in). The initial content had 30 September 2026 from the transition FAQ, which predates the circular.
- **Correction:** the 2025 Act section for the tax audit default fee is now marked as disputed between section 428(c) and section 446 (two Taxguru articles differ).
- SKILL.md: routing for income tax returns, a pointer to `MATURITY.md`, and a "prepare, don't file" guardrail. README: layout, maturity index, acknowledgements, ind-IT-fastds, "no filing" disclaimer. Weekly prompt: regenerate `MATURITY.md` in each update.

## 2026-12-23: initial content

- Added the `indian-ca` skill (router `SKILL.md`), 11 reference files, 4 checklists, 3 templates and 3 calculation scripts with tests.
- Confirmed against official sources on 2026-12-23:
  - Income-tax Act, 2025 in force from 1 April 2026; 1961 Act continues for earlier years; section 63 corresponds to section 44AB; thresholds unchanged; Form 26 from Tax Year 2026-27 (due 30 Sept 2027); FY 2025-26 tax audit in Forms 3CA/3CB/3CD due 30 Sept 2026. Source: Income Tax Department, "FAQs on Interplay and Transition from the Income Tax Act, 1961 to the Income Tax Act, 2025" (incometaxindia.gov.in).
  - ICAI Code of Ethics 13th edition, issued 30 May 2026, effective 1 April 2026 (item (xxxi) of Volume I from 11 December 2025). Source: icai.org, Ethical Standards Board announcement.
- Recorded from secondary sources only, to be confirmed by a weekly update: Rule 47 and Form 26 structure; section 428(c) fee; small company limits under G.S.R. 880(E) of 1 December 2025; revised SA 600 status; GSTR-9 / 9C thresholds and due date for FY 2025-26; NFRA Rule 3 classes; most 1961-to-2025 section mappings.
- Everything else is tagged `[U]` (not checked live) and should be confirmed before use.
