// ================================================================ STAND-INS
// Plain figures for the units of 711, drawn in code until the real artwork is approved. Same scale as the soldiers.
const CLOTH={sspear:'#d9c29a',sbow:'#c9a06a',uspear:'#8d949c',ubow:'#b9a888',uhorse:'#8d949c',ucamel:'#a89a7c',qasim:'#5d4a3a'}
function man(g,x,y,f,o){ // f is the way he faces, -1 or 1
 let s=o.s||1,w=o.step||0;g.save();g.translate(x,y);g.scale(s*f,s);g.lineCap='round'
 g.fillStyle='#0003';g.beginPath();g.ellipse(0,0,3.4,1.5,0,0,7);g.fill()
 g.strokeStyle=o.leg||'#6b4a33';g.lineWidth=1.3;g.beginPath();g.moveTo(-.6,-4);g.lineTo(-.8+w*1.6,0);g.moveTo(.6,-4);g.lineTo(.8-w*1.6,0);g.stroke()
 g.fillStyle=o.c;g.beginPath();g.moveTo(-1.9,-8.6);g.lineTo(1.9,-8.6);g.lineTo(2.3,-3);g.lineTo(-2.3,-3);g.fill()
 g.fillStyle=o.t;g.fillRect(-2.1,-5.6,4.2,1.1)
 g.fillStyle='#8a5a3c';g.beginPath();g.arc(0,-10,1.5,0,7);g.fill()
 g.fillStyle=o.head;g.beginPath();if(o.cone){g.moveTo(-1.7,-10);g.lineTo(0,-13.4);g.lineTo(1.7,-10)}else g.arc(0,-10.6,1.6,Math.PI,0);g.fill()
 let a=o.hit||0
 if(o.spear){g.strokeStyle='#5a4128';g.lineWidth=.7;g.beginPath();g.moveTo(1.6-a*2,-2);g.lineTo(3+a*5,-15+a*7);g.stroke();g.fillStyle='#dfe6ea';g.beginPath();g.arc(3+a*5,-15+a*7,.8,0,7);g.fill()}
 if(o.shield){g.fillStyle=o.shield;g.strokeStyle='#2b2018';g.lineWidth=.4;g.beginPath();g.ellipse(1.6,-6,1.9,2.4,0,0,7);g.fill();g.stroke();g.fillStyle=o.t;g.beginPath();g.arc(1.6,-6,.7,0,7);g.fill()}
 if(o.bow){g.strokeStyle='#4d3216';g.lineWidth=.8;g.beginPath();g.arc(1.4,-7,o.bow,-1.25,1.25);g.stroke()}
 g.restore()
}
function beast(g,x,y,f,o){ // horse or camel with its rider
 let w=o.step||0;g.save();g.translate(x,y);g.scale(f*(o.s||1),o.s||1);g.lineCap='round';g.fillStyle='#0003';g.beginPath();g.ellipse(0,0,9,3,0,0,7);g.fill()
 g.strokeStyle=o.coat;g.lineWidth=1.5;g.beginPath();for(let [a,p] of [[-5,w],[-3.6,-w],[4,-w],[5.2,w]]){g.moveTo(a,-6);g.lineTo(a+p*2.4,0)}g.stroke()
 g.fillStyle=o.coat;g.beginPath();g.ellipse(0,-8,7,3.1,0,0,7);g.fill();g.lineWidth=o.camel?2:2.8;g.beginPath();g.moveTo(5.5,-9);if(o.camel)g.quadraticCurveTo(9,-8,9,-14);else g.lineTo(8.6,-13.4);g.stroke()
 g.beginPath();g.ellipse(10.2,-14.4,2.4,1.2,.35,0,7);g.fill();if(o.camel){g.beginPath();g.ellipse(-.6,-11,3,2.6,0,0,7);g.fill()}
 g.lineWidth=1;g.beginPath();g.moveTo(-6.8,-9);g.lineTo(-9,-5);g.stroke();g.fillStyle=o.t;g.fillRect(-2.4,-11,4.8,3.2);g.restore()
 man(g,x+f*.2,y-(o.camel?9:7)*(o.s||1),f,{...o.rider,hit:o.hit,s:.92*(o.s||1)})
}
function tusker(g,x,y,f,o){
 let w=o.step||0,c=o.coat;g.save();g.translate(x,y);g.scale(f*1.25,1.25);g.lineCap='round';g.fillStyle='#0004';g.beginPath();g.ellipse(0,0,15,4.6,0,0,7);g.fill()
 g.strokeStyle=c;g.lineWidth=4;g.beginPath();for(let [a,p] of [[-7,w],[-4,-w],[5,-w],[8,w]]){g.moveTo(a,-8);g.lineTo(a+p*1.8,-1)}g.stroke()
 g.fillStyle=c;g.beginPath();g.ellipse(0,-13,12,7,0,0,7);g.fill();g.beginPath();g.ellipse(12,-16,4.8,5,0,0,7);g.fill()
 g.strokeStyle=c;g.lineWidth=2.4;g.beginPath();g.moveTo(15.4,-15);if(o.panic)g.quadraticCurveTo(21,-17,19,-26);else g.quadraticCurveTo(19,-9,17,-2);g.stroke()
 g.strokeStyle='#f3ecd8';g.lineWidth=1.1;g.beginPath();g.moveTo(14.6,-12);g.quadraticCurveTo(18,-10,20,-12);g.stroke()
 g.fillStyle='#0002';g.beginPath();g.ellipse(10,-16,2.6,3.8,-.2,0,7);g.fill();g.fillStyle=o.t;g.beginPath();g.moveTo(-6,-19);g.lineTo(5,-19);g.lineTo(6,-10);g.lineTo(-7,-10);g.fill()
 g.fillStyle=o.gold?'#d9a93a':'#7a5532';g.fillRect(-6,-23,11,4);g.restore()
 man(g,x+f*11,y-25,f,{c:'#caa978',t:o.t,head:'#efe2c4',s:.85});man(g,x-f*3,y-28,f,{c:o.gold?'#c8342c':'#caa978',t:o.gold?'#f1cf63':o.t,head:o.gold?'#f1cf63':'#efe2c4',bow:4,s:.95,hit:o.hit})
 if(o.gold){g.strokeStyle='#8a6a2a';g.lineWidth=.9;g.beginPath();g.moveTo(x-f*6,y-30);g.lineTo(x-f*6,y-47);g.stroke();g.fillStyle='#f4efe2';g.strokeStyle='#d9a93a';g.beginPath();g.moveTo(x-f*6-10,y-45);g.quadraticCurveTo(x-f*6,y-55,x-f*6+10,y-45);g.closePath();g.fill();g.stroke()}
}
function catapult(g,x,y,f,o){
 let a=o.hit?-.9+1.9*o.hit:-.9;g.save();g.translate(x,y);g.scale(f,1);g.fillStyle='#0004';g.beginPath();g.ellipse(0,0,15,5,0,0,7);g.fill()
 g.strokeStyle='#6d4b2a';g.lineWidth=2;g.lineCap='round';g.beginPath();g.moveTo(-11,0);g.lineTo(0,-22);g.lineTo(11,0);g.moveTo(-7,-7);g.lineTo(7,-7);g.stroke()
 g.translate(0,-22);g.rotate(a);g.strokeStyle='#8a6236';g.lineWidth=2.2;g.beginPath();g.moveTo(-20,0);g.lineTo(10,0);g.stroke();g.strokeStyle='#cbb58c';g.lineWidth=.6;g.beginPath();for(let j=-2;j<3;j++){g.moveTo(10,0);g.lineTo(12+j,12)}g.stroke();g.restore()
 for(let j=0;j<4;j++)man(g,x+f*(9+j%2*6),y+2+j*2-(j>1?5:0),-f,{c:CLOTH.ubow,t:o.t,head:'#e9e0cb',s:.85,step:o.step})
}
const SPOTS=[[-9,-5],[1,-6],[10,-4],[-6,3],[4,4],[13,3]]
function figure(g,k,s,x,y,f,o={}){
 let t=s?'#ff4829':'#1189ff',w=o.step||0,hit=o.hit||0
 if(k==='surya'||k==='parimal'){let c=k==='surya'?'#c9472f':'#1f7f72';g.fillStyle='#0003';g.beginPath();g.ellipse(x,y,3.4,1.5,0,0,7);g.fill();g.fillStyle=c;g.beginPath();g.moveTo(x-1.6,y-9);g.lineTo(x+1.6,y-9);g.lineTo(x+3.2,y);g.lineTo(x-3.2,y);g.fill();g.fillStyle='#f1cf63';g.fillRect(x-3.1,y-1,6.2,.9);g.fillRect(x-1.6,y-6.4,3.2,.7);g.fillStyle='#8a5a3c';g.beginPath();g.arc(x,y-10.4,1.5,0,7);g.fill();g.fillStyle='#21140e';g.beginPath();g.arc(x-f*.5,y-10.9,1.6,2.6,6.6);g.fill();g.strokeStyle='#f6e3b0';g.lineWidth=1;g.beginPath();g.moveTo(x-2,y-8);g.quadraticCurveTo(x,y-5,x+2.4,y-4);g.stroke();return}
 if(k==='eleph'||k==='dahir')return tusker(g,x,y,f,{t,coat:k==='dahir'?'#d9d4cb':'#77716c',gold:k==='dahir',step:w,hit,panic:o.panic})
 if(k==='usiege')return catapult(g,x,y,f,{t,step:w,hit})
 if(k==='qasim'){beast(g,x,y,f,{t,coat:'#2e2521',step:w,hit,s:1.12,rider:{c:'#4a6a58',t:'#f1cf63',head:'#d6dbe0',cone:1,spear:1}});g.strokeStyle='#5a4128';g.lineWidth=.9;g.beginPath();g.moveTo(x-f*11,y);g.lineTo(x-f*11,y-27);g.stroke();g.fillStyle=t;g.beginPath();g.moveTo(x-f*11,y-27);g.lineTo(x-f*22,y-24);g.lineTo(x-f*11,y-20);g.fill();return}
 if(k==='uhorse'||k==='ucamel'){for(let [j,[a,b]] of [[-9,-5],[7,-2],[-3,6]].entries())beast(g,x+a,y+b,f,{t,coat:k==='ucamel'?'#c19a63':['#6b4529','#8a6746','#3f2d22'][j],camel:k==='ucamel',step:w*(j%2?-1:1),hit,s:.86,rider:{c:CLOTH[k],t,head:k==='ucamel'?'#efe6d2':'#c3cad0',cone:k==='uhorse',spear:1,shield:k==='ucamel'?'#9b7445':0}});return}
 let bow=k==='ubow'||k==='sbow',um=k[0]==='u'
 for(let [j,[a,b]] of SPOTS.entries())man(g,x+a,y+b,f,{c:CLOTH[k],t,leg:um?'#54463a':'#8a5a3c',head:um?bow?'#e9e0cb':'#c3cad0':j%2?'#f0e4c8':'#3a241a',cone:um&&!bow,spear:!bow,shield:bow?0:um?'#a6442e':'#6f4d2c',bow:bow?um?3.2:4.6:0,step:w*(j%2?-1:1),hit})
}
function drawAncient(u,a,b,f){
 let yaw=u.a??0,face=Math.sin(yaw)<-.05?-1:Math.sin(yaw)>.05?1:u.s?-1:1,fast=speedOf(u)/20,step_=u.mv?Math.sin((S.t+f*.1)*9*min(1.7,max(.8,fast))+u.i):0,since=u.show>0?3-u.show:9,hit=since<.35?Math.sin(since/.35*Math.PI):0
 figure(x,u.k,u.s,a,b,face,{step:step_,hit,panic:u.panic>0})
 if(u.panic>0){x.fillStyle='#ffd27a';x.font='700 11px sans-serif';x.fillText('!',a-2,b-52)}
}
function drawFallenAncient(g){let k=min(1,(46-(S.t-g.t))/8);x.save();x.globalAlpha=.9*k;x.translate(g.x,g.y);let big=cls(g.k)==='eleph'
 if(big){x.fillStyle=g.k==='dahir'?'#d9d4cb':'#77716c';x.beginPath();x.ellipse(0,0,17,8,.1,0,7);x.fill();x.beginPath();x.ellipse(16,2,6,5,0,0,7);x.fill()}
 else if(g.k==='usiege'){x.strokeStyle='#4d3520';x.lineWidth=2;x.beginPath();x.moveTo(-14,3);x.lineTo(12,-4);x.moveTo(-8,-6);x.lineTo(9,6);x.stroke()}
 else for(let [j,[a,b]] of SPOTS.entries()){if(cls(g.k)==='horse'){if(j>2)break;x.fillStyle=g.k==='ucamel'?'#c19a63':'#5b3c26';x.beginPath();x.ellipse(a,b,7,2.8,j,0,7);x.fill()}x.fillStyle=CLOTH[g.k]||'#999';x.beginPath();x.ellipse(a+(cls(g.k)==='horse'?4:0),b,3.6,1.3,j*1.3,0,7);x.fill()}
 x.restore()}
// The Umayyad camp: rows of plain tents behind a ditch.
function drawCamp(b){
 x.save();x.translate(b.x,b.y);x.fillStyle='#8d7448';x.globalAlpha=.55;x.beginPath();x.ellipse(0,4,86,50,0,0,7);x.fill();x.globalAlpha=1;x.strokeStyle='#5f4a2c';x.lineWidth=4;x.beginPath();x.ellipse(0,4,84,48,0,1.9,7.5);x.stroke()
 let down=b.hp<=0;for(let r=0;r<4;r++)for(let j=0;j<5;j++){let u=(j-2)*29+(r%2?10:-4),v=-28+r*18;if((u/76)**2+((v-2)/42)**2>1||r===1&&j===2)continue;if(down&&(r+j)%2)continue;x.fillStyle='#0003';x.beginPath();x.ellipse(u+2,v+6,13,4,0,0,7);x.fill();x.fillStyle=(r+j)%3?'#d8cbaa':'#c7b48c';x.beginPath();x.moveTo(u-11,v+5);x.lineTo(u,v-9);x.lineTo(u+11,v+5);x.fill();x.fillStyle='#8d7a55';x.beginPath();x.moveTo(u,v-9);x.lineTo(u+11,v+5);x.lineTo(u+3,v+5);x.fill()}
 if(!down){x.fillStyle='#e9dfc4';x.beginPath();x.moveTo(-24,2);x.lineTo(0,-32);x.lineTo(24,2);x.fill();x.fillStyle='#b9a67a';x.beginPath();x.moveTo(0,-32);x.lineTo(24,2);x.lineTo(6,2);x.fill();x.fillStyle='#ff4829';x.fillRect(-15,-10,30,2.4);x.strokeStyle='#5a4128';x.lineWidth=1.2;x.beginPath();x.moveTo(0,-32);x.lineTo(0,-48);x.stroke();x.beginPath();x.moveTo(0,-48);x.lineTo(15,-44);x.lineTo(0,-40);x.fill()}
 x.restore();if(b.hp<b.mx*.67)for(let [u,v] of [[-30,-10],[28,4]]){smoke(b.x+u,b.y+v-8);blaze(b.x+u,b.y+v,b.hp<=0?1.2:.8)}
}
