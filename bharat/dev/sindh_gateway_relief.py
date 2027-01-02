"""Original period-inspired relief and textile detail on East village civic gate.
Draw-only: no new model, prop, shadow, scale, source rectangle or hitbox.
Uses the already-existing grandGateway atlas. One lazy bounded derived canvas.
"""
from pathlib import Path

def apply_sindh_gateway_relief(s):
    if 'BHARAT_SINDH_GATEWAY_RELIEF_V1' in s:return s
    a="function grandGatePiece(a,b,k=1,g=x){if(ART.grandGateway){let m=k/3;g.drawImage(ART.grandGateway,0,0,414,261,a-225*m,b-162*m,414*m,261*m)}}"
    b='''// BHARAT_SINDH_GATEWAY_RELIEF_V1 — original masonry and handloom details on existing civic gate.
let sindhGatewayReliefCache=null;
function sindhGatewayRelief(art){
 if(!art||art.width!==414||art.height!==261)return art;
 if(sindhGatewayReliefCache?.art===art)return sindhGatewayReliefCache.canvas;
 try{
  const c=document.createElement('canvas');c.width=414;c.height=261;
  const g=c.getContext('2d',{willReadFrequently:true});
  g.drawImage(art,0,0);
  const original=g.getImageData(0,0,414,261);
  g.globalCompositeOperation='source-atop';
  const pg=(P,col)=>{g.beginPath();P.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.closePath();g.fillStyle=col;g.fill()};
  const ln=(P,col,w=1)=>{g.beginPath();P.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.strokeStyle=col;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.stroke()};
  const shadow='#67503a99',warm='#c49c72bf',light='#e0c69bbf',iron='#92634ab8';
  // Very thin pigment wash over the two existing sandstone faces, preserving
  // all inherited granular stones, shadows, aperture and stair geometry.
  pg([[69,99],[136,114],[136,181],[69,161]],'#ae825b24');
  pg([[260,143],[324,158],[324,215],[260,198]],'#c19c6629');
  pg([[329,157],[394,112],[394,137],[329,225]],'#ad815d13');
  // Original recessed geometric cornice running along the old isometric beam.
  const band=(ax,ay,bx,by,h,col=iron)=>{
   pg([[ax,ay],[bx,by],[bx,by+h],[ax,ay+h]],col);
   ln([[ax,ay+.6],[bx,by+.6]],light,.8);
   ln([[ax,ay+h-.55],[bx,by+h-.55]],shadow,.9);
   const dx=bx-ax,dy=by-ay,L=Math.hypot(dx,dy);
   for(let t=2.7;t<L-1.6;t+=6.4){
    const u=ax+dx*t/L,v=ay+dy*t/L+h*.49;
    pg([[u-1.85,v],[u,v-h*.29],[u+1.85,v],[u,v+h*.29]],'#bd986fba');
    ln([[u-1.0,v],[u,v-h*.19],[u+1.05,v]],'#dbc2989e',.6)
   }
  };
  band(70,105.2,135.8,120,5.2,'#92674fa5');
  band(140,119.5,254.5,145.5,6.4,'#8d6548bd');
  band(259.6,147.2,323.2,161.7,5.15,'#94654bae');
  // Warmer low stone plinth course below the existing small windows.
  band(69.1,153.2,136.4,169.5,4.1,'#9b765b8c');
  band(259.5,196.6,323.5,211.0,4.2,'#a77b5999');
  // Roof cornices follow the three inherited tiered porch fronts.
  band(86,55.8,130.4,65.9,3.65,'#987456ac');
  band(159.7,64.1,244.1,83.2,4.0,'#9b7454be');
  band(276.7,101.5,320.8,111.1,3.55,'#a4805c9c');
  // The six real dark apertures keep their centers; carved lintels / jambs.
  const windowTrim=(u,v,w=6.1,h=9.3)=>{
   ln([[u-.8,v+h],[u-.8,v-.7],[u+w+.9,v+1.1],[u+w+.9,v+h+1.3]],shadow,1.3);
   ln([[u,v+h-.3],[u,v],[u+w,v+1.3],[u+w,v+h+.7]],warm,.85);
   ln([[u-.5,v+h+1.2],[u+w+.5,v+h+2.4]],light,1.1);
   pg([[u-.7,v-2.9],[u+w+.7,v-1.3],[u+w+.7,v+.15],[u-.7,v-1.5]],'#a77b5895');
  };
  for(const [u,v] of [[82,124.7],[99.5,128.3],[116.5,132.3],[272,170.1],[289.1,173.9],[305.9,177.7]])windowTrim(u,v);
  // Existing gateway pillars stay clear of the open passage; thin stepped
  // masonry panels and tiny embossed rosettes imply hand-carved workmanship.
  const pier=(u,v,w,h)=>{
   pg([[u,v],[u+w,v+2.7],[u+w,v+h+2.7],[u,v+h]],'#a77e5c59');
   ln([[u+.75,v+h-.65],[u+.75,v+.85],[u+w-.7,v+3.3]],light,.75);
   ln([[u+w-.7,v+3.3],[u+w-.7,v+h+1.7],[u+.75,v+h-.65]],shadow,.9);
   for(let j=0;j<3;j++){const y=v+5.3+j*(h-8)/3,x=u+w*.5;
    pg([[x,y-.95],[x+2.55,y+1.4],[x,y+3.1],[x-2.55,y+.6]],'#ba986f92');
    ln([[x-2,y+.6],[x,y-.4],[x+2,y+1.4]],light,.6)
   }
  };
  pier(144.7,140.4,11,32.5);pier(239.4,162.3,11.1,33.8);
  // Small muted woven textiles within the original front wall (not added
  // flags or props; existing blue faction flags are entirely unchanged).
  const textile=(ax,ay,w,h,col,shade)=>{
   const bx=ax+w,by=ay+w*.23;
   pg([[ax-.6,ay-.75],[bx+.7,by+.2],[bx+.6,by+h-1],[ax-.8,ay+h+.8]],'#59453794');
   pg([[ax,ay],[bx,by],[bx,by+h-2.4],[ax+w*.53,ay+w*.12+h],[ax,ay+h-1.8]],col);
   for(let j=1;j<4;j++){
    const u=ax+w*j/4,v=ay+w*.23*j/4;
    pg([[u-.45,v+.8],[u+.7,v+1],[u+.6,v+h-2.5],[u-.55,v+h-2.8]],shade);
   }
   ln([[ax-.8,ay-.4],[bx+.8,by-.4]],'#c8a579dc',1.45);
   ln([[ax+.9,ay+1.9],[bx-.9,by+1.9]],'#c7a077c9',.9);
   ln([[ax+.7,ay+h-3],[ax+w*.53,ay+w*.12+h-2],[bx-.7,by+h-4.1]],'#d8b98bd0',1.15);
   const u=ax+w*.52,v=ay+w*.12+h*.49;
   pg([[u-2.7,v],[u,v-3.4],[u+2.7,v],[u,v+3.4]],'#c7a47ada');
   pg([[u-1.3,v],[u,v-1.85],[u+1.3,v],[u,v+1.85]],shade);
  };
  textile(83.5,144.1,16.5,13.5,'#a0644fdf','#714c3c98');
  textile(290.4,190.2,16.1,12.5,'#8d6750e5','#695044b6');
  // Preserve even the inherited antialias and cast shadow exactly. No painted
  // mark is allowed onto partially transparent outline/shadow pixels.
  g.globalCompositeOperation='source-over';
  const result=g.getImageData(0,0,414,261);
  for(let j=0;j<result.data.length;j+=4){
   if(original.data[j+3]<250){for(let k=0;k<4;k++)result.data[j+k]=original.data[j+k]}
   else result.data[j+3]=original.data[j+3]
  }
  g.putImageData(result,0,0);
  sindhGatewayReliefCache={art,canvas:c};return c
 }catch{sindhGatewayReliefCache={art,canvas:art};return art}
}
function grandGatePiece(a,b,k=1,g=x){if(ART.grandGateway){
 let m=k/3,art=g===x&&S.sc?.map===1&&!S.test&&!S.prac?sindhGatewayRelief(ART.grandGateway):ART.grandGateway;
 g.drawImage(art,0,0,414,261,a-225*m,b-162*m,414*m,261*m)
}}
// Prepare this one static surface during ordinary art startup, rather than
// spending a frame budget on its first appearance after a camera pan.
artReady.then(()=>{if(ART.grandGateway)sindhGatewayRelief(ART.grandGateway)},()=>{})'''
    assert s.count(a)==1
    return s.replace(a,b,1)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_sindh_gateway_relief(a.source.read_text()))
