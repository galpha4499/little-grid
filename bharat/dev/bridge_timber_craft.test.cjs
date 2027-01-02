const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("newGame(0,1,0,1);started=true;paused=true;layout();S.reveal=1");
 assert(E(`(()=>{const before=pack(),terrain=Array.from(ground),n=S.b.length;z=2.15;
  for(const a of [188,528,858]){look(a,798);drawAncientBridges()}
  const keys=[...paintCache.keys()].filter(k=>k.startsWith('period-bridge-timber-craft-v1-'));
  if(keys.length!==3||keys.some(k=>paintCache.get(k).width!==288||paintCache.get(k).height!==456))return false;
  for(const a of [188,528,858]){look(a,798);drawAncientBridges()}
  return before===pack()&&n===S.b.length&&terrain.every((v,i)=>v===ground[i])&&[...paintCache.keys()].filter(k=>k.startsWith('period-bridge-timber-craft-v1-')).length===3
 })()`),'Three bounded cached 96×152 bridge decals; drawing does not touch terrain or save');
 const h=fs.readFileSync(root+'/bharat/index.html','utf8');assert(h.includes('BHARAT_BRIDGE_BANKS_V1')&&h.includes('BHARAT_BRIDGE_TIMBER_CRAFT_V1'));
 assert(h.includes('for(let a of [188,528,858])')&&h.includes('x.drawImage(picture,a-48,722,96,152)'));
 console.log('Bridge timber craft: exact original crossing/decal anchors, 3 bounded caches, no terrain/world/save changes PASS');
})().catch(e=>{console.error(e);process.exit(1)});
