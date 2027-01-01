"""Campaign-only compact coal pit and field generator visual layer.

Original assets use the 94×82 period draw cell, 282×246 source pixels and
the existing (47,41) ground anchor. Oil, resource costs, workers, coal
links, electricity calculations, fuel burn and building footprints are
untouched. Only visual ore/coal links use the same earthen haul depiction.
"""
from pathlib import Path

MARK='BHARAT_COMPACT_INFRASTRUCTURE_V1'

def apply_compact_infrastructure(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep('function house(k,s,a,b,f=1,g=x){', '''// BHARAT_COMPACT_INFRASTRUCTURE_V1: historical coal pit and low expedition field unit.
const COMPACT_INFRA={
 coal:{file:'period-coal',label:'Coal pit',crop:[76,82,127,67],fallbackCrop:[72,61,146,102]},
 power:{file:'field-generator',label:'Field generator',crop:[91,84,100,63],fallbackCrop:[90,76,120,87]}
};
for(const q of Object.values(COMPACT_INFRA))artReady.then(async()=>{
 const i=new Image();i.src='past/'+q.file+'.webp';
 try{await i.decode()}catch{if(!i.naturalWidth)return}
 if(i.naturalWidth===282&&i.naturalHeight===246)q.i=i
},()=>{});
function compactInfraScenario(k,s=0){return s===0&&!!S?.sc&&!S.test&&!!COMPACT_INFRA[k]}
function compactInfraLabel(k){return compactInfraScenario(k)?COMPACT_INFRA[k].label:B[k][0]}
function compactInfraPicture(k){
 const q=COMPACT_INFRA[k];if(q.i)return q.i;
 // Compact native fallback during decode or offline failure; never flash the giant old tower.
 return decal('compact-infra-fallback-'+k,94,82,(g,r,oval,path)=>{
  if(k==='coal'){
   oval(-5,3,19,10,'#74634c80');path([[-20,0],[-13,-8],[3,-8],[10,1],[1,10],[-15,6]],'#958772');
   path([[-14,0],[-9,-5],[1,-5],[5,1],[-1,5],[-9,4]],'#353638');
   for(let n=0;n<20;n++)oval(-13+r()*17,4+r()*4,1+r()*1.2,.5+r()*.6,['#393936','#4b4b48','#60605e'][n%3]);
   path([[6,-1],[6,-14],[18,-9],[18,4]],'#6f5538',1.1);
   path([[3,-13],[10,-18],[23,-12],[16,-7]],'#a78b62');
  }else{
   oval(-1,2,16,7,'#403c3055');
   path([[-13,-4],[2,-11],[13,-4],[-2,3]],'#8c9378');
   path([[-13,-4],[-2,3],[-2,9],[-13,2]],'#535c4a');
   path([[-2,3],[13,-4],[13,2],[-2,9]],'#747d64');
   for(let j=0;j<4;j++)path([[-12,-2+j],[-6,1+j]],'#353e35',.55);
   path([[3,3],[10,0]],'#657e90',.7);
   for(let j=0;j<3;j++)oval(13+j*2,5-j*.6,1.4,1.2,'#93886b');
  }
 });
}
function compactInfraFrame(g,k,a,b,f=1){g.save();g.globalAlpha*=clamp(.35+.65*f,.35,1);g.drawImage(compactInfraPicture(k),a-47,b-41,94,82);g.restore()}
function compactInfraIcon(g,k){
 const q=COMPACT_INFRA[k],i=compactInfraPicture(k),[sx,sy,w,h]=q.i?q.crop:q.fallbackCrop,f=min(32/w,30/h);
 g.drawImage(i,sx,sy,w,h,18-w*f/2,18-h*f/2,w*f,h*f)
}
function drawCompactInfrastructure(b){
 pad(b);compactInfraFrame(x,b.k,b.x,b.y,b.done)
 if(b.done<1)return bar(b.x,b.y+22,30,b.done,'#ffd45e')
 if(b.k==='power'&&b.fuel>0&&!(b.off>0)){
  const p=(t*.48+b.i*.13)%1;puff(b.x+5-1.6*p,b.y-7-5*p,1.4+2.0*p,'#b4afa0',.17*(1-p))
 }
 if(b.hp<b.mx*.55){smoke(b.x-4,b.y-5,'#4c463f',.26);if(b.hp<b.mx*.28)blaze(b.x+4,b.y-2,.5)}
}
function house(k,s,a,b,f=1,g=x){if(compactInfraScenario(k,s))return compactInfraFrame(g,k,a,b,f);''')
    rep(' if(traditionalWork(b))return drawTraditionalWork(b)\n if(!b.sea)pad(b)',
        ' if(compactInfraScenario(b.k,b.s))return drawCompactInfrastructure(b)\n if(traditionalWork(b))return drawTraditionalWork(b)\n if(!b.sea)pad(b)')
    rep("else if(BUILD.includes(k)||WORKS[k]!=null||SKY[k]){let q=",
        "else if(compactInfraScenario(k,s))compactInfraIcon(g,k);\n  else if(BUILD.includes(k)||WORKS[k]!=null||SKY[k]){let q=")
    rep("const nameB=b=>b.sea&&b.k==='data'?'Underwater data centre':B[b.k][0]",
        "const nameB=b=>b.sea&&b.k==='data'?'Underwater data centre':(b.s===0&&S.sc&&!S.test&&({coal:'Coal pit',power:'Field generator'}[b.k]))||B[b.k][0]")
    rep("btn('build:'+k,B[k][0],S.sc", "btn('build:'+k,compactInfraLabel(k),S.sc")
    rep("mode.k,B[mode.k][0],bad||(lose?", "mode.k,compactInfraLabel(mode.k),bad||(lose?")
    rep("fort:'Defends the expedition and trains engineers.'}[k]",
        "fort:'Defends the expedition and trains engineers.',coal:'Local coal pit beside a mountain. Two worker groups supply a field generator.',power:'Compact expedition generator. Burns coal and makes 40 MW; connects to the existing grid.'}[k]")
    # Match existing ore haul visually, while keeping BY.coal, belt path/flow and power generation unchanged.
    rep("S.sc&&!S.test&&a.s===0&&a.k==='mine'&&!b.sea",
        "S.sc&&!S.test&&a.s===0&&['mine','coal'].includes(a.k)&&!b.sea")
    rep("S.sc&&!S.test&&byId.get(q.a)?.s===0&&byId.get(q.a)?.k==='mine'",
        "S.sc&&!S.test&&byId.get(q.a)?.s===0&&['mine','coal'].includes(byId.get(q.a)?.k)")
    rep("['mine','farm','camp'].includes(site.k)", "['mine','farm','camp','coal'].includes(site.k)")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html');before=p.read_text();after=apply_compact_infrastructure(before)
    if after!=before:p.write_text(after)
