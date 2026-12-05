---
name: saudi-judgment-verification
description: Verify whether an Arabic PDF/image file is a real Saudi administrative-court judgment (or judicial order) versus a pleading/memo/letter/evidence. Use when filtering case files, building judgment inventories, or quality-checking extracted judgments. Checks file type, QR/verification code, court header, case/circuit metadata, parties, reasons, operative ruling, signatures/seal markers, and produces a pass/fail report with evidence.
---

# Saudi Judgment Verification

Use this skill to classify legal documents and verify that a file is an actual judicial judgment/decision (حكم/قرار قضائي) before counting it as precedent.

## What counts as a judgment

Treat as a judgment/decision only when the document is issued by a judicial body and contains adjudicative content:
- Court header: ديوان المظالم / المحكمة الإدارية / محكمة الاستئناف الإدارية / المحكمة الإدارية العليا.
- Case identifiers: رقم الدعوى/القضية، رقم الحكم/القرار، تاريخ (هجري).
- Circuit/department: الدائرة (or appellate circuit) where visible.
- Parties: مدعي/مدعى عليه or مستأنف/مستأنف ضده/معترض.
- Judicial reasoning: الأسباب/الوقائع/حيثيات/من حيث.
- Operative outcome: حكمت/قررت/انتهت/لذلك.
- Authentication marker when available: QR code or verification link/code (e.g. bog.gov.sa verification / تمت المصادقة إلكترونياً).

## What is NOT a judgment

Classify separately (do not count as judgment): صحيفة دعوى، مذكرة، لائحة اعتراضية، مذكرة رد، خطاب، عقد، لائحة داخلية، دليل، تقرير، مستند إثبات، لقطة شاشة، مراسلات، نماذج.

## Verification workflow

1. **Identify file type**: PDF preferred. Images (JPG/PNG) can be judgment copies but must be flagged for weaker extractability.
2. **Extract text** (PyMuPDF). Normalize Arabic (NFKC, unify alef/yaa/taa marbuta, remove tatweel, normalize spaces) before matching.
3. **Detect QR/authentication**:
   - Scan embedded PDF images/xobjects with OpenCV QRCodeDetector.
   - If none found, render pages (first/last) at 200 DPI and scan.
   - Record QR payload (verification URL/code) as evidence; do not guess.
4. **Check required fields**:
   - Header/court name.
   - Circuit name/number (`الدائرة ...`).
   - Case number and/or judgment number.
   - Parties.
   - Reasons section (`الأسباب`, `الوقائع`, `حيث`, `من حيث`, `بناء على ما تقدم`).
   - Operative ruling (`حكمت`, `قررت`, `لذلك`, `منطوق`).
5. **Score/decision**:
   - `VERIFIED_JUDGMENT`: PDF + court header + case id + parties + reasons + operative ruling; QR preferred (mark `QR_MISSING` if absent but other signals strong).
   - `LIKELY_JUDGMENT_NEEDS_REVIEW`: most signals present but missing QR or text garbled/scanned.
   - `NOT_JUDGMENT`: pleading/memo/letter/evidence or missing adjudicative structure.
6. **Report** per file: path, type, pages, QR found/payload, circuit, case no, reasons yes/no, ruling yes/no, decision, evidence notes.

## Evidence rules

- Never mark as judgment based on filename alone.
- For scanned/garbled PDFs, use OCR/vision verification before rejecting.
- If QR is absent but the document is clearly a full court judgment, report `QR not detected` (could be omitted in copy/scan) rather than calling it fake.
- Keep page references for extracted fields.
- Do not alter source files.

## Quick commands (local)

Use Python + PyMuPDF + OpenCV (`cv2`) available in this environment. For scanned files, use Tesseract Arabic OCR or the PDF vision verifier skill.
