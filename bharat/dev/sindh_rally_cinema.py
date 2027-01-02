"""Frame real gathered Sindhi defenders; no state, art or dialogue edits."""
def apply_sindh_rally_cinema(h):
    if 'BHARAT_SINDH_RALLY_CINEMA_V1' in h:return h
    def rep(a,b):
        nonlocal h
        if h.count(a)!=1:raise ValueError('rally anchor '+a)
        h=h.replace(a,b)
    rep('function storyFocus(d){','''// BHARAT_SINDH_RALLY_CINEMA_V1 — existing gathered actors and one-shot camera.
function rallyCinematicShot(wide){
 if(!campaignActive()||S.sc.map===1||!S.sc.safe||!S.sc.united)return null;
 const home=royalHome();if(!storyVisible(home))return null;
 const actors=S.u.filter(u=>u.s===0&&['sspear','sbow','eleph'].includes(u.k)&&Math.hypot(u.x-(home.x+50),u.y-(home.y+90))<120&&storyVisible(u));
 if(actors.length<4)return null;
 let loX=Math.min(...actors.map(u=>u.x)),hiX=Math.max(...actors.map(u=>u.x)),loY=Math.min(...actors.map(u=>u.y)),hiY=Math.max(...actors.map(u=>u.y));
 if(wide){loX=Math.min(loX,home.x-20);hiX=Math.max(hiX,home.x+20);loY=Math.min(loY,home.y-30)}
 const landscape=vw>vh&&vh<=520,usableWidth=landscape?vw*.44:vw-32,usableHeight=landscape?vh-90:vh*.54;
 const z=Math.min(wide?1.62:2.25,usableWidth/(hiX-loX+(wide?36:32)),usableHeight/(hiY-loY+45));
 const xx=(loX+hiX)/2,yy=(loY+hiY)/2,target=actors.reduce((a,b)=>Math.hypot(a.x-xx,a.y-yy)<=Math.hypot(b.x-xx,b.y-yy)?a:b);
 return {x:xx+(landscape?vw*.22/z:0),y:yy-8/z,z,story:true,target:target.i}
}
function storyFocus(d){''')
    rep(' const who=d.speaker,what=d.text;\n if(S.sc.map===1){', ''' const who=d.speaker,what=d.text;
 if(S.sc.map!==1&&who==='Major Meghnadh'&&what.startsWith('Sindh stands with us.')){
  const shot=rallyCinematicShot(true);if(shot)return shot
 }
 if(S.sc.map===1){''')
    rep("else if(who==='Sindhi villagers'){p=royalHome();wide=true}","else if(who==='Sindhi villagers'){const shot=rallyCinematicShot(false);if(shot)return shot;p=royalHome();wide=true}")
    return h
if __name__=='__main__':
    import sys
    p=sys.argv[1];h=open(p).read();open(p,'w').write(apply_sindh_rally_cinema(h))
