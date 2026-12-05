import argparse, csv, json, re, sys
from pathlib import Path
import os
from datetime import datetime

def read_pdf_text(path: Path, max_pages=None):
    text_pages = []
    # try pdfplumber
    try:
        import pdfplumber
        with pdfplumber.open(str(path)) as pdf:
            n = len(pdf.pages)
            lim = min(n, max_pages) if max_pages else n
            for i in range(lim):
                t = pdf.pages[i].extract_text() or ''
                text_pages.append((i+1, t))
        joined = '\n'.join(t for _,t in text_pages).strip()
        if len(joined) > 200:
            return text_pages, 'pdfplumber'
    except Exception:
        pass
    # fallback pypdf
    try:
        from pypdf import PdfReader
        r = PdfReader(str(path))
        n = len(r.pages)
        lim = min(n, max_pages) if max_pages else n
        for i in range(lim):
            t = r.pages[i].extract_text() or ''
            text_pages.append((i+1, t))
        return text_pages, 'pypdf'
    except Exception:
        pass
    return [], 'none'

def normalize(s):
    s = s or ''
    s = re.sub(r'\s+', ' ', s).strip()
    return s

def extract_fields(text):
    t = text
    def find(pat):
        m = re.search(pat, t)
        return normalize(m.group(1)) if m else ''
    case = find(r'(?:رقم\s*الدعوى|الدعوى\s*رقم)\s*[:：]?\s*([\d/]+)')
    appeal = find(r'(?:رقم\s*الاستئناف|الاستئناف\s*رقم)\s*[:：]?\s*([\d/]+)')
    date = find(r'(?:تاريخ\s*الحكم|تاريخ\s*الجلسة|صدر\s*في)\s*[:：]?\s*([0-9]{1,2}/[0-9]{1,2}/[0-9]{4}|[0-9]{4}/[0-9]{1,2}/[0-9]{1,2})')
    court = find(r'(المحكمة\s+الإدارية[\s\wء-ي]+?|محكمة\s+الاستئناف\s+الإدارية[\s\wء-ي]+?|ديوان\s+المظالم)')
    subject = find(r'(?:الموضوع|موضوع\s*الدعوى)\s*[:：]?\s*(.{10,120})')
    return {'case_no': case, 'appeal_no': appeal, 'date': date, 'court': court[:120], 'subject': subject[:180]}

def chunk_text(text_pages, chunk_chars=1800, overlap=200):
    chunks = []
    buf = ''
    start_page = None
    end_page = None
    for pg, t in text_pages:
        t = normalize(t)
        if not t:
            continue
        if start_page is None: start_page = pg
        end_page = pg
        buf = (buf + ' ' + t).strip()
        while len(buf) >= chunk_chars:
            chunk = buf[:chunk_chars]
            chunks.append({'start_page': start_page, 'end_page': end_page, 'text': chunk})
            buf = buf[chunk_chars-overlap:]
            start_page = end_page
    if buf.strip():
        chunks.append({'start_page': start_page or 1, 'end_page': end_page or start_page or 1, 'text': buf.strip()})
    return chunks

def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument('--workspace', default=r'E:\اوراق خاصة والسيرة الذاتية\اوراق المحامي والقضية\اوراق المحامي والقضية')
    ap.add_argument('--outdir', default=str(Path(__file__).resolve().parents[1] / 'data'))
    ap.add_argument('--max-pages', type=int, default=0)
    args = ap.parse_args()
    ws = Path(args.workspace)
    outdir = Path(args.outdir); outdir.mkdir(parents=True, exist_ok=True)

    sources = []
    # local judgments
    k = ws / 'كل الأحكام'
    if k.exists():
        for p in k.rglob('*.pdf'):
            sources.append(('local_judgment', p))
    # BoG precedents PDF
    bog_pdf = Path(os.environ.get('BOG_SAWABIQ_PDF', str(Path.home() / 'bog_sawabiq_full.pdf')))
    if bog_pdf.exists():
        sources.append(('bog_precedents_pdf', bog_pdf))
    # also user-supplied collection if present
    for name in ['مجموعة احكام ضد الجامعة.pdf']:
        for p in ws.rglob(name):
            sources.append(('user_collection', p))

    seen = set()
    uniq = []
    for kind, p in sources:
        rp = str(p.resolve())
        if rp.lower() in seen: continue
        seen.add(rp.lower()); uniq.append((kind,p))

    jsonl = outdir / 'bog_precedents_index.jsonl'
    csvp = outdir / 'bog_precedents_index.csv'
    summary = []
    with jsonl.open('w', encoding='utf-8') as jf:
        for kind, p in uniq:
            pages, engine = read_pdf_text(p, max_pages=args.max_pages or None)
            full = '\n'.join(t for _,t in pages)
            fields = extract_fields(full[:20000])
            chunks = chunk_text(pages)
            rec_base = {
                'source_kind': kind,
                'path': str(p),
                'name': p.name,
                'engine': engine,
                'pages': len(pages),
                **fields,
                'indexed_at': datetime.now().isoformat(timespec='seconds'),
            }
            for i, ch in enumerate(chunks):
                rec = {**rec_base, 'chunk_id': i, **ch}
                jf.write(json.dumps(rec, ensure_ascii=False) + '\n')
            summary.append({**rec_base, 'chunks': len(chunks), 'chars': len(full)})

    with csvp.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['source_kind','name','path','pages','chunks','chars','case_no','appeal_no','date','court','subject','engine','indexed_at'])
        w.writeheader(); w.writerows(summary)

    rep = outdir.parent / 'references' / 'index-summary.md'
    rep.parent.mkdir(parents=True, exist_ok=True)
    lines = ['# BoG Index Summary', '', f'- Indexed at: {datetime.now().isoformat(timespec="seconds")}', f'- Sources: {len(summary)}', f'- JSONL: `{jsonl}`', f'- CSV: `{csvp}`', '', '| kind | name | pages | chunks | case | appeal | court |', '|---|---|---:|---:|---|---|---|']
    for s in summary:
        lines.append(f"| {s['source_kind']} | {s['name']} | {s['pages']} | {s['chunks']} | {s['case_no']} | {s['appeal_no']} | {s['court']} |")
    rep.write_text('\n'.join(lines)+'\n', encoding='utf-8')
    print(f'indexed_sources={len(summary)}')
    print(f'jsonl={jsonl}')
    print(f'csv={csvp}')
    print(f'summary={rep}')

if __name__ == '__main__':
    main()
