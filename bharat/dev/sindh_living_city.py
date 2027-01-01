"""Original grand Sindhi landmarks, dense civic compounds and subtle worker motion.
Draw-only, imported original camera-matched temple/gateway study assets; no map,
collision, economy, story, unit dimensions or rules changes.
"""
from pathlib import Path

def apply_sindh_living_city(s):
    if 'BHARAT_SINDH_LIVING_CITY_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    # Original monuments are optional at decode time; the existing shrine/settlement remains a fallback.
    rep('pastTown:0,temple:0,umayyadCamp:0','pastTown:0,temple:0,grandTemple:0,grandGateway:0,umayyadCamp:0')
    rep("'pastTown','temple','umayyadCamp'","'pastTown','temple','grandTemple','grandGateway','umayyadCamp'")
    rep("catch(e){\n  if(k!=='artisan'&&k!=='armoured')throw e","catch(e){\n  if(k==='grandTemple'||k==='grandGateway')return;\n  if(k!=='artisan'&&k!=='armoured')throw e")
    rep('function drawPastCity(b){','''// BHARAT_SINDH_LIVING_CITY_V1 — original stone-built city centres, existing world footprints.
function grandTemplePiece(a,b,k=1,g=x){if(ART.grandTemple)g.drawImage(ART.grandTemple,0,0,132,180,a-22*k,b-38*k,44*k,60*k);else templePiece(a,b,k,g)}
function grandGatePiece(a,b,k=1,g=x){if(ART.grandGateway){let m=k/3;g.drawImage(ART.grandGateway,0,0,414,261,a-225*m,b-162*m,414*m,261*m)}}
function grandSindhGround(kind){
 return decal('grand-sindh-ground-'+kind,144,94,(g,r,oval,path)=>{
  // Soften edges into the actual terrain, then build a sandstone civic court.
  oval(0,5,65,40,'#97794d30');oval(0,7,58,34,'#b19a7354');
  const east=kind==='east',river=kind==='river',cx=river?4:0;
  const court=[[cx-25,-24],[cx+25,-24],[cx+28,19],[cx+15,31],[cx-16,31],[cx-28,19]];
  path(court,'#aa9270a0');g.save();g.beginPath();court.forEach(([u,v],i)=>i?g.lineTo(u,v):g.moveTo(u,v));g.closePath();g.clip();
  for(let row=0;row<15;row++)for(let col=0;col<13;col++){
   let u=cx-30+col*4.8+(row%2)*2.2,v=-25+row*3.8;
   path([[u,v],[u+4.5,v],[u+4.5,v+3.45],[u,v+3.45]],['#c0ab8375','#b09a7480','#a48c686e'][Math.floor(r()*3)]);
   path([[u+.1,v+.1],[u+4.3,v+.1]],'#e0c99c65',.35);
  }g.restore();
  // The river footway remains open at relative x≈−23, directly below the bridge.
  const lanes=river?[[[-23,-30],[-23,-20],[-21,4],[-14,22],[-10,39]],[[-48,-12],[-29,-10],[-21,4]],[[48,12],[22,15],[-14,22]]]:
      [[[-49,-19],[-29,-10],[-11,5]],[[51,-18],[27,-8],[10,5]],[[-43,19],[-22,18],[0,26]],[[42,19],[24,18],[0,26]],[[0,25],[0,39]]];
  for(const P of lanes){path(P,'#755d426d',6.0);path(P,'#bca17bba',4.3);path(P,'#c9b38e77',1.3)}
  for(let n=0;n<68;n++){let a=r()*TAU,q=Math.sqrt(r()),u=Math.cos(a)*59*q,v=7+Math.sin(a)*35*q;oval(u,v,.6+r()*1.1,.3+r()*.6,['#8c7a5555','#71804855','#d3bd9060'][n%3])}
  for(const [u,v] of [[-55,-17],[54,-23],[-55,17],[56,23],[-34,31],[33,31]]){
   oval(u-1,v+1,5,2.25,'#25371e45');for(let n=0;n<6;n++)oval(u-3+r()*6,v-2+r()*4,1.5+r()*1.6,1+r()*1.1,['#52683b','#6b7d43','#82924b'][n%3])
  }
 });
}
function grandSindhCore(g,a,b,f=.95,tier=0,kind='major'){
 const p=grandSindhGround(kind);g.drawImage(p,a-72*f,b-47*f,144*f,94*f);
 // Historic building scale is inherited. The monumental temple has a broad complex
 // at its native sprite scale; river approach is clear, East Village has the civic gateway.
 const pieces=kind==='river'?
 [[0,-47,-24,.94],[1,52,-26,.94],[2,16,-9,1.55],[0,-49,0,1.02],[1,-34,15,1.02],[1,50,15,.94],[3,-36,29,1.02],[4,35,30,.94]]:
 kind==='east'?
 [[0,-49,-25,.94],[1,-28,-25,.98],[2,9,-25,1.55],[0,49,-22,.94],[3,-53,1,1.00],[1,51,1,1.00],[4,-48,28,.9],[1,49,28,.94],[6,0,19,.74]]:
 [[0,-46,-24,.94],[1,-25,-23,1.04],[1,30,-25,1.04],[0,49,-21,.94],[2,0,-10,1.55],[0,-49,0,1.02],[1,-31,10,1.05],[1,33,10,1.05],[0,52,4,1.02],[3,-29,26,1.12],[1,46,25,.94],[4,24,29,.94]];
 if(tier>0&&kind==='major')pieces.push([0,-52,19,.94]);
 pieces.sort((p,q)=>p[2]-q[2]);
 for(const [i,dx,dy,k] of pieces)if(i!==2&&i!==6)pastShadow(i,a+dx*f,b+dy*f,k*f,g);
 for(const [i,dx,dy,k] of pieces){let u=a+dx*f,v=b+dy*f,w=k*f;
  if(i===2)grandTemplePiece(u,v,w,g);else if(i===6)grandGatePiece(u,v,w,g);else pastPiece(i,u,v,w,g,false)
 }
 // Existing household details remain visible in ordinary compounds, not on the new gate.
 if(kind==='major'){const daily=householdDetails();g.drawImage(daily,a-72*f,b-47*f,144*f,94*f)}
}
function drawPastCity(b){''')
    rep("x.globalAlpha=done?.35+.6*b.done:1;villageCore(x,b.x,b.y,f,level(b));",
        "x.globalAlpha=done?.35+.6*b.done:1;const kind=S.sc?.map===1?(b.i===S.sc.villages?.[0]?'river':b.i===S.sc.villages?.[1]?'east':'major'):'major';if(ART.grandTemple)grandSindhCore(x,b.x,b.y,f,level(b),kind);else villageCore(x,b.x,b.y,f,level(b));")
    rep("function pastTownSilhouette(g,a,b,f=.95){villageCore(g,a,b,f)}","function pastTownSilhouette(g,a,b,f=.95){if(ART.grandTemple)grandSindhCore(g,a,b,f);else villageCore(g,a,b,f)}")
    # Original stone sprite recoloured once in a local cache; full-height masonry
    # replaces blue-grey squashed walls, with no actual fort geometry changes.
    rep('function drawPastFort(b){','''function royalSandstoneCell(col,row){
 return decal('royal-sandstone-'+col+'-'+row,48,56,(g)=>{
  wallCell(g,col,row,0,16);
  g.save();g.setTransform(1,0,0,1,0,0);
  try{const im=g.getImageData(0,0,144,168),d=im.data;
   for(let i=0;i<d.length;i+=4)if(d[i+3]){
    const l=.2126*d[i]+.7152*d[i+1]+.0722*d[i+2],blue=d[i+2]-d[i]>38&&d[i+2]-d[i+1]>20;
    if(!blue){d[i]=clampMath(l*1.11+8);d[i+1]=clampMath(l*1.02+5);d[i+2]=clampMath(l*.83+3)}
   }g.putImageData(im,0,0)
  }catch{}g.restore();
 });
}
function clampMath(v){return Math.max(0,Math.min(255,v))}
function drawPastFort(b){''')
    rep("const lowWall=(c,row,a,b,h=.65)=>{g.save();g.translate(a,b);g.scale(1,h);wallCell(g,c,row,0,0);g.restore()};",
        "const lowWall=(c,row,a,b,h=.90)=>{g.save();g.translate(a,b);g.scale(1,h);g.drawImage(royalSandstoneCell(c,row),-24,-44,48,56);g.restore()};")
    rep("if(ART.walls){for(let a of [-24,0,24])lowWall(0,1,a,-18);for(let a of [-32,32])for(let v of [-9,10])lowWall(12,1,a,v)}",
        "if(ART.walls){for(let a of [-24,-12,0,12,24])lowWall(0,1,a,-18);for(let a of [-32,32])for(let v of [-9,0,10])lowWall(12,1,a,v)}")
    rep("for(let a of [-32,32])lowWall(1,6,a,22,.72)","for(let a of [-32,32])lowWall(1,6,a,22,.9)")
    rep("decal('old-sindhi-fort-village',112,128","decal('old-sindhi-fort-sandstone',112,128")
    # Pose and tool display are strictly visual; only actual assigned, arrived
    # and currently working citizens use them. Different rates/seeds avoid unison.
    rep('function drawPeople(u,a,b,f,citizen){','''function periodWorkCycle(now,id,member,kind){
 const rate=kind==='farm'?.74:kind==='camp'?.86:1.03,phase=(now*rate+id*.618034+member*.173)%1;
 const swing=.5-.5*Math.cos(phase*TAU),bend=Math.pow(swing,1.7);
 return {phase,swing,bend};
}
function drawPeriodWorker(g,u,key,a,b,facing,now,n,kind){
 const p=periodWorkCycle(now,u.i,n,kind),angle=facing*TAU/16,dx=Math.sin(angle),dy=-Math.cos(angle)*.62;
 const lean=dx*p.bend*.20,working=1-p.bend*.17;
 const handX=a+dx*(1.4+1.2*p.swing),handY=b-5.7+p.bend*.9+dy*.5,
       endX=a+dx*(3.2+1.8*p.swing)+Math.cos(angle)*(.55-p.swing),
       endY=b-7.5+6.0*p.bend+dy*(2.0+p.swing);
 const tool=()=>{
  g.save();g.strokeStyle='#4e3727';g.lineCap='round';g.lineWidth=.85;g.beginPath();g.moveTo(handX,handY);g.lineTo(endX,endY);g.stroke();
  g.strokeStyle='#9c7953';g.lineWidth=.38;g.beginPath();g.moveTo(handX+.18,handY);g.lineTo(endX+.18,endY);g.stroke();
  g.strokeStyle='#a9a396';g.lineWidth=.55;g.beginPath();
  if(kind==='farm'){g.moveTo(endX,endY);g.quadraticCurveTo(endX+dx*1.6+1.2,endY+1.0,endX+.8,endY+2.0)}
  else{g.moveTo(endX-.85,endY-.55);g.lineTo(endX+.9,endY+.55)}
  g.stroke();g.restore();
 };
 // A small bend and reach, still fixed at the original foot anchor.
 if(dy<0)tool();
 g.save();g.translate(a,b);g.transform(1,0,-lean,working,0,0);pastFrame(g,key,0,'idle',D(now*.61+n)%2,facing,0,0);g.restore();
 if(dy>=0)tool();
 if(kind==='farm'&&p.bend>.83){g.save();g.globalAlpha=.72;g.strokeStyle='#c4a35b';g.lineWidth=.38;g.beginPath();g.moveTo(endX,endY+1);g.lineTo(endX+.7,endY-.4);g.moveTo(endX+.4,endY+1);g.lineTo(endX+1.3,endY-.25);g.stroke();g.restore()}
}
function drawPeople(u,a,b,f,citizen){''')
    rep("for(const [ox,oy,n] of workerGroup){let key=(u.i+n)%2?'village1':'village2',act=moving?'walk':'idle',i=moving?D(pastStep(u,a,b)/10*8+n*3)%8:D(idle*2+n)%2;pastFrame(x,key,0,act,i,facing,a+ox,b+oy)}",
        "for(const [ox,oy,n] of workerGroup){let key=(u.i+n)%2?'village1':'village2';if(!moving&&site&&u.at&&u.o.a==='work'&&site.done>=1&&site.hp>0&&['farm','camp','mine','coal'].includes(site.k))drawPeriodWorker(x,u,key,a+ox,b+oy,facing,now,n,site.k);else{let act=moving?'walk':'idle',i=moving?D(pastStep(u,a,b)/10*8+n*3)%8:D(idle*2+n)%2;pastFrame(x,key,0,act,i,facing,a+ox,b+oy)}}")
    rep("let key=(u.i+n)%2?'village1':'village2';pastFrame(x,key,0,'idle',D(idle*2+n)%2,facing,a+ox,b+oy);continue",
        "let key=(u.i+n)%2?'village1':'village2';if(!moving&&u.at&&site.done>=1&&site.hp>0)drawPeriodWorker(x,u,key,a+ox,b+oy,facing,now,n,site.k);else pastFrame(x,key,0,'idle',D(idle*2+n)%2,facing,a+ox,b+oy);continue")
    return s

def apply_sindh_living_city_sw(s):
    if './grandTemple.webp' in s:return s
    return s.replace('const files=[',"const files=['./grandTemple.webp','./grandGateway.webp',",1)

def apply_sindh_living_city_offline_source(s):
    # Existing portable generator uses the exact initial-art list.
    return s.replace("'pastTown','temple','umayyadCamp'","'pastTown','temple','grandTemple','grandGateway','umayyadCamp'")

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_sindh_living_city(a.source.read_text()))
