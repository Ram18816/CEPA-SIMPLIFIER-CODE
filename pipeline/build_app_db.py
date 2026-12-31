import pandas as pd, sqlite3, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent          # the repository folder
SRC = ROOT / "source_files"                           # put the official PDFs and the Top-100 XLS here (see pipeline/README.md)

oc=pd.read_pickle('oc2.pkl'); a2=pd.read_pickle('a2b.pkl'); b2=pd.read_pickle('b2.pkl'); top=pd.read_pickle('top.pkl')
psr=pd.DataFrame(json.load(open('psr_final.json')))
ind6=a2.groupby(a2.hs8.str[:6]).desc.agg(lambda s:' '.join(dict.fromkeys(x for x in s if x and x.lower()!='other'))[:300])
b8=dict(zip(b2.hs8,b2.desc.str.strip(' -')))
oman=pd.DataFrame({'hs12':oc.hs12,'hs8':oc.hs8,'hs6':oc.hs6,'description':oc.full_desc,'general_duty':oc.general_duty,
 'ind':oc.IND,'ind_meaning':oc.ind_category_meaning,'cat_2b':oc.oman_cepa_category.fillna(''),
 'cat_2b_hs6':oc.get('annex_2b_hs6',pd.Series('',index=oc.index)).fillna(''),'mfn_2b':oc.mfn_2B.fillna(''),
 'cross_check':oc.cross_check,'additional_duty':oc.additional_duty_note,'psr_code':oc.psr_code,'psr_rule':oc.psr_rule,
 'efta':oc.EFTA,'sg':oc.SG,'usa':oc.USA,'page':oc.page})
oman['search_text']=(oman.description+' '+oman.hs8.map(b8).fillna('')+' '+oman.hs6.map(ind6).fillna('')).str.lower()
india=pd.DataFrame({'sno':a2.sno,'hs8':a2.hs8,'hs6':a2.hs8.str[:6],'description':a2.desc,'mfn':a2.mfn.astype(str),'modality':a2.modality,
 'cepa_type':a2.india_cepa_type,'psr_code':a2.psr_code,'psr_rule':a2.psr_rule,'page':a2.page})
opath=oc.groupby('hs6').path.first()
india['context']=india.hs6.map(opath).fillna('')
india['search_text']=(india.description+' '+india.context).str.lower()
top['anti_dumping_at_hs6']=top.india_hs8.str[:6].map(oc.groupby('hs6').additional_duty_note.agg(lambda s:'Yes' if (s!='').any() else '')).fillna('')
con=sqlite3.connect(ROOT/'data'/'cepa.db')
oman.to_sql('oman',con,if_exists='replace',index=False); india.to_sql('india',con,if_exists='replace',index=False)
psr[['code','description','rule']].to_sql('psr',con,if_exists='replace',index=False); top.to_sql('top100',con,if_exists='replace',index=False)
con.execute('create index if not exists io on oman(hs12)'); con.execute('create index if not exists ii on india(hs8)'); con.commit(); con.execute('vacuum'); con.close()
