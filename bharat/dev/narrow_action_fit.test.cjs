// Narrow portrait action bar fit: slightly tighter controls on coarse phone widths.
// Does not change hit-target minimums below 44px or any gameplay.
const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync('bharat/index.html','utf8');
const css=h.match(/<style>([\s\S]*?)<\/style>/)[1];
const mark='/* BHARAT_NARROW_ACTION_FIT_V1',end='/* END BHARAT_NARROW_ACTION_FIT_V1 */';
assert.equal(css.split(mark).length,2,'marked block present');
const block=css.slice(css.indexOf(mark),css.indexOf(end)+end.length);
assert(block.includes('@media (max-width:400px) and (orientation:portrait) and (pointer:coarse)'));
assert(block.includes('#acts{gap:4px}'));
assert(block.includes('.act{width:72px;min-height:78px;font-size:11.5px}'));
console.log('narrow action bar fit CSS present and scoped');
