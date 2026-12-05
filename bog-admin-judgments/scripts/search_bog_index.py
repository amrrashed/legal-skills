import argparse, json, re, sys
from pathlib import Path
from collections import Counter

def norm(s):
    s = (s or '').lower()
    s = re.sub(r'[أإآ]', 'ا', s)
    s = re.sub(r'ة', 'ه', s)
    s = re.sub(r'ى', 'ي', s)
    s = re.sub(r'ؤ|ئ', 'ء', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s

def tokens(s):
    s = norm(s)
    return [t for t in re.split(r'[^\wء-ي]+', s, flags=re.UNICODE) if len(t) > 1]

def score_chunk(qtoks, text):
    nt = norm(text)
    c = Counter(tokens(text))
    score = 0.0
    matched = []
    for t in qtoks:
        if not t: continue
        tf = c.get(t, 0)
        if tf:
            score += 1 + min(tf, 5) * 0.2
            matched.append(t)
        elif t in nt:
            score += 0.6
            matched.append(t)
    # phrase bonus
    phrase = ' '.join(qtoks)
    if phrase and phrase in nt:
        score += 2.0
    return score, matched

def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument('--query', required=True)
    ap.add_argument('--top', type=int, default=15)
    ap.add_argument('--index', default=r'C:\Users\amr_r\.config\opencode\skills\bog-admin-judgments\data\bog_precedents_index.jsonl')
    args = ap.parse_args()
    p = Path(args.index)
    if not p.exists():
        print('INDEX_NOT_FOUND', p); sys.exit(1)
    qtoks = tokens(args.query)
    if not qtoks:
        print('EMPTY_QUERY'); sys.exit(1)
    rows = []
    with p.open(encoding='utf-8') as f:
        for line in f:
            line=line.strip()
            if not line: continue
            rec=json.loads(line)
            s, matched = score_chunk(qtoks, rec.get('text','') + ' ' + rec.get('name','') + ' ' + rec.get('subject',''))
            if s > 0:
                rec['_score']=s
                rec['_matched']=matched[:12]
                rows.append(rec)
    rows.sort(key=lambda r:r['_score'], reverse=True)
    seen = set()
    out=[]
    for r in rows:
        k = (r.get('path'), r.get('start_page'), r.get('end_page'))
        if k in seen: continue
        seen.add(k); out.append(r)
        if len(out)>=args.top: break
    for i,r in enumerate(out,1):
        snippet = re.sub(r'\s+',' ', r.get('text',''))[:320]
        print(f"[{i}] score={r['_score']:.2f} kind={r.get('source_kind')} pages={r.get('start_page')}-{r.get('end_page')}")
        print(f"    name={r.get('name')}")
        print(f"    path={r.get('path')}")
        print(f"    matched={','.join(r.get('_matched',[]))}")
        print(f"    snippet={snippet}")
        print()

if __name__ == '__main__':
    main()
