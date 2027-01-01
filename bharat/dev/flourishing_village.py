"""Small original household and market details; draw-only, same footprint and anchors."""
from pathlib import Path

def apply_flourishing_village(s):
    if 'BHARAT_FLOURISHING_VILLAGE_V1' in s:
        return s

    def replace(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)

    replace('function villageCore(g,a,b,f=.95,tier=0){','''// BHARAT_FLOURISHING_VILLAGE_V1 — tiny signs of daily life, no new world objects.
function householdDetails(royal=false){
 return decal('period-household-details-'+royal,144,94,(g,r,oval,path)=>{
  function jar(a,b,k=1){
   g.save();g.translate(a,b);g.scale(k,k);
   oval(-.7,.6,2.4,1.05,'#30251e50');
   path([[-1.4,-4.8],[1.35,-4.8],[1,-3.7],[2,-2.4],[1.8,-.8],[.85,0],[-.9,0],[-1.8,-1],[-1.8,-2.6],[-.8,-3.7]],'#9f6143');
   path([[-.5,-4],[.6,-4],[1.35,-2.5],[1,-.6],[.1,-.2]],'#c38e63');
   oval(0,-4.7,1.42,.62,'#b78556');oval(0,-4.7,.85,.29,'#5a392b');
   path([[-1.65,-1.9],[1.8,-1.8]],'#70442f80',.4);
   g.restore()
  }
  function basket(a,b,k=1,produce=false){
   g.save();g.translate(a,b);g.scale(k,k);
   oval(-1,.5,2.7,1.1,'#30271c55');
   path([[-2.3,-1.7],[2.3,-1.7],[1.7,.1],[-1.6,.1]],'#8e6a40');
   oval(0,-1.7,2.3,1.25,'#bb9761');oval(0,-1.7,1.75,.8,produce?'#5f7139':'#8a6237');
   path([[-1.7,-.7],[1.7,-.7]],'#cfad73',.42);
   for(let j=-1;j<=1;j++)path([[j,-.85],[j-.15,-.05]],'#634a31',.3);
   if(produce)for(let i=0;i<5;i++)oval((r()-.5)*2.5,-1.8+(r()-.5)*.7,.32,.25,['#c1ad65','#758844','#a16f3e'][i%3]);
   g.restore()
  }
  // All positions belong to existing home/market courtyards, not roads or the central gate.
  if(royal){
   jar(-15,15,.88);jar(-12,14,.72);basket(17,15,.85,1);basket(20,15,.72,0);
   jar(-26,-1,.72);basket(26,-1,.8,1);
  }else{
   jar(-39,13,1);jar(-35,14,.78);basket(-32,14,.82,0);
   basket(-13,30,1.1,1);basket(-9,29,.84,1);jar(-16,30,.88);
   jar(39,11,.85);basket(43,11,.95,1);jar(41,13,.68);
   jar(-38,-12,.75);basket(39,-14,.8,0);
  }
 });
}
function villageCore(g,a,b,f=.95,tier=0){''')
    replace("  if(i===2&&typeof templePiece==='function')templePiece(u,v,w,g);else pastPiece(i,u,v,w,g)\n }\n}", """  if(i===2&&typeof templePiece==='function')templePiece(u,v,w,g);else pastPiece(i,u,v,w,g)
 }
 const daily=householdDetails();g.drawImage(daily,a-72*f,b-47*f,144*f,94*f)
}""")
    replace('  // Open gate: the worn centre track is visible between the low stone wings.',
            '  g.drawImage(householdDetails(true),-72,-47,144,94);\n  // Open gate: the worn centre track is visible between the low stone wings.')
    return s

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_flourishing_village(p.read_text()))
