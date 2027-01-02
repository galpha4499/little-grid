// BHARAT_DRONE_SCAN_SCOUT_V1 — fictional unarmed observation device. One frozen
// coarse minimap snapshot; no new unit, visibility, targeting or world effects.
const DRONE_SCAN_COOLDOWN=75,DRONE_SCAN_FADE=18,DRONE_SCAN_SECTOR=160,DRONE_SCAN_MAX=5;
const droneScanMap=()=>S.sc?.map===1?1:2;
function droneScanEligible(b){
 if(!campaignActive()||!b||!expeditionHQ(b)||b.s!==0||b.hp<=0||b.done<1||b.as||S.won!=null||S.sc.complete)return false;
 return droneScanMap()===2||droneScanMap()===1&&!!S.sc.secured?.[0]&&!arrivalWorksPending()&&!openingLocked()
}
function droneScanRecord(){
 const n=S?.sc?.droneScan;
 if(!campaignActive()||!n||n.map!==droneScanMap()||!Number.isFinite(n.at)||n.at<0||n.at>S.t+.01||!Array.isArray(n.sectors))return null;
 return n
}
function droneScanRemaining(){const n=droneScanRecord();return n?max(0,Math.ceil(DRONE_SCAN_COOLDOWN-(S.t-n.at))):0}
function droneScanBounds(){
 const [x0,y0,x1,y1]=region();
 // Before the king is rescued the northern act remains a story discovery.
 return [x0,droneScanMap()===2&&S.sc.royalIntro&&!S.sc.dahirSafe?max(y0,850):y0,x1,y1]
}
function droneScanSnapshot(){
 const [x0,y0,x1,y1]=droneScanBounds(),bins=new Map();
 for(const u of S.u){
  if(u.s!==1||u.hp<=0||!U[u.k]||!armed(u.k)||civ(u.k)||royalUnit(u)||u.x<x0||u.y<y0||u.x>=x1||u.y>=y1||u.fly)continue;
  // Quantization deliberately discards identities, counts and exact positions.
  const x=D(u.x/DRONE_SCAN_SECTOR),y=D(u.y/DRONE_SCAN_SECTOR),key=x+','+y;
  const p=bins.get(key)||{x,y,n:0};p.n++;bins.set(key,p)
 }
 return [...bins.values()].filter(p=>p.n>=2).sort((a,b)=>b.n-a.n||a.y-b.y||a.x-b.x).slice(0,DRONE_SCAN_MAX).map(p=>[p.x,p.y])
}
function droneScanLaunch(b){
 if(!started||!droneScanEligible(b)||paused||dlg.open||mode||boxMode||menuPage||powerGod>=0||S.dialogue?.length||sel.length!==1||sel[0]!==b.i||byId.get(b.i)!==b||droneScanRemaining())return false;
 S.sc.droneScan={map:droneScanMap(),at:S.t,sectors:droneScanSnapshot()};
 toast(S.sc.droneScan.sectors.length?'Major Meghnadh · Drone launched. Approximate enemy locations marked briefly on the minimap.':'Major Meghnadh · Drone launched. No enemy gatherings detected in this area.');
 save();ui(true);return true
}
function droneScanActionCard(b){
 if(!droneScanEligible(b))return '';
 const wait=droneScanRemaining();
 return btn('droneScan:'+b.i,wait?'Drone cooling':'Launch drone','sat',{off:!!wait||paused||!!S.dialogue?.length,n:wait?wait+'s':null});
}
function drawDroneScanPings(g){
 const n=droneScanRecord();if(!n)return;
 const elapsed=S.t-n.at;if(elapsed<0||elapsed>=DRONE_SCAN_FADE)return;
 const fade=clamp(1-elapsed/DRONE_SCAN_FADE,0,1),[a,b,c,d]=region(),[sx,sy,ex,ey]=droneScanBounds();
 g.save();g.globalAlpha=.85*min(1,.25+elapsed*2)*fade;
 g.fillStyle='#ff8a7a';
 for(const q of n.sectors.slice(0,DRONE_SCAN_MAX)){
  if(!Array.isArray(q)||!Number.isInteger(q[0])||!Number.isInteger(q[1]))continue;
  const left=max(sx,q[0]*DRONE_SCAN_SECTOR),right=min(ex,(q[0]+1)*DRONE_SCAN_SECTOR),top=max(sy,q[1]*DRONE_SCAN_SECTOR),bottom=min(ey,(q[1]+1)*DRONE_SCAN_SECTOR);
  if(right<=left||bottom<=top)continue;
  // Existing minimap enemy dot style at a coarse sector centre, not a live target.
  g.fillRect(((left+right)/2-a)*192/(c-a)-1.5,((top+bottom)/2-b)*220/(d-b)-1.5,3,3)
 }
 g.restore()
}
