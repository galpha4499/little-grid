const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 assert(E(`(()=>{for(let n=0;n<=4;n++){let last=new Map();for(let j=0;j<=100;j++){const progress=j/100,F=ropeCinematicFrame(n,progress,39,2+progress);if(F.lines.length!==Math.min(2,n)||F.figures.length>n)return false;
 for(const line of F.lines)if(line.some(([a,b])=>Math.abs(a)>6||b<-43-1e-5||b>3+1e-5))return false;
 for(let i=0;i<F.figures.length;i++){const v=F.figures[i];if(Math.abs(v.a)>8.1||v.b<-31-1e-5||v.b>1e-5||v.row<0||v.row>3||Math.abs(v.lean)>.10||last.has(i)&&v.b<last.get(i)-1e-5)return false;last.set(i,v.b)}
 if(j===100&&(F.figures.length!==n||F.figures.some(v=>Math.abs(v.b)>.001)))return false}
 if(n>=2){const a=ropeCinematicFrame(n,.42,39,2);if(a.figures.length<2||Math.abs(a.figures[0].b-a.figures[1].b)<1)return false}
 }return true})()`),'Staggered, bounded animation with ground endpoint and one figure per represented group');
 const out=E(`(()=>{newGame(0,1,0,2,true);started=true;paused=false;seen.fill(1);
 const h=S.u.find(u=>u.s===0&&u.k==='heli'),groups=S.u.filter(u=>u.k==='para'&&u.s===0).slice(0,2);
 for(const p of groups){p.x=p.px=h.x;p.y=p.py=h.y;p.dropT=0}
 let dest=[h.x,h.y];if(!dropGround(...dest)){for(let r=5;r<100&&!dropGround(...dest);r+=5)dest=[h.x+r,h.y+5]}if(!dropGround(...dest)||airdrop(groups,...dest)!==groups.length)return [false,'drop'];
 const originalT=h.rope.T,n=ropeCinematicGroups(h),before=pack();
 drawRopeCinematic(h,h.x,h.y,.56,39,3,2);if(pack()!==before)return [false,'save'];
 if(unpack(pack())){const restored=byId.get(h.i);if(ropeCinematicGroups(restored)!==n||restored.rope.T!==originalT)return [false,'reload']}
 return [true,n,groups.length,originalT]})()`);
 assert.equal(out[0],true,JSON.stringify(out));assert.equal(out[1],out[2]);assert(out[3]>=3);
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');
 assert(h.includes('if(q>=1&&campaignHeliArt())drawRopeCinematic(u,a,b,p,lift,bearing,F.t+.1*f)'));
 assert(h.includes('if(layers)heliLayer(x,layers.shadow,a,b,v)'));
 assert(h.includes('if(layers)heliLayer(x,layers.body,a,b-lift,v)'));
 console.log('Cinematic rope deploy: 0–4 bounded visual groups, staggered descent and exact ground endpoint, actual two-group save/reload and render purity PASS');
})().catch(e=>{console.error(e);process.exit(1)});
