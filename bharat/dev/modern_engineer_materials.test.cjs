// Offline material source guard; native pixel/performance audit is separate.
const fs=require('fs'),crypto=require('crypto'),assert=require('node:assert/strict');
const files={
  "bharat/base/artisan.webp": "5af1386808b531020887db43600031fc67c116b2194044cb3272c11fc856b884",
  "bharat/people1.webp": "d04d13cbe5d200d135bf09ff9d610e72af05833cfb42d7f5135858cee71bf277",
  "bharat/people2.webp": "5712856b13252528d135fb9edd9c135b87ae8e7cdbb6daea8fafb9febd0f2002",
  "bharat/people3.webp": "90c62a69d5cf98cdb64c0043973a06c40c6ad828a3860b0a83944796c9c73084",
  "bharat/people4.webp": "1ce2f0423b7398975ed1052c8191222dd3097d406e0d7f9211107a003e9b24c1",
  "bharat/people5.webp": "312a8bbbd5e760d229755d09f0461a5cedc59f26210468874bdf01773344429c"
};
for(const [p,sha] of Object.entries(files))assert.equal(crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex'),sha,p+' unexpected atlas change');
const sw=fs.readFileSync('bharat/sw.js','utf8');assert(sw.includes("'artisan'")&&sw.includes("[1,2,3,4,5].map(i=>'./people'+i+'.webp')"));
const old=fs.readFileSync('bharat/dev/modern_engineer_materials.py','utf8');assert(old.includes('if src.resolve()==dst.resolve()')&&old.includes('quality=90'));
const n=Object.keys(files).slice(0,6).reduce((n,p)=>n+fs.statSync(p).size,0);assert(n<6113392,'Do not grow the modern crew asset payload');
console.log('Original modern crew assets, existing offline paths and smaller payload PASS');
