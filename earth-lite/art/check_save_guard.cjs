// Two independent Earth Lite sessions sharing one browser-like storage area.
// node art/check_save_guard.cjs [index.html] [--reproduce]
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(process.argv[2]||'index.html','utf8'), KEY='singularityEarthLite.world.v1', BACK='singularityEarthLite.world.backup';
function part(start,end){const i=html.indexOf(start),j=html.indexOf(end,i);assert(i>=0&&j>i,start);return html.slice(i,j)}
const code=part('const slotKey=', 'let last=performance.now()')+part('let resumed=false;', 'const liftPreview=')+
 '\nfunction end(){S.won=1;'+part('view.over=0;', 'over()')+'}\n';
let db=new Map(),writes=0;
const raw=t=>JSON.stringify({t});
function tab(){
 const q={S:{t:0},view:{},KEY,HOME_:'singularityEarthLite',storageOK:true,log:[],started:true,
  unpack(s){q.S=JSON.parse(s);return true},pack(){return JSON.stringify(q.S)},toast(s){q.log.push(s)},$:()=>null,
  localStorage:{
   getItem(k){if(q.denyRead)throw Error('denied');return db.get(k)??null},
   setItem(k,s){if(q.denyWrite===k)throw Error('quota');writes++;db.set(k,s)},
   removeItem(k){if(q.denyDelete)throw Error('denied');db.delete(k)}
  }};
 vm.createContext(q);vm.runInContext(code,q);return q
}
const slot=()=>db.get(KEY);
function pair(){
 db.clear();db.set(KEY,raw(1));let a=tab(),b=tab();b.S.t=25;b.save();assert.equal(slot(),raw(25));return [a,b]
}
let [a,b]=pair();a.S.t=12;a.save();const overwritten=slot()===raw(12);
[a,b]=pair();a.end();const deleted=!db.has(KEY);
[a,b]=pair();b.end();a.save();const revived=db.has(KEY);
console.log({overwritten,deleted,revived});
if(process.argv.includes('--reproduce')){assert(overwritten&&deleted&&revived);process.exit(0)}
assert(!overwritten&&!deleted&&!revived);
[a,b]=pair();a.save();a.save();assert(!a.storageOK);assert.equal(a.log.length,1);assert.equal(slot(),raw(25));
b.S.t=33;b.save();assert.equal(slot(),raw(33));b.end();assert(!db.has(KEY));a.save();assert(!db.has(KEY));
db.clear();a=tab();b=tab();b.save();a.S.t=5;a.save();assert.equal(slot(),raw(0));assert(!a.storageOK);
db.set(KEY,'broken');db.set(BACK,'older');a=tab();a.denyWrite=BACK+'.1';a.save();assert.equal(slot(),'broken');assert(!a.storageOK);
a.denyWrite=KEY;a.save();assert.equal(db.get(BACK+'.1'),'broken');assert.equal(slot(),'broken');assert(!a.storageOK);
a.denyWrite=null;a.save();assert(a.storageOK);assert.equal(slot(),raw(0));assert.equal(db.get(BACK),'older');assert(!db.has(BACK+'.2'));
db.set(KEY,'bad');a=tab();a.end();assert.equal(slot(),'bad');
db.set(KEY,raw(4));a=tab();a.denyRead=true;a.S.t=7;a.save();assert(!a.storageOK);assert.equal(slot(),raw(4));
a.denyRead=false;a.save();assert(a.storageOK);assert.equal(slot(),raw(7));a.denyDelete=true;a.end();assert(!a.storageOK);assert.equal(slot(),raw(7));
for(const mode of ['test','prac']){a=tab();a.S[mode]=1;a.S.t=300;a.save();a.end();assert.equal(slot(),raw(7))}
a=tab();a.pack=()=>{db.set(KEY,raw(39));return raw(31)};a.save();assert.equal(slot(),raw(39));assert(!a.storageOK);
console.log('PASS: conflicts, missing slots, backup, quota, retry, denied deletion, unsaved modes and late writes');
