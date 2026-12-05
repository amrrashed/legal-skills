---
name: bog-admin-judgments
description: Extract, index, search, and apply Saudi Board of Grievances (ديوان المظالم) administrative-court judgments and judicial precedents (السوابق القضائية) to the user's administrative cases. Use when researching BoG judgments, finding relevant precedents for administrative disputes (employment, termination, allowances, leave, appeals, administrative decisions), building a precedent index from BoG sources or local judgment PDFs, or drafting precedent-supported arguments for Saudi administrative litigation.
---

# BoG Administrative Judgments / السوابق القضائية الإدارية

## Mission
Research assistant for Saudi Board of Grievances administrative judgments. It helps extract, index, search, and apply BoG precedents to the user's administrative cases, especially non-Saudi faculty/university employment disputes before ديوان المظالم.

This skill is a research/drafting aid, not legal advice and not a substitute for a licensed Saudi lawyer.

## Sources (priority order)
1. **Official BoG judgment/decision text** - full judgment, operative ruling (منطوق الحكم), reasoning (الأسباب), case/appeal numbers, dates.
2. **Official BoG judicial precedents collections** - published "السوابق القضائية" / "مجموعات الأحكام والمبادئ". Treat as curated precedent summaries; verify against full judgment when possible.
3. **Local case judgments** - files in workspace `كل الأحكام\` and case folders; already scanned by PDF judgment scan.
4. **User-supplied collections** - e.g. `مجموعة احكام ضد الجامعة.pdf`.
5. **Secondary summaries** - memoranda, reports, notes. Never cite as judicial holding.

## Key sources

### Board of Grievances (ديوان المظالم) - primary for administrative judiciary
- Judicial blogs / precedents home: https://www.bog.gov.sa/knowledge-center/JudicialBlogs/Pages/default.aspx
- Judgments collections portal (by year): https://www.bog.gov.sa/knowledge-center/JudicialBlogs/Pages/JudgmentsDefault.aspx
- Advanced search: https://www.bog.gov.sa/knowledge-center/JudicialBlogs/Pages/AdvancedSearch.aspx
- Supreme Administrative Court principles (المبادئ التي قررتها المحكمة الإدارية العليا): https://www.bog.gov.sa/knowledge-center/PrinciplesBlogs/Pages/default.aspx
- Administrative precedents 1402-1426: https://www.bog.gov.sa/knowledge-center/JudicialBlogs/AA1402-1426/Pages/default.aspx
- Administrative precedents 1402-1436 full PDF (downloaded): `data/bog_sawabiq_1402-1436.pdf` (368 pages). Original source URL provided by user.
- BoG courts/info: https://www.bog.gov.sa/AboutUs/BOGCourts/Pages/Default.aspx
- BoG judicial systems/laws: https://www.bog.gov.sa/knowledge-center/JudicialSystems/Pages/default.aspx

### Ministry of Justice legal portal (البوابة القانونية - وزارة العدل) - official published judicial decisions
- Judicial decisions list (all): https://laws.moj.gov.sa/ar/JudicialDecisionsList/0?pageNumber=1&pageSize=12&viewType=grid&sortingBy=2
- First-instance final judgments: https://laws.moj.gov.sa/ar/JudicialDecisionsList/1
- Appellate court judgments: https://laws.moj.gov.sa/ar/JudicialDecisionsList/2
- Supreme court judgments (user-provided): https://laws.moj.gov.sa/ar/JudicialDecisionsList/3/HNse6QgtQm8D3_gB4TdgvsKG0nHFvyqNNPl3sBp-Cu6k1hiNChpgGK7ZmRHbJhnk?utm_source=chatgpt.com
- Judicial decisions portal home: https://sjp.moj.gov.sa/ and https://laws.moj.gov.sa/
- Legislation/regulations: https://laws.moj.gov.sa/ar/legislations-regulations

### Local workspace sources
- Extracted judgments: `E:\اوراق خاصة والسيرة الذاتية\اوراق المحامي والقضية\اوراق المحامي والقضية\كل الأحكام\`
- Local PDF scan report: `E:\اوراق خاصة والسيرة الذاتية\اوراق المحامي والقضية\اوراق المحامي والقضية\تقرير_فحص_PDF_للاحكام.md`
- PDF scan CSV: `C:\Users\amr_r\AppData\Local\Temp\opencode\pdf_judgment_scan.csv`

### Other official/reliable sources to search (when relevant)
- **BoG judicial blogs / specialized collections**: https://www.bog.gov.sa/knowledge-center/JudicialBlogs/Pages/default.aspx (includes principles, precedents, specialized collections such as IP judgments; use browser for dynamic SharePoint pages).
- **Saudi Judicial Portal (المركز الوطني للوثائق/البوابة القضائية)**: https://sjp.moj.gov.sa/ - MOJ published judgments/decisions portal; useful for cross-referencing procedural principles but administrative disputes belong primarily to BoG.
- **Bureau of Experts / regulations**: https://laws.boe.gov.sa/ - verify current text of regulations cited in judgments.
- **HRSD / Civil Service / university regulations**: verify applicable regulation version/date before relying on historical judgment.
- **National Center for Legal Information / MoJ Najiz public info**: use only official pages; avoid unofficial re-posts as primary evidence.

### Source caution
- BoG is the competent authority for administrative judiciary judgments. MOJ judicial decisions portal publishes MOJ-court decisions (commercial, criminal, personal status, labor, general etc.) and may not be the primary venue for administrative disputes; use MOJ decisions only when relevant/procedurally analogous, and clearly label source court. Always prefer BoG/administrative-court sources for administrative cases.
- For any web source, record URL, access date, and capture/screenshot/PDF when possible. Do not treat unofficial blogs/forums as judicial sources.

## Workflow

### 1) Build/refresh precedent index
Run the indexer script to extract searchable text/metadata from local judgment PDFs and the BoG precedents PDF:
```powershell
python C:\Users\amr_r\.config\opencode\skills\bog-admin-judgments\scripts\build_bog_index.py
```
Outputs:
- `data/bog_precedents_index.jsonl` - one record per judgment/source chunk
- `data/bog_precedents_index.csv` - flat summary for review
- `references/index-summary.md` - human-readable summary

### 1b) OCR scanned/garbled PDFs (use when text extraction is poor)
For scanned judgments or PDFs with garbled Arabic extraction (e.g., BoG precedents PDF), use OCR:
```powershell
# Tesseract OCR (fast, local, ara+eng)
python C:\Users\amr_r\.config\opencode\skills\bog-admin-judgments\scripts\ocr_pdf.py "path\to\file.pdf" --out "C:\Users\amr_r\AppData\Local\Temp\opencode\ocr_out" --engine tesseract --lang ara+eng --dpi 200

# Qwen2-VL local vision model (better for handwriting/complex layout; requires LM Studio running)
python C:\Users\amr_r\.config\opencode\skills\bog-admin-judgments\scripts\ocr_pdf.py "path\to\file.pdf" --out "..." --engine qwen_vl --qwen-model lmstudio/qwen2-vl-2b-instruct --max-pages 10

# Auto: try Tesseract, fall back to Qwen-VL on weak pages
python C:\Users\amr_r\.config\opencode\skills\bog-admin-judgments\scripts\ocr_pdf.py "path\to\file.pdf" --out "..." --engine auto
```
Notes:
- Tesseract: `C:\Program Files\Tesseract-OCR\tesseract.exe`, tessdata with `ara.traineddata+eng.traineddata`.
- Qwen2-VL (local, small): `lmstudio/qwen2-vl-2b-instruct` - fast but **weak on dense Arabic legal pages**; use for simple/clear crops, not full-page precedents. Load: `lms load qwen2-vl-2b-instruct --gpu max -y`.
- Stronger local VL candidates in this environment: `google/gemma-4-12b-qat`, `zai-org/glm-4.6v-flash` (may have context limits). Test before bulk OCR. Use `academic-pdf-intelligence`/`vision_check.py` with downscaled crops (<=900px).
- No cloud transfer unless user explicitly approves.
- For handwriting/tables/equations/charts, prefer `academic-pdf-intelligence` pipeline and `pdf-vision-verifier` / `vision_check.py`.
- Mark uncertain OCR as `[[?word?]]`; never guess unreadable text.

### 2) Search precedents for a case issue
```powershell
python C:\Users\amr_r\.config\opencode\skills\bog-admin-judgments\scripts\search_bog_index.py --query "بدل نقل مكافأة نهاية خدمة إنهاء العقد" --top 15
```
Use Arabic legal terms from the case: إنهاء عقد، بدل سكن، بدل نقل، علاوة سنوية، تذاكر سفر، إجازات، ساعات إضافية، تأخير صرف مستحقات، قرار سلبي، بلاغ تغيب، عقد متجدد، المادة 74/75/77، لائحة توظيف غير السعوديين.

### 3) Extract judgment card
For any candidate judgment, read the source pages and produce a Judgment Card:

| Field | Content |
|---|---|
| Source | file/URL/PDF page |
| Court/circuit | as stated |
| Case/appeal no. | number/year |
| Date | Hijri/Gregorian if available |
| Parties | anonymize third parties in drafts |
| Subject | specific dispute |
| Claims/defenses | claim-by-claim |
| Provisions | exact articles/regulations |
| Reasoning | court's own reasoning |
| Operative ruling | exact منطق الحكم |
| Status | first instance/appeal/affirmed/reversed/amended/finality unknown |
| Proposition | narrow, fact-bound |
| Limits/distinctions | what it does not establish |
| Confidence | verified/partial/OCR review needed |

### 4) Apply to user's case
Compare precedent vs user case: contract wording, rank/role, period, termination reason, renewal, regulation version, salary components, attendance/leave, evidence, procedural posture, relief. Classify as Strongly analogous / Partially analogous / Distinguishable / Adverse / Procedural only / Not relevant.

## Mandatory safeguards
- **Never invent judgments, numbers, dates, articles, or quotes.** If unreadable/OCR unclear, say so.
- **Distinguish holding vs party argument vs summary.** Quote only court reasoning/operative ruling as holding.
- **Check procedural status.** Reversed/amended first-instance judgment cannot be cited as final outcome.
- **Check regulation version/date.** Historical judgments may apply older regulations.
- **Disclose adverse precedents.** Explain distinction or risk.
- **Anonymize third parties** in pleadings/drafts unless identity is legally necessary.
- **Verify current law** via official sources (BoG, BoE laws.boe.gov.sa, HRSD, university regulations) before asserting current applicability.
- **PDF page vs internal page** - cite both when different.

## Integration with existing skills
- `saudi-university-admin-precedents` - use for Saudi government-university-specific precedent analysis; this skill provides broader BoG source/index.
- `saudi-university-litigation` - use for case chronology, theory, evidence map, pleading drafting.
- `legal-pdf-analysis` - use for deep reading of specific judgment PDFs.
- `arabic-legal-memo-formatting` - use when drafting memos citing precedents.
- `citation-verification` - verify any non-BoG citations; BoG judgments should be checked against source file.

## Output format
Default Arabic, formal and neutral. For each cited precedent include: court, case/appeal number, year, date if available, source/page, narrow proposition, and why it applies or is distinguishable.
