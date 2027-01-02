"""Remember the individual formation slot once a friendly campaign move enters its final approach."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_FORMATION_FINAL_ROUTE_V1' not in s:
 a="""   let c=cell(u.x,u.y),f=field(dom,gx,gy);if(!f)return false
   if((gx!==x||gy!==y)&&f[c]<70&&!(f=field(dom,x,y)))return false"""
 b="""   // BHARAT_FORMATION_FINAL_ROUTE_V1: do not oscillate back to the shared field after entering the individual slot route.
   let c=cell(u.x,u.y),grouped=gx!==x||gy!==y,order=grouped?routeOrder:null;
   let f=order?.routeFinal?field(dom,x,y):field(dom,gx,gy);if(!f)return false
   if(grouped&&!order?.routeFinal&&f[c]<70){if(order)order.routeFinal=1;if(!(f=field(dom,x,y)))return false}"""
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 # Only the same actual formation go order; a combat pursuit or a different call is not the slot route.
 a=" const dry=dryLandUnit(u);\n if(dry){"
 b=" const dry=dryLandUnit(u),routeOrder=campaignActive()&&u.s===0&&u.o?.a==='go'&&(gx!==x||gy!==y)&&u.o.x===x&&u.o.y===y&&u.o.gx===gx&&u.o.gy===gy?u.o:null;\n if(dry){"
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 # A final order inside its passable target cell can approach its exact slot, even on costly city footprints.
 a="if(!(d<110&&clearLine(dom,u.x,u.y,x,y,landOnly(u)||corner))){"
 b="if(!(d<110&&(clearLine(dom,u.x,u.y,x,y,landOnly(u)||corner)||routeOrder?.routeFinal&&here===cell(x,y)&&step(dom,here)))){"
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 # The new final-route latch must not admit a coarse diagonal corner into impassable forest or wall.
 a="if(dry&&at(a,b)===1){let c=cell(u.x,u.y)"
 b="if(dry&&(at(a,b)===1||routeOrder?.routeFinal&&!step(domain(u),cell(a,b)))){let c=cell(u.x,u.y)"
 assert s.count(a)==1,(a,s.count(a));p.write_text(s.replace(a,b,1))
