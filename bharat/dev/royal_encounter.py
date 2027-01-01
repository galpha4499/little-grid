"""Map 2 royal encounter and small, saved, in-game dialogue windows."""
from pathlib import Path
import re
root=Path('bharat');p=root/'index.html';s=p.read_text()
if 'BHARAT_ROYAL_ENCOUNTER_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:110],s.count(a))
        s=s.replace(a,b,1)
    rep('const CHAPTERS=[',"""// BHARAT_ROYAL_ENCOUNTER_V1
const king=()=>S.u.find(u=>u.k==='dahir'&&u.s===0&&u.hp>0)
const CHAPTERS=[""")
    rep("{t:'Bring Dahir’s daughters home from the old fort'", """{t:'Reach and protect the cornered Raja Dahir',at:king,done:()=>!S.sc.royalIntro||S.sc.dahirMet},
  {t:'Bring Raja Dahir to the Expedition Fort',at:king,done:()=>!S.sc.royalIntro||S.sc.dahirSafe},
  {t:'Bring Dahir’s daughters home from the old fort'""")
    rep('function newGame(power=0,diff=1,demo=0,stage=2){','function newGame(power=0,diff=1,demo=0,stage=2,royalIntro=false){')
    rep('setScene();rewire();','setScene(royalIntro);rewire();')
    rep('function setScene(){','function setScene(royalIntro=false){')
    rep('u.guard=1}\n}\n// The Umayyad side','u.guard=1}\n if(royalIntro)royalEncounter()\n}\n// The Umayyad side')
    rep('function march(L,t){','''function narrative(speaker,text){S.dialogue??=[];S.dialogue.push({speaker,text})}
function royalEncounter(){
 const X=S.sc,k=king();if(!k)return;X.royalIntro=1;X.dahirMet=0;X.dahirSafe=0
 let move=(u,x,y)=>{[u.x,u.y]=snap(0,x,y);u.px=u.x;u.py=u.y;give(u,null)}
 move(k,650,1090)
 let e=S.u.filter(u=>u.s===0&&['sspear','sbow'].includes(u.k)).slice(0,2);e.forEach((u,i)=>move(u,630+i*40,1110))
 let L=[...S.u.filter(u=>u.s===1&&u.k==='uspear').slice(0,5),...S.u.filter(u=>u.s===1&&u.k==='ubow').slice(0,3)]
 X.royalGuard=L.map(u=>u.i)
 L.forEach((u,i)=>{move(u,720+i%4*15,1050+D(i/4)*20);u.guard=0})
 narrative('Major Meghnadh','Our scouts report a royal party surrounded by the invading force. We must get the king out alive.')
}
function royalStory(){
 const X=S.sc,k=king();if(!k)return win(1,'dahir')
 let para=nearest(S.u.filter(u=>u.s===0&&u.k==='para'&&u.hp>0),k.x,k.y)
 if(!X.dahirMet&&para&&para.d<SCEN.follow&&!S.u.some(u=>u.s===1&&u.hp>0&&X.royalGuard.includes(u.i))){
  X.dahirMet=1;narrative('Muhammad ibn al-Qasim · Umayyad camp',"Hajjaj expects word of our conquest. Bring Dahir’s daughters before me; they shall be sent as captives to the Caliph.");narrative('Raja Dahir','I am Raja Dahir of Sindh. Your strange machines and weapons are unknown to me, yet you have saved my life. I would not abandon my people or my daughters. Surya Devi and Parimal Devi are trapped at the old fort. I beseech you: bring them home.')
 }
 if(X.dahirMet&&!X.dahirSafe){
  let h=cities(0).find(expeditionHQ)||cities(0)[0]
  if(h&&gap(h,k)<SCEN.home){X.dahirSafe=1;narrative('Major Meghnadh','The king is safe. Now we bring his daughters home. Not one of them is to be left behind.')}
  else if(para&&para.d>26)give(k,{a:'go',x:para.o.x+12,y:para.o.y+8,atk:false})
 }
}
function march(L,t){''')
    rep('if(S.tut!=null){X.tutDelay=(X.tutDelay||0)+1;X.next++;return}', 'if(S.tut!=null){X.tutDelay=(X.tutDelay||0)+1;X.next++;return}\n if(X.royalIntro&&!X.dahirSafe){X.royalDelay=(X.royalDelay||0)+1;X.next++;return}')
    rep('SCEN.column.at+(X.tutDelay||0)','SCEN.column.at+(X.tutDelay||0)+(X.royalDelay||0)')
    rep('if(X.map===1)return arrivalStory();let c=', 'if(X.map===1)return arrivalStory();if(X.royalIntro&&!X.dahirSafe){let lost=chapter().lost?.();if(lost)return win(1,lost);royalStory();if(S.won!=null||!X.dahirSafe)return}let c=')
    rep("say(0,LINES.safe,c.x,c.y,'lab')}", "say(0,LINES.safe,c.x,c.y,'lab');if(X.royalIntro){narrative('Surya Devi','We feared our father had fallen. You have given us back our family.');narrative('Parimal Devi','We are ready to stand with our people.');narrative('Raja Dahir','My daughters are home. From this day, Sindh will stand with the expedition. Our kingdom is not theirs to take.');if(!X.united){X.united=1;let i=0;for(let k of ['sspear','sspear','sspear','sspear','sbow','sbow','sbow','eleph'])muster(0,k,c.x+50,c.y+90,i++);rehash();say(0,'Sindh has rallied behind the expedition',c.x,c.y,'lab')}}}")
    rep("const waitingVIP=u=>!!(S.sc&&!S.test&&!S.sc.safe&&!S.sc.met&&VIPS.includes(u?.k))","const waitingVIP=u=>!!(S.sc&&!S.test&&(S.sc.royalIntro&&!S.sc.dahirMet&&u?.k==='dahir'||!S.sc.safe&&!S.sc.met&&VIPS.includes(u?.k)))")
    rep('if(waitingVIP(u)){if(u.o)give(u,null);u.mv=0;return}','if(waitingVIP(u)){if(u.o)give(u,null);if(u.k!==\'dahir\'){u.mv=0;return}}')
    rep("let g=goal(),at=g&&g.at();if(S.sc?.map===1)","let g=goal(),at=g&&g.at();if(S.sc?.royalIntro&&!S.sc.dahirSafe)return g&&at?[g.t,'see:'+at.i]:null;if(S.sc?.map!==1&&S.sc?.safe&&at?.k==='city'&&at.hp<=0)return ['Camp walls down. Send special forces or Sindhi spearmen to occupy it.','see:'+at.i];if(S.sc?.map===1)")
    rep("else if(v==='begin2'){save();newGame(0,setup.diff);","else if(v==='begin2'){save();newGame(0,setup.diff,0,2,true);")
    rep('newGame(0,diff);S.sc.arrivalComplete=1;','newGame(0,diff,0,2,true);S.sc.arrivalComplete=1;')
    rep('function tipButton(text){',"""function storyHtml(){let d=S.dialogue?.[0];const safe=v=>String(v).replace(/[<>&]/g,c=>({'<':'&lt;','>':'&gt;','&':'&amp;'}[c]));return d?'<div class="story"><strong>'+safe(d.speaker)+'</strong><p dir=auto>'+safe(d.text)+'</p><button data-a=storynext>Continue</button></div>':''}
function tipButton(text){""")
    rep("+(mission?tipButton(mission[0]):'')+(fresh.map","+(mission?tipButton(mission[0]):'')+(started&&!tut?storyHtml():'')+(fresh.map")
    rep("let [v,k,q]=s.split(':'),n=N(0),b=one()","let [v,k,q]=s.split(':'),n=N(0),b=one()\n if(v==='storynext'){S.dialogue?.shift();save();ui(true);return}")
    rep('</style></head>','\n#msg .story{pointer-events:auto;max-width:min(240px,100%);background:#22231cf4;border:1px solid #b6a18366;border-radius:9px;padding:7px 9px;color:#eadcc8;font-size:12px;line-height:1.3}#msg .story strong{color:#f0d18d}#msg .story p{margin:5px 0 6px}#msg .story button{padding:5px 10px;min-height:26px}\n</style></head>')
    rep('block();rehash();territory();budget=60;rewire();wireUp(99);survey();fog();grid();for(let n of nations())economy(n)\n}\nfunction arrivalStartWorks(){', "block();rehash();territory();budget=60;rewire();wireUp(99);survey();fog();grid();for(let n of nations())economy(n);narrative('Major Meghnadh','Ten years ago, Bhagwati Chamunda came to me in a dream. She placed a rifle in my hands and charged me to defend Bharatvarsh.');narrative('Major Meghnadh','I trained this battalion in secret for a decade. When AI opened a wormhole into the past, we seized the prototype and crossed. There is no road home.');narrative('Major Meghnadh','Sindh. The year is 711. Two villages stand in the path of the invading army. This is where history changes.')\n}\nfunction arrivalStartWorks(){")
    rep("if(j===0)arrivalStartWorks()","if(j===0){arrivalStartWorks();narrative('Paras','Jai Bhawani!');narrative('Village elder','You stood between our families and the mleccha barbarians invading our land. We have oil and metal nearby. Your engineers may establish a base.')}else narrative('Village elder','Both villages are safe. Word has reached Raja Dahir, but the king is surrounded. He needs you now.')")
    rep("LINES.open.split('\\n\\n').map(q=>'<p>'+q+'</p>').join('')","'<p>Two compact chapters · defend the villages, then rally with Raja Dahir.</p><p class=ver>Inspired by historical accounts of Sindh recorded in the Chachnama.</p>'")
    rep('Both villages are secure and your resource base stands. Raja Dahir has heard of your arrival.', 'Both villages are secure and your resource base stands. Raja Dahir has heard of your arrival. <strong>Paras: Jai Bhawani!</strong>')
    rep('The Umayyad camp is broken, Raja Dahir lives, and his daughters are home. Sindh did not fall.', 'Dahir lives. His daughters are free. Sindh stands. <strong>Paras: Jai Bhawani!</strong>')
    rep("X.found[j]=1;say(0,'Discovered '+V[j].name,V[j].x,V[j].y,'lab')", "X.found[j]=1;say(0,'Discovered '+V[j].name,V[j].x,V[j].y,'lab');if(j===0){narrative('Village elder · Sindhi','توهان ڪير آهيو؟ هي گهوڙن کانسواءِ هلندڙ گاڏيون ڪهڙيون آهن؟');narrative('Major Meghnadh','Switch on the translator.');narrative('Expedition translator','Who are you? What are these vehicles that move without horses?');narrative('Major Meghnadh','Our special AI translators let us speak your language. We are here to protect you and your people.')}")
    rep("{t:'Discover and secure the first river village'","{t:'Protect the Devi temple and secure the river village'")
    rep("X.wave++;march(L,v);say(0,'Invading force approaching '+v.name,v.x,v.y,'war')","X.wave++;march(L,v);say(0,'Invading force approaching '+v.name,v.x,v.y,'war');if(j===0)narrative('Village elder','The invaders are approaching the Devi temple at the heart of our village. Please protect it and our families!')")
    rep("narrative('Paras','Jai Bhawani!');narrative('Village elder','You stood between our families", "narrative('Paras','Jai Bhawani!');narrative('Village priest','You protected the Devi temple as though it were your own. We feared you at first, but you stood with us when it mattered.');narrative('Village elder','You stood between our families")
    p.write_text(s)
sw=root/'sw.js';s=sw.read_text();s=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'17'",s,count=1);sw.write_text(s)
