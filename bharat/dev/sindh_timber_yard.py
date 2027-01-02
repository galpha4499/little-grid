"""Original timber supply-yard art at the same existing period camp anchors.

The building, log stack footprint and actual wood production remain unchanged.
Only the bounded cached decorative decal is redrawn; no new assets or gameplay.
"""
from pathlib import Path

def apply_sindh_timber_yard(s):
    if 'BHARAT_SINDH_TIMBER_YARD_V1' in s:return s
    old="""  }else if(k==='camp'){
   pastPiece(1,-12,-5,.92,g)
   for(let i=0;i<5;i++){let a=4+i*3,v=5+i*2;path([[a,v],[a+22,v+10]],'#553d29',4);path([[a,v-1],[a+22,v+9]],'#bc9561',1.2);oval(a+22,v+10,2.2,1.6,'#c9a77c')}
  }else{pastPiece(3,-7,1,1.45,g);pastPiece(1,18,4,.68,g)}"""
    new="""  }else if(k==='camp'){
   // BHARAT_SINDH_TIMBER_YARD_V1 — cut timber within the old existing yard.
   // Old shed, five logs, and narrow stack area retained. No raised collision or lot change.
   pastPiece(1,-12,-5,.92,g)
   // Packed earth and chips stay within the old narrow stack footprint.
   path([[2,5],[6,2.8],[40,20.8],[38,24.5],[32,24],[3,9]],'#81664950');
   for(let n=0;n<27;n++){const q=r(),u=4+32*q,v=5+16*q+(r()-.5)*3.2;
    path([[u-.5,v],[u+.7,v+.3]],['#c7a47190','#79593884','#d6b88d72'][n%3],.42);
   }
   // Stagger the actual five logs just enough to read individually on a phone.
   for(const i of [3,2,1,0,4]){
    const slots=[[4,5,15],[21,12.7,16],[9,5.3,15],[26,13,11],[9,10,24]];
    const [a,b,l]=slots[i],c=a+l,d=b+l*10/22;
    const wood=['#856344','#7a573b','#916c48','#79593c','#a17a4e'][i];
    path([[a-.4,b+.8],[c-.4,d+.8]],'#342c224f',4.1);
    path([[a,b],[c,d]],'#4e392a',3.7);
    path([[a,b-.37],[c,d-.37]],wood,2.65);
    // Fine bark ridges catch light from the upper right, below the original outline.
    for(let j=0;j<5;j++){
     const t=.07+j*.18,span=.10+r()*.035,u=a+l*t,v=b+(d-b)*t;
     path([[u,v-.77],[u+l*span,v+(d-b)*span-.77]],j%2?'#baa077a0':'#6f4c37c0',.40);
    }
    path([[a+.4,b-1],[c-.45,d-.9]],'#d3b17b9c',.54);
    oval(c,d,2.10,1.52,'#4e392b');
    oval(c+.10,d-.08,1.80,1.27,'#c8a475');
    oval(c+.15,d-.08,1.28,.89,'#96744d');
    oval(c+.18,d-.09,.86,.58,'#d6b787');
    oval(c+.18,d-.09,.27,.25,'#765435');
    path([[c+.25,d],[c+1.1,d-.55]],'#876441b7',.32);
   }
  }else{pastPiece(3,-7,1,1.45,g);pastPiece(1,18,4,.68,g)}"""
    assert s.count(old)==1, s.count(old)
    s=s.replace(old,new,1)
    return s.replace("return decal('villager-work-'+k+(k==='farm'?'-grain-'+variant:''),94,82,","return decal('villager-work-'+k+(k==='farm'?'-grain-'+variant:k==='camp'?'-timber-v1':''),94,82,",1)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_sindh_timber_yard(a.source.read_text()))
