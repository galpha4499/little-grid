const fs=require('fs'),h=fs.readFileSync('bharat/index.html','utf8'),e=h.split('<script id=engine>')[1].split('</script>')[0];
new Function(e+`
{
const ck=(v,m)=>{if(!v)throw Error(m)};
for(const bx of [188,528,858])for(const dir of [1,-1])for(const mixed of [true,false]){
 newGame(0,1,0,2,true);N(0).res.oil=999;N(0).dry=0;
 const from=dir===1?940:650,to=dir===1?650:940,P=[];
 let types=mixed?['para','scout','sspear','eleph','truck','heli']:['para','para','para','para'];
 for(let i=0;i<types.length;i++){let [x,y]=snap(0,bx+(i-(types.length-1)/2)*16,from);P.push(spawn(0,types[i],x,y))}
 send(P,bx,to,'move');let done=0,worst=0;for(let t=0;t<1600;t++){budget=5;for(let u of P){if(!u.o)continue;let o=u.o;if(go(u,o.x,o.y,.1,o.gx,o.gy)){worst=Math.max(worst,dist(u.x,u.y,o.x,o.y));give(u,null);done++}
 if(!flies(u.k))ck(at(u.x,u.y)!==1&&!u.boat,'Wet/boat on dry unit '+u.k+' '+bx+' '+dir+' '+t)}
 if(P.every(u=>!u.o))break}
 ck(done===P.length&&worst<4,'Route stopped prematurely or stuck '+[bx,dir,mixed,done,worst]);console.log('Bridge '+bx+' '+(dir===1?'northbound':'southbound')+' '+(mixed?'mixed':'Para-only')+': arrived '+done+', no wet/boat, max end error '+worst.toFixed(2))
}
 newGame(0,1,0,2,true);let p=spawn(0,'scout',858,750);ck(dryLandUnit(p)&&domain(p)===0,'No-dock scout not dry');
 p.boat=1;p.wait=1.4;restoreLandUnit(p);ck(!p.boat&&p.wait===0,'Legacy dry boat flag not recovered');
 // Generic dock/ship paths must remain open; existing dock definitions are preserved in sandbox.
 testGame(1);let dk=built(0,'dock')[0]||erect(0,'dock',1110,1220,1),u=spawn(0,'scout',1000,1100),ship=spawn(0,'boat',1130,1100);
 ck(domain(u)===1&&!dryLandUnit(u)&&domain(ship)===2&&!dryLandUnit(ship),'Valid dock/naval domain incorrectly denied');
 let pair=null;for(let y=100;y<H-100&&!pair;y+=10)for(let x=1100;x<W-30&&!pair;x+=10){if(at(x+5,y+5)===0&&at(x+15,y+5)===1)pair=[x+5,y+5,x+15,y+5]}
 ck(pair,'No shore fixture');[u.x,u.y]=pair.slice(0,2);let wet=false;for(let i=0;i<70;i++){budget=5;go(u,pair[2],pair[3],.1);if(at(u.x,u.y)===1&&u.boat){wet=true;break}}ck(wet,'Legitimate dock transport blocked');
 console.log('Legacy dry flag recovery; valid dock and naval domains remain active, real dock transport crosses shore')
}
`)();
