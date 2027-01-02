// Portrait phone action buttons retain comfortable touch size.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
const css=h.match(/<style>([\s\S]*?)<\/style>/)[1];
const marker='/* BHARAT_MOBILE_PORTRAIT_ACTS_V1';
assert.equal(css.split(marker).length,2,'One portrait acts style block');
const block=css.slice(css.indexOf(marker));
const mediaRe=/@media\s*([^{}]+)\{([\s\S]*?\n)\}/g;
const media=[...block.matchAll(mediaRe)];
assert.deepEqual(media.map(m=>m[1].trim()),[
 '(max-width:480px) and (orientation:portrait)',
 '(max-width:360px) and (orientation:portrait)'
],'Only narrow portrait phones are adjusted');
function rules(text){
 const out=new Map();
 for(const m of text.matchAll(/([^{}]+)\{([^{}]+)\}/g)){
   const d=Object.fromEntries(m[2].split(';').filter(Boolean).map(p=>{const i=p.indexOf(':');return [p.slice(0,i).trim(),p.slice(i+1).trim()]}));
   out.set(m[1].trim(),d);
 }
 return out;
}
const phone=rules(media[0][2]),small=rules(media[1][2]);
const act=phone.get('#acts .act'),canvas=phone.get('#acts .act canvas');
assert(act&&canvas,'Action button styles present');
assert(parseFloat(act['min-width'])>=68,'Action buttons stay wide enough to tap');
assert(parseFloat(act['min-height'])>=72,'Action buttons stay tall enough to tap');
const compact=small.get('#acts .act');
assert(parseFloat(compact['min-height'])>=72);
console.log('Portrait phone action buttons keep generous touch targets.');
process.exit(0);
