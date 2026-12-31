import pandas as pd, re, sqlite3, datetime as dt, json
oc=pd.read_pickle('oc.pkl'); b2=pd.read_pickle('b2.pkl'); a2=pd.read_pickle('a2.pkl'); top=pd.read_pickle('top.pkl')
EIF=dt.date(2026,6,1); TODAY=dt.date.today()
IND_MEAN={'A':'A - duty free from 1 Jun 2026','B':'B - phased to 0% by 1 Jun 2030','C':'C - phased to 0% by 1 Jun 2035',
          'X':'X - excluded from CEPA (MFN applies)','E':'E - prohibited/restricted in Oman (no preference)','':'Not stated in Customs tariff'}
# anti-dumping / producer-specific duty in description
def ad(d):
    m=re.match(r'^\s*(\d+\.\d+)%\s',d or '')
    return f'{m.group(1)}%' if m and float(m.group(1))>0 else ''
oc['additional_duty_note']=[('Anti-dumping/additional duty '+ad(d)+' (producer-specific - see Oman tariff)') if ad(d) else '' for d in oc.desc]
oc['desc']=[re.sub(r'^\s*\d+\.\d+%\s*','',d) for d in oc.desc]
# 6-digit fallback to 2B
b6=b2.groupby(b2.hs8.str[:6]).oman_cepa_category.agg(lambda s: ', '.join(sorted(set(s))))
miss=oc.oman_cepa_category.isna()
oc.loc[miss,'annex_2b_hs6']=oc.loc[miss,'hs6'].map(b6)
def check(r):
    i=r.IND; c=r.oman_cepa_category
    if pd.isna(c):
        c6=r.annex_2b_hs6
        if pd.isna(c6): return 'Not in Annex 2B (even at HS6)'
        if i and i==c6: return 'Match at HS6 (national split)'
        if i in('X','E') and not any(x in c6 for x in 'ABC'): return 'Match at HS6 (excluded)'
        return f'Review: Customs {i or "blank"} vs 2B(HS6) {c6}'
    if not i: return 'IND blank in Customs tariff'
    if i==c: return 'Match'
    if i=='X' and c not in('A','B','C'): return 'Match (excluded)'
    if i=='E': return 'Oman prohibits/restricts (overrides 2B '+c+')'
    if i=='A' and c=='Prohibited': return 'Review: 2B lists as Prohibited'
    return f'MISMATCH: Customs {i} vs 2B {c}'
oc['cross_check']=oc.apply(check,axis=1)
oc['ind_category_meaning']=oc.IND.map(IND_MEAN).fillna(oc.IND)
def rate_num(s):
    m=re.match(r'^(\d+(\.\d+)?)%?$',str(s).strip()); return float(m.group(1)) if m else None
def oman_duty(cat,gd,on):
    base=rate_num(gd)
    if cat=='A': return 0.0
    if cat in('B','C') and base is not None:
        steps=5 if cat=='B' else 10
        yrs=on.year-2026-(1 if (on.month,on.day)<(6,1) else 0)
        return round(max(0.0,base*(steps-1-yrs)/steps),2)
    return base
oc['cepa_duty_today_pct']=[oman_duty(c,g,TODAY) for c,g in zip(oc.IND,oc.general_duty)]
# India side
def ind_duty(mod,mfn,on):
    base=rate_num(mfn); mod=mod or ''
    if base is None: return None
    yrs=on.year-2026-(1 if (on.month,on.day)<(6,1) else 0)
    if mod.startswith('TEI'): return 0.0
    m=re.match(r'TEP over (\d+) years',mod)
    if m: n=int(m.group(1)); return round(max(0.0,base*(n-1-yrs)/n),2)
    m=re.match(r'TR of (\d+)% over (\d+) years',mod)
    if m:
        cut=int(m.group(1))/100; n=int(m.group(2)); done=min(yrs+1,n)/n
        return round(base*(1-cut*done),2)
    if mod.startswith('EXC'): return base
    return None
a2['cepa_duty_today_pct']=[ind_duty(m,f,TODAY) for m,f in zip(a2.modality,a2.mfn)]
a2['desc']=a2.desc.str.strip()
for d in (oc,a2): d.columns=[str(c) for c in d.columns]
oc.to_pickle('oc2.pkl'); a2.to_pickle('a2b.pkl')
con=sqlite3.connect('cepa_master.db')
oc.to_sql('oman_tariff',con,if_exists='replace',index=False)
a2[['sno','hs8','desc','mfn','modality','india_cepa_type','cepa_duty_today_pct','psr_code','psr_rule','page']].to_sql('annex_2a',con,if_exists='replace',index=False)
con.close()
print(oc.cross_check.value_counts().to_string()); print('AD lines',(oc.additional_duty_note!='').sum())
print(a2.india_cepa_type.value_counts().to_string()); print('india duty None',a2.cepa_duty_today_pct.isna().sum())
