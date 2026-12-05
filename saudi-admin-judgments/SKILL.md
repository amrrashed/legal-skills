---
name: saudi-admin-judgments
description: read, ocr, transcribe, index, search, compare, and legally analyze arabic saudi administrative judgments from board of grievances files, scanned pdfs, images, and official judgment webpages. use for extracting case metadata, facts, claims, defenses, reasons, holdings, appeal outcomes, cited laws, exact quotations, and precedent matrices while preserving source/page citations and separating text from inference.
---

# Saudi Administrative Judgments

Process Arabic Saudi judgments as evidence-bearing legal documents. Prefer official sources and preserve the original wording, page, URL, and confidence for every material proposition.

## Workflow

1. Inventory inputs and classify each as official webpage, text PDF, scanned PDF, image, DOCX, or plain text.
2. Acquire the source without bypassing authentication, CAPTCHA, robots controls, or access restrictions. For dynamic pages, use the browser/Playwright available in the host and save either HTML or print-to-PDF.
3. Extract text:
   - Run `python scripts/extract_document.py INPUT --out-dir OUTPUT` for local files.
   - If a PDF has little embedded text, the script falls back to OCR when `pdftoppm` and `tesseract` with `ara` are installed.
   - Prefer OCRmyPDF (`ocrmypdf -l ara+eng --rotate-pages --deskew --clean`) when available, then re-run extraction.
4. Check quality before analysis. Inspect random pages plus the first page, dispositive section, dates, judgment/case numbers, party labels, and cited article numbers. If confidence is weak, mark the field `[غير مؤكد من OCR]`; never silently repair a legal number.
5. Segment the judgment into metadata, facts, claimant requests, defenses, procedural history, reasons, disposition, appeal, and cited authorities.
6. Produce `case.json` using `references/case-schema.md`. Run `python scripts/validate_case_json.py case.json`.
7. Write the requested Arabic report using `references/output-template.md`. Quote only text verified against the source and attach pinpoint citations.
8. For multiple judgments, deduplicate by court + judgment number + date. Build a precedent matrix and distinguish identical judgments, related appellate stages, supporting authorities, conflicting authorities, and merely similar facts.
9. Verify current legal status separately against the official legislation source. Do not infer that a cited historical provision is still in force.

## Source hierarchy

Use this order unless the user directs otherwise:
1. Official judgment page or official PDF from the Saudi Ministry of Justice or Board of Grievances.
2. Official legislation/current-status source from the Bureau of Experts.
3. Official court or judicial collection metadata.
4. Secondary copies only as discovery aids, clearly labeled.

See `references/official-sources.md` for the supplied official portals.

## OCR policy

- Preserve two layers: `raw_text` exactly as extracted and `normalized_text` for search.
- Normalize only presentation variants for search: Arabic/Persian digits, tatweel, repeated whitespace, and common Unicode forms. Do not replace names, amounts, dates, article numbers, negations, or dispositive wording.
- Arabic is the primary OCR language; add English for Latin numbers and mixed text (`ara+eng`).
- Use 300-400 DPI. Re-run difficult pages at 400 DPI after deskew/rotation.
- Treat confusion among `٠/٥/٦`, `١/٧`, `٢/٣`, `ة/ه`, `ى/ي`, and punctuation as high-risk around identifiers.
- If local OCR fails, a cloud OCR service may be used only with user permission and after considering confidentiality. Prefer Azure AI Document Intelligence, Google Cloud Vision, or AWS Textract; disclose the provider and do not upload confidential files by default.

## Legal-analysis rules

- Separate `منطوق الحكم` from `الأسباب`; never summarize one as the other.
- Separate the court's statement from a party's claim or defense.
- Distinguish first-instance judgment, appellate judgment, and Supreme Administrative Court principle.
- Never call a judgment a binding precedent unless the source/jurisdiction supports that characterization. Use `حكم مؤيد` or `اتجاه قضائي` when appropriate.
- Do not invent party names hidden as `(…)` or infer anonymized identifiers.
- For every quotation provide: exact quote, page/section, judgment number, judgment date, court, and source URL/file.
- When the user asks for cases supporting a proposition, include contrary or limiting cases found in the searched set.
- State that the output is research assistance, not a substitute for review of the official instrument.

## Search strategy

Generate Arabic variants without changing the legal concept. Search the exact phrase first, then stems/synonyms, then statutory article + issue. Useful fields include: case number, first-instance judgment number, appellate audit/judgment number, subject, summary, judgment basis, classification, reasons, and disposition.

## Output modes

- **Single-case brief:** use `references/output-template.md`.
- **Exact extraction:** return verbatim text with pinpoint citation and OCR confidence, followed by a short context note.
- **Precedent research:** return a matrix with proposition, supporting/limiting effect, court level, finality, exact passage, metadata, source, and confidence.
- **Audit:** list extraction conflicts and pages requiring manual verification before substantive conclusions.
