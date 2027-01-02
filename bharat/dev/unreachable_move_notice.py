from pathlib import Path
p=Path('bharat/index.html')
s=p.read_text()
old='if(step(dom,c)||u.stuck>4)return u.stuck=0,true;u.x=a;u.y=b;return false}'
new='''if(step(dom,c)||u.stuck>4){
    // BHARAT_UNREACHABLE_MOVE_NOTICE_V1: retain the existing dry route rejection, explain an explicit impossible ground order.
    if(campaignActive()&&u.s===0&&dry&&step(dom,c)&&u.o?.a==='go'&&u.o.x===x&&u.o.y===y){const txt='No land route to that destination';if(!news.some(q=>q.txt===txt&&S.t-q.t<2))say(0,txt,u.x,u.y)}
    return u.stuck=0,true
   }u.x=a;u.y=b;return false}'''
assert s.count(old)==1
p.write_text(s.replace(old,new))
