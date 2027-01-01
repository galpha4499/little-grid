// The sheets of the past units: files, cell tables, cache list, credits and the licence line.
const fs=require('fs'),assert=require('node:assert/strict')
const h=fs.readFileSync('bharat/index.html','utf8'),sw=fs.readFileSync('bharat/sw.js','utf8'),PAST=JSON.parse(h.match(/\nconst PAST=(\{.*\})\n/)[1])
for(const k of ['eleph','sspear']){const q=PAST[k],n=Object.values(q.r).reduce((v,[a,b])=>Math.max(v,a+b),0)
 assert.equal(q.c.length,n*16*6);assert(fs.existsSync('bharat/past/'+q.f+'.webp'));assert(sw.includes('./past/'+q.f+'.webp'))
 for(const a of ['idle','walk','attack','fall'])assert(q.r[a])}
assert(PAST.eleph.r.panic);assert(fs.existsSync('bharat/past/CREDITS.md'));assert(h.includes('0 A.D. by Wildfire Games')&&h.includes('creativecommons.org/licenses/by-sa/3.0'))
new Function(h.split('<script>').pop().split('</script>')[0]);console.log('Past unit sheets, cells, cache and credits present.')
