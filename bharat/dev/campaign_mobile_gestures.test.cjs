const fs = require('fs');
const html = fs.readFileSync('bharat/index.html', 'utf8');
if (!html.includes('// BHARAT_CAMPAIGN_MOBILE_GESTURES_V1')) throw new Error('mark missing');
if (!html.includes('On a phone, double-tap a unit to focus it.')) throw new Error('mobile gesture text missing');
if (html.includes("[ 'Controls','Touch: drag the map, pinch to zoom, tap a unit then ground or an enemy. Hold and drag to box-select. Mouse:")) throw new Error('old text still present');
console.log('campaign_mobile_gestures: PASS');
