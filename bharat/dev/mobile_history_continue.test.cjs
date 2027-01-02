const assert = require('assert');
const fs = require('fs');
const html = fs.readFileSync('bharat/index.html', 'utf8');
assert(html.includes('BHARAT_MOBILE_HISTORY_CONTINUE_V1'), 'mobile history Continue CSS present');
assert(html.includes('#dlg[data-k=history-opening] .btn.big.go{width:100%;min-height:48px;font-size:16px}'), 'full-width Continue rule present');
console.log('mobile history Continue CSS verified');
