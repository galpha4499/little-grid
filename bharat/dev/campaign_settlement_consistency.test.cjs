const fs = require('fs');
const assert = require('node:assert/strict');
const h = fs.readFileSync('bharat/index.html', 'utf8');
assert(h.includes("campaignActive()?'settlement':'city'"), 'Conditional settlement wording present');
assert(!h.includes("your city'"), 'No bare your city remaining in campaign paths');
console.log('Settlement consistency wording verified in source.');
