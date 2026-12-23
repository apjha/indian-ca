# Changelog

Each weekly update adds a dated section at the top, with a citation for every change. Older sections stay as a record of what changed and when.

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
