import json,re,collections
NOISE=re.compile(r'^(Legends|S\. ?(No)?\s|HS 8|No \(|MFN Rates|01 April|\d[AB] - \d+$)')
def parse(name, mod_re, rate_re):
    P=json.load(open(f'raw_{name}.json'))
    rows=[]; orphan=[]
    for pg,t in P:
        for l in t.splitlines():
            l=l.strip()
            if not l or NOISE.match(l): continue
            m=re.match(r'^(\d+)\s+(\d{7,8})\b\s*(.*)$',l)
            if m:
                rest=m[3]
                mm=re.search(mod_re+r'\s*$',rest)
                mod=mm.group(0).strip() if mm else ''
                rest=rest[:mm.start()].strip() if mm else rest
                rm=re.search(rate_re+r'\s*$',rest)
                rate=rm.group(0).strip() if rm else ''
                desc=rest[:rm.start()].strip() if rm else rest
                r=dict(sno=int(m[1]),hs8=m[2].zfill(8),desc=desc,mfn=rate,modality=mod,page=pg,pre=list(orphan))
                orphan=[]; rows.append(r)
            else:
                orphan.append(l)
                if rows: rows[-1].setdefault('post',[]).append(l)
    for i,r in enumerate(rows):
        if len(r['desc'])<3:
            extra=' '.join(r['pre'][-2:])
            r['desc']=(extra+' '+r['desc']).strip()
            r['desc_note']='reconstructed'
        if not r['modality'] or not r['mfn']:
            r['tail']=' '.join(r.get('post',[])[:2])
        r.pop('pre',None); r.pop('post',None)
    return rows
B=parse('2B', r'(Prohibited|[A-Z]{1,3}\*?)', r'(Prohibited|Free|\d+(\.\d+)?\s*%)')
A=parse('2A', r'(TEI|EXC|TEP over \d+ years|TR of [\d.]+% over \d+ years|TRQ.*|TR.*)', r'(\d+(\.\d+)?%?)')
for n,R in (('2B',B),('2A',A)):
    print(n,len(R),'unique',len({r['hs8'] for r in R}))
    print(' modality',collections.Counter(r['modality'] for r in R).most_common(15))
    print(' mfn',collections.Counter(r['mfn'] for r in R).most_common(12))
    bad=[r for r in R if not r['modality'] or not r['mfn']]
    print(' missing',len(bad)); [print('   ',r) for r in bad[:6]]
    print(' recon desc',sum(1 for r in R if r.get('desc_note')))
json.dump({'2B':B,'2A':A},open('schedules.json','w'))
