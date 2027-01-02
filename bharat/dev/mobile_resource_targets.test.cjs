// Portrait phone resource buttons meet 44px touch targets.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
const css=h.match(/<style>([\s\S]*?)<\/style>/)[1];
const marker='/* BHARAT_MOBILE_RESOURCE_TARGETS_V1';
assert.equal(css.split(marker).length,2,'One mobile resource target style block');
const block=css.slice(css.indexOf(marker));
const mediaRe=/@media\s*([^{}]+)\{([\s\S]*?\n)\}/g;
const media=[...block.matchAll(mediaRe)].slice(0,2);
assert.deepEqual(media.map(m=>m[1].trim()),[
 '(max-width:600px) and (orientation:portrait)',
 '(max-width:350px) and (orientation:portrait)'
],'Only portrait phones change');
function rules(text){
 const out=new Map();
 for(const m of text.matchAll(/([^{}]+)\{([^{}]+)\}/g)){
   const d=Object.fromEntries(m[2].split(';').filter(Boolean).map(p=>{const i=p.indexOf(':');return [p.slice(0,i).trim(),p.slice(i+1).trim()]}));
   out.set(m[1].trim(),d);
 }
 return out;
}
const phone=rules(media[0][2]),narrow=rules(media[1][2]);
const btn=phone.get('#res button');
assert(btn,'Resource button styles present');
assert(parseFloat(btn['min-height'])>=44,'Resource buttons at least 44px on portrait');
assert.equal(narrow.get('#res')['grid-template-columns'],'repeat(3,1fr)','Narrow phones wrap to three columns');
assert(css.slice(0,css.indexOf(marker)).includes('#res button{'),'Original desktop styling retained');
const patch=fs.readFileSync('bharat/dev/patch.py','utf8');
assert(patch.includes("run_path('bharat/dev/mobile_resource_targets.py')['apply_mobile_resource_targets']"),'Regeneration includes mobile resource targets');
console.log('Portrait resource buttons meet 44px targets; narrow phones wrap cleanly. PASS');
