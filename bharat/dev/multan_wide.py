"""Expand only the campaign Sun Temple's cached courtyard."""
from pathlib import Path

COURT = r"""
  // BHARAT_MULTAN_WIDE_V1. All distances are local world units.
  // Leave the southwest apron clear for the sisters at (-31,40) and (-23,40).
  if(sun){
   const floor=[[-55,-33],[55,-33],[55,26],[18,26],[18,37],[11,37],[10,39],[7,41],[2,42],[-5,41],[-10,39],[-11,37],[-18,37],[-18,26],[-55,26]];
   g.save();
   g.beginPath();
   floor.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));
   g.closePath();g.clip();
   path(floor,'#a08a69');
   const paving=['#c2aa88','#b8a380','#c8b28e','#bba37e','#c5ae8a'];
   for(let j=0;j<19;j++)for(let i=0;i<20;i++){
    const a=-61+i*6+(j%2)*3,v=-33+j*4.1;
    path([[a,v],[a+5.86,v],[a+5.86,v+3.96],[a,v+3.96]],paving[Math.floor(r()*5)]);
    path([[a,v],[a+5.8,v]],'#f5ddb785',.23);
    if(r()<.25)oval(a+2,v+1,.8,.32,'#94795940');
   }
   // Light central causeway with paired red stone and ivory margins.
   path([[-11,4],[11,4],[11,44],[-11,44]],'#dec59c80');
   for(const side of [-1,1]){
    const line=[[side*26,-21],[side*26,17],[side*12,24],[side*12,42]];
    path(line,'#885a3f',2);path(line,'#e8cf98',.7);
    for(let v=-17;v<18;v+=4){
     const a=side*26;
     path([[a-1,v],[a,v-1],[a+1,v],[a,v+1]],'#f2dbac');
    }
    // Inset garden beds and water jars along the residential terraces.
    for(const v of [-14,-4,11]){
     const a=side*30;
     oval(a-1,v+1,4.2,2.3,'#5e473c70');
     oval(a,v,3.4,2,'#846546');oval(a,v-.8,3.4,2,'#dec093');
     oval(a,v-.8,2.9,1.6,'#564d34');
     for(let n=0;n<22;n++){
      const u=a+4*r()-2,w=v-1-r()*3;
      oval(u,w,1.15,.8,['#52623b','#778644','#919951','#b6ac59'][n%4]);
      if(n%5===0)oval(u,w-.5,.48,.35,'#efaa43');
     }
    }
   }
   g.restore();
   function stone(col,row,a,v,h=.9){
    if(!ART.walls)return;
    g.save();g.translate(a,v);g.scale(1,h);
    g.drawImage(royalSandstoneCell(col,row),-24,-44,48,56);
    g.restore();
   }
   for(let a=-48;a<=48;a+=12)stone(0,1,a,-33);
   for(const side of [-1,1]){
    for(let v=-26;v<=24;v+=10)stone(12,1,side*55,v);
    stone(1,6,side*55,-33,1.18);
    stone(1,6,side*55,-4,1.08);
   }
   const villas=[[1,-40,-19,.87],[7,39,-19,.91],[2,1,-6,.80],[3,-40,9,.82],[0,40,9,.85]];
   for(const [kind,a,v,k] of villas)if(kind!==2&&kind!==7)pastShadow(kind,a,v,k,g);
   for(const [kind,a,v,k] of villas){
    if(kind===2)templePiece(a,v,k,g,true);
    else if(kind===7)royalResidencePiece(a,v,k,g);
    else pastPiece(kind,a,v,k,g,false);
   }
   // A sunburst mosaic in the open forecourt.
   oval(0,24,8,4.4,'#8d6047');oval(0,24,7.4,4,'#e4c68d');oval(0,24,6.6,3.6,'#ab7049');
   for(let n=0;n<12;n++){
    const t=n*TAU/12;
    const ray=(angle,radius)=>[radius*Math.cos(angle),24+radius*.55*Math.sin(angle)];
    path([ray(t,1),ray(t-.23,3.8),ray(t,6.2),ray(t+.23,3.8)],'#f3d9a3');
   }
   oval(0,24,1.8,1,'#eeb962');
   for(const side of [-1,1]){
    for(const a of [24,36,48])stone(0,1,side*a,26);
    stone(1,6,side*55,26,1.16);
    stone(12,1,side*18,28);
    stone(1,6,side*16,32,1.11);
   }
   g.save();g.translate(0,12);g.scale(1.18,1.12);
  }else{
"""

def apply_multan_wide(html):
    if 'BHARAT_MULTAN_WIDE_V1' in html:
        return html
    def replace(a,b):
        nonlocal html
        assert html.count(a)==1,a
        html=html.replace(a,b)
    replace("'old-sindhi-fort-royal-court-v1',112,128,(g,r,oval,path)=>{",
            "'old-sindhi-fort-royal-court-v1',sun?148:112,128,(g,r,oval,path)=>{"+COURT)
    replace('  // Original gatepost positions:', '  }\n  // Original gatepost positions:')
    replace(' // Small hanging gate cloths,',' const wide=!!(S.sc?.royalIntro&&!S.test&&!S.prac&&S.sc.fort===b.i);\n if(wide)g.translate(0,4)\n  // Small hanging gate cloths,')
    replace(' });\n x.drawImage(picture,b.x-56,b.y-64,112,128);drawRoyalBannerLife(b)',
            '  if(sun)g.restore();\n });\n if(sun)x.drawImage(picture,b.x-74,b.y-64,148,128);\n else x.drawImage(picture,b.x-56,b.y-64,112,128);drawRoyalBannerLife(b)')
    replace('of [-19,19].entries()', 'of (wide?[-39,39]:[-19,19]).entries()')
    replace(' // The existing royal pennant keeps',' if(wide){g.translate(0,8);g.scale(1.18,1.12)}\n // The existing royal pennant keeps')
    return html

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_multan_wide(p.read_text()))
