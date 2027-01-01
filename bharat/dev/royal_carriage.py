"""One cosmetic royal carriage while both rescued sisters travel together.

Both princesses retain their existing identities, health, coordinates, movement
paths, selection, win/loss logic and save state. No vehicle is spawned.
"""
from pathlib import Path
import json,re
root=Path('bharat');p=root/'index.html';s=p.read_text()
if 'BHARAT_ROYAL_CARRIAGE_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    # Keep the translated first contact before the villager's plea even if the
    # first invasion wave starts before the player discovers the village.
    rep(";if(j===0)narrative('Village elder','The invaders are approaching the Devi temple at the heart of our village. Please protect it and our families!')","")
    rep("narrative('Major Meghnadh','Our special AI translators let us speak your language. We are here to protect you and your people.')","narrative('Major Meghnadh','Our special AI translators let us speak your language. We are here to protect you and your people.');narrative('Village elder','The invading army threatens the Devi temple at the heart of our village. Please protect it and our families!')")
    intro="narrative('Village elder · Sindhi','توهان ڪير آهيو؟ هي گهوڙن کانسواءِ هلندڙ گاڏيون ڪهڙيون آهن؟');narrative('Major Meghnadh','Switch on the translator.');narrative('Expedition translator','Who are you? What are these vehicles that move without horses?');narrative('Major Meghnadh','Our special AI translators let us speak your language. We are here to protect you and your people.');narrative('Village elder','The invading army threatens the Devi temple at the heart of our village. Please protect it and our families!')"
    rep("if(j===0){"+intro+"}","if(j===0)firstVillageContact(true)")
    rep("function arrivalStory(){","function firstVillageContact(plea){"+intro.replace(";narrative('Village elder','The invading army threatens",";if(plea)narrative('Village elder','The invading army threatens")+"}\nfunction arrivalStory(){")
    rep("let j=X.wave-1;X.secured[j]=1;X.found[j]=1;","let j=X.wave-1;if(j===0&&!X.found[0])firstVillageContact(false);X.secured[j]=1;X.found[j]=1;")
    rep("X.met=1;say(0,LINES.found,u.x,u.y,'lab')","X.met=1;say(0,LINES.found,u.x,u.y,'lab');if(X.royalIntro)narrative('Major Meghnadh','Surya Devi, Parimal Devi. Take the royal carriage. We will escort you safely to your father.')")
    rep("Surya Devi: “You took your time. We can walk, and we can fight. Lead on”","Surya Devi: “Our carriage is ready. Please lead us to our father.”")
    rep("Our scouts report a royal party surrounded by the invading force. We must get the king out alive.","Our scouts report a royal party surrounded by the invading force. Dahir’s scattered guards have joined us, but his people still await word of their king. We must get him out alive.")
    # The sisters must reach the same expedition fort as their father.
    rep("let c=cities(0)[0],ladies=S.u.filter(u=>VIPS.includes(u.k))","let c=cities(0).find(expeditionHQ)||cities(0)[0],ladies=S.u.filter(u=>VIPS.includes(u.k))")
    rep("ladies.every(u=>nearest(cities(0),u.x,u.y).d<SCEN.home)","ladies.every(u=>gap(c,u)<SCEN.home)")
    # Do not silently discard unread dialogue when a fast player finishes a map.
    rep("function storyHtml(){", """function storyRecap(){const safe=v=>String(v).replace(/[<>&]/g,c=>({'<':'&lt;','>':'&gt;','&':'&amp;'}[c]));return S.dialogue?.length?'<details class="story-recap"><summary>Remaining story dialogue</summary>'+S.dialogue.map(d=>'<p><strong>'+safe(d.speaker)+'</strong><br><span dir=auto>'+safe(d.text)+'</span></p>').join('')+'</details>':''}
function storyHtml(){""")
    rep("your name and difficulty carry forward.</p><button", "your name and difficulty carry forward.</p>'+storyRecap()+'<button")
    rep("+'</table><button class=\"btn big go\" data-a=new>New game</button>','over')", "+'</table>'+storyRecap()+'<button class=\"btn big go\" data-a=new>New game</button>','over')")
    rep("toast(why(0,'b',kk)||place(0,kk,mode.x,mode.y))", "toast(why(0,'b',kk)||place(0,kk,mode.x,mode.y)||(S.sc?.map===1&&!S.sc.secured[0]?'Secure the first village to release the engineers':'Choose an available worker'))")
    # A period village cannot have a visible electric line until modernised.
    # Preserve the grid itself; only the visual wire/pole layer is gated.
    rep("for(let [a,b,g] of wires){\n  if(!spotted(a)","for(let [a,b,g] of wires){\n  if(S.sc&&!S.test&&(!lorryAllowed(a)||!lorryAllowed(b)))continue;\n  if(!spotted(a)")
    meta=json.loads((root/'past/carriage.json').read_text())
    assert meta['px']==2 and meta['bearings']==16
    rows=meta['rows'];cells=meta['cells'];assert rows['idle']==[0,1] and len(cells)==16*sum(x[1] for x in rows.values())
    meta={'px':meta['px'],'r':rows,'c':[i for cell in cells for i in cell]}
    rep("function drawUnit(u,f){",'''// BHARAT_ROYAL_CARRIAGE_V1; optional visual art, never part of simulation.
const ROYAL_WAGON='''+json.dumps(meta,separators=(',',':'))+''';
artReady.then(async()=>{const q=new Image();q.src='past/carriage.webp';try{await q.decode()}catch{if(!q.naturalWidth)return}ROYAL_WAGON.i=q},()=>{})
function royalCarriagePair(f=1){
 if(!S.sc?.met||S.sc.safe||S.test)return null;
 let a=S.u.find(u=>u.k==='surya'&&u.s===0&&u.hp>0),b=S.u.find(u=>u.k==='parimal'&&u.s===0&&u.hp>0);
 if(!a||!b||a.boat||b.boat||gap(a,b)>40||!(a.mv||a.o?.a==='go')||!(b.mv||b.o?.a==='go'))return null;
 const pos=u=>({x:(u.px??u.x)+(u.x-(u.px??u.x))*f,y:(u.py??u.y)+(u.y-(u.py??u.y))*f});
 let ap=pos(a),bp=pos(b),m={x:(ap.x+bp.x)/2,y:(ap.y+bp.y)/2},x=ap.x+(bp.x-ap.x)*.3,y=ap.y+(bp.y-ap.y)*.3;
 if([ap,bp,m,{x,y}].some(p=>at(p.x,p.y)===1))return null;
 let dx=(a.x-(a.px??a.x))+(b.x-(b.px??b.x)),dy=((a.y-(a.py??a.y))+(b.y-(b.py??b.y)))*YK;
 let yaw=Math.hypot(dx,dy)>.02?Math.atan2(dx,-dy):a.a??0;
 return {a,b,ap,bp,x,y,yaw,bearing:Math.round(yaw*16/TAU)&15,moving:!!(a.mv||b.mv)}
}
function drawRoyalCarriage(p,f){
 const q=ROYAL_WAGON,sz=SOLDIER/q.px,d=pastStep(p.a,p.x,p.y),[row,n]=p.moving?q.r.walk:q.r.idle,i=p.moving?D(d/18*n)%n:0,k=((row+i)*16+p.bearing)*6,c=q.c;
 if(sel.includes(p.a.i)||sel.includes(p.b.i))halo(p.x,p.y+1,25,'#baff92',1.85)
 x.drawImage(q.i,c[k],c[k+1],c[k+2],c[k+3],p.x-c[k+4]*sz,p.y-c[k+5]*sz,c[k+2]*sz,c[k+3]*sz)
 // Both princesses remain independently vulnerable and selectable.
 let health=[p.a,p.b].map(u=>u.hp/maxHp(u.s,u.k));
 if(sel.includes(p.a.i)||sel.includes(p.b.i)||health.some(h=>h<.995)){
  bar(p.x-8,p.y-36,14,health[0],hpc(health[0]));bar(p.x+8,p.y-36,14,health[1],hpc(health[1]))
 }
}
function drawUnit(u,f){''')
    rep('let list=[];picks=[]','let list=[];picks=[];let carriage=ROYAL_WAGON.i?royalCarriagePair(f):null;if(carriage&&onscreen(carriage.x,carriage.y,100))list.push([carriage.y,5,carriage])')
    rep("for(let u of S.u){if(u.s&&!S.reveal&&(!vis[tcell(u.x,u.y)]||hidden(u,0)))continue;if(onscreen(u.x,u.y,60))list.push", "for(let u of S.u){if(carriage&&(u===carriage.a||u===carriage.b))continue;if(u.s&&!S.reveal&&(!vis[tcell(u.x,u.y)]||hidden(u,0)))continue;if(onscreen(u.x,u.y,60))list.push")
    rep('for(let [,k,o] of list)k===4?', 'for(let [,k,o] of list)k===5?drawRoyalCarriage(o,f):k===4?')
    # Tapping the carriage body (when no nearer existing unit is hit) selects its
    # actual first passenger. Underlying unit selection is not replaced.
    rep('let bb=null,bd=1e9;for(let b of S.b)',"""if(!best&&ROYAL_WAGON.i){let p=royalCarriagePair();if(p&&Math.hypot(p.x-wx,(p.y-12-wy)*YK)<18){best=p.a;d=0}}
 let bb=null,bd=1e9;for(let b of S.b)""")
    p.write_text(s)
sw=root/'sw.js';t=sw.read_text()
t=t.replace("const files=[","const files=['./past/carriage.webp',",1) if './past/carriage.webp' not in t else t
t=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'28'",t,count=1);sw.write_text(t)
