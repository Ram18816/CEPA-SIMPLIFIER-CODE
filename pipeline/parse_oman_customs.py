import pdfplumber, re, json
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent          # the repository folder
SRC = ROOT / "source_files"                           # put the official PDFs and the Top-100 XLS here (see pipeline/README.md)

F=str(SRC/'oman_customs.pdf')
AR=re.compile(r'[؀-ۿ]')
def cluster(words, tol=2.5):
    lines=[]
    for w in sorted(words,key=lambda w:w['top']):
        if lines and abs(w['top']-lines[-1]['top'])<=tol: lines[-1]['w'].append(w)
        else: lines.append({'top':w['top'],'w':[w]})
    return lines
def page_rows(i):
    out=[]
    with pdfplumber.open(F) as p:
        ws=p.pages[i].extract_words(x_tolerance=1.5)
    codew=[w for w in ws if w['x0']>=640 and re.fullmatch(r'\d{2}',w['text'])]
    anchors=[]
    for L in cluster(codew):
        ds=sorted(L['w'],key=lambda w:w['x0'])
        code=''.join(w['text'] for w in ds)
        if len(code)==12: anchors.append({'top':L['top'],'code':code,'eng':[], 'cat':{}})
    rest=[w for w in ws if w not in codew]
    ctx=[]
    for w in rest:
        a=min(anchors,key=lambda a:abs(a['top']-w['top']),default=None)
        if a and abs(a['top']-w['top'])<=4:
            x,t=w['x0'],w['text']
            if 150<=x<175: a['cat']['IND']=t
            elif 175<=x<200: a['cat']['EFTA']=t
            elif 200<=x<222: a['cat']['SG']=t
            elif 222<=x<243: a['cat']['USA']=t
            elif 243<=x<278: a['cat']['RATE']=(a['cat'].get('RATE','')+' '+t).strip()
            elif 278<=x<640 and not AR.search(t): a['eng'].append(w)
        else:
            ctx.append(w)
    for a in anchors:
        eng=' '.join(w['text'] for w in sorted(a['eng'],key=lambda w:w['x0']))
        out.append(dict(page=i+1,top=a['top'],code=a['code'],eng=re.sub(r'\s+',' ',eng).strip(),**a['cat']))
    # context lines (headings without a 12-digit code), English part only
    for L in cluster(ctx):
        ds=sorted(L['w'],key=lambda w:w['x0'])
        eng=' '.join(w['text'] for w in ds if 240<=w['x0']<640 and not AR.search(w['text']))
        head=[w['text'] for w in ds if w['x0']>=640 and re.fullmatch(r'\d{2}\.\d{2}',w['text'])]
        if eng or head:
            out.append(dict(page=i+1,top=L['top'],code='',ctx=re.sub(r'\s+',' ',eng).strip(),heading=head[0] if head else ''))
    out.sort(key=lambda r:r['top'])
    return out
if __name__=='__main__':
    with pdfplumber.open(F) as p: n=len(p.pages)
    with Pool(2) as pool: res=pool.map(page_rows, range(n))
    json.dump([r for pr in res for r in pr], open('oman_customs_raw.json','w'))
