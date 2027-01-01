"""North-bank royal rescue and one-shot return pursuit, new scenarios only."""
from pathlib import Path
import re
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_RESCUE_STAKES_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 rep('function oldFort(){','''// BHARAT_RESCUE_STAKES_V1
function oldFort(north=false){
 if(north){for(let r=0;r<180;r+=10)for(let i=0;i<16;i++){let x=560+Math.cos(i*TAU/16)*r,y=560+Math.sin(i*TAU/16)*r/YK,ok=x>90&&x<1000&&y>490&&y<710;if(ok)for(let b=-34;b<=44&&ok;b+=10)for(let a=-40;a<=40;a+=10){let c=cell(x+a,y+b);if(ground[c]||bl[c]){ok=false;break}}if(ok&&field(0,470,1290)?.[cell(x,y+40)]<OUT)return [x,y]}}
''')
 rep('let [fx_,fy]=oldFort(),','if(royalIntro)S.sc.rescueStakes=1;let [fx_,fy]=oldFort(royalIntro),')
 rep('if(!X.col&&S.t>=','if(!X.col&&!X.rescueStakes&&S.t>=')
 rep('function story(){','''function rescuePursuit(X,ladies){
 if(!X.rescueStakes||X.safe||!X.met||X.pursuit||ladies.length!==VIPS.length||!ladies.every(u=>u.hp>0&&u.s===0))return;
 let target=ladies[0],c=cities(1)[0],h=royalHome();if(!c||c.hp<=0||h&&ladies.every(u=>gap(h,u)<SCEN.home))return;
 X.pursuit=1;X.col=1;let L=[],i=0,n=[24,30,36][S.diff??1];for(let j=0;j<n;j++)L.push(muster(1,['uspear','ubow','uhorse','ucamel'][j%4],c.x,c.y+95,i++));
 X.pursuitIds=L.map(u=>u.i);march(L,target);rehash();say(0,'Umayyad troops are closing in on the carriage',target.x,target.y,'war');narrative('Expedition scout','Umayyad troops are closing in on the carriage.');
}
function story(){''')
 rep('if(c&&X.met&&ladies.length===VIPS.length','rescuePursuit(X,ladies);if(c&&X.met&&ladies.length===VIPS.length')
 rep('The king is safe. Send Paras north to the Old Royal Fort.','The king is safe. The princesses are beyond the village, across the river. Send Paras north to the Old Royal Fort.')
 # A period village serves as a geographical landmark, not free production.
 # Keep its footprint east of the tested x515 bridge escort route.
 rep("drawStreets()\n drawBelts()\n let list=[];picks=[];","drawStreets()\n drawBelts()\n let list=[];picks=[];if(S.sc?.rescueStakes&&S.sc?.map!==1&&!S.test&&ART.pastTown&&(S.reveal||seen[tcell(590,875)])&&onscreen(590,875,100))list.push([875,6,{x:590,y:875}]);")
 rep("for(let [,k,o] of list)k===5?drawRoyalCarriage(o,f):","for(let [,k,o] of list)k===6?villageCore(x,o.x,o.y,.95):k===5?drawRoyalCarriage(o,f):")
 rep("drawWires();for(let [,k,b] of list)if(!k){plate(b);need(b)}","drawWires();for(let [,k,b] of list)if(!k){plate(b);need(b)}else if(k===6){x.save();let scale=clamp(1/z,.55,1.4);x.translate(b.x,b.y+54);x.scale(scale,scale);x.font='600 11px system-ui';x.textAlign='center';x.textBaseline='middle';let w=x.measureText('Riverside village').width+16;x.fillStyle='#24251bcc';x.beginPath();x.roundRect(-w/2,-8,w,16,8);x.fill();x.fillStyle='#e0cda4';x.fillText('Riverside village',0,0);x.restore()}")
 # The live chase warning lives in the persistent objective, not behind queued dialogue.
 rep("return g&&at?[g.t,'see:'+at.i]:null\n}\nfunction advice()","return g&&at?[S.sc.pursuit&&!S.sc.safe&&S.sc.pursuitIds?.some(i=>byId.get(i)?.hp>0&&byId.get(i).s===1)?'Umayyad pursuit! Escort both princesses to the Expedition Fort':g.t,'see:'+at.i]:null\n}\nfunction advice()")
 p.write_text(s)
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'31'",sw.read_text(),count=1))
