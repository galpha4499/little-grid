"""Original cached camp artwork. No gameplay, footprint or asset changes.

Apply after the historical town and cinematic layers. The existing camp
positions, red pennant, damage particles and destroyed-state logic remain.
"""
from pathlib import Path

def apply_umayyad_camp_polish(s):
    if 'BHARAT_UMAYYAD_CAMP_POLISH_V1' in s:
        return s
    begin='function drawCamp(b){'
    end='\nconst TOWNX='
    assert s.count(begin)==1 and s.count(end)==1
    i=s.index(begin); j=s.index(end,i)
    return s[:i]+'''// BHARAT_UMAYYAD_CAMP_POLISH_V1: original weathered ridge tents at the existing footprint.
function drawCamp(b){
 const down=b.hp<=0;
 const picture=decal('umayyad-camp-v1-'+(down?'burned':'standing'),184,120,(g,r,oval,path)=>{
  // A soft dust clearing lets the existing grass texture show through.
  g.save();g.translate(0,4);g.scale(1,50/86);
  const ground=g.createRadialGradient(0,0,10,0,0,86);
  ground.addColorStop(0,down?'#55463780':'#a58a5e8c');
  ground.addColorStop(.76,down?'#71604065':'#987d514f');
  ground.addColorStop(1,'#99805b00');g.fillStyle=ground;
  g.fillRect(-86,-86,172,172);g.restore();
  for(let i=0;i<100;i++){let a=r()*TAU,d=Math.sqrt(r())*80;
   oval(Math.cos(a)*d,4+Math.sin(a)*d*.56,.6+r()*1.2,.24+r()*.4,['#5c4d3730','#d3bd8c44','#85725035'][i%3])
  }
  if(down)for(let i=0;i<18;i++){let a=r()*TAU,d=Math.sqrt(r())*64;
   oval(Math.cos(a)*d,4+Math.sin(a)*d*.45,2+r()*4,1+r()*1.7,'#312b2430')
  }
  // An uneven low timber boundary, with the same opening as the inherited ring.
  const fence=(a,b)=>{
   const u=Math.cos(a)*84,v=4+Math.sin(a)*48,x=Math.cos(b)*84,y=4+Math.sin(b)*48,broken=down&&r()<.35;
   if(broken)return;
   path([[u-1,v+2],[x-1,y+2]],'#392e2360',3.3);
   path([[u,v],[x,y]],'#5b462f',2.4);
   path([[u,v-.55],[x,y-.55]],'#9d8058',.75);
   path([[u,v+.8],[u,v-3.4]],'#4e3b28',2.1);
   path([[u-.25,v-.6],[u-.25,v-3.4]],'#b09465',.65);
  };
  for(let a=1.9;a<7.5;a+=.095)if(Math.sin(a)<=0)fence(a,Math.min(7.5,a+.095))
  function tent(u,v,k,chief,variant,burned){
   g.save();g.translate(u,v);g.scale(k,k);
   // Anchor on existing ground point; offset soft shadows to the same side as existing assets.
   oval(-3,6,14,4.8,'#241f1839');oval(-6,6,11,3,'#25221832');
   const P=[[-12,-2],[-4,-13],[6,-5],[-2,8]],
         Q=[[-4,-13],[2,-7],[12,3],[6,-5]],
         F=[[-2,8],[6,-5],[12,3]];
   const palettes=[['#bba885','#dbc9a2','#998362','#776347'],['#bda783','#d6ba90','#937b59','#715b40'],['#a89879','#cbbb99','#8d7758','#695840']];
   let c=palettes[variant%3];if(burned)c=['#8d795a','#b1a07c','#7a654b','#62513d'];
   // Two opaque cloth planes and one angled entrance gable.
   path(P,c[0]);path(Q,c[1]);path(F,c[2]);
   // Velvet shadows beneath the overhanging cloth, and ridge/seam glints.
   path([[-12,-2],[-2,8],[12,3]],'#52452fa0',.8);
   path([[-4,-13],[6,-5]],'#f1deb383',.58);
   path([[2,-7],[12,3]],'#e7d2a568',.52);
   path([[-4,-11],[-10,-2]],'#e3cda96a',.44);
   path([[6,-4],[0,7]],'#d4b98b70',.45);
   // Open entrance reads as a small triangular shaded recess at native zoom.
   path([[1,6],[5,-1],[8,4]],c[3]);
   path([[3,5],[5,.8],[6,4.5]],'#30291e');
   path([[1,6],[5,-1]],'#d0bc906d',.45);
   // Clip sparse fabric grain and creases to the two cloth planes, not the ground.
   for(let poly of [P,Q]){
    g.save();g.beginPath();poly.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.closePath();g.clip();
    for(let n=0;n<19;n++){let a=-12+r()*23,b=-13+r()*20;
     path([[a,b],[a+1+r()*3,b+1+r()*2]],n%2?'#6d593321':'#f5e6c52a',.36)
    }
    g.restore()
   }
   // The main pavilion carries only the inherited restrained red team marking.
   if(chief){path([[-6,-4],[3,3],[4,2],[-5,-5]],'#9d392e');path([[3,3],[9,1.5],[9.5,.6],[4,2]],'#7e352a')}
   // Thin guy ropes and short stakes are intentionally tiny; they don't change the silhouette.
   for(let [a,b,c,d] of [[-12,-2,-15,2],[12,3,14,6]]){path([[a,b],[c,d]],'#5a49398b',.4);path([[c,d-.7],[c,d+.5]],'#614a31',.55)}
   g.restore()
  }
  let places=[];for(let row=0;row<4;row++)for(let j=0;j<5;j++){
   let u=(j-2)*29+(row%2?10:-4),v=-28+row*18;
   if((u/76)**2+((v-2)/42)**2>1||row===1&&j===2||down&&(row+j)%2)continue;
   places.push({u,v,k:.91+(row+j)%3*.035,chief:false,variant:(row+j)%3})
  }
  if(!down)places.push({u:0,v:-1,k:2.05,chief:true,variant:0});
  places.sort((a,b)=>a.v-b.v);
  for(let p of places)tent(p.u,p.v,p.k,p.chief,p.variant,down);
  // Front boundary overlaps the feet as in the original depth order.
  for(let a=1.9;a<7.5;a+=.095)if(Math.sin(a)>0)fence(a,Math.min(7.5,a+.095));
  if(!down){path([[0,-31],[0,-48]],'#604831',1.15);path([[.4,-48],[14,-44.2],[.4,-40.5]],'#a93629');path([[.4,-48],[14,-44.2]],'#d06a4b',.55)}
 });
 x.drawImage(picture,b.x-92,b.y-60,184,120);
 if(b.hp<b.mx*.67)for(let [u,v] of [[-30,-10],[28,4]]){smoke(b.x+u,b.y+v-8);blaze(b.x+u,b.y+v,b.hp<=0?1.2:.8)}
}
''' + s[j:]

if __name__=='__main__':
    p=Path('bharat/index.html')
    before=p.read_text()
    after=apply_umayyad_camp_polish(before)
    if after!=before:p.write_text(after)
