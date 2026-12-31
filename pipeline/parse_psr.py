import re,glob,json
txt=[]
for f in sorted(glob.glob('ocr/psr-*.txt')): txt+=open(f).read().splitlines()
start=None
for i,l in enumerate(txt):
    if 'TABLE 1' in l.upper(): start=i; break
lines=txt[start+1:]
RULE=re.compile(r'((?:WO|CC|CTH|CTSH|VA ?\(?\d+%?\)?|Melt(?:ed)? and pour(?:ed)?|\+|or|and|,|\s)+)\s*[|:;.,\'’\)\]}i]*\s*$')
TOKEN=re.compile(r'\b(WO|CC|CTH|CTSH|VA)\b')
HEAD=re.compile(r'^\s*[\|_"\'\-\s]*(?P<code>(?:ex\.?\s*)?(?:Chapter\s+\d{1,2}|\d{4,6}(?:\s*[-–]\s*\d{4,6})?))\s+(?P<rest>.*)$',re.I)
ent=[]
for l in lines:
    s=l.strip().replace('—','-')
    if not s or re.match(r'^(HS Code|_?" ?Product Specific|- Product Specific|Description|Rule \(PSR\)|\d{1,3}$)',s,re.I): continue
    m=HEAD.match(s)
    if m and not re.match(r'^\d+(\.\d+)?%',m['rest']):
        ent.append({'code':m['code'],'text':m['rest']})
    elif ent:
        ent[-1]['text']+=' '+s
out=[]
for e in ent:
    t=e['text'].replace('|',' | ')
    # rule = tokens region after last '|' if present else trailing tokens
    toks=[]
    for seg in re.split(r'\|',t):
        if TOKEN.search(seg) and len(re.sub(r'(WO|CC|CTH|CTSH|VA|\d+%|[\s\+\(\)\.,;:\-\'’_}{\]\[]|or|and|Melt|melt|pour|ed)','',seg))<4:
            toks.append(seg)
    rule=' '.join(toks) if toks else ''
    if not rule:
        m=re.search(r'((?:WO|CC|CTH|CTSH)(?:\s*\+?\s*VA\s*\d+%)?|VA\s*\d+%)',t); rule=m.group(0) if m else ''
    desc=t
    for k in toks: desc=desc.replace(k,' ')
    rule=re.sub(r'\s+',' ',re.sub(r'[|_:;\'’}\]\[]',' ',rule)).strip(' .,')
    rule=re.sub(r'\s*\+\s*',' + ',rule).replace('VA (','VA ').replace('%)','%')
    code=re.sub(r'\s+',' ',e['code']).strip()
    code=re.sub(r'^ex\.?\s*','ex ',code,flags=re.I)
    num=re.sub(r'^ex ','',code)
    if re.fullmatch(r'\d{5}',num) or re.fullmatch(r'\d{3}',num): num='0'+num; code=('ex ' if code.startswith('ex') else '')+num
    melt='melt' in t.lower()
    out.append({'code':code,'description':re.sub(r'\s+',' ',desc).strip(' |.-'),'rule':rule+(' (melt and pour)' if melt and 'elt' not in rule else ''),'raw':t})
json.dump(out,open('psr.json','w'),indent=0)
print(len(out))
for o in out: print(f"{o['code']:<16}{o['rule']:<26}{o['description'][:70]}")
