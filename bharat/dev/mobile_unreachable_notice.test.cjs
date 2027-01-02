const assert = require('assert');
const fs = require('fs');
const html = fs.readFileSync('bharat/index.html', 'utf8');
assert(html.includes("document.getElementById?.('msg')||document.querySelector?.('#msg')"), 'notice surfaces in #msg');
assert(html.includes('setTimeout(()=>b.remove?.(),2200)'), 'notice auto-dismisses');
console.log('mobile_unreachable_notice.test.cjs PASS');
