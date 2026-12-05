---
name: arabic-legal-memo-formatting
description: Reusable Arabic legal-memo formatting standard captured from the user's edited Saudi administrative appeal memo. Use when creating or revising Arabic litigation memoranda, appeal briefs (مذكرات استئناف), statements of claim, or internal legal reports in DOCX — especially before adding text to an existing user-formatted file, fixing reversed/misplaced parentheses, or reproducing the same visual style in a fresh document.
---

# Arabic Legal Memo Formatting (Sakkal Majalla / RTL)

This skill records the formatting standard of the user's edited appeal memo
(`مذكرة استئناف - مسودة.docx`) so it can be reproduced exactly and so that new
text can be inserted into an existing file without changing its appearance.
It is a formatting contract, not a substitute for legal review.

## 1. When to use

- Editing an existing Arabic legal DOCX while preserving the user's layout.
- Building a new Arabic legal memo that must look like the user's approved one.
- Auditing or repairing Arabic parentheses, quotation marks, numerals and RTL direction.
- Generating internal (non-filing) risk reports that accompany a filing draft.

## 2. Page and paragraph specification (exact)

| Element | Value |
| --- | --- |
| Page | A4 — 21.00 × 29.70 cm |
| Margins | Top 2.2 cm, Bottom 2.2 cm, Left 2.5 cm, Right 2.5 cm |
| Font | `Sakkal Majalla` for `ascii`, `hAnsi` and `cs` |
| Size | 14 pt everywhere (body, headings, lists, signature) |
| Line spacing | 1.4 (exact `w:line="336"`, `w:lineRule="auto"`) |
| Default paragraph direction | RTL — every paragraph carries `<w:bidi/>` in `w:pPr` |
| Centered blocks | Title, case number, addressee, electronic filing number |
| Body blocks | Justified (`alignment = JUSTIFY`) when they carry argument text |
| Headings | Bold 14 pt, not centered; 10 pt before (`127000` EMU), 4 pt after (`50800` EMU) |
| Body paragraphs | 6 pt after (`76200` EMU) |
| Numbered lists / document schedule | 3 pt after (`38100` EMU) |

## 3. Document skeleton (fixed order)

1. Centered title, e.g. `مذكرة استئناف`.
2. Addressee line (court / panel) — centered, bold.
3. `السلام عليكم ورحمة الله وبركاته، وبعد:` — centered.
4. Party/data lines: `مقدمها:` / `المستأنف:`, `ضد:`, `رقم الدعوى:`, `الحكم المستأنف:`.
5. `أولاً: تمهيد` + one justified preamble paragraph.
6. `البيانات الأساسية` (when kept) — bold label runs followed by normal runs.
7. `ثانياً: القبول شكلاً`, `ثالثاً: خلاصة الحكم المستأنف وأسبابه`.
8. `رابعاً: أسباب الاستئناف` — grounds titled `السبب الأول: …`, `السبب الثاني: …`.
9. `خامساً: الطلبات` — numbered requests with Arabic-Indic numerals (`١-`, `٢-`).
10. `سادساً: المستندات المرافقة`.
11. Closing: `وتفضلوا بقبول فائق الاحترام والتقدير`, name, iqama, signature/date.

Renumber every following section and ground when a new heading or ground is
inserted. Never leave two `أولاً` headings or a duplicated ground number.

## 4. Numerals, dates and quotation marks

- Use Arabic-Indic digits (`٠١٢٣٤٥٦٧٨٩`) and Arabic decimal separator `٫`
  (e.g. `١٢٫٤٢٧٫٧٧`) throughout one document. Do not mix with `12,427.77`.
- Keep Hijri dates in Arabic-Indic digits with `هـ`; keep Gregorian years with `م`.
- Use `« »` for quoted contract clauses, and `﴿ ﴾` for Qur'anic text.
- Use the en dash `–` (not `-`) for parenthetical asides inside Arabic text.
- Preserve the exact claimed amount; do not introduce فوائس or new money claims.

## 5. Parentheses — the critical repair rule

The user reports that parentheses often appear reversed/misplaced, especially in
text extracted from PDFs or pasted from RTL sources.

1. Store parentheses in **logical order in the string**: `(` opens, `)` closes.
   Correct: `رقم (١٤٤٨١٣٥٥٤) لعام ١٤٤٨هـ`
   Wrong (visual RTL order, must be repaired): `)٤٤٨١٣٥٥٤( رقم`
2. Never leave a stray closer: `بتاريخ ٠٧/٠٢/١٤١٧هـ)` → remove the extra `)`.
3. Never leave an opener without a closer, or a closer without an opener.
4. Put Arabic punctuation **after** the closing parenthesis:
   `… على أن (لمجلس التعليم العالي حق تفسير هذه اللائحة).`
   `… عبارة (ما لم يرد نص على خلاف ذلك)، فلا …`
5. `بـ(` and `و(` are fine, but keep the pair adjacent to the word it qualifies.
6. Do not "fix" a visually mirrored pair by reversing its characters — the
   stored logical order is already correct; fix the **RTL cascade** instead
   (see §6.1). Reversing characters breaks search and extraction. Confirmed on
   the user's edited memo: balancing characters alone left the parentheses
   reversed; adding run-level `<w:rtl/>` fixed the display.
7. Verification: for every paragraph, `text.count('(') == text.count(')')`, no
   `)(` reversal pattern inside a single parenthetical phrase, **and** every
   run that contains `<w:t>` carries `<w:rtl/>` (see §6.1).

## 6. Preserving direction when editing with python-docx

### 6.1 The full RTL cascade — mandatory fix for reversed parentheses

Word's own UI writes **three** direction settings for an Arabic paragraph. All
three must be present. A paragraph-level `<w:bidi/>` alone only flips page layout
and the paragraph-mark anchor — it does **not** reverse run-internal character
order, so parentheses still render visually reversed (`)١٢٣(` instead of
`(١٢٣)`). This was the exact defect in the user's memo: 59/59 paragraphs had
`w:bidi`, but most content runs lacked `w:rtl`.

| # | Location | Element |
| --- | --- | --- |
| 1 | `w:pPr` of every paragraph | `<w:bidi/>` |
| 2 | `w:pPr/w:rPr` (paragraph mark) | `<w:rtl/>` |
| 3 | `w:rPr` of **every** run carrying `<w:t>` | `<w:rtl/>` |

Insert `<w:rtl/>` in schema order inside `CT_RPr`: after `w:sz`/`w:szCs` (and
`w:vertAlign`) and **before** `w:cs`, `w:em`, `w:lang`, `w:eastAsianLayout`,
`w:specVanish`, `w:oMath`. Use a bare `<w:rtl/>` (never `w:val="0"`).

Repair recipe — operate on raw `word/document.xml` with `lxml` so rsids,
`proofErr` markers, bold labels and every user edit survive: for each `w:p`,
ensure `w:pPr/w:bidi`, ensure `w:pPr/w:rPr/w:rtl`, then for each `w:r` that has
a `w:t`, ensure `w:rPr/w:rtl`; re-zip copying all other members unchanged.
Verified on the user's memo: 59 paragraphs, 391 content runs + 31 paragraph
marks received `w:rtl`, zero text changes (apart from one separate `،.` typo).
Safe here because the document is pure Arabic (0 Latin/CJK characters), so
every run is genuinely RTL. If a run contained a real Latin token, treat it as
a separate case rather than blanket-stamping it.

### 6.2 Editing rules

- Clone an existing paragraph's `_p` element with `copy.deepcopy` and set only
  the text of its first run. This keeps `w:bidi`, font, size, spacing, and bold
  labels intact.
- Do not rebuild paragraphs from scratch inside a user-formatted file.
- When a new paragraph must be created, copy a same-role paragraph (heading,
  justified body, centered data line, list item) as its template.
- Set text by editing `run.text`; avoid `paragraph.text = …` because it discards
  run-level formatting and mixed bold labels.
- If a fresh document must be generated, apply the full cascade of §6.1
  (`w:bidi` + paragraph-mark `w:rtl` + run-level `w:rtl`) and set
  `<w:rFonts w:ascii="Sakkal Majalla" w:hAnsi="Sakkal Majalla" w:cs="Sakkal Majalla"/>`,
  `w:sz=28`, `w:szCs=28` on every run.

## 7. Insertion recipe (safe, formatting-preserving)

```python
import copy
from docx import Document
from docx.text.paragraph import Paragraph

def set_text(p, text):
    runs = p.runs
    for r in runs[1:]:
        r._element.getparent().remove(r._element)
    (runs[0] if runs else p.add_run()).text = text

def clone_after(anchor, template, text):
    new = copy.deepcopy(template._p)
    anchor._p.addnext(new)
    p = Paragraph(new, anchor._parent)
    set_text(p, text)
    return p

def clone_before(anchor, template, text):
    new = copy.deepcopy(template._p)
    anchor._p.addprevious(new)
    p = Paragraph(new, anchor._parent)
    set_text(p, text)
    return p
```

Insert in the correct sequence: when inserting two paragraphs before the same
anchor, insert the **body first**, then the **heading before the body**.

## 8. Filing draft vs internal report

- Filing memo: formal, evidence-bound, no internal caveats, no فوائس, one amount.
- Internal pre-signature report: separate DOCX, clearly marked
  `مستند داخلي للمراجعة – غير معد للتقديم أمام المحكمة`. It is where conflicts,
  calculation mismatches, missing evidence, deadline risk and procedural
  admissibility risk (e.g. المادة ٤٠) are recorded.
- Never mix the two: do not put internal warnings in the filing draft, and do
  not omit them from the internal report.

## 9. Final verification checklist

- [ ] A4, margins and 1.4 line spacing unchanged.
- [ ] Sakkal Majalla 14 pt on every run, including newly inserted ones.
- [ ] Bold section headings; justified argument paragraphs; 3 pt list spacing.
- [ ] Case number, daira, judgment date consistent across all sections.
- [ ] Every ground and section numbered once, in sequence.
- [ ] `(`/`)` balanced and logically ordered in every paragraph, and every run
      with `<w:t>` carries `<w:rtl/>` (full RTL cascade of §6.1 — otherwise the
      parentheses display reversed).
- [ ] Arabic-Indic numerals used consistently; amount `١٢٫٤٢٧٫٧٧` intact.
- [ ] No Latin/CJK stray tokens, no فوائس, no new monetary claim.
- [ ] Original evidence files and any existing `لائحة الدعوي\مذكرة.docx` untouched.
- [ ] Internal report updated with any new conflict introduced by edits.
