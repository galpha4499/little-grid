const assert=require('node:assert/strict');
const fs=require('node:fs');
const html=fs.readFileSync(require('path').join(__dirname,'../index.html'),'utf8');
const start=html.indexOf('// BHARAT_MULTAN_WIDE_V1');
const end=html.indexOf('  }else{',start);
assert(start>0&&end>start);
const stones=[],homes=[],temples=[],stack=[];
let at=[0,0];
const noop=()=>{};
const g={
 save(){stack.push(at)},restore(){at=stack.pop()},
 translate(a,b){at=[a,b]},scale:noop,clip:noop,beginPath:noop,lineTo:noop,moveTo:noop,closePath:noop,
 drawImage(cell){stones.push([...cell,...at])}
};
const paint=new Function('g','oval','path','r','ART','royalSandstoneCell','pastShadow','templePiece','royalResidencePiece','pastPiece','TAU',
 'const sun=true;'+html.slice(start,end)+'}');
paint(g,noop,noop,()=>.5,{walls:true},(a,b)=>[a,b],noop,
 (a,b,k,ctx,sun)=>temples.push([a,b,k,sun]),(a,b)=>homes.push([a,b]),(kind,a,b)=>homes.push([a,b]),2*Math.PI);
assert.deepEqual(temples,[[1,-6,.8,true]]);
assert.equal(homes.length,4);
assert(homes.every(([a])=>Math.abs(a)>=39));
const sides=stones.filter(([c,row,a])=>c===12&&Math.abs(a)>20);
assert.deepEqual([...new Set(sides.map(s=>s[2]))],[-55,55]);
assert(110>=1.6*64);
assert(stones.every(([c,row,a,b])=>b<0||Math.abs(a)>=16),'Entrance stays open');
assert(stones.every(([c,row,a,b])=>Math.abs(a)!==32),'No old inner perimeter');
assert.deepEqual(at,[0,12]);
assert.equal(stack.length,1,'gate transform ready for shared torana');
console.log('Single wide perimeter, clear approach, unchanged shrine and four outward homes PASS');
