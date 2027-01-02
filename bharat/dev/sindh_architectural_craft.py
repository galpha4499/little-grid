"""Original Sindhi domestic/market architectural craft for existing four cells.
All source/destination rectangles, source alpha, cast shadows and world scale
unchanged. Four bounded pigment variants each; no new asset, model or mechanic.
"""
from pathlib import Path

def apply_sindh_architectural_craft(s):
    if 'BHARAT_SINDH_ARCHITECTURAL_CRAFT_V1' in s:return s
    a='function pastPiece(i,a,b,k=1,g=x,shade=true){'
    b='''// BHARAT_SINDH_ARCHITECTURAL_CRAFT_V1 — original sandstone and textile craft.
const sindhCraftCache=new Map();
let sindhCraftAtlas=null,sindhCraftVariants=null;
function sindhCraftCell(i,v){
 const src=v?ART.pastTownLife:ART.pastTown;
 if(!src||ART.pastTown.width!==792||ART.pastTown.height!==180||
    (v&&(src.width!==792||src.height!==540))||i<0||i>3||v<0||v>3)return null;
 if(sindhCraftAtlas!==ART.pastTown||sindhCraftVariants!==ART.pastTownLife){
  sindhCraftCache.clear();sindhCraftAtlas=ART.pastTown;sindhCraftVariants=ART.pastTownLife
 }
 const key=i*4+v;if(sindhCraftCache.has(key))return sindhCraftCache.get(key);
 const c=document.createElement('canvas');c.width=132;c.height=180;
 const g=c.getContext('2d',{willReadFrequently:true});
 try{
  g.drawImage(src,i*132,v?(v-1)*180:0,132,180,0,0,132,180);
  const original=g.getImageData(0,0,132,180);
  // Hand-painted bands and handloom shades on the inherited roof/wall planes.
  // Warm earth pigments with weathered indigo or green-grey, never team colors.
  // source-atop avoids filling the original empty margin and edge silhouette.
  g.globalCompositeOperation='source-atop';
  const brick=['#a16c4bc8','#9e6c53cf','#a25944c4','#ae8057cc'][v];
  const shade=['#856345b4','#526e75c4','#8b594bb4','#797a55bd'][v];
  const rim='#d7b589cc',white='#e5cb9eaa',dark='#5f4b3e91';
  const pg=(P,fill)=>{g.beginPath();P.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.closePath();g.fillStyle=fill;g.fill()};
  const ln=(P,color,w=1)=>{g.strokeStyle=color;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.beginPath();P.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.stroke()};
  const lintel=(u,y,w,dy)=>{
   const P=[[u,y],[u+w,y-dy],[u+w,y-dy+2.8],[u,y+2.8]];
   pg(P,brick);ln([[u+.5,y+.4],[u+w-.4,y-dy+.4]],rim,.65);
   for(let j=1;j<4;j++){const x=u+w*j/4,b=y-dy*j/4;ln([[x-.8,b+1.4],[x,b+.65],[x+.8,b+1.4]],white,.7)}
  };
  const frieze=(u,y,w,dy)=>{
   pg([[u,y],[u+w,y+dy],[u+w,y+dy+2.7],[u,y+2.7]],brick);
   ln([[u,y+.25],[u+w,y+dy+.25]],rim,.65);
   const len=Math.hypot(w,dy);
   for(let j=3;j<len-1;j+=4){const a=u+w*j/len,b=y+dy*j/len;
    pg([[a-.8,b+1.9],[a,b+.65],[a+.8,b+1.9]],white)}
  };
  // Drawing patterned textiles follows each actual inherited sloped canopy.
  // Use a transparent wash, not a painted block: fabric folds remain visible.
  const canopy=(P,ink,edge)=>{
   pg(P,ink);ln(edge,'#4c3e33aa',1.8);
   ln(edge,'#d6b689cc',.78);
   const [a,b]=edge[0],[d,e]=edge[edge.length-1],n=7;
   for(let j=1;j<n;j++){
    const u=a+(d-a)*j/n,y=b+(e-b)*j/n;
    ln([[u,y-.35],[u-.22,y+1.2]],'#d9c294b0',.7)
   }
  };
  if(i===0){
   // Two adjoining faces of the low roof cornice, and an inset door architrave.
   frieze(43,116.5,20.5,8.2);frieze(65,124,23,-11.1);
   ln([[72.5,139],[72.5,127.3],[80.3,123.7],[80.3,135.7]],'#b6845dbe',1.8);
   ln([[73.2,138.5],[73.2,128],[79.7,125],[79.7,136.3]],rim,.58);
   lintel(72,125.8,9.2,4.1);
   // Small painted stucco panels flank the existing doorway.
   pg([[66.9,129],[69.9,127.5],[69.9,137.7],[66.9,139.1]],'#ad78633d');
   ln([[67.4,137.6],[69.2,136.8]],white,.7);
   // Painted threshold within the existing stone plinth.
   pg([[73.2,140.5],[81.8,136.5],[84.2,138],[75.4,142.2]],brick);
   ln([[75.3,141.6],[83.2,137.9]],rim,.85)
  }else if(i===1){
   // Rear masonry cornice and small doorway; sun-warmed side, darker shade.
   frieze(55,102,22,10.3);frieze(78,111.6,16.5,-7);
   ln([[86.5,124.3],[86.5,114.9],[92,112.4],[92,122]],'#b98a60c7',1.25);
   lintel(85.6,113.7,7.4,3.2);
   frieze(34,114.2,12.9,5.9);frieze(47.2,119.3,10.6,-4.7);
   canopy([[51.5,119.1],[67,113.3],[80.9,119.1],[62.7,127.6]],shade,[[51.5,119.1],[62.7,127.6],[80.9,119.1]]);
   // Existing courtyard parapet is warmer terracotta with a narrow geometric detail.
   frieze(64.3,137.9,15.2,-6.5);
   for(let j=0;j<3;j++){let x=65.6+j*3.2,y=137.3-j*1.4;ln([[x,y+2.6],[x+1.4,y+.5],[x+2.2,y+1.5]],'#b79572b5',.7)}
  }else if(i===2){
   // Upper floor and balcony friezes continue round both sandstone faces.
   frieze(38.5,101.3,22,9.1);frieze(63,110.1,31.4,-12.6);
   frieze(65,125.5,29.5,-12.5);
   // Delicate carved lattice on the existing dark window, keeping its aperture.
   for(let j=0;j<4;j++){let a=78+j*3.15,b=109.6-j*1.4;ln([[a,b],[a,b+8.25]],'#a88361ba',.75)}
   for(let j=0;j<3;j++){let b=109.8+j*2.6;ln([[76.5,b],[89.7,b-5.2]],'#ab8b68b0',.7)}
   ln([[76.6,117],[90,111.7]],rim,.9);
   // Rooftop shelter and ground-floor shade both occupy their original geometry.
   canopy([[43.7,85.5],[57.8,80.3],[79.5,90.2],[62.5,96.2]],shade,[[43.7,85.5],[62.5,96.2],[79.5,90.2]]);
   canopy([[42,126],[50.5,121.6],[64,128.4],[51,135]],shade,[[42,126],[51,135],[64,128.4]]);
   lintel(72.7,129.5,11.2,5.2);
   ln([[73.8,143],[73.8,132],[82.4,128],[82.4,138.3]],'#b6875ab0',1.2)
  }else{
   // Both existing market stalls gain handloom dyed edging and woven stripe trim.
   const L=[[30.7,115],[54,105.7],[62.5,103],[69.3,115],[48.3,126]];
   const R=[[70,111.6],[80.4,105.6],[99.5,114.9],[87,121.1]];
   canopy(L,'#b1745050',[[31.2,115.8],[48.3,126],[69.3,115]]);
   canopy(R,shade,[[70,111.6],[87,121.1],[99.5,114.9]]);
   // The five handloom folds keep their diagonal light/dark contrast.
   for(let j=0;j<5;j++){
    const q=j/5,u=34+25*q,y=115-10*q,ex=50+16*q,ey=123-7*q;
    pg([[u,y],[u+1.7,y-.7],[ex+1.4,ey-.8],[ex,ey]],brick)
   }
   // A small woven mat at the existing central doorway, not an obstacle.
   pg([[63.5,137.1],[71,133.4],[78.1,137],[70.5,141]],'#8b7653bf');
   for(let j=0;j<3;j++){const u=65+j*1.7,y=137.2-j*.8;ln([[u,y],[u+6.5,y+3.2]],j===1?'#a35e499e':white,.66)}
   ln([[64,137.3],[70.6,140.8],[78,137.1]],dark,.78)
  }
  g.globalCompositeOperation='source-over';
  // Canvas source-atop should preserve alpha; enforce exact inherited alpha,
  // including antialiased edges, and restore any wholly transparent pixel.
  const result=g.getImageData(0,0,132,180);
  for(let j=0;j<result.data.length;j+=4){
   if(original.data[j+3]<250){for(let k=0;k<4;k++)result.data[j+k]=original.data[j+k]}
   else result.data[j+3]=original.data[j+3]
  }
  g.putImageData(result,0,0);sindhCraftCache.set(key,c);return c
 }catch{return null}
}
function pastPiece(i,a,b,k=1,g=x,shade=true){'''
    assert s.count(a)==1
    s=s.replace(a,b,1)
    a=""" else if(v)g.drawImage(ART.pastTownLife,i*132,(v-1)*180,132,180,a-22*k,b-38*k,44*k,60*k);
 else g.drawImage(ART.pastTown,i*132,0,132,180,a-22*k,b-38*k,44*k,60*k);"""
    b=""" else {
  const crafted=i<4&&k>=.8&&g===x&&S.sc&&!S.test&&!S.prac?sindhCraftCell(i,v):null;
  if(crafted)g.drawImage(crafted,0,0,132,180,a-22*k,b-38*k,44*k,60*k);
  else if(v)g.drawImage(ART.pastTownLife,i*132,(v-1)*180,132,180,a-22*k,b-38*k,44*k,60*k);
  else g.drawImage(ART.pastTown,i*132,0,132,180,a-22*k,b-38*k,44*k,60*k);
 }"""
    assert s.count(a)==1
    s=s.replace(a,b,1)
    # Decorative flat inlay within the existing paved court; the original
    # lanes are drawn after this and preserve all their original anchors.
    a="  const inset=court.map(([u,v])=>[cx+(u-cx)*.92,3+(v-3)*.92]);path([...inset,inset[0]],'#a48b6590',.65);"
    b=a+'''
  if(courtCraft){
  // Recessed oxide-toned stone border and small floral geometry in the
  // existing precinct. Original sandstone court outline and routes stay put.
  const band=court.map(([u,v])=>[cx+(u-cx)*.84,3+(v-3)*.84]);
  path([...band,band[0]],'#76574777',3.05);
  path([...band,band[0]],'#b4886c9b',1.85);
  for(let k=0;k<band.length;k++){
   const [a,b]=band[k],[c,d]=band[(k+1)%band.length],dx=c-a,dy=d-b,L=Math.hypot(dx,dy),ux=dx/L,uy=dy/L;
   for(let j=2.3;j<L-1.7;j+=3.25){
    const x=a+ux*j,y=b+uy*j;
    path([[x-ux*1.15,y-uy*1.15],[x-uy*.75,y+ux*.75],[x+ux*1.15,y+uy*1.15],[x+uy*.75,y-ux*.75]],'#dbc19aaf');
   }
  }
  // Not a raised structure or ritual decal copied from a real site: an original
  // abstract sandstone/terracotta motif placed in the inherited open paving.
  const med=river?[5,25]:east?[-16,-5]:[9,24],u=med[0],v=med[1];
  oval(u,v,6.5,3.85,'#8a6f5793');
  oval(u,v,5.8,3.38,'#d5b78abf');
  oval(u,v,4.9,2.86,'#a4775c99');
  for(let j=0;j<8;j++){
   const t=j*TAU/8,a=t-.29,b=t+.29;
   path([[u+Math.cos(t)*1.12,v+Math.sin(t)*.65],[u+Math.cos(a)*3.05,v+Math.sin(a)*1.82],[u+Math.cos(t)*4.15,v+Math.sin(t)*2.45],[u+Math.cos(b)*3.05,v+Math.sin(b)*1.82]],'#d9bd93bc');
  }
  oval(u,v,1.2,.72,'#806149b0');
  }
'''
    assert s.count(a)==1
    s=s.replace(a,b,1)
    a="function grandSindhGround(kind){\n return decal('grand-sindh-civic-street-v1-'+kind,144,94,"
    b="function grandSindhGround(kind){\n const courtCraft=!!(S.sc&&!S.test&&!S.prac);\n return decal('grand-sindh-civic-street-v1-'+kind+(courtCraft?'-craft':''),144,94,"
    assert s.count(a)==1
    return s.replace(a,b,1)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_sindh_architectural_craft(a.source.read_text()))
