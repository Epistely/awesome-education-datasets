// Local logic test for the generated HTML. No external libraries or browser required.
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const root=__dirname+'/../';
const records=JSON.parse(fs.readFileSync(root+'data/catalog.json','utf8'));
const html=fs.readFileSync(root+'catalog.html','utf8');
const nodes={};
const get=s=>nodes[s]??={value:'',setAttribute(){},reset(){for(const x of Object.values(nodes))x.value=''}};
const doc={documentElement:{},querySelector:get,querySelectorAll:()=>[]};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document:doc},{timeout:2500});
const count=()=>get('#list').innerHTML.split('<details id=').length-1;
const change=(s,v)=>{get('#'+s).value=v;get('form').oninput()};
for(const lang of ['zh','en']){
 assert.equal(count(),records.length);
 for(const r of records){
   const card=get('#list').innerHTML.split('<details id="'+r.series+'"')[1].split('</details>')[0];
   assert(card.includes(r.title[lang]));
   assert(card.includes(r.variable));
   assert(card.includes(r.entry.replaceAll('&','&amp;')));
 }
 get('#toggle').onclick();
}
change('q','BELONG');assert.equal(count(),1);
change('q','受教育');assert(get('#list').innerHTML.includes('id="cfps"'));
get('#clearFilters').onclick();
for(const k of ['category','fee','access']){
 for(const v of new Set(records.map(r=>r[k]))){
   change(k,v);assert.equal(count(),records.filter(r=>r[k]===v).length);
 }
 get('#clearFilters').onclick();
}
change('category','panel');change('access','application');assert.equal(count(),3);assert(get('#list').innerHTML.includes('id="clhls"'));
change('fee','free');assert.equal(count(),0);
get('#clearFilters').onclick();assert.equal(count(),records.length);
console.log('PASS: bilingual records, links, search, all filters, intersections, empty result and reset');
assert.doesNotMatch(html.split('<form>')[1].split('</form>')[0],/(id|name)="(reset|submit)"/i);
for(const r of records){
 change('q',r.paper_doi);
 assert(get('#list').innerHTML.includes('id="'+r.series+'"'));
 assert(get('#list').innerHTML.includes('href="'+(['ednet','dfe-spc'].includes(r.series)?r.paper_source:'https://doi.org/'+r.paper_doi)+'"'));
}
change('q','C22');assert.equal(count(),1);assert(get('#list').innerHTML.includes('id="ceps"'));
get('#clearFilters').onclick();assert.equal(count(),records.length);
console.log('PASS: form name collisions, paper lookup and targets, CEPS item');
for(const lang of ['zh','en']){
 for(const id of ['cfps','clhls','cgss']){
  const card=get('#list').innerHTML.split('<details id="'+id+'"')[1].split('</details>')[0];
  assert.equal(card.includes('<em>'),id!=='cgss');
  if(id!=='cgss') assert(card.includes(lang==='zh'?'条款核查</em>':'Terms check</em>'));
 }
 for(const [q,id] of [['CFPS2022EDUY','cfps'],['A7a','cgss'],['Years of schooling','clhls']]){
  change('q',q);assert(get('#list').innerHTML.includes('id="'+id+'"'));
  get('#clearFilters').onclick();
 }
 get('#toggle').onclick();
}
console.log('PASS: China survey searches and bilingual policy warnings');

change('q','PISA 2025');
assert.equal(count(),1);
assert(get('#list').innerHTML.includes('pisa-2025-database.html'));
assert(get('#list').innerHTML.includes('pisa-2022-database.html'));
assert(get('#list').innerHTML.includes('BELONG'));
console.log('PASS: PISA 2025 search and distinct 2022 measurement example');
