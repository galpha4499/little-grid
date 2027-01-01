"""Original draw-only Sindhi timber bridge detail. Apply after period_villages.py.
Only cosmetic cached canvas art changes; land, collision, routes and anchors are unchanged.
"""
from pathlib import Path


def apply_bridge_detail(s):
    if 'BHARAT_BRIDGE_DETAIL_V1' in s:
        return s
    begin='function drawAncientBridges(){'
    end='\nfunction drawPastFort(b){'
    assert s.count(begin)==1 and s.count(end)==1
    i=s.index(begin); j=s.index(end,i)
    return s[:i]+'''// BHARAT_BRIDGE_DETAIL_V1: weathered timber and stone approaches. Existing path/geometry remains untouched.
function drawAncientBridges(){
 const px=ART.land.width/W,py=ART.land.height/H;
 for(let a of [188,528,858]){
  if(!onscreen(a,798,92))continue;
  const picture=decal('period-bridge-detail-'+a,96,152,(g,r,oval,path)=>{
   // A contiguous neighboring clean terrain strip avoids a seam and cannot include the old steel rails.
   // Sample 100 units away; outer 12 units softly feather into the original river bank.
   const src=a+(a===188?100:-100);
   g.drawImage(ART.land,(src-48)*px,722*py,96*px,152*py,-48,-76,96,152);
   g.save();g.globalCompositeOperation='destination-in';
   let fade=g.createLinearGradient(-48,0,48,0);fade.addColorStop(0,'#0000');fade.addColorStop(.15,'#000');fade.addColorStop(.85,'#000');fade.addColorStop(1,'#0000');g.fillStyle=fade;g.fillRect(-48,-76,96,152);
   fade=g.createLinearGradient(0,-76,0,76);fade.addColorStop(0,'#0000');fade.addColorStop(.07,'#000');fade.addColorStop(.93,'#000');fade.addColorStop(1,'#0000');g.fillStyle=fade;g.fillRect(-48,-76,96,152);g.restore();
   // Worn earth ramps and small retaining stones at the existing deck ends.
   for(let side of [-1,1]){
    let y=side*47,d=side;
    oval(-3,y+d*5,27,8,'#5c4b3435');
    oval(0,y+d*7,26,10,'#9b835c75');
    path([[-24,y-d*2],[24,y-d*2],[23,y+d*6],[17,y+d*11],[-16,y+d*11],[-23,y+d*6]],'#9b835c78');
    path([[-17,y-d*3],[17,y-d*3],[18,y+d*9],[-18,y+d*9]],'#baa88179');
    for(let yy=0;yy<3;yy++)for(let j=0;j<7;j++){
      if(j>1&&j<5&&yy>0)continue;
      let u=-22+j*7+(yy%2)*2.4,v=y+d*(yy*3.1-1.2),w=4.8+r()*2.3,h=2+r()*1.25;
      path([[u-w/2,v-h/2],[u+w/2-1,v-h/2],[u+w/2,v+h/2-.6],[u-w/2+.7,v+h/2]],['#8d8371','#a0957d','#b5a687','#827968'][Math.floor(r()*4)]);
      path([[u-w/2+.5,v-h/2+.2],[u+w/2-1,v-h/2+.2]],'#d6c6a180',.4);
      path([[u-w/2,v+h/2],[u+w/2-.5,v+h/2]],'#55493d93',.5);
    }
    for(let j=0;j<18;j++){let u=(r()-.5)*48,v=y+d*(4+r()*11);oval(u,v,.5+r()*1.05,.28+r()*.55,['#685e4855','#dbbf8a75','#8f765655'][j%3]);}
   }
   // Sun falls from the right: offset shadow, dark lower girders and exposed beam ends.
   let beamShade=g.createLinearGradient(-34,0,-23,0);beamShade.addColorStop(0,'#25372b00');beamShade.addColorStop(1,'#25372b65');g.fillStyle=beamShade;g.fillRect(-34,-46,12,95);oval(-25,-47,7,3,'#25372b33');oval(-25,49,7,3,'#25372b33');
   g.fillStyle='#403326';g.fillRect(-24,-47,48,97);
   g.fillStyle='#594332';g.fillRect(-23,-47,46,94);
   for(let y=-42;y<43;y+=16){
    g.fillStyle='#493726';g.fillRect(-25,y,50,2.8);g.fillStyle='#9b7950';g.fillRect(-25,y-.3,50,.8);
    for(let side of [-1,1]){let u=side*23.8;g.fillStyle='#785637';g.fillRect(u-1.25,y+.3,2.5,1.8);oval(u,y+1.2,.7,.42,'#3f2e20a0');}
   }
   // Individual split-hewn boards, modestly varied grain and irregular seams. All lie inside the old deck width.
   const timber=['#8a704d','#9b8057','#806342','#a1845d','#8d7451','#74583d','#9b7a50'];
   let y=-46,row=0;
   while(y<47.5){
    let h=Math.min(3.15+r()*.92,47.5-y),u0=-19+r()*.38,u1=19-r()*.38;
    g.fillStyle=timber[Math.floor(r()*timber.length)];g.fillRect(u0,y,u1-u0,Math.max(.4,h-.27));
    path([[u0+.2,y+.28],[u1-.3,y+.28]],'#c2a57a90',.42);
    path([[u0+.1,y+h-.12],[u1-.1,y+h-.12]],'#3d2c20b0',.52);
    for(let n=0;n<4;n++){let u=-17+r()*29,v=y+.55+r()*Math.max(.2,h-1.0),length=2.4+r()*7.7;
     path([[u,v],[Math.min(18,u+length*.5),v+(r()-.5)*.38],[Math.min(18,u+length),v+(r()-.5)*.5]],n%2?'#ac8e6177':'#59432f75',.24+r()*.15)}
    if(row%4===2){let u=-12+r()*23,v=y+h*.52;oval(u,v,.9,.34,'#5c463369');oval(u+.1,v,.46,.18,'#58412f90')}
    for(let u of [-17.2,17.2]){oval(u,y+h*.55,.34,.27,'#422f21c2');oval(u+.14,y+h*.48,.15,.11,'#cdb08785')}
    row++;y+=h;
   }
   // Low continuous wooden kerbs, visible side faces and short squared pegs (not a modern guardrail).
   for(let side of [-1,1]){let u=side*21;
    g.fillStyle='#4b3726';g.fillRect(u-2,-49,4,99);g.fillStyle='#745537';g.fillRect(u-1.25,-49,2.5,97);
    path([[u-.7,-48.5],[u-.7,49]],'#b28c5c',.74);path([[u+1.5,-48],[u+1.5,50]],'#3d2c20bf',.8);
    for(let y=-45;y<50;y+=11.5){
     g.fillStyle='#453222';g.fillRect(u-2.2,y-2.5,4.1,5.15);
     g.fillStyle='#92714a';g.fillRect(u-1.9,y-3.45,3.25,4.15);
     path([[u-1.85,y-3.4],[u+1.35,y-3.4],[u+1.15,y-2.25],[u-1.65,y-2.25]],'#bd9865');
     path([[u-1.45,y+.8],[u+1.1,y+.8]],'#5a432ecc',.54);
     oval(u-.1,y-2.1,.38,.33,'#654b33');
    }
   }
  });
  x.drawImage(picture,a-48,722,96,152);
 }
}'''+s[j:]


if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_bridge_detail(p.read_text()))
