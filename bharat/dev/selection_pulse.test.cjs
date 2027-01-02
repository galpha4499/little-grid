const fs = require('fs');
const html = fs.readFileSync('bharat/index.html', 'utf8');
if (!html.includes("let p=1+.08*Math.sin(t*6)")) {
  console.error('selection pulse not found');
  process.exit(1);
}
console.log('selection pulse present');
process.exit(0);
