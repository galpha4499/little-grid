const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
for(const m of h.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new Function(m[1]);
new Function(e+`
{
 const ck=(v,m)=>{if(!v)throw Error(m)};
 newGame(0,1,0,2,true);let X=S.sc,h=royalHome(),K=king();X.dahirMet=X.dahirSafe=1;K.x=h.x;K.y=h.y;S.calm=1;
 let L=S.u.filter(u=>VIPS.includes(u.k)),P=S.u.filter(u=>u.s===0&&u.k==='para'),A=P[0],B=P[1],ids=L.map(u=>u.i);
 for(let u of P.slice(2)){u.x=h.x;u.y=h.y}
 A.x=L[0].x-40;A.y=L[0].y+15;B.x=L[1].x+48;B.y=L[1].y+15;rehash();story();
 ck(X.met&&X.escortPara===A.i,'One shared initial escort not nearest midpoint');
 const aid=A.i,bid=B.i;let maxGap=gap(...L);
 give(A,{a:'go',x:h.x,y:h.y,atk:false});give(B,{a:'go',x:820,y:600,atk:false});
 for(let j=0;j<1300&&!S.sc.safe;j++){
  S.t+=.1;budget=5;for(let u of [A,B,...L]){if(u.hp>0)think(u,.1);ck(at(u.x,u.y)!==1,'Escort or VIP entered water')}
  if(j%10===0)story();
  maxGap=Math.max(maxGap,gap(...L));
  if(j===70){ck(S.sc.escortPara===aid&&maxGap<40,'Sisters split despite shared escort');ck(unpack(pack()),'Mid-rescue save failed');X=S.sc;A=byId.get(aid);B=byId.get(bid);L=ids.map(i=>byId.get(i));ck(X.escortPara===aid,'Saved escort ID lost')}
 }
 ck(S.sc.safe&&S.sc.united&&maxGap<40,'Real route failed to deliver paired sisters');console.log('Shared escort crossing and save: both home; max pair separation '+maxGap.toFixed(1));
 let u=L[0];give(u,{a:'go',x:h.x+40,y:h.y+45,atk:false});let manual=u.o;story();ck(u.o===manual,'Released princess manual order overwritten');
 newGame(0,1,0,2,true);X=S.sc;X.dahirMet=X.dahirSafe=X.met=1;L=S.u.filter(u=>VIPS.includes(u.k));P=S.u.filter(u=>u.s===0&&u.k==='para');A=P[0];B=P[1];A.x=L[0].x-20;A.y=L[0].y;B.x=L[1].x+25;B.y=L[1].y;X.escortPara=A.i;A.hp=0;followRoyalPair(X,L);ck(X.escortPara===B.i,'Lost escort not reassigned');
 B.fly={};followRoyalPair(X,L);ck(X.escortPara!==B.i,'Airborne unit became escort');delete X.escortPara;ck(unpack(pack()),'Old save without shared key fails');X=S.sc;L=S.u.filter(u=>VIPS.includes(u.k));followRoyalPair(X,L);ck(!X.escortPara,'Old save inferred an absent escort');let replacement=S.u.find(u=>u.k==='para'&&u.s===0&&u.hp>0&&!u.fly);replacement.x=L[0].x-24;replacement.y=L[0].y;followRoyalPair(X,L);ck(X.escortPara===replacement.i,'Old save failed to reacquire approaching escort');
 console.log('Shared escort loss, airborne exclusion, old save migration and released princess control pass');
}
`)();
