"""Keep existing Para formation locations but reduce avoidable crossing on new orders."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_PARA_FORMATION_SLOTS_V1' not in s:
 a=""" L.forEach((u,i)=>{let r=D(i/wide),n=min(wide,L.length-r*wide),c=i%wide-(n-1)/2,a=x-dy*c*gapv-dx*r*gapv,b=y+(dx*c*gapv-dy*r*gapv)/YK;[a,b]=flies(u.k)?[clamp(a,9,W-9),clamp(b,9,H-9)]:snap(domain(u),a,b);if(!flies(u.k)&&!naval(u.k)&&at(x,y)!==1&&at(a,b)===1)[a,b]=[x,y];if(u.k==='para')[a,b]=cover(a,b);give(u,{a:'go',x:a,y:b,gx,gy,atk:mode==='attack'&&!civ(u.k),pace:slow})})"""
 b=""" // BHARAT_PARA_FORMATION_SLOTS_V1: create the original formation, then reduce unnecessary crossing.
 let plans=L.map((u,i)=>{let r=D(i/wide),n=min(wide,L.length-r*wide),c=i%wide-(n-1)/2,a=x-dy*c*gapv-dx*r*gapv,b=y+(dx*c*gapv-dy*r*gapv)/YK;[a,b]=flies(u.k)?[clamp(a,9,W-9),clamp(b,9,H-9)]:snap(domain(u),a,b);if(!flies(u.k)&&!naval(u.k)&&at(x,y)!==1&&at(a,b)===1)[a,b]=[x,y];if(u.k==='para')[a,b]=cover(a,b);return {u,o:{a:'go',x:a,y:b,gx,gy,atk:mode==='attack'&&!civ(u.k),pace:slow}}})
 if(campaignActive()){
  const P=plans.filter(q=>q.u.k==='para'),cost=(p,o)=>dist(p.u.x,p.u.y,o.x,o.y);
  // Three bounded passes; same-kind Para slots only. No role or destination changes.
  for(let pass=0;pass<3;pass++){let changed=false;for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){
   const a=P[i],b=P[j],before=cost(a,a.o)+cost(b,b.o),after=cost(a,b.o)+cost(b,a.o);
   if(after+.1<before){[a.o,b.o]=[b.o,a.o];changed=true}
  }if(!changed)break}
 }
 for(let p of plans)give(p.u,p.o)"""
 assert s.count(a)==1,(a,s.count(a));p.write_text(s.replace(a,b,1))
