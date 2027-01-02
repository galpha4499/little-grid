"""Reuse only the opaque terrain and visible control tint beneath minimap symbols."""
def apply_mini_territory_cache(s):
    if 'BHARAT_MINI_TERRITORY_V1' in s:
        return s
    start = s.index('function drawMini(){')
    end = s.index(' if(!S.reveal)g.drawImage(fogC', start)
    old = s[start:end]
    assert old.count('g.drawImage(ART.land') == 1 and 'owner[i]===0||seen[i]' in old
    base = old[old.index('g.drawImage(ART.land'):]
    new = """// BHARAT_MINI_TERRITORY_V1. Keep fog, pings, camera and units live.
let miniBase=null;
function paintMiniBase(g,f,h){
 """ + base + """}
function drawMiniBase(g,f,h){
 if(!miniBase){
  const layer=document.createElement('canvas');
  layer.width=192;layer.height=220;
  const ctx=layer.getContext('2d');
  if(!ctx)return paintMiniBase(g,f,h);
  miniBase={layer,ctx,land:null,cells:new Int8Array(TW*TH)};
  layer.addEventListener?.('contextrestored',()=>{miniBase.land=null});
 }
 const c=miniBase;
 if(c.ctx.isContextLost?.())return paintMiniBase(g,f,h);
 let dirty=c.land!==ART.land;
 // Compare effective tint, not simulation time or object identities. A load
 // can change either input array without advancing a single campaign tick.
 for(let i=0;i<owner.length;i++){
  const k=owner[i]===0?0:owner[i]>0&&seen[i]?1:-1;
  if(k!==c.cells[i]){dirty=true;c.cells[i]=k}
 }
 if(dirty){
  c.land=null;
  paintMiniBase(c.ctx,f,h);
  c.land=ART.land;
 }
 g.drawImage(c.layer,0,0);
}
function drawMini(){
 if(!ART.land)return;let g=mini.getContext('2d'),f=192/W,h=220/H;drawMiniBase(g,f,h)
"""
    return s[:start]+new+s[end:]
