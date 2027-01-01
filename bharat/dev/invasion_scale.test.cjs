const fs=require('fs'),assert=require('node:assert/strict'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
new Function(e+`
for(let difficulty=0;difficulty<3;difficulty++){
newGame(0,difficulty,0,1);for(let c=0;c<3;c++)dismissStory();S.sc.found[0]=1;arrivalHost();
if(S.u.filter(u=>u.s===1).length!==[18,22,26][difficulty])throw Error('Incorrect first invasion wave');
}
if(SCEN.guard.uspear!==36||SCEN.guard.ubow!==22||SCEN.wave.size.join()!=='14,20,28'||SCEN.wave.cap!==170)throw Error('Invalid campaign force cap');
console.log('Numerically superior first waves; original Map 2 guard and cap preserved')
`)();
assert(h.includes('let n=j?[24,30,36][d]:[18,22,26][d]'));console.log('Larger second waves registered');
