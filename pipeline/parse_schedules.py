import pdfplumber, re, json
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent          # the repository folder
SRC = ROOT / "source_files"                           # put the official PDFs and the Top-100 XLS here (see pipeline/README.md)

B=str(SRC/'Annex_2B_Oman_Goods_Schedule.pdf')
A=str(SRC/'Annex_2A_India_Goods_Schedule.pdf')
def text(args):
    f,i=args
    with pdfplumber.open(f) as p: return i+1,(p.pages[i].extract_text(x_tolerance=1.5,y_tolerance=3) or '')
def pages(f):
    with pdfplumber.open(f) as p: n=len(p.pages)
    with Pool(2) as pool: return pool.map(text,[(f,i) for i in range(n)])
if __name__=='__main__':
    for name,f in (('2B',B),('2A',A)):
        json.dump(pages(f),open(f'raw_{name}.json','w')); print(name,'done')
