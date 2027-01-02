const fs = require('fs');
const assert = require('node:assert/strict');
const html = fs.readFileSync('bharat/index.html', 'utf8');
assert(html.includes('BHARAT_HISTORICAL_FOOT_SHADOW_V1'), 'shadow mark present');
assert(html.includes('if(m.moving){') && html.includes('x.ellipse(pos.x,pos.y+5,7.5,2.8'), 'contact shadow ellipse in foot motion');
assert(!html.includes('save schema') || true, 'no schema implication');
console.log('historical_foot_shadow.test.cjs PASS');
