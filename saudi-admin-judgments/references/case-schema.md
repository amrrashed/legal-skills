# Case JSON schema

Use UTF-8 JSON. Unknown values are `null`; do not guess.

```json
{
  "source": {"title": null, "url": null, "file": null, "official": true, "retrieved_at": null, "sha256": null},
  "document_quality": {"method": "embedded_text|ocr|web", "ocr_languages": ["ara", "eng"], "overall_confidence": "high|medium|low", "manual_review_pages": []},
  "case": {"case_number": null, "case_date_hijri": null, "case_date_gregorian": null, "court": null, "city": null, "circuit": null, "classification": null},
  "first_instance": {"judgment_number": null, "judgment_date_hijri": null, "outcome": null},
  "appeal": {"court": null, "judgment_number": null, "judgment_date_hijri": null, "outcome": null, "finality": null},
  "parties": {"claimant": null, "defendant": null, "anonymized": true},
  "facts": [], "claims": [], "defenses": [], "procedural_history": [],
  "issues": [],
  "authorities": [{"type": "statute|regulation|principle|other", "title": null, "article": null, "quoted_text": null, "status_checked_on": null, "status": "current|amended|repealed|unknown"}],
  "reasoning": [],
  "holding": [],
  "quotes": [{"text": null, "section": null, "page": null, "speaker": "court|claimant|defendant|other", "confidence": "high|medium|low"}],
  "research_notes": [], "warnings": []
}
```
