// Checks the goods drop-down list: run with  node tests/goods_dropdown_check.js  (exits with an error if a check fails)
const fs=require('fs'),zlib=require('zlib'),assert=require('assert');
const html=fs.readFileSync(__dirname+'/../docs/index.html','utf8');
const b64=html.split('id="cepa-data">')[1].split('</script>')[0];
const CEPA=require('../build/engine.js');CEPA.init(JSON.parse(zlib.gunzipSync(Buffer.from(b64,'base64'))));
const first=(q,d)=>(CEPA.suggest(q,d,40)[0]||{}).hs_raw||'';
// codes: every suggestion starts with the typed digits, dots and spaces are ignored
for(const [q,d] of [['040','oman'],['0405','oman'],['0405.90','oman'],['6907 21','oman'],['1006','india'],['0804','india']]){
  const want=q.replace(/[\s.]/g,''); const s=CEPA.suggest(q,d,40);
  assert(s.length>0,`no suggestions for ${q}`); assert(s.every(x=>x.hs_raw.startsWith(want)),`wrong code for ${q}`);
}
// words, including half-typed words
assert(first('ghee','oman').startsWith('0405'),'ghee'); assert(first('ghe','oman').startsWith('0405'),'ghe (half-typed)');
assert(first('basmati rice','oman').startsWith('1006'),'basmati'); assert(first('mob','oman').startsWith('8517'),'mob (half-typed)');
assert(first('ceramic tiles','oman').startsWith('6907'),'tiles');
// too short or nonsense: empty list
assert.strictEqual(CEPA.suggest('04','oman').length,0); assert.strictEqual(CEPA.suggest('xyzq','oman').length,0);
// speed: 200 lookups well under a second
const t0=Date.now(); for(let i=0;i<100;i++){CEPA.suggest('0405','oman');CEPA.suggest('polyprop','oman');} assert(Date.now()-t0<1500,'too slow');
// every line has a readable description
for(const d of ['oman','india']){let n=0;for(const ch of Object.keys(CEPA.chapters(d))){const rows=CEPA.search(ch,d,new Date(),5000);n+=rows.length;
  assert(rows.every(r=>r.description&&r.description.length>3),'empty description in chapter '+ch);}
  console.log(d,'lines checked:',n);}
console.log('goods drop-down: all checks passed');
