import json,re,sqlite3,collections
import pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent          # the repository folder
SRC = ROOT / "source_files"                           # put the official PDFs and the Top-100 XLS here (see pipeline/README.md)

R=json.load(open('oman_customs_raw.json'))
S=json.load(open('schedules.json')); PSR=json.load(open('psr_final.json'))
AR=re.compile(r'[؀-ۿ]')
def norm_rate(r):
    r=r or ''
    t=re.sub(r'[؀-ۿ]','',r).replace(' ','').upper()
    if 'PROHIBIT' in t or 'PROHIBIT' in ''.join(sorted(t)) or re.search(r'P.?R.?O.?H.?I.?B',t): return 'Prohibited'
    m=re.fullmatch(r'\s*(\d+(\.\d+)?)%\s*',r)
    if m: return m.group(1)+'%'
    if 'PROTE' in t or 'PROT' in t: return 'Protection duty (see tariff)'
    if 'KG' in t or 'RO' in t: return 'Specific duty (see tariff)'
    if re.search(r'[؀-ۿ]',r): return 'Restricted (see tariff)'
    return r.strip() or ''
# ---- Oman customs 12-digit with heading context
rows=[];head4='';headtxt={};ctxbuf=[]
for r in R:
    if not r['code']:
        if r.get('heading'): head4=r['heading']; headtxt[head4]=r.get('ctx','')
        elif r.get('ctx'): ctxbuf=(ctxbuf+[r['ctx']])[-3:]
        continue
    if r.get('RATE','').startswith('For the') or re.match(r'^(of (sub)?headings)',r['eng'] or ''): continue
    c=r['code']
    rows.append(dict(hs12=c,hs8=c[:8],hs6=c[:6],hs4=c[:4],ch=c[:2],desc=(r['eng'] or '').strip(' :'),
        heading=headtxt.get(f'{c[:2]}.{c[2:4]}',''),ctx=' '.join(ctxbuf[-1:]),
        general_duty=norm_rate(r.get('RATE')),IND=r.get('IND') or '',EFTA=r.get('EFTA') or '',SG=r.get('SG') or '',USA=r.get('USA') or '',page=r['page']))
    ctxbuf=[]
oc=pd.DataFrame(rows).drop_duplicates('hs12')
b2=pd.DataFrame(S['2B']); a2=pd.DataFrame(S['2A'])
def b_mod(m,desc):
    if m in('A','B','C'): return m
    if m=='Prohibited': return 'Prohibited'
    if 'special goods' in (desc or ''): return 'Special goods (excluded)'
    return 'Excluded (no concession)'
b2['oman_cepa_category']=[b_mod(m,d) for m,d in zip(b2.modality,b2.desc)]
b2['mfn']=b2.apply(lambda r: r.mfn or (re.search(r'(\d+%)',r.desc).group(1) if re.search(r'(\d+%)',r.desc or '') else ''),axis=1)
b2['desc']=b2.desc.str.replace(r'\s*\d+%\s*special goods','',regex=True).str.replace(r'\s*\d+%$','',regex=True)
# fill empty Oman customs desc from 2B
bdesc=dict(zip(b2.hs8,b2.desc.str.strip(' -')))
oc['desc']=[d if d and len(d)>2 else (bdesc.get(h8) or ctx or '') for d,h8,ctx in zip(oc.desc,oc.hs8,oc.ctx)]
oc=oc.merge(b2[['hs8','mfn','oman_cepa_category','page']].rename(columns={'mfn':'mfn_2B','page':'page_2B'}),on='hs8',how='left')
IND_MEAN={'A':'A','B':'B','C':'C','X':'Excluded','E':'Excluded/Exempt (E)'}
def check(r):
    i,c=r.IND,r.oman_cepa_category
    if pd.isna(c): return 'HS8 not in Annex 2B'
    if not i: return 'IND blank in Customs tariff'
    if i==c: return 'Match'
    if i in('X','E') and not c in ('A','B','C'): return 'Match (excluded)'
    if i=='A' and c=='Prohibited': return 'Check: Prohibited in 2B'
    return f'MISMATCH (Customs {i} vs 2B {c})'
oc['cross_check']=oc.apply(check,axis=1)
# ---- India 2A
def a_cat(m):
    m=m or ''
    if m.startswith('TEI'): return 'Immediate elimination'
    if m.startswith('TEP'): return 'Phased elimination'
    if m.startswith('TRQ') or 'TRQ' in m: return 'Tariff rate quota'
    if m.startswith('TR'): return 'Tariff reduction'
    if m.startswith('EXC'): return 'Excluded'
    return 'See PDF'
a2['india_cepa_type']=a2.modality.map(a_cat)
def a_mfn(r):
    if r.mfn: return r.mfn
    m=re.search(r'(\d+(\.\d+)?%?\s*(or\s*)?Rs\.?.*|Rs\.? ?\d+.*)$',r.desc or '')
    return m.group(0) if m else 'See PDF'
a2['mfn']=a2.apply(a_mfn,axis=1)
a2['desc']=a2.desc.str.replace(r'\s*(\d+(\.\d+)?%?\s*(or\s*)?Rs\.?.*|Rs\.? ?\d+.*)$','',regex=True)
# ---- PSR lookup
psr=pd.DataFrame(PSR)
def psr_for(hs):
    hs6,hs4,ch=hs[:6],hs[:4],int(hs[:2]); best=None;score=-1
    for p in PSR:
        c=p['code'].replace('ex ','')
        s=-1
        if re.fullmatch(r'\d{6}',c) and c==hs6: s=3
        elif re.fullmatch(r'\d{4}',c) and c==hs4: s=2
        elif re.fullmatch(r'\d{4}-\d{4}',c):
            a,b=c.split('-'); s=2 if a<=hs4<=b else -1
        elif c.startswith('Chapter') and int(c.split()[1])==ch: s=1
        if s>score: best,score=p,s
    return (best['code'],best['rule']) if best else ('','No specific PSR listed - check Annex 3B')
cache={}
def psr6(h):
    if h[:6] not in cache: cache[h[:6]]=psr_for(h)
    return cache[h[:6]]
oc[['psr_code','psr_rule']]=[psr6(h) for h in oc.hs12]
a2[['psr_code','psr_rule']]=[psr6(h) for h in a2.hs8]
# ---- top 100
t=pd.read_excel(SRC/'Indias_Top_100_exports_to_Oman.xls',header=2)
t.columns=['sno','hs8','commodity','fy2425','fy2526','growth']; t=t.dropna(subset=['hs8'])
t['hs8']=t.hs8.astype(str).str.replace(r'\.0$','',regex=True).str.zfill(8)
out=[]
for _,r in t.iterrows():
    sub=oc[oc.hs6==r.hs8[:6]]; bsub=b2[b2.hs8.str[:6]==r.hs8[:6]]
    ic=sorted(set(sub.IND)-{''}); bc=sorted(set(bsub.oman_cepa_category))
    gd=sorted(set(sub.general_duty)-{''})
    if sub.empty: status='No Oman tariff line at HS6'
    elif set(ic)<= {'A'} and set(bc)<={'A'}: status='Match - duty free (A)'
    elif all(x in('A','B','C') for x in ic) and set(ic)==set(bc): status='Match'
    else: status='Review'
    out.append(dict(sno=int(r.sno),india_hs8=r.hs8,commodity=r.commodity,export_2025_26_usd_mn=r.fy2526,
        oman_lines_at_hs6=len(sub),oman_customs_IND_category=', '.join(ic) or '-',annex_2B_category=', '.join(bc) or '-',
        oman_general_duty=', '.join(gd) or '-',cepa_duty_now='0%' if ic==['A'] else ('phased' if ic else '-'),
        cross_check=status,psr_rule=psr6(r.hs8)[1],oman_hs12_examples=', '.join(sub.hs12.head(3))))
top=pd.DataFrame(out)
# ---- save
con=sqlite3.connect('cepa_master.db')
oc.to_sql('oman_tariff',con,if_exists='replace',index=False)
b2[['sno','hs8','desc','mfn','modality','oman_cepa_category','page']].to_sql('annex_2b',con,if_exists='replace',index=False)
a2[['sno','hs8','desc','mfn','modality','india_cepa_type','psr_code','psr_rule','page']].to_sql('annex_2a',con,if_exists='replace',index=False)
psr.to_sql('psr',con,if_exists='replace',index=False); top.to_sql('top100',con,if_exists='replace',index=False)
con.close()
oc.to_pickle('oc.pkl'); b2.to_pickle('b2.pkl'); a2.to_pickle('a2.pkl'); top.to_pickle('top.pkl')
print('oman',len(oc)); print(oc.cross_check.value_counts().to_string()); print(top.cross_check.value_counts().to_string())
print(oc.general_duty.value_counts().head(10).to_string())
