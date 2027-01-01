// Adapted from Grok's optional visual treatment (PR #97); original game-native implementation.
// Deliberately restrained: dust and tiny dried oxblood marks only, never wounds, sprays or body-part effects.
// Pure rendering. Uses actual engine graves and hit timestamps; no saved state, new particles or simulation RNG.
const MATURE_VISUAL_LIMITS=Object.freeze({graves:24,hits:18,scannedUnits:220});
function matureVisualOn(){return typeof window!=='undefined'&&window.MATURE===true&&!!S?.sc&&!S.test}
function matureVisualRng(key){
 let n=2166136261;for(let i=0;i<key.length;i++){n^=key.charCodeAt(i);n=Math.imul(n,16777619)}n=n>>>0||1;
 return ()=>{n^=n<<13;n^=n>>>17;n^=n<<5;return (n>>>0)/4294967296};
}
function matureVisible(a,b){return Number.isFinite(a)&&Number.isFinite(b)&&onscreen(a,b,18)&&at(a,b)!==1&&(S.reveal||vis[tcell(a,b)])}
function matureCombatant(o){return !!(o&&U[o.k]&&!o.q&&!o.boat&&!o.fly&&!civ(o.k)&&armed(o.k)&&!VIPS.includes(o.k)&&!naval(o.k)&&!flies(o.k))}
function matureHuman(o){return ['inf','at','foot','bow','horse'].includes(cls(o.k))}
function matureEllipse(g,a,b,w,h,angle){g.beginPath();g.ellipse(a,b,Math.max(.1,w),Math.max(.1,h),angle,0,TAU);g.fill()}
function matureDust(g,a,b,age,r,seed,weight){
 const rand=matureVisualRng(seed),fade=Math.max(0,1-age/2.1);
 if(fade<=0)return;
 // Soft ochre dust, left drift consistent with the existing right-hand sunlight.
 for(let j=0;j<2;j++){
  const dx=(rand()-.5)*r*.85,dy=(rand()-.5)*r*.3,n=r*(.27+rand()*.2)+age*2;
  const px=a+dx-age*(1.1+rand()),py=b+dy-age*(1.2+rand()*.9);
  const col=g.createRadialGradient(px,py,0,px,py,n);
  col.addColorStop(0,'#a89165');col.addColorStop(1,'#a8916500');
  g.globalAlpha=.22*fade*weight;g.fillStyle=col;matureEllipse(g,px,py,n,n*.66,0)
 }
}
function matureGroundMark(g,o,age){
 // A small ground stain, approximately human-foot scale. Neutral to both armies.
 const rand=matureVisualRng(o.k+':'+o.s+':'+o.x+':'+o.y+':'+o.t),fade=Math.min(1,age*3,(40-age)/10);
 if(fade<=0)return;
 for(let j=0;j<3;j++){
  let dx=(rand()-.5)*10.0,dy=(rand()-.5)*4.6,rx=1.9+rand()*1.25,ry=.70+rand()*.70,rot=(rand()-.5)*.55;
  // Dark umber/oxblood only; dries to less saturated soil over time.
  g.globalAlpha=.33*fade;g.fillStyle=age<10?'#62352a':'#5b4636';matureEllipse(g,o.x+dx,o.y+dy+2,rx,ry,rot);
  g.globalAlpha=.075*fade;g.fillStyle='#8a6a4d';matureEllipse(g,o.x+dx,o.y+dy+2,rx*1.5,ry*1.4,rot)
 }
}
function drawMatureAftermath(g){
 if(!matureVisualOn())return; // Default/off path is a single early return, with no reads of units or graves.
 g.save();
 try{
  let deaths=0;
  for(let j=graves.length-1;j>=0&&deaths<MATURE_VISUAL_LIMITS.graves;j--){
   const o=graves[j],age=S.t-o.t;
   if(!matureCombatant(o)||age<0||age>=40||!matureVisible(o.x,o.y))continue;deaths++;
   if(matureHuman(o))matureGroundMark(g,o,age);
   if(age<2.1)matureDust(g,o.x,o.y,age,cls(o.k)==='eleph'?11:6,o.k+':'+o.x+':'+o.y+':'+o.t,.85)
  }
  let hits=0,scanned=0;
  for(const u of S.u){
   if(++scanned>MATURE_VISUAL_LIMITS.scannedUnits||hits>=MATURE_VISUAL_LIMITS.hits)break;
   const age=S.t-u.hit;
   if(!Number.isFinite(u.hit)||age<0||age>.36||u.hp<=0||!matureCombatant(u)||!matureVisible(u.x,u.y))continue;
   const hp=maxHp(u.s,u.k);if(!Number.isFinite(hp)||hp<=0||u.hp/hp>.72)continue;hits++;
   matureDust(g,u.x,u.y,age*3,3.8,u.k+':'+u.i+':'+u.hit,.65)
  }
 }finally{g.restore()}
}
