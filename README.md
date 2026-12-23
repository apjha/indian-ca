# indian-ca

A Claude skill and reference library for Indian Chartered Accountant work: company statutory audit, CARO 2020, tax audit and income tax return preparation under both Income-tax Acts, financial and internal audits, GST annual returns, LLP and company law compliance, SEBI LODR, NFRA and ICAI ethics.

The skill helps a professional draft working papers, checklists, letters and report formats, run exact calculations, and find which law, section, form or date applies to an engagement. It drafts and flags issues. It does not sign, attest or give audit opinions.

> **Please read the [disclaimer](#disclaimer) before using anything in this repository.**

## Layout

```
indian-ca/
├── README.md
├── CHANGELOG.md                       What changed each week, with citations
├── skills/
│   └── indian-ca/                     The skill (copy or link this folder)
│       ├── SKILL.md                   Router: works out the job, entity and year, then loads only what it needs
│       ├── references/                One file per area of law, with sources and "as of" dates
│       │   ├── sources-and-verification.md   Official sources and the status tags used everywhere
│       │   ├── companies-act-audit.md        Sections 139-148, Audit Rules, small company limits
│       │   ├── caro-2020.md
│       │   ├── standards-on-auditing.md      SAs, SREs, SAEs, SRSs, SIAs, SQMs
│       │   ├── accounting-standards.md       Ind AS and AS applicability
│       │   ├── income-tax-tax-audit.md       44AB (1961 Act) and section 63 (2025 Act)
│       │   ├── income-tax-return-filing.md   ITR due dates, forms, rates, reconciliations
│       │   ├── income-tax-concordance.md     1961 to 2025 section mapping
│       │   ├── gst.md
│       │   ├── llp.md
│       │   ├── sebi-lodr.md
│       │   ├── nfra.md
│       │   └── icai-code-of-ethics.md
│       ├── checklists/                Audit programme, CARO and tax audit clause maps, ITR filing, GST checklist
│       ├── templates/                 Engagement letter, representation letter, auditor's report outline
│       └── scripts/                   materiality.py, sampling.py, ageing.py, slab_tax.py (+ tests)
└── update/
    └── weekly-update-prompt.md        Prompt for the weekly reference update run
```

## How the skill works

1. It identifies the job type, the entity type and the financial or tax year.
2. It picks the right law for the year. For income tax, FY 2025-26 and earlier fall under the Income-tax Act, 1961 (section 44AB, Forms 3CA/3CB/3CD), and Tax Year 2026-27 onwards falls under the Income-tax Act, 2025 (section 63, Form 26).
3. It loads only the reference files, checklists and templates that job needs.
4. Before quoting a rate, threshold, form or due date, it checks the status tag on that fact and, if needed, checks the official site live. It always says the source and the date of the figure.
5. It runs the scripts for numbers instead of estimating.

### Status tags

Every fact in `references/` carries a tag:

| Tag | Meaning |
|---|---|
| `[V YYYY-MM-DD: source]` | Checked against the official source on that date |
| `[S YYYY-MM-DD: source]` | Checked only against a secondary source (publisher or forum); must be confirmed |
| `[U]` | Not checked live when written; must be confirmed before use |

Much of the initial material is `[S]` or `[U]`. The weekly update confirms these over time.

## Using the skill

### In Claude Code

Clone the repository once and link the skill folder into a skills directory:

```bash
git clone https://github.com/apjha/indian-ca.git ~/indian-ca
mkdir -p ~/.claude/skills
ln -s ~/indian-ca/skills/indian-ca ~/.claude/skills/indian-ca      # personal, all projects
# or, for one project only:
# ln -s ~/indian-ca/skills/indian-ca /path/to/project/.claude/skills/indian-ca
```

Run `git pull` in `~/indian-ca` after each merged update and the skill picks up the new reference files. Claude Code loads the skill when a request matches its description, or you can ask for it by name. On Windows, copy the folder instead of linking it, and copy it again after each pull.

### In a Claude account (claude.ai, desktop, mobile)

1. Zip the `skills/indian-ca` folder (the zip should contain the `indian-ca` folder with `SKILL.md` inside).
2. In Claude, open Settings, find Skills (under Capabilities or Customize, depending on the app version), and upload the zip.
3. **After every merged update, upload the zip again.** An uploaded skill is a copy; it does not follow the repository.

### Running the scripts yourself

The scripts use only the Python 3 standard library.

```bash
cd skills/indian-ca/scripts
python3 materiality.py --benchmark profit-before-tax --amount 48500000 --percent 5
python3 sampling.py size --book-value 5200000 --tolerable 1500000 --confidence 95
python3 sampling.py select --csv population.csv --tolerable 1500000 --confidence 95 --seed 2026
python3 ageing.py --csv debtors.csv --as-of 2026-03-31 --overdue-days 45
python3 slab_tax.py --income 1275000 --year 2025-26 --regime new
cd .. && python3 -m unittest discover -s scripts/tests    # run the tests
```

Percentages, confidence levels and tolerable misstatement are the auditor's judgment. The defaults are common practice, not requirements of any Standard on Auditing.

## Weekly updates

Laws, forms and due dates change often. A scheduled run follows `update/weekly-update-prompt.md` once a week:

- It looks at what CBDT, MCA, CBIC/GSTN, ICAI, NFRA and SEBI published recently.
- It changes a reference file only when it has read the official notification, circular or announcement, and it cites the number, date, effective date and link for each change.
- It keeps superseded rules, marked with the period they applied to, because audits of earlier years need them.
- It records each week's changes in `CHANGELOG.md`.
- It opens a pull request named `Weekly reference update: YYYY-MM-DD`. **It never commits to `main`.**

### Reviewing an update pull request

1. Read the summary and the "Needs a human decision" section.
2. Open each official link and check that the change matches the document, including the effective date.
3. Check that nothing was deleted that an earlier year still needs.
4. Look at "Leads not confirmed" and decide whether to wait or investigate.
5. Merge only when every citation checks out. Then `git pull` (Claude Code) or re-upload the zip (Claude account).

Even after a weekly update, the reference files can be up to a week behind, so the skill still checks due dates and extensions live when it runs.

## Similar open-source projects

Other public GitHub projects cover parts of this ground, mostly ITR preparation for individuals (for example karanb192/itr-wala, NidheeshJain/itr-prep-skill), tax audit working papers (Wadhawnaiya/tax-audit-skill) and broader CA skill packs (amit-voais/fortax-skills). This repository does not include code from them. Check each project's licence before reusing anything.

## Disclaimer

- **Not professional advice.** This repository is for general information and to help qualified professionals prepare their own work. It is not legal, tax, accounting or audit advice, and the author is not offering professional services through it.
- **Not a substitute for a Chartered Accountant.** Audit, tax audit, certification and attest work in India must be performed and signed by a practising Chartered Accountant (or, where the law allows, another authorised professional) who exercises their own professional judgment and takes responsibility for it.
- **No filing.** The skill prepares computations and returns; it does not file returns or forms, log in to government portals, or handle passwords or OTPs. Filing and e-verification are for the taxpayer or their authorised representative.
- **No attestation.** Nothing produced with this skill is an audit report, certificate or opinion. The skill does not sign documents or generate UDINs, and its drafts must be reviewed, changed as needed and signed by the responsible professional.
- **May be out of date or wrong.** Indian laws, rules, standards, forms, thresholds and due dates change frequently, sometimes with retrospective effect. The material here may be incomplete, out of date or incorrect, and much of it has not yet been checked against official sources (see the status tags).
- **Verify before relying.** Always confirm against the current Acts, rules, notifications, circulars and ICAI pronouncements on the official websites before relying on anything here.
- **Client confidentiality.** Do not commit client data or personal information to this repository. When you use the skill with client documents, you are responsible for complying with your confidentiality obligations and the ICAI Code of Ethics.
- **No liability.** The material is provided "as is", without warranty of any kind. The author accepts no liability for any loss arising from its use.
- **Trademarks and copyright.** Names of regulators and publications are used only to identify sources. Official texts remain the property of their issuers; this repository summarises and cites them and does not reproduce them in full.
