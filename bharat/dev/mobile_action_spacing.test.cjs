// Narrow portrait phones receive slightly tighter action button spacing.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
const css=h.match(/<style>([\s\S]*?)<\/style>/)[1];
const marker='/* BHARAT_MOBILE_ACTION_SPACING_V1';
assert.equal(css.split(marker).length,2,'One action spacing style block');
const block=css.slice(css.indexOf(marker));
assert(block.includes('@media (max-width:400px) and (orientation:portrait)'),'Confined to narrow portrait');
assert(block.includes('.act{width:72px;min-height:78px;font-size:11px}'),'Action buttons get breathing room');
console.log('mobile_action_spacing.test.cjs PASS');
