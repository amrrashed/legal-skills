#!/usr/bin/env python3
import argparse, hashlib, html, json, re, shutil, subprocess, sys
from pathlib import Path

def run(cmd):
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode: raise RuntimeError(p.stderr.strip() or 'command failed')
    return p.stdout

def normalize(s):
    trans = str.maketrans('۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩', '01234567890123456789')
    s = html.unescape(s).translate(trans).replace('\u0640','')
    return re.sub(r'[ \t]+', ' ', re.sub(r'\n{3,}', '\n\n', s)).strip()

def extract(path, work):
    ext = path.suffix.lower(); method='plain'
    if ext == '.pdf':
        if not shutil.which('pdftotext'): raise RuntimeError('Install poppler-utils (pdftotext).')
        raw = run(['pdftotext','-layout',str(path),'-'])
        if len(re.sub(r'\s','',raw)) < 250:
            if not (shutil.which('pdftoppm') and shutil.which('tesseract')):
                raise RuntimeError('Scanned PDF detected. Install poppler-utils, tesseract-ocr, and Arabic language data.')
            imgdir=work/'pages'; imgdir.mkdir(exist_ok=True)
            run(['pdftoppm','-r','350','-png',str(path),str(imgdir/'page')])
            chunks=[]
            for img in sorted(imgdir.glob('page-*.png')):
                chunks.append(run(['tesseract',str(img),'stdout','-l','ara+eng','--psm','6']))
            raw='\n\n'.join(chunks); method='ocr'
        else: method='embedded_text'
    elif ext in {'.png','.jpg','.jpeg','.tif','.tiff','.webp'}:
        if not shutil.which('tesseract'): raise RuntimeError('Install tesseract-ocr with Arabic language data.')
        raw=run(['tesseract',str(path),'stdout','-l','ara+eng','--psm','6']); method='ocr'
    elif ext in {'.html','.htm'}:
        text=path.read_text(encoding='utf-8',errors='replace')
        raw=re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style).*?>.*?</\\1>',' ',text)); method='html'
    elif ext == '.docx':
        try:
            from docx import Document
        except ImportError: raise RuntimeError('Install python-docx for DOCX input.')
        raw='\n'.join(p.text for p in Document(path).paragraphs); method='docx'
    else: raw=path.read_text(encoding='utf-8',errors='replace')
    return raw, method

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('input'); ap.add_argument('--out-dir',default='extracted')
    a=ap.parse_args(); src=Path(a.input); out=Path(a.out_dir); out.mkdir(parents=True,exist_ok=True)
    raw,method=extract(src,out)
    (out/'raw_text.txt').write_text(raw,encoding='utf-8')
    (out/'normalized_text.txt').write_text(normalize(raw),encoding='utf-8')
    meta={'source_file':str(src),'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'method':method,'characters':len(raw)}
    (out/'extraction.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(meta,ensure_ascii=False))
if __name__=='__main__': main()
