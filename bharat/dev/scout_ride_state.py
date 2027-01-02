from pathlib import Path
p=Path('bharat/index.html')
s=p.read_text()
def sub(old,new,count=1):
 global s
 assert s.count(old)==count,(old[:120],s.count(old))
 s=s.replace(old,new)
# Optional saved passenger relation. Existing scout path/units remain unchanged.
sub('const landOnly=u=>ANCIENT.has(u.k)||!!u.villager', '''// BHARAT_SCOUT_RIDE_STATE_V1 — one existing Para record may be carried by an existing scout.
// A live relationship is validated on load and after each simulation update; old saves have no ride field.
const carriedPara=u=>!!(u?.k==='para'&&u.s===0&&Number.isInteger(u.ride)&&u.ride>0&&campaignActive());
const scoutPassenger=scout=>scout?.k==='scout'&&scout.s===0&&scout.hp>0&&campaignActive()?S.u.find(u=>u.hp>0&&carriedPara(u)&&u.ride===scout.i)||null:null;
const rideDry=(x,y)=>Number.isFinite(x)&&Number.isFinite(y)&&inRegion(x,y)&&x>5&&y>8&&x<W-5&&y<H-5&&at(x,y)!==1&&!!step(0,cell(x,y));
function scoutReleaseSpot(scout,passenger=scoutPassenger(scout)){
 if(!scout||!rideDry(scout.x,scout.y))return null;
 // Existing map geometry only; a nearby clear connected spot, never across a river or wall.
 for(let r of [28,36,44])for(let j=0;j<16;j++){
  const a=j*TAU/16,x=scout.x+Math.cos(a)*r,y=scout.y+Math.sin(a)*r/YK,c=cell(x,y);
  if(!rideDry(x,y)||bl[c]||wl[c]||!clearLine(0,scout.x,scout.y,x,y,true))continue;
  if(S.u.some(v=>v!==scout&&v!==passenger&&v.hp>0&&!carriedPara(v)&&!v.fly&&!flies(v.k)&&gap(v,{x,y})<max(12,(room(v)+room(passenger||scout))/2-3)))continue;
  return [x,y]
 }return null
}
function releaseScoutRide(u,scout,force=false){
 if(!u||u.k!=='para'||u.s!==0||u.ride==null)return false;
 if(!force&&(!carriedPara(u)||!scoutPassenger(scout)||scoutPassenger(scout)!==u||scout.boat||scout.fly||scout.rope))return false;
 const source=scout?.k==='scout'&&scout.s===0&&rideDry(scout.x,scout.y)?scout:null;
 let pos=source&&scoutReleaseSpot(source,u);
 if(!pos&&force){
  if(source)pos=[source.x,source.y];else if(rideDry(u.x,u.y))pos=[u.x,u.y];
  // Only a malformed save with neither valid current nor carrier coordinates reaches this emergency repair.
  else if(Number.isFinite(u.x)&&Number.isFinite(u.y)){const p=snap(0,u.x,u.y);if(rideDry(...p))pos=p}
  if(!pos){const h=cities(0).find(expeditionHQ)||cities(0)[0];if(h){const p=snap(0,h.x,h.y+45);if(rideDry(...p))pos=p}}
 }
 if(!pos)return false;
 delete u.ride;give(u,null);u.post=null;u.explore=0;u.fortified=0;u.boat=0;u.mv=0;u.still=0;u.att=0;delete u.rope;
 u.x=u.px=pos[0];u.y=u.py=pos[1];return true
}
function syncScoutRides(){
 let occupied=null;
 for(const u of S.u){
  if(u.ride==null)continue;
  if(u.k!=='para'||u.s!==0||!campaignActive()||u.hp<=0||u.fly){delete u.ride;continue}
  const scout=byId.get(u.ride),valid=carriedPara(u)&&scout?.k==='scout'&&scout.s===0&&scout.hp>0&&!scout.fly&&!scout.rope&&!scout.boat&&Number.isFinite(scout.x)&&Number.isFinite(scout.y)&&inRegion(scout.x,scout.y)&&at(scout.x,scout.y)!==1&&!occupied?.has(scout.i);
  if(!valid){if(releaseScoutRide(u,scout,true))continue;delete u.ride;restoreLandUnit(u);continue}
  (occupied??=new Set()).add(scout.i);
  // No independent orders, action or movement while aboard; sync after the actual scout's path and separation.
  if(u.o)give(u,null);u.post=null;u.explore=0;u.fortified=0;u.tg=0;u.at=0;u.boat=0;u.mv=0;u.show=0;u.att=0;delete u.rope;
  // Keep last valid hidden passenger position during any transient blocked carrier cell.
  if(rideDry(scout.x,scout.y)){u.x=u.px=scout.x;u.y=u.py=scout.y}
 }
}
const landOnly=u=>ANCIENT.has(u.k)||!!u.villager''')
# A legacy dock cannot put a passenger-bearing car in water; standalone scouts retain existing behavior.
sub("!landOnly(u)&&has(u.s,'dock')?1:0", "!landOnly(u)&&has(u.s,'dock')&&!(u.k==='scout'&&scoutPassenger(u))?1:0")
# Existing roster remains; passenger excluded from independent temporary participation.
sub("if(o&&(waitingVIP(u)||waitingEngineer(u)||", "if(o&&(carriedPara(u)||waitingVIP(u)||waitingEngineer(u)||")
sub("list.filter(u=>u.k!=='van').sort", "list.filter(u=>u.k!=='van'&&!carriedPara(u)).sort")
sub("u.s===0&&u.hp>0&&!ANCIENT.has(u.k)&&armed(u.k)&&u.k!=='citizen'&&gap(u,V[j])<150", "u.s===0&&u.hp>0&&!carriedPara(u)&&!ANCIENT.has(u.k)&&armed(u.k)&&u.k!=='citizen'&&gap(u,V[j])<150")
sub("u.s===0&&u.k==='para'&&u.hp>0&&!u.fly&&!u.boat&&!u.rope", "u.s===0&&u.k==='para'&&u.hp>0&&!carriedPara(u)&&!u.fly&&!u.boat&&!u.rope")
sub("u?.s===0&&u.k==='para'&&u.hp>0&&!u.fly&&!u.boat&&!u.rope", "u?.s===0&&u.k==='para'&&u.hp>0&&!carriedPara(u)&&!u.fly&&!u.boat&&!u.rope")
sub("other=S.u.filter(u=>!L.includes(u))", "other=S.u.filter(u=>!L.includes(u)&&!carriedPara(u))")
sub("for(let u of S.u)if(u.s===0)see(u.x,u.y,sight(0,u.k));", "for(let u of S.u)if(u.s===0&&!carriedPara(u))see(u.x,u.y,sight(0,u.k));")
sub("for(let u of S.u)hash[", "for(let u of S.u)if(!carriedPara(u))hash[")
# Existing target/health rules do not independently target a group that is not on the map.
sub("function hurt(t,v,from,s){if(S.sc?.map", "function hurt(t,v,from,s){if(carriedPara(t))return;if(S.sc?.map")
sub("function fight(u,t,dt){\n let d=gap", "function fight(u,t,dt){\n if(carriedPara(u)||carriedPara(t))return false;\n let d=gap")
sub("const dropBase=u=>u?.s===0&&u.hp>0&&", "const dropBase=u=>u?.s===0&&u.hp>0&&!carriedPara(u)&&")
sub("function think(u,dt){\n if(u.rope)", "function think(u,dt){\n if(carriedPara(u))return;\n if(u.rope)")
sub("if(u.at||u.fly||u.rope||u.k==='merchant'", "if(carriedPara(u)||u.at||u.fly||u.rope||u.k==='merchant'")
sub("let drop=S.b.some(b=>b.hp<=0&&b.k!=='city')\n for(let u of S.u)if(u.hp<=0)", "syncScoutRides();\n let drop=S.b.some(b=>b.hp<=0&&b.k!=='city')\n for(let u of S.u)if(u.hp<=0)")
sub("if(u.s===2||u.fly||naval(u.k)||flies(u.k)||u.boat||", "if(carriedPara(u)||u.s===2||u.fly||naval(u.k)||flies(u.k)||u.boat||")
sub("const force=(s,fn=()=>1)=>S.u.filter(u=>u.s===s&&armed(u.k)", "const force=(s,fn=()=>1)=>S.u.filter(u=>u.s===s&&!carriedPara(u)&&armed(u.k)")
sub("let free=S.u.filter(u=>u.s===s&&!u.o&&!u.explore&&!u.fly", "let free=S.u.filter(u=>u.s===s&&!carriedPara(u)&&!u.o&&!u.explore&&!u.fly")
sub("for(let u of S.u)if(u.s===s&&!u.tg&&!civ(u.k)&&!naval(u.k)&&", "for(let u of S.u)if(u.s===s&&!carriedPara(u)&&!u.tg&&!civ(u.k)&&!naval(u.k)&&")
sub("block();for(let u of S.u)restoreLandUnit(u);rehash();territory();fog()", "block();for(let u of S.u)if(!carriedPara(u))restoreLandUnit(u);syncScoutRides();rehash();territory();fog()")
p.write_text(s)
