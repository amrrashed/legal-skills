import argparse, json, os, re, subprocess, sys, shutil
from pathlib import Path
from datetime import datetime

def run(cmd, **kw):
    p = subprocess.run(cmd, capture_output=True, text=True, **kw)
    return p.returncode, p.stdout, p.stderr

def find_tesseract():
    for c in [os.environ.get('TESSERACT_CMD'), r'C:\Program Files\Tesseract-OCR\tesseract.exe', shutil.which('tesseract')]:
        if c and Path(c).exists():
            return str(Path(c))
    return None

def ocr_with_tesseract(img_path, lang='ara+eng', tessdata=None):
    tess = find_tesseract()
    if not tess:
        return {'status':'FAIL','error':'tesseract not found'}
    cmd = [tess, str(img_path), 'stdout', '-l', lang]
    if tessdata:
        cmd += ['--tessdata-dir', str(tessdata)]
    rc,out,err = run(cmd)
    return {'status':'OK' if rc==0 else 'FAIL','text':out,'stderr':err[:500],'engine':'tesseract'}

def downscale_for_vl(img_path, max_dim=900):
    try:
        from PIL import Image
        im = Image.open(img_path)
        w,h = im.size
        scale = min(1.0, max_dim / max(w,h))
        if scale >= 1.0:
            return img_path, None
        nw, nh = max(1,int(w*scale)), max(1,int(h*scale))
        im = im.resize((nw,nh), Image.LANCZOS)
        tmp = img_path.with_name(img_path.stem + '.vl.jpg')
        im.convert('RGB').save(tmp, 'JPEG', quality=90)
        return tmp, tmp
    except Exception:
        return img_path, None

def ocr_with_qwen_vl(img_path, model='lmstudio/qwen2-vl-2b-instruct', endpoint='http://127.0.0.1:1234/v1/chat/completions'):
    # use existing vision_check.py
    vc = Path(os.environ.get('VISION_CHECK_PY', str(Path(__file__).resolve().parents[3] / 'academic-pdf-intelligence' / 'scripts' / 'vision_check.py')))
    if not vc.exists():
        return {'status':'FAIL','error':'vision_check.py not found'}
    use_img, tmp = downscale_for_vl(Path(img_path))
    py = sys.executable
    rc,out,err = run([py, str(vc), str(use_img), '--model', model, '--endpoint', endpoint, '--timeout','180',
                      '--prompt','اقرأ النص العربي والإنجليزي في هذه الصفحة حرفياً كما يظهر، مع الحفاظ على الأسطر والجداول قدر الإمكان. إذا كانت كلمة غير واضحة اكتب [[?كلمة?]]. لا تترجم ولا تلخص.'])
    if tmp and tmp.exists():
        try: tmp.unlink()
        except Exception: pass
    try:
        obj = json.loads(out)
    except Exception:
        obj = {'status':'FAIL','raw':out[:1000],'stderr':err[:500]}
    obj['engine']='qwen_vl'
    return obj

def render_pages(pdf, outdir, dpi=200, max_pages=None):
    import fitz
    doc = fitz.open(str(pdf))
    outdir.mkdir(parents=True, exist_ok=True)
    pages = []
    n = min(doc.page_count, max_pages) if max_pages else doc.page_count
    for i in range(n):
        p = doc.load_page(i)
        pix = p.get_pixmap(matrix=fitz.Matrix(dpi/72,dpi/72), alpha=False)
        img = outdir / f'page_{i+1:04d}.png'
        pix.save(str(img))
        pages.append(img)
    doc.close()
    return pages

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pdf')
    ap.add_argument('--out', required=True)
    ap.add_argument('--engine', choices=['tesseract','qwen_vl','auto'], default='auto')
    ap.add_argument('--lang', default='ara+eng')
    ap.add_argument('--dpi', type=int, default=200)
    ap.add_argument('--max-pages', type=int, default=0)
    ap.add_argument('--tessdata')
    ap.add_argument('--qwen-model', default='lmstudio/qwen2-vl-2b-instruct')
    ap.add_argument('--endpoint', default='http://127.0.0.1:1234/v1/chat/completions')
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    pdf = Path(args.pdf)
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    imgs = render_pages(pdf, out/'pages', dpi=args.dpi, max_pages=args.max_pages or None)
    records = []
    for img in imgs:
        rec = {'image':str(img), 'page': int(re.search(r'(\d+)', img.stem).group(1))}
        if args.engine in ('tesseract','auto'):
            t = ocr_with_tesseract(img, lang=args.lang, tessdata=args.tessdata)
            rec['tesseract'] = t
            if t.get('status')=='OK' and len((t.get('text') or '').strip()) > 30:
                rec['selected']='tesseract'
                rec['text']=t.get('text','')
            elif args.engine == 'tesseract':
                rec['selected']='tesseract'; rec['text']=t.get('text','')
        if args.engine == 'qwen_vl' or (args.engine=='auto' and rec.get('selected')!='tesseract'):
            q = ocr_with_qwen_vl(img, model=args.qwen_model, endpoint=args.endpoint)
            rec['qwen_vl'] = q
            content = q.get('content','') if isinstance(q.get('content',''), str) else json.dumps(q.get('content',''), ensure_ascii=False)
            rec['selected']='qwen_vl'; rec['text']=content
        (out/'text').mkdir(exist_ok=True)
        (out/'text'/f"page_{rec['page']:04d}.txt").write_text(rec.get('text',''), encoding='utf-8')
        records.append(rec)
        print(json.dumps({'page':rec['page'],'selected':rec.get('selected'),'chars':len(rec.get('text',''))}, ensure_ascii=False))
    report = {'pdf':str(pdf),'created':datetime.now().isoformat(timespec='seconds'),'engine':args.engine,'pages':len(records),'records':records}
    (out/'ocr_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    # combined text
    combined = '\n\n'.join([f"<!-- PAGE {r['page']} -->\n{r.get('text','')}" for r in records])
    (out/'combined.txt').write_text(combined, encoding='utf-8')
    print(json.dumps({'status':'OK','out':str(out),'pages':len(records)}, ensure_ascii=False))

if __name__ == '__main__':
    main()
