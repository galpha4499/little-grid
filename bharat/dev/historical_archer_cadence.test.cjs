const fs=require('fs'),assert=require('node:assert/strict'),path=require('path');
const {createCanvas,Image}=require('@napi-rs/canvas');
const page=require('./page_stub.cjs');
const root=path.join(__dirname,'..'),h=fs.readFileSync(path.join(root,'index.html'),'utf8');
(async()=>{
 const p=page(path.join(root,'..'),{w:390,h:844,touch:true});await p.settle();
 const r=p.E(`(()=>{
 const rows={};for(const k of ['sbow','ubow']){
  const n=PAST[k].r.attack[1],prep=[.41,.28,.17,.08].map(cd=>historicalBowFrame(k,n,9,cd,true,0)),release=historicalBowFrame(k,n,0,.9,false,0),
   later=historicalBowFrame(k,n,.25,.8,false,0),recover=historicalBowFrame(k,n,.45,.8,false,0);
  if(historicalBowFrame(k,n,9,.1,false,0)!==-1||historicalBowFrame(k,n,9,.6,true,0)!==-1||historicalBowFrame(k,n,9,0,true,0)!==-1||historicalBowFrame(k,n,9,.4,true,4)<0)return null;
  if(historicalBowFrame(k,n,.03,1,false,4)==release||prep.some(i=>i<0||i>=n))return null;
  rows[k]={prep,release,later,recover,n}
 }
 newGame(0,1,0,2,true);started=true;paused=false;
 for(const k of ['sbow','ubow']){
  const u=S.u.find(v=>v.k===k),v=S.u.find(v=>u&&v.s!==u.s&&v.hp>20);
  if(!u||!v)return null;
  shoot(u,v);const after=pack();
  // Render actual fired unit at observed shot and subsequent recovery.
  for(let i=0;i<7;i++)drawPast(u,u.x,u.y,0);
  if(pack()!==after)return null;
 }
 return rows
 })()`);
 assert(r);assert.equal(r.sbow.release,4);assert.equal(r.ubow.release,3);assert.equal(r.sbow.recover,5);assert.equal(r.ubow.recover,0);
 // Decode the original 16-bearing attack strips. Native evidence uses the
 // same source crop and anchor math as actual pastFrame at the same scale.
 const past=JSON.parse(h.match(/^const PAST=(\{.*\})$/m)[1]);
 const out=process.env.ARCHER_ART_OUT,c=createCanvas(390,844),g=c.getContext('2d');
 g.fillStyle='#747d58';g.fillRect(0,0,c.width,c.height);
 for(let si=0;si<2;si++){
  const k=['sbow','ubow'][si],q=past[k],im=new Image();im.src=fs.readFileSync(path.join(root,'past',q.f+'.webp'));await im.decode();
  const samples=[...r[k].prep,r[k].release,r[k].later,r[k].recover];
  for(let j=0;j<samples.length;j++)for(let b of [4,12]){
   const i=samples[j],o=((q.r.attack[0]+i)*16+b)*6,[sx,sy,w,hh,ox,oy]=q.c.slice(o,o+6);
   assert(sx>=0&&sy>=0&&sx+w<=im.width&&sy+hh<=im.height);const m=.65/q.px*2;
   const a=si*190+(b===4?50:135),y=40+j*110;
   g.drawImage(im,sx,sy,w,hh,a-ox*m,y-oy*m,w*m,hh*m)
  }
 }
 assert(g.getImageData(0,0,390,844).data.some((v,i)=>i%4===0&&v!==116));
 if(out)fs.writeFileSync(out,c.toBuffer('image/png'));
 console.log(JSON.stringify(r),'Actual shot/render save invariance and original atlas cadence PASS');
})().catch(e=>{console.error(e);process.exit(1)});
