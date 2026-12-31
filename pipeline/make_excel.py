import pandas as pd, json, datetime as dt
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
oc=pd.read_pickle('oc2.pkl'); a2=pd.read_pickle('a2b.pkl'); b2=pd.read_pickle('b2.pkl'); top=pd.read_pickle('top.pkl')
psr=pd.DataFrame(json.load(open('psr_final.json')))
# refresh top100 with final cross-check wording + anti-dumping
ad=oc.groupby('hs6').additional_duty_note.agg(lambda s: 'Yes - producer-specific' if (s!='').any() else '')
top['anti_dumping_at_hs6']=top.india_hs8.str[:6].map(ad).fillna('')
fmt=lambda h: f'{h[:4]}.{h[4:6]}.{h[6:8]}.{h[8:10]}.{h[10:]}' if len(h)==12 else f'{h[:4]}.{h[4:6]}.{h[6:]}'
O=pd.DataFrame({'HS Code (12-digit)':oc.hs12.map(fmt),'HS8':oc.hs8,'Description (Oman Customs)':oc.full_desc,
 'General Duty (Oman)':oc.general_duty,'India CEPA Category (Oman Customs)':oc.IND,'Category Meaning':oc.ind_category_meaning,
 'CEPA Duty Today %':oc.cepa_duty_today_pct,'Annex 2B Category (HS8)':oc.oman_cepa_category.fillna(''),
 'Annex 2B Category (HS6, if HS8 split)':oc.get('annex_2b_hs6',pd.Series('',index=oc.index)).fillna(''),
 'Cross-check':oc.cross_check,'Additional / Anti-dumping Duty':oc.additional_duty_note,
 'PSR (Rule of Origin)':oc.psr_rule,'PSR Ref':oc.psr_code,'EFTA':oc.EFTA,'Singapore':oc.SG,'USA':oc.USA,'Tariff PDF Page':oc.page})
B=pd.DataFrame({'S.No':b2.sno,'HS8':b2.hs8,'Description':b2.desc,'MFN (2022)':b2.mfn,'Modality':b2.modality,'Oman CEPA Category':b2.oman_cepa_category,'PDF Page':b2.page})
A=pd.DataFrame({'S.No':a2.sno,'HS8':a2.hs8,'Description':a2.desc,'MFN (2022)':a2.mfn,'Modality':a2.modality,'Type':a2.india_cepa_type,'Est. CEPA Duty Today %':a2.cepa_duty_today_pct,'PSR (Rule of Origin)':a2.psr_rule,'PSR Ref':a2.psr_code,'PDF Page':a2.page})
T=top.rename(columns={'sno':'S.No','india_hs8':'India HS8','commodity':'Commodity','export_2025_26_usd_mn':'Exports 2025-26 (US$ mn)','oman_lines_at_hs6':'Oman lines at HS6','oman_customs_IND_category':'Oman Customs IND Category','annex_2B_category':'Annex 2B Category','oman_general_duty':'Oman General Duty','cepa_duty_now':'CEPA Duty Now','cross_check':'Cross-check','psr_rule':'PSR (Rule of Origin)','oman_hs12_examples':'Oman 12-digit examples','anti_dumping_at_hs6':'Anti-dumping at HS6'})
R=O[~O['Cross-check'].str.startswith(('Match','Oman prohibits'))]
P=psr[['code','description','rule','verified']].rename(columns={'code':'HS / Chapter','description':'Description','rule':'Product Specific Rule','verified':'Verification'}).fillna('')
ROO=pd.DataFrame([
 ('Origin criteria (Art. 3.3)','Wholly obtained (Art. 3.4) OR sufficient working per the Product Specific Rule (Annex 3B).'),
 ('Value addition (Art. 3.3)','Build-down: (FOB - non-originating materials)/FOB x100, or Build-up: (originating materials + direct labour + direct overhead)/FOB x100. Final manufacture must occur in the exporting Party.'),
 ('De minimis (Art. 3.5)','Non-originating materials failing the CTC still qualify if <=10% of FOB/Ex-Works value (textiles Ch. 50-63: <10% of weight or value).'),
 ('Minimal operations (Art. 3.6)','Preservation, repacking, cleaning, simple combining/labelling, cutting to length etc. do NOT confer origin.'),
 ('Bilateral cumulation (Art. 3.7)','Inputs originating in the other Party count as originating.'),
 ('Direct consignment (Art. 3.12)','Ship directly, or via non-Parties only under customs control with no operations beyond unloading/reloading/preservation.'),
 ('Proof of origin','Certificate of Origin (paper or electronic with QR code), in English, valid 12 months from issue, one import declaration per certificate.'),
 ('Issuance timing (Art. 3.14)','Issued before or within 5 working days of export; may be issued retrospectively within 12 months of shipment (marked ISSUED RETROSPECTIVELY).'),
 ('PSR codes (Annex 3B)','WO = wholly obtained; CC = change of chapter (2-digit); CTH = change of heading (4-digit); CTSH = change of sub-heading (6-digit); VA x% = value addition; Melt and pour = iron/steel 7206-7229.'),
 ('India: certificate filing','India issues e-Certificates of Origin via trade.gov.in ("India Oman CEPA").'),
],columns=['Topic','Rule (summarised from CEPA Chapter 3)'])
out='CEPA_Master.xlsx'
with pd.ExcelWriter(out,engine='openpyxl') as w:
    pd.DataFrame().to_excel(w,'Summary',index=False)
    for name,df in [('Oman_Tariff_IND_2026',O),('Top100_CrossCheck',T),('Review_Items',R),('Oman_CEPA_2B',B),('India_CEPA_2A',A),('Product_Specific_Rules',P),('Rules_of_Origin',ROO)]:
        df.to_excel(w,name,index=False)
wb=load_workbook(out)
thin=Side(style='thin',color='BFBFBF')
for ws in wb.worksheets:
    if ws.title=='Summary': continue
    for c in ws[1]:
        c.font=Font(name='Arial',bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E78'); c.alignment=Alignment(wrap_text=True,vertical='center')
    ws.row_dimensions[1].height=32
    for row in ws.iter_rows(min_row=2):
        for c in row: c.font=Font(name='Arial',size=9)
    for i,col in enumerate(ws.columns,1):
        L=max(len(str(c.value or '')) for c in list(col)[:300])
        ws.column_dimensions[get_column_letter(i)].width=min(60,max(9,L*0.9))
    ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
    if ws.title=='Rules_of_Origin':
        ws.column_dimensions['B'].width=110
        for r in ws.iter_rows(min_row=2):
            for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
# Summary with live formulas
s=wb['Summary']
s['A1']='India-Oman CEPA - Master Tariff Workbook'; s['A1'].font=Font(name='Arial',bold=True,size=14,color='1F4E78')
s['A2']=f'Built {dt.date.today():%d %b %Y} from: Oman Customs Tariff 2026 (ROP DG Customs), CEPA Annex 2A & 2B, Chapter 3 Rules of Origin, Annex 3B PSR, India top-100 exports file.'
s['A2'].font=Font(name='Arial',italic=True,size=9)
rows=[('Oman Customs tariff lines (12-digit)',"=COUNTA(Oman_Tariff_IND_2026!A:A)-1"),
 ('  India category A (duty free)','=COUNTIF(Oman_Tariff_IND_2026!E:E,"A")'),
 ('  India category B (0% by 2030)','=COUNTIF(Oman_Tariff_IND_2026!E:E,"B")'),
 ('  India category C (0% by 2035)','=COUNTIF(Oman_Tariff_IND_2026!E:E,"C")'),
 ('  X - excluded','=COUNTIF(Oman_Tariff_IND_2026!E:E,"X")'),
 ('  E - prohibited/restricted in Oman','=COUNTIF(Oman_Tariff_IND_2026!E:E,"E")'),
 ('Cross-check: matches Annex 2B','=COUNTIF(Oman_Tariff_IND_2026!J:J,"Match*")+COUNTIF(Oman_Tariff_IND_2026!J:J,"Oman prohibits*")'),
 ('Cross-check: items to review','=COUNTA(Review_Items!A:A)-1'),
 ('Lines with anti-dumping / additional duty','=COUNTIF(Oman_Tariff_IND_2026!K:K,"Anti*")'),
 ('Annex 2B lines (Oman CEPA, HS8)','=COUNTA(Oman_CEPA_2B!A:A)-1'),
 ('  Annex 2B duty-free share (A+B+C)','=(COUNTIF(Oman_CEPA_2B!F:F,"A")+COUNTIF(Oman_CEPA_2B!F:F,"B")+COUNTIF(Oman_CEPA_2B!F:F,"C"))/B14'),
 ('Annex 2A lines (India CEPA, HS8)','=COUNTA(India_CEPA_2A!A:A)-1'),
 ('  India lines liberalised (not excluded)','=(B16-COUNTIF(India_CEPA_2A!F:F,"Excluded"))/B16'),
 ('Top-100 exports: match','=COUNTIF(Top100_CrossCheck!J:J,"Match*")'),
 ('Top-100 exports: review','=COUNTIF(Top100_CrossCheck!J:J,"Review")'),
 ('Product specific rules listed','=COUNTA(Product_Specific_Rules!A:A)-1')]
s['A4']='Metric'; s['B4']='Value'
for c in (s['A4'],s['B4']): c.font=Font(name='Arial',bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E78')
for i,(k,f) in enumerate(rows,5):
    s.cell(i,1,k).font=Font(name='Arial',size=10); c=s.cell(i,2,f); c.font=Font(name='Arial',size=10)
    c.number_format='0.00%' if 'share' in k or 'liberalised' in k else '#,##0'
s['A22']='Official reference figures: Oman 98.08% of tariff lines duty-free for India; India liberalises 77.79% of 12,556 lines (Govt. of India, Dec 2025).'
s['A23']='Notes: B/C and phased India duties are estimates assuming equal annual cuts each 1 June from 1 Jun 2026. CEPA rates need originating goods + CEPA certificate of origin. Confirm with Oman Customs / CBIC before relying on them.'
for a in ('A22','A23'): s[a].font=Font(name='Arial',size=9,italic=True)
s.column_dimensions['A'].width=48; s.column_dimensions['B'].width=14
wb.save(out); print('saved')
