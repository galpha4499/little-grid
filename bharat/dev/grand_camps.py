"""Original Blender camp art, with legacy procedural fallback and existing damage FX."""
from pathlib import Path
import re
p=Path('bharat/index.html');s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
rep('pastTown:0,temple:0}', 'pastTown:0,temple:0,umayyadCamp:0,umayyadOutpost:0,umayyadBurned:0}')
rep("'pastTown','temple'].includes(k)","'pastTown','temple','umayyadCamp','umayyadOutpost','umayyadBurned'].includes(k)")
rep(" const down=b.hp<=0;\n const picture=decal('umayyad-camp-v1-'+", """ const down=b.hp<=0,small=b.name==='Umayyad eastern outpost'||S.sc?.finalBases?.[1]===b.i;
 const art=down?ART.umayyadBurned:small?ART.umayyadOutpost:ART.umayyadCamp;
 if(art){
  const [ax,ay]=down?[279,161]:small?[157,102]:[281,176],scale=(down&&small ? .52 : 1)/3;
  x.drawImage(art,b.x-ax*scale,b.y-ay*scale,art.width*scale,art.height*scale);
  if(b.hp<b.mx*.67)for(let [u,v] of [[-30,-10],[28,4]]){smoke(b.x+u,b.y+v-8);blaze(b.x+u,b.y+v,b.hp<=0?1.2:.8)}
  return
 }
 const picture=decal('umayyad-camp-v1-'+""")
p.write_text(s)
sw=Path('bharat/sw.js');t=sw.read_text();t=t.replace("const files=[","const files=['./umayyadCamp.webp','./umayyadOutpost.webp','./umayyadBurned.webp',",1);t=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'34'",t,count=1);sw.write_text(t)
