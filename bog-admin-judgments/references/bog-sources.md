# BoG / Administrative Judgments Sources

## Official portals
- **BoG judgments collections** (primary administrative judiciary): https://www.bog.gov.sa/knowledge-center/JudicialBlogs/Pages/JudgmentsDefault.aspx
- **BoG advanced search**: https://www.bog.gov.sa/knowledge-center/JudicialBlogs/Pages/AdvancedSearch.aspx
- **BoG administrative precedents 1402-1426**: https://www.bog.gov.sa/knowledge-center/JudicialBlogs/AA1402-1426/Pages/default.aspx
- **BoG judicial systems/laws**: https://www.bog.gov.sa/knowledge-center/JudicialSystems/Pages/default.aspx

## MOJ Legal Portal (البوابة القانونية) - official published judicial decisions
- All: https://laws.moj.gov.sa/ar/JudicialDecisionsList/0?pageNumber=1&pageSize=12&viewType=grid&sortingBy=2
- First-instance final: https://laws.moj.gov.sa/ar/JudicialDecisionsList/1 (user-provided)
- Appellate: https://laws.moj.gov.sa/ar/JudicialDecisionsList/2
- Supreme: https://laws.moj.gov.sa/ar/JudicialDecisionsList/3/HNse6QgtQm8D3_gB4TdgvsKG0nHFvyqNNPl3sBp-Cu6k1hiNChpgGK7ZmRHbJhnk?utm_source=chatgpt.com (user-provided)
- Portal: https://laws.moj.gov.sa/ / https://sjp.moj.gov.sa/

**Caution**: MOJ portal covers MOJ courts (commercial/criminal/personal status/labor/general). Administrative disputes are primarily BoG jurisdiction. Use MOJ decisions only when relevant and label the source court clearly.

## Downloaded/local sources
- BoG full precedents PDF (1402-1436H, 368p): `data/bog_sawabiq_1402-1436.pdf`
- Local extracted judgments: `E:\اوراق خاصة والسيرة الذاتية\اوراق المحامي والقضية\اوراق المحامي والقضية\كل الأحكام\`
- Local PDF scan report: `E:\اوراق خاصة والسيرة الذاتية\اوراق المحامي والقضية\اوراق المحامي والقضية\تقرير_فحص_PDF_للاحكام.md`
- Scan CSV: `C:\Users\amr_r\AppData\Local\Temp\opencode\pdf_judgment_scan.csv`

## OCR / extraction tooling
- `scripts/ocr_pdf.py` - renders PDF pages and runs OCR (Tesseract `ara+eng` default; optional Qwen2-VL via local LM Studio endpoint using `academic-pdf-intelligence/scripts/vision_check.py`).
- For garbled Arabic PDF text (like BoG precedents PDF), prefer OCR/render+VL verification on needed pages, not blind text extraction.
- Local vision model (verified in this environment): `lmstudio/qwen2-vl-2b-instruct` at `http://127.0.0.1:1234/v1/chat/completions` (downscale large pages; timeout 180s).

## Notes
- BoG website is SharePoint-based; dynamic content may need browser automation.
- Always capture: case/appeal number, year, date, court/circuit, subject, reasoning, operative ruling, appeal/finality status, source/page reference.
- Never invent judgments or citations; mark OCR uncertainty as [[?...?]].
