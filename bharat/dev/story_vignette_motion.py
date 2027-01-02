"""Living story cutaway: a quiet standard and warm illumination, existing illustrations only."""
MARK='// BHARAT_STORY_VIGNETTE_MOTION_V1'

def apply_story_vignette_motion(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    a=s.index("  if(k==='qasim-scene'||k==='rally-scene'){")
    b=s.index("  }else if((S?.sc",a)
    s=s[:a]+"""  if(k==='qasim-scene'||k==='rally-scene'){
   drawStoryCutaway(g,k,cineMotion()?performance.now()/1000:0);
"""+s[b:]
    rep("function paint(el){",'''// BHARAT_STORY_VIGNETTE_MOTION_V1 — decorative existing story art, never simulation.
function drawStoryCutaway(g,k,seconds=0){
 const q=k==='qasim-scene',lamp=Math.sin(seconds*1.8)*.65;
 g.fillStyle='#26291e';g.fillRect(0,0,36,36);
 const glow=g.createRadialGradient(20+lamp,23,2,18,20,21);
 glow.addColorStop(0,q?'#88734475':'#88784975');glow.addColorStop(1,'#24261c00');g.fillStyle=glow;g.fillRect(0,0,36,36);
 g.fillStyle='#13160f55';g.beginPath();g.ellipse(18,30,16,3,0,0,TAU);g.fill();
 if(q&&PAST.uhorse?.i){
  // Keep the historical leader distinguishable even in the little dialogue illustration.
  pastFrame(g,'uhorse',1,'idle',0,5,7,23,.43);
  pastFrame(g,'uhorse',1,'idle',0,5,29,23,.43);
  pastFrame(g,PAST.qasim?.i?'qasim':'uhorse',1,'idle',0,5,18,29,.57);
  const ripple=Math.sin(seconds*2.7)*.85;
  g.strokeStyle='#876b46';g.lineWidth=.65;g.beginPath();g.moveTo(28,24);g.lineTo(28,8);g.stroke();
  g.fillStyle='#9e4032';g.beginPath();g.moveTo(28,8);g.quadraticCurveTo(31,8.6+ripple,35,10-ripple*.35);
  g.lineTo(34.4,13+ripple*.2);g.quadraticCurveTo(31,12.2+ripple*.5,28,13);g.closePath();g.fill();
  g.strokeStyle='#c29b6088';g.lineWidth=.36;g.beginPath();g.moveTo(28.3,8.6);g.quadraticCurveTo(31,9.2+ripple,34.6,10.5-ripple*.35);g.stroke();
 }else if(!q&&PAST.sspear?.i&&PAST.sbow?.i){
  pastFrame(g,'sbow',0,'idle',0,6,8,25,.9);pastFrame(g,'sspear',0,'idle',0,6,24,25,.9);pastFrame(g,'sspear',0,'idle',0,5,16,32,.95)
 }else sprite(q?'qasim':'sspear',q?1:0,3,18,26,g)
}
// One tiny canvas only, at most eight times per second. Preserve the
// connected reading card and its controls; skip hidden/modal/reduced motion.
let cutawayAt=-Infinity;
function cutawayFrame(now){
 if(!started||document.hidden||dlg.open||!ART.motor||now-cutawayAt<125)return;
 cutawayAt=now;if(!cineMotion())return;
 const c=$('#msg').querySelector('.story-vignette');
 if(!c)return;
 if(c.hidden||!['qasim-scene','rally-scene'].includes(c.dataset.p))return;
 const g=c.getContext('2d'),n=c.width;
 g.clearRect(0,0,n,n);g.save();g.scale(n/36,n/36);
 drawStoryCutaway(g,c.dataset.p,now/1000);g.restore()
}
function paint(el){''')
    rep("cineFrame(now);draw(paused||openingLocked()?1:min(1,acc/.1));cineMatte(now);pointAt();requestAnimationFrame(frame)","cineFrame(now);draw(paused||openingLocked()?1:min(1,acc/.1));cineMatte(now);pointAt();cutawayFrame(now);requestAnimationFrame(frame)")
    return s
