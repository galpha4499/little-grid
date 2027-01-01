"""Original map-camera montage and event-linked optional cinematic focus.

The opening is already frozen by opening_gate.py; narrative shots are purely
client-side. Battle-time focus is opt-in and respects fog, with immediate
cancellation when the player moves the camera. No video or audio dependencies.
"""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_CINEMATIC_STORY_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    rep('function storyHtml(){', '''// BHARAT_CINEMATIC_STORY_V1
let cineWorld=null,cineOpening=-1,cineMove=null,cineFlash=0;
const cineMotion=()=>!matchMedia('(prefers-reduced-motion: reduce)').matches;
function cancelCine(){cineMove=null;cineFlash=0}
function cineGo(p,now=performance.now(),duration=680){
 if(!p)return;const dest={x:p.x,y:p.y,z:p.z??z};
 if(!cineMotion()||document.hidden){cx=dest.x;cy=dest.y;z=dest.z;clampCam();cancelCine();return}
 cineMove={world:S,from:{x:cx,y:cy,z},dest,at:now,duration};cineFlash=now;
}
function openingShot(){
 const h=byId.get(S.sc?.hq),p=S.u.find(u=>u.k==='para'&&u.leader)||S.u.find(u=>u.k==='para');
 if(!h)return null;
 if(S.sc.opening===3)return {x:h.x,y:h.y+32,z:max(1.5,vw/640)};
 if(S.sc.opening===2&&p)return {x:p.x+12,y:p.y-12,z:max(2.2,vw/510)};
 if(S.sc.opening===1){const v=arrivalVillages()[0];return {x:(h.x+v.x)*.5,y:(h.y+v.y)*.5+44,z:max(1.08,vw/930)}}
 return null
}
function openingReturn(){cancelCine();const h=byId.get(S.sc?.hq);if(h){z=max(1.6,vw/750);look(h.x,h.y)}cineOpening=0;if(cineMotion())cineFlash=performance.now()}
function cineFrame(now){
 if(cineWorld!==S){cineWorld=S;cineOpening=-1;cancelCine()}
 if(document.hidden){cancelCine();cineOpening=-1;return}
 if(started&&openingLocked()&&!dlg.open&&cineOpening!==S.sc.opening){cineOpening=S.sc.opening;cineGo(openingShot(),now)}
 if(cineMove){let m=cineMove;if(m.world!==S){cancelCine();return}
  const f=clamp((now-m.at)/m.duration,0,1),q=f*f*(3-2*f);
  cx=m.from.x+(m.dest.x-m.from.x)*q;cy=m.from.y+(m.dest.y-m.from.y)*q;z=m.from.z+(m.dest.z-m.from.z)*q;clampCam();if(f===1)cineMove=null
 }
}
function cineMatte(now){
 let opening=started&&openingLocked()&&!dlg.open,fade=cineFlash?max(0,1-(now-cineFlash)/330):0;
 if(!opening&&!fade)return;
 x.save();x.setTransform(dpr,0,0,dpr,0,0);
 if(opening){x.fillStyle='#171710';let h=min(24,vh*.03);x.fillRect(0,0,vw,h);x.fillRect(0,vh-h,vw,h)}
 if(fade){x.globalAlpha=fade*.44;x.fillStyle='#151710';x.fillRect(0,0,vw,vh)}
 x.restore();
}
function storyFocus(d){
 if(!d||!S.sc||S.test||openingLocked())return null;let p=null;
 if(S.sc.map===1){
  if(/Village|priest|farmer|translator|Paras/.test(d.speaker)||/engineers|farmers|temple/.test(d.text)){
   let i=/Both villages|second village/.test(d.text)?1:0;if(!S.sc.found?.[i])return null;p=arrivalVillages()[i];
  }
 }else if(/Qasim/.test(d.speaker))p=S.u.find(u=>u.k==='qasim'&&u.hp>0);
 else if(/Surya|Parimal/.test(d.speaker)||/carriage|daughters home/.test(d.text))p=S.u.find(u=>u.k==='surya'&&u.hp>0);
 else if(/Raja Dahir/.test(d.speaker)||/king|royal party/.test(d.text))p=king();
 if(!p||!inRegion(p.x,p.y))return null;
 // Never reveal the position of an unseen enemy or an unexplored scene.
 if(!S.reveal&&(!seen[tcell(p.x,p.y)]||p.s===1&&(!vis[tcell(p.x,p.y)]||p.k&&U[p.k]&&hidden(p,0))))return null;
 return {x:p.x,y:p.y+18/z,z:clamp(z,1.4,2.3)}
}
function storyEyebrow(d){
 if(openingLocked())return 'I · THE LAST EXPEDITION · '+(4-S.sc.opening)+'/3';
 if(S.sc?.map===1)return 'I · SINDH · 711 CE';
 return 'II · THE KING OF SINDH · 711–712 CE';
}
function storyHtml(){''')
    rep("'<div class=\"story\"><strong>'+safe(d.speaker)", "'<div class=\"story cinematic-card\"><small class=\"scene-tag\">'+storyEyebrow(d)+'</small><strong>'+safe(d.speaker)")
    rep("storyLine(d,safe,'p')+'<button data-a=storynext>Continue</button></div>'","storyLine(d,safe,'p')+'<div class=\"story-actions\"><button data-a=storynext>Continue</button>'+(storyFocus(d)?'<button data-a=storyfocus>Focus scene</button>':'')+'</div></div>'")
    rep("if(v==='storynext'){if(dismissStory()){paused=false;acc=0;last=performance.now()}save();ui(true);return}","if(v==='storyfocus'){const p=storyFocus(S.dialogue?.[0]);if(p)cineGo(p);return}\n if(v==='storynext'){if(dismissStory()){openingReturn();paused=false;acc=0;last=performance.now()}save();ui(true);return}")
    rep('cv.onpointerdown=e=>{if(openingLocked())return;','cv.onpointerdown=e=>{if(openingLocked())return;cancelCine();')
    rep('cv.onwheel=e=>{e.preventDefault();if(openingLocked())return;','cv.onwheel=e=>{e.preventDefault();if(openingLocked())return;cancelCine();')
    rep('const jump=e=>{if(openingLocked())return;','const jump=e=>{if(openingLocked())return;cancelCine();')
    rep("addEventListener('keydown',e=>{if(openingLocked()&&!dlg.open)return;","addEventListener('keydown',e=>{if(openingLocked()&&!dlg.open)return;cancelCine();")
    rep('draw(paused||openingLocked()?1:min(1,acc/.1));pointAt();requestAnimationFrame(frame)','cineFrame(now);draw(paused||openingLocked()?1:min(1,acc/.1));cineMatte(now);pointAt();requestAnimationFrame(frame)')
    rep("page('Map 1 complete · Two villages secured','<p>","page('Map 1 complete · Two villages secured','<p class=\"chapter-cut\">II · THE KING OF SINDH</p><p>")
    rep('started=true;paused=false;dlg.close();paintFog();save();ui(true)}','started=true;paused=false;dlg.close();cineWorld=S;cancelCine();if(cineMotion())cineFlash=performance.now();paintFog();save();ui(true)}')
    rep('</style></head>','''\n/* Cinematic cuts animate only presentation, never the engine. */
#msg .cinematic-card{animation:story-dissolve .26s ease-out}
@keyframes story-dissolve{from{opacity:.35;transform:translateY(3px)}to{opacity:1;transform:translateY(0)}}
.scene-tag{display:block;font-size:10px;line-height:1.3;letter-spacing:.085em;color:#c5a876;margin:0 0 5px}
.story-actions{display:flex;flex-wrap:wrap;gap:5px}.story-actions button{min-height:44px}
.chapter-cut{color:#e8c78b;letter-spacing:.12em;font-size:13px;font-weight:bold;margin:14px 0}
@media(prefers-reduced-motion:reduce){#msg .cinematic-card{animation:none}}
</style></head>''')
    p.write_text(s)
