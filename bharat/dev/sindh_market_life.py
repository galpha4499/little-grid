"""Original v45 living Sindh: same-footprint pigment variants, richer house skyline,
market goods, and job-accurate gather/contact/idle motions. Draw only.
"""
from pathlib import Path

def apply_sindh_market_life(s):
    if 'BHARAT_SINDH_MARKET_LIFE_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep('pastTown:0,temple:0,grandTemple:0','pastTown:0,pastTownLife:0,temple:0,grandTemple:0')
    rep("'pastTown','temple','grandTemple'","'pastTown','pastTownLife','temple','grandTemple'")
    rep("if(k==='grandTemple'||k==='grandGateway')return;","if(k==='grandTemple'||k==='grandGateway'||k==='pastTownLife')return;")
    rep("function pastPiece(i,a,b,k=1,g=x,shade=true){if(shade)pastShadow(i,a,b,k,g);g.drawImage(ART.pastTown,i*132,0,132,180,a-22*k,b-38*k,44*k,60*k)}",'''// BHARAT_SINDH_MARKET_LIFE_V1 — original texture pigments, exact prior alpha.
function periodHouseVariant(i,a,b){
 // Stable per existing house anchor; never simulation randomness.
 return ((Math.imul(Math.round(a*7),73856093)^Math.imul(Math.round(b*11),19349663)^Math.imul(i+1,83492791))>>>0)%4
}
function periodMarketFringe(g,a,b,k,v){
 const time=S.t,cols=['#ad856b','#728b9a','#b17560','#a69360'],c=cols[v];
 g.save();g.lineCap='round';g.strokeStyle=c;g.lineWidth=.39*k;
 // Three short tassels follow the existing left canopy edge; no new awning.
 for(let j=0;j<3;j++){
  let u=a+(37+j*4-66)*k/3,w=b+(121+j*1.7-114)*k/3-1.15*k;
  let sway=.24*k*Math.sin(time*2.2+a*.061+b*.04+j*.72);
  g.beginPath();g.moveTo(u,w);g.quadraticCurveTo(u+sway,w+.6*k,u+sway*.7,w+1.15*k);g.stroke()
 }
 g.restore();
}
function pastPiece(i,a,b,k=1,g=x,shade=true){
 if(shade)pastShadow(i,a,b,k,g);
 const v=ART.pastTownLife&&i<4&&k>=.8?periodHouseVariant(i,a,b):0;
 if(v)g.drawImage(ART.pastTownLife,i*132,(v-1)*180,132,180,a-22*k,b-38*k,44*k,60*k);
 else g.drawImage(ART.pastTown,i*132,0,132,180,a-22*k,b-38*k,44*k,60*k);
 if(i===3&&k>=.85&&g===x&&S.sc&&!S.test)periodMarketFringe(g,a,b,k,v)
}''')
    # Replace a few existing house images with the already-approved taller
    # cell 2 at exactly the same anchors and sizes. Sentinel 7 distinguishes
    # this house from the existing monumental temple sentinel 2.
    rep("[[0,-47,-24,.94],[1,52,-26,.94]","[[7,-47,-24,.94],[1,52,-26,.94]")
    rep("[[0,-49,-25,.94],[1,-28,-25,.98]","[[7,-49,-25,.94],[1,-28,-25,.98]")
    rep("[3,-53,1,1.00],[1,51,1,1.00]","[3,-53,1,1.00],[7,51,1,1.00]")
    rep("[[0,-46,-24,.94],[1,-25,-23,1.04]","[[0,-46,-24,.94],[7,-25,-23,1.04]")
    rep("[1,-31,10,1.05],[1,33,10,1.05]","[1,-31,10,1.05],[7,33,10,1.05]")
    rep("for(const [i,dx,dy,k] of pieces)if(i!==2&&i!==6)pastShadow(i,a+dx*f,b+dy*f,k*f,g);",
        "for(const [i,dx,dy,k] of pieces)if(i!==2&&i!==6)pastShadow(i===7?2:i,a+dx*f,b+dy*f,k*f,g);")
    rep("if(i===2)grandTemplePiece(u,v,w,g);else if(i===6)grandGatePiece(u,v,w,g);else pastPiece(i,u,v,w,g,false)",
        "if(i===2)grandTemplePiece(u,v,w,g);else if(i===6)grandGatePiece(u,v,w,g);else pastPiece(i===7?2:i,u,v,w,g,false)")
    rep('function grandSindhCore(g,a,b,f=.95,tier=0,kind=\'major\'){','''function marketCourtyardGoods(){
 return decal('period-market-courtyard-goods',22,14,(g,r,oval,path)=>{
  // Two small woven mats beside an existing shop, with jars and produce baskets.
  oval(-1,2,9,4,'#352c2050');
  path([[-9,-1],[-4,-3],[1,0],[-4,2]],'#928465');
  path([[-9,-1],[-4,-3],[1,0],[-4,2],[-9,-1]],'#c1a274',.40);
  for(let j=0;j<3;j++)path([[-8+j*1.3,-.7-j*.48],[-3+j*1.3,1.2-j*.48]],'#b9a078',.42);
  const jar=(u,v,k)=>{oval(u-.6,v+.5,1.8*k,.8*k,'#3c302358');
   path([[u-k*.65,v-k*3],[u+k*.65,v-k*3],[u+k*.5,v-k*2],[u+k*1.1,v-k],[u+k*.76,v],[u-k*.77,v],[u-k*1.1,v-k],[u-k*.5,v-k*2]],'#a16f49');
   path([[u+.35*k,v-k*2.5],[u+.7*k,v-k],[u+.46*k,v-.1*k]],'#d0a06b',.42*k);
   oval(u,v-3*k,.65*k,.33*k,'#bb9767');oval(u,v-3*k,.39*k,.18*k,'#644632')
  };
  jar(2,-1,1);jar(4.4,0,.78);
  for(let j=0;j<2;j++){let u=-1+j*3,v=3+j*.6;oval(u-.5,v+.3,2.2,1.15,'#3f332352');
   path([[u-1.7,v-1.8],[u+1.7,v-1.8],[u+1.1,v],[u-1.1,v]],'#8e6e45');
   oval(u,v-1.8,1.7,.86,'#ba995f');oval(u,v-1.8,1.25,.58,'#6f793b');
   for(let n=0;n<3;n++)oval(u+(r()-.5)*1.8,v-1.85+(r()-.5)*.6,.3,.23,['#bd9d4d','#8b9a55','#af7749'][n])
  }
 });
}
function grandSindhCore(g,a,b,f=.95,tier=0,kind='major'){''')
    rep("if(kind==='major'){const daily=householdDetails();g.drawImage(daily,a-72*f,b-47*f,144*f,94*f)}",
        """if(kind==='major'){const daily=householdDetails();g.drawImage(daily,a-72*f,b-47*f,144*f,94*f)}
 const goods=marketCourtyardGoods(),[gx,gy]=kind==='river'?[-23,34]:kind==='east'?[-46,12]:[-18,34];
 g.drawImage(goods,a+(gx-11)*f,b+(gy-7)*f,22*f,14*f)""")
    # Small task-state motion accents after the actual tool reaches contact.
    rep("return {phase,swing,bend};", """const gather=kind==='farm'?Math.max(0,1-Math.abs(phase-.75)/.19):0,contact=Math.max(0,1-Math.abs(phase-.52)/.105);
 return {phase,swing,bend,gather,contact};""")
    rep("if(kind==='farm'&&p.bend>.83){g.save();g.globalAlpha=.72;g.strokeStyle='#c4a35b';g.lineWidth=.38;g.beginPath();g.moveTo(endX,endY+1);g.lineTo(endX+.7,endY-.4);g.moveTo(endX+.4,endY+1);g.lineTo(endX+1.3,endY-.25);g.stroke();g.restore()}",
        """if(kind==='farm'&&p.bend>.83){g.save();g.globalAlpha=.72;g.strokeStyle='#c4a35b';g.lineWidth=.38;g.beginPath();g.moveTo(endX,endY+1);g.lineTo(endX+.7,endY-.4);g.moveTo(endX+.4,endY+1);g.lineTo(endX+1.3,endY-.25);g.stroke();g.restore()}
 // After a harvest reach, a tiny sheaf is briefly gathered against the other
 // hand. Cutting/mining contact produces only a few fading wood/stone specks.
 if(kind==='farm'&&p.gather>.08){
  g.save();g.globalAlpha=.8*p.gather;g.strokeStyle='#c3a057';g.lineWidth=.45;g.lineCap='round';
  let qx=a-dx*.9-.55,qy=b-5.0+p.bend*.65;
  for(let j=0;j<3;j++){g.beginPath();g.moveTo(qx+j*.27,qy+1.5);g.lineTo(qx+(j-1)*.65,qy-.85-j*.24);g.stroke()}
  g.strokeStyle='#927241';g.lineWidth=.36;g.beginPath();g.moveTo(qx-.25,qy+.5);g.lineTo(qx+.72,qy+.5);g.stroke();g.restore();
 }else if(kind!=='farm'&&p.contact>.04){
  g.save();g.globalAlpha=.52*p.contact;g.fillStyle=kind==='camp'?'#b49365':'#c3b29b';
  for(let j=0;j<3;j++){let e=1-p.contact;g.beginPath();g.ellipse(endX+(j-1)*(1.1+e*.7),endY+.25-e*(.6+j*.18),.38,.24,0,0,TAU);g.fill()}g.restore();
 }""")
    rep('function drawPeople(u,a,b,f,citizen){','''function drawPeriodIdle(g,u,key,a,b,facing,now,n){
 const phase=(now*.20+u.i*.382+n*.11)%1,turn=phase>.71&&phase<.84?1:phase>.32&&phase<.42?-1:0;
 // Only genuinely idle existing villagers shift their weight / look around.
 // The foot anchor and all simulation fields remain unchanged.
 g.save();g.translate(a,b);g.transform(1,0,Math.sin(phase*TAU)*.025,.99+.01*Math.cos(phase*TAU),0,0);
 pastFrame(g,key,0,'idle',D(now*.64+n)%2,(facing+turn+16)&15,0,0);g.restore()
}
function drawPeople(u,a,b,f,citizen){''')
    rep("else{let act=moving?'walk':'idle',i=moving?D(pastStep(u,a,b)/10*8+n*3)%8:D(idle*2+n)%2;pastFrame(x,key,0,act,i,facing,a+ox,b+oy)}}",
        "else if(!moving&&!site&&!u.o)drawPeriodIdle(x,u,key,a+ox,b+oy,facing,now,n);else{let act=moving?'walk':'idle',i=moving?D(pastStep(u,a,b)/10*8+n*3)%8:D(idle*2+n)%2;pastFrame(x,key,0,act,i,facing,a+ox,b+oy)}}")
    return s

def apply_sindh_market_life_sw(s):
    if './pastTownLife.webp' in s:return s
    return s.replace('const files=[',"const files=['./pastTownLife.webp',",1)

def apply_sindh_market_life_offline_source(s):
    return s.replace("'pastTown','temple','grandTemple'","'pastTown','pastTownLife','temple','grandTemple'")

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_sindh_market_life(a.source.read_text()))
