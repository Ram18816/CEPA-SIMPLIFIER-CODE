const fs=require('fs'),zlib=require('zlib');
const html=fs.readFileSync(__dirname+'/../docs/index.html','utf8');
const b64=html.split('id="cepa-data">')[1].split('</script>')[0];
const CEPA=require('../build/engine.js');CEPA.init(JSON.parse(zlib.gunzipSync(Buffer.from(b64,'base64'))));
for(const [q,m] of [["accounting","oman"],["accounting","india"],["software","oman"],["bank","india"],["hospital","oman"],["yoga","oman"],["lawyer","oman"],["insurance","india"],["restaurant","oman"],["telecom","india"],["freight forwarding","oman"],["ca firm","india"]])
  console.log(m.padEnd(6),q.padEnd(18),'->',CEPA.searchServices(q,m,2).map(x=>x.sector.slice(0,45)+' | '+x.ownership).join('  ||  '));
for(const q of ["Can an Indian CA firm set up 100% owned in Oman?","How long can my engineers stay in Oman?","Can an Omani bank open a branch in India?","What is the duty on basmati rice?","Indian hospital ownership in Oman","visa for business visitors to India","Rule of origin for gold jewellery 7113"]){
  const r=CEPA.ask(q); console.log('\nQ:',q,'| kind',r.kind||'goods','| market/dir',r.market||r.direction); console.log(r.answer.slice(0,420));}

// ---- checks (the script stops with an error if one fails) ----
const assert=require('assert');
const top=(q,m)=>(CEPA.searchServices(q,m,1)[0]||{}).sector||'';
assert(/accounting/i.test(top('accounting','oman')),'accounting in Oman');
assert(/insurance/i.test(top('insurance','india')),'insurance in India');
assert(/life/i.test(CEPA.ask('can omani investors own an insurance company in india').answer),'insurance company = life/non-life');
assert(/100%/.test(CEPA.ask('Can an Indian CA firm set up 100% owned in Oman?').answer),'CA firm ownership 100%');
assert(/90 days/.test(CEPA.ask('How long can my engineers stay in Oman?').answer),'business visitors 90 days');
assert.strictEqual(CEPA.ask("India's duty on Omani dates").direction,'india','dates question goes to India');
assert(/within quota/.test(CEPA.ask("India's duty on Omani dates").answer),'dates: 0% within the quota');
assert(!/best match: HS/.test(CEPA.ask('What does CTSH mean?').answer),'a rules question shows no product');
for(const s of CEPA.servicesAll?CEPA.servicesAll():[])assert(s.sector&&s.ownership,'sector has name and ownership');
console.log('\nservices and Ask: all checks passed');
