"""Two small original in-card cutaways; no camera/fog changes or new assets."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_STORY_CUTAWAYS_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b,1)
 rep("Hajjaj expects news of our conquest. Bring Dahir’s daughters before me. They shall be sent captive to the Caliph.","Hajjaj awaits word of our conquest. Bring me Dahir’s daughters. The Caliph shall receive them as captives.")
 rep("function storyHtml(){","""// BHARAT_STORY_CUTAWAYS_V1
function storyVignette(d){let k=/Muhammad ibn al-Qasim/.test(d.speaker)?'qasim-scene':d.speaker==='Sindhi villagers'?'rally-scene':'';return k?'<canvas class="story-vignette" width="108" height="108" data-p="'+k+'" aria-hidden="true"></canvas>':''}
function storyHtml(){""")
 rep("storyLine(d,safe,'p')+'<div class=\"story-actions\">","storyVignette(d)+storyLine(d,safe,'p')+'<div class=\"story-actions\">")
 rep("if(k.startsWith('period-')&&['farm','camp','store'].includes(k.slice(7))&&ART.pastTown&&ART.build)","""if(k==='qasim-scene'||k==='rally-scene'){
   // Reuse the existing exact 16-bearing art in a purely illustrative cutaway, not a real map view.
   const q=k==='qasim-scene';g.fillStyle='#26291e';g.fillRect(0,0,36,36);
   let glow=g.createRadialGradient(20,23,2,18,20,21);glow.addColorStop(0,q?'#88734475':'#88784975');glow.addColorStop(1,'#24261c00');g.fillStyle=glow;g.fillRect(0,0,36,36);
   g.fillStyle='#13160f55';g.beginPath();g.ellipse(18,30,16,3,0,0,TAU);g.fill();
   if(q&&PAST.uhorse?.i){for(const [a,b,z] of [[7,23,.43],[29,23,.43],[18,29,.57]])pastFrame(g,'uhorse',1,'idle',0,5,a,b,z);g.strokeStyle='#876b46';g.lineWidth=.65;g.beginPath();g.moveTo(28,24);g.lineTo(28,8);g.stroke();g.fillStyle='#9e4032';g.beginPath();g.moveTo(28,8);g.lineTo(35,10);g.lineTo(28,13);g.fill()}
   else if(!q&&PAST.sspear?.i&&PAST.sbow?.i){pastFrame(g,'sbow',0,'idle',0,6,8,25,.9);pastFrame(g,'sspear',0,'idle',0,6,24,25,.9);pastFrame(g,'sspear',0,'idle',0,5,16,32,.95)}
   else sprite(q?'qasim':'sspear',q?1:0,3,18,26,g)
  }else if(k.startsWith('period-')&&['farm','camp','store'].includes(k.slice(7))&&ART.pastTown&&ART.build)""")
 rep('</style></head>','\n#msg .story-vignette{float:right;width:74px;height:74px;margin:4px 0 5px 8px;border-radius:5px;border:1px solid #b6a18345;pointer-events:none}.story-actions{clear:both}\n</style></head>')
 p.write_text(s)
