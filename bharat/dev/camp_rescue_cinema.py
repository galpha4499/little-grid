"""Two covered carriages and recovered sacred objects; two visual-only local cuts."""
def apply_camp_rescue_cinema(h):
    if 'BHARAT_CAMP_RESCUE_CINEMA_V1' in h:return h
    def replace(a,b):
        nonlocal h
        if h.count(a)!=1:raise ValueError('camp rescue anchor '+a[:100])
        h=h.replace(a,b)
    anchor='function capture(b,s){\n '+('if(riversideCivic(b))return;\n ' if 'function capture(b,s){\n if(riversideCivic(b))return;\n ' in h else '')+'let old=b.s;'
    replace(anchor,anchor[:-len('let old=b.s;')]+"""const firstLiberation=campaignActive()&&S.sc?.royalIntro&&S.sc.safe&&S.sc.finalBases?.includes(b.i)&&b.s===1&&s===0&&b.from==null;
 let old=b.s;""")
    replace('N(s).res.wealth+=80;\n // BHARAT_STRONGHOLD_RECAPTURE', '''N(s).res.wealth+=80;
 // BHARAT_CAMP_RESCUE_CINEMA_V1 — the durable first-capture flag prevents repeats.
 if(firstLiberation){
  narrative('Expedition scout','The women are free. Two covered carriages are taking them and the recovered gold idols and temple treasures to the Expedition Fort.');
  Object.assign(S.dialogue[S.dialogue.length-1],{rescueCamp:b.i,rescueLeg:'depart'});
  narrative('Expedition steward','Both carriages are safe at the fort. The families are together again. The gold idols will go back to the temple and the treasure to the villages.');
  Object.assign(S.dialogue[S.dialogue.length-1],{rescueCamp:b.i,rescueLeg:'arrive'});
 }
 // BHARAT_STRONGHOLD_RECAPTURE''')
    replace('function storyFocus(d){\n if(!d||!S.sc||S.test||openingLocked())return null;', '''function storyFocus(d){
 if(!d||!S.sc||S.test||openingLocked())return null;
 if(d.rescueCamp!=null){const q=campRescueScene(d);if(!q)return null;let p=q.pads[0],r=q.pads[1],x=(p.x+r.x+q.site.x)/3,y=(p.y+r.y+q.site.y)/3,z=Math.min(1.8,vw/180,vh/220);if(vw>vh&&vh<=520)x+=vw*.22/z;return {x,y:y-10,z,story:true,target:q.site.i}}''')
    replace('function storyVignette(d){let k=', '''function storyVignette(d){if(campRescueScene(d))return rescueShotCanvas(d,'story-vignette');let k=''')
    replace('q.dataset.h=html;paint(q);q.scrollLeft=l;storyAutoBind(q,card);','q.dataset.h=html;paint(q);paintCampRescues(q);q.scrollLeft=l;storyAutoBind(q,card);')
    replace('function drawRoyalCarriage(p,f){', '''// Visual-only local shots, never a route or simulated unit.
function campRescueScene(d){
 if(!d||!Number.isInteger(d.rescueCamp)||!campaignActive()||!S.sc?.safe||!S.sc.finalBases?.includes(d.rescueCamp)||!['depart','arrive'].includes(d.rescueLeg))return null;
 const camp=byId.get(d.rescueCamp),site=d.rescueLeg==='depart'?camp:royalHome();
 if(!camp||camp.from!==1||!storyVisible(site)||site.s!==0)return null;
 const pad=(a,b)=>{
  for(const dx of [-14,0,14])for(const dy of [-14,0,14]){
   let x=a+dx,y=b+dy,c=cell(x,y);
   if(!inRegion(x,y)||ground[c]!==0||bl[c]||wl[c]||!(S.reveal||seen[tcell(x,y)]))return false;
  }
  return true;
 };
 const sign=d.rescueLeg==='depart'?1:-1;
 for(const dy of [110,126,94,78,-110,-126,-94,-78])for(const dx of [48,-48,0,84,-84,120,-120]){
  let a=site.x+dx,b=site.y+dy*sign;
  if(pad(a-25,b)&&pad(a+25,b))return {site,camp,pads:[{x:a-25,y:b,bearing:4},{x:a+25,y:b,bearing:4}]};
 }
 return null
}
function drawRescueWagon(g,p){
 const q=ROYAL_WAGON;if(!q.i)return;
 const k=(q.r.idle[0]*16+p.bearing)*6,c=q.c,sz=SOLDIER/q.px;
 g.drawImage(q.i,c[k],c[k+1],c[k+2],c[k+3],p.x-c[k+4]*sz,p.y-c[k+5]*sz,c[k+2]*sz,c[k+3]*sz)
}
function rescueShotCanvas(d,cls=''){return '<canvas class="'+cls+'" width="180" height="120" data-rescue-shot="'+d.rescueCamp+':'+d.rescueLeg+'" aria-label="Two covered carriages"></canvas>'}
function campRescueVictoryHtml(){
 if(S.won!==0||S.how!=='sindh')return '';
 const ids=[...new Set((S.dialogue||[]).filter(d=>d.rescueCamp!=null).map(d=>d.rescueCamp))];
 return ids.map(i=>{const a={rescueCamp:i,rescueLeg:'depart'},b={rescueCamp:i,rescueLeg:'arrive'};if(!campRescueScene(a)||!campRescueScene(b))return '';return '<div class="rescue-victory"><strong>Two carriages safely returned · '+(S.sc.finalBases[1]===i?'Eastern outpost':'Northern camp')+'</strong><div class="rescue-victory-pair"><figure>'+rescueShotCanvas(a)+'<figcaption>Liberated camp</figcaption></figure><figure>'+rescueShotCanvas(b)+'<figcaption>Expedition Fort</figcaption></figure></div><small>Rescued women and recovered sacred objects.</small></div>'}).join('')
}
function paintCampRescues(el){
 for(const cv of el.querySelectorAll?.('canvas[data-rescue-shot]')||[]){
  if(cv.dataset.rescuePainted)continue;
  const [i,leg]=cv.dataset.rescueShot.split(':'),q=campRescueScene({rescueCamp:Number(i),rescueLeg:leg});
  if(!q||!ROYAL_WAGON.i||!ART.land||!ART.build)continue;
  const g=cv.getContext('2d'),[a,b]=q.pads,p=q.site,xx=(a.x+b.x+p.x)/3,yy=(a.y+b.y+p.y)/3,scale=Math.min(cv.width/240,cv.height/200),sw=cv.width/scale,sh=cv.height/scale;
  g.save();g.fillStyle='#28291f';g.fillRect(0,0,cv.width,cv.height);g.translate(cv.width/2,cv.height/2);g.scale(scale,scale);g.translate(-xx,-yy);
  const sx=Math.max(0,xx-sw/2),sy=Math.max(0,yy-sh/2),ex=Math.min(W,xx+sw/2),ey=Math.min(H,yy+sh/2);
  if(ex>sx&&ey>sy)g.drawImage(ART.land,sx*ART.land.width/W,sy*ART.land.height/H,(ex-sx)*ART.land.width/W,(ey-sy)*ART.land.height/H,sx,sy,ex-sx,ey-sy);
  if(leg==='depart'&&ART.umayyadBurned){const art=ART.umayyadBurned,z=S.sc.finalBases[1]===q.camp.i ? .52/3 : 1/3;g.drawImage(art,p.x-279*z,p.y-161*z,art.width*z,art.height*z)}
  else if(leg==='arrive')house('fort',0,p.x,p.y,1,g);
  if(!S.reveal)g.drawImage(fogC,0,0,W,H);
  q.pads.forEach(o=>drawRescueWagon(g,o));g.restore();cv.dataset.rescuePainted='1';
 }
}
function drawRoyalCarriage(p,f){''')
    replace('if(carriage&&onscreen(carriage.x,carriage.y,100))list.push([carriage.y,5,carriage])','''if(carriage&&onscreen(carriage.x,carriage.y,100))list.push([carriage.y,5,carriage])
 const rescue=!dlg.open&&S.won==null&&campRescueScene(S.dialogue?.[0]);if(rescue)for(const p of rescue.pads)if(onscreen(p.x,p.y,80))list.push([p.y,7,p])''')
    replace('k===6?villageCore(x,o.x,o.y,.95):k===5?', 'k===7?drawRescueWagon(x,o):k===6?villageCore(x,o.x,o.y,.95):k===5?')
    replace("+'</table>'+storyRecap()+(retryEligible()", "+'</table>'+campRescueVictoryHtml()+storyRecap()+(retryEligible()")
    replace("New game</button>'),'over')}", "New game</button>'),'over');paintCampRescues(dlg)}")
    replace('/* BHARAT_MOBILE_BUILD_TABS_V1','.rescue-victory{margin:12px 0}.rescue-victory-pair{display:grid;grid-template-columns:1fr 1fr;gap:6px}.rescue-victory-pair figure{margin:4px 0}.rescue-victory-pair canvas{width:100%;height:auto;border:1px solid #8a7855;border-radius:6px}.rescue-victory-pair figcaption{font-size:12px}\n/* BHARAT_MOBILE_BUILD_TABS_V1')
    return h
if __name__=='__main__':
    import sys
    p=sys.argv[1];h=open(p).read();open(p,'w').write(apply_camp_rescue_cinema(h))
