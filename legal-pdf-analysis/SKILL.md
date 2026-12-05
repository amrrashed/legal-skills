---
name: legal-pdf-analysis
description: Analyze Arabic legal PDFs such as court judgments, pleadings, regulations, contracts, and official correspondence with traceable page references.
---

# Legal PDF analysis
- Extract/OCR the source first using `arabic-pdf-extraction` and `arabic-ocr-engine`.
- Preserve exact quotations separately from analysis; never invent legal wording, article numbers, dates, amounts, or case identifiers.
- Attach a page number to every material fact and quotation. If page numbering differs between PDF viewer and printed page, report both when possible.
- Build structured outputs for parties, claims, defenses, procedural history, decisions, cited laws, dates, deadlines, and financial amounts.
- Distinguish source facts, party allegations, court findings, and your own analysis.
- Flag OCR uncertainty in names, Hijri/Gregorian dates, amounts, and legal article numbers; request visual verification.
- Do not infer missing pages or treat an OCR omission as proof that information is absent.
