# Saudi Legal Skills (OpenCode / Agent Skills)

A curated bundle of reusable **agent skills** for Saudi administrative-court / government-university employment litigation workflows (pleadings, appeals, financial claims, absconding-report disputes, procedure, regulations reference), plus Arabic legal PDF analysis and memo formatting.

> **Language:** Arabic-first content (legal drafting). Skill metadata is English/Arabic as appropriate.

## What is inside

| Skill | Purpose |
|---|---|
| `saudi-university-litigation` | Orchestrator: fact map, theory, evidence, verification, drafting handoff |
| `saudi-university-pleadings-drafting` | Pleading/appeal structure, argument bank, relief wording, anti-patterns |
| `saudi-university-financial-claims` | Financial claims matrix (housing, tickets, end-of-service, allowances, etc.) |
| `saudi-absence-report-claims` | Challenging malicious absconding/absence reports and claiming compensation |
| `saudi-admin-case-procedure` | Procedural gates (deadlines, standing, characterization, negative decision, etc.) |
| `saudi-regulations-reference` | Pick/cite the correct regulation (non-Saudi university employment, HR/civil service by reference, Labor Law by reference) |
| `saudi-university-admin-precedents` | Extract/apply administrative-court precedent principles (verify status/scope first) |
| `saudi-university-comprehensive-skill` | Comprehensive checklist/reference for common faculty entitlements |
| `saudi-admin-judgments` | Read/OCR/index/search/admin-judgment analysis workflow |
| `bog-admin-judgments` | Board of Grievances judgment indexing/search (local-first) |
| `legal-pdf-analysis` | Traceable Arabic legal PDF analysis (page-cited) |
| `arabic-legal-memo-formatting` | Arabic legal memo DOCX formatting conventions |
| `mapping-legal-cases` | Map a case folder into structured analysis files |

## Official sources (verify before citing)

- Board of Grievances judicial blogs (judgments): https://www.bog.gov.sa/knowledge-center/JudicialBlogs/Pages/default.aspx
- Judgments by year: https://www.bog.gov.sa/knowledge-center/JudicialBlogs/Pages/JudgmentsDefault.aspx
- Advanced search: https://www.bog.gov.sa/knowledge-center/JudicialBlogs/Pages/AdvancedSearch.aspx
- Supreme Administrative Court principles: https://www.bog.gov.sa/knowledge-center/PrinciplesBlogs/Pages/default.aspx
- Board of Grievances laws/regulations (administrative court): https://www.bog.gov.sa/knowledge-center/JudicialSystems/Pages/default.aspx
- Saudi legislation portal (BOE): https://laws.boe.gov.sa/
- Ministry of Justice legal portal: https://laws.moj.gov.sa/

**Rule:** never cite a search snippet as a judgment. Verify the final judgment text, appeal status, and current regulation text/date.

## How to use

- Copy a skill folder into your OpenCode skills directory (e.g. `~/.config/opencode/skills/`), or point your agent loader at this repo.
- Each skill has a `SKILL.md` with trigger description and workflow; some include `references/` and `scripts/`.

## Privacy / safety

- Do **not** commit real client files, IDs, phone numbers, private judgments, or extracted case indexes.
- `bog-admin-judgments/data/` is gitignored (local indexes only).
- These skills are drafting aids, not legal advice. Verify facts, dates, jurisdiction, regulation versions, and precedent finality before filing.

## License

Choose a license before publishing (e.g. MIT). No license file is included by default.

