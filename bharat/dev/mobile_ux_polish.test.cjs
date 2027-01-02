// Verify mobile UX polish markers and refined hint text.
const fs = require('node:fs');
const assert = require('node:assert/strict');
const h = fs.readFileSync(process.argv[2] || 'bharat/index.html', 'utf8');
assert(h.includes('// BHARAT_MOBILE_UX_POLISH_V1'));
assert(h.includes("Paras off-screen · tap Locate."));
assert(h.includes('aria-label="Locate selected Paras on map"'));
assert(!h.includes("Paras off-screen · tap Locate to find them."));
console.log('Mobile UX polish present: clearer off-screen hint and button label.');
