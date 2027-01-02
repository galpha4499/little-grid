"""Keep worship assignments aligned with the expedition's first-contact and engineer gates."""
from pathlib import Path

def apply_prayer_assignment_guard(s):
    if 'BHARAT_PRAYER_ASSIGNMENT_GUARD_V1' in s:
        return s

    old="""  if(start>=cap)return toast('All '+cap+' places are taken')
  let score=u=>gap(c,u)+(u.o?1000:0)
  let people=S.u.filter(u=>!u.s&&u.hp>0&&u.k==='citizen'&&!u.boat&&!u.fly&&(!u.o||u.o.a==='work')&&gap(c,u)<700).sort((a,b)=>score(a)-score(b))"""
    new="""  if(start>=cap)return toast('All '+cap+' places are taken')
  // BHARAT_PRAYER_ASSIGNMENT_GUARD_V1: never count a worker whose prayer order the engine rejects.
  // Before first contact the Expedition Fort cannot recruit distant villagers to pray.
  if(campaignActive()&&S.sc?.map===1&&!S.sc.secured[0]&&expeditionHQ(c))return toast('Secure the first village before assigning worshippers here')
  let score=u=>gap(c,u)+(u.o?1000:0)
  let people=S.u.filter(u=>!u.s&&u.hp>0&&u.k==='citizen'&&!u.boat&&!u.fly&&!waitingEngineer(u)&&(!u.o||u.o.a==='work')&&gap(c,u)<700).sort((a,b)=>score(a)-score(b))"""
    assert s.count(old)==1,('prayer candidate anchor',s.count(old))
    s=s.replace(old,new,1)
    old="let u=people.shift();give(u,{a:'pray',id:c.i,slot,x:pos[0],y:pos[1]});list.push(u)"
    new="let u=people.shift();give(u,{a:'pray',id:c.i,slot,x:pos[0],y:pos[1]});if(u.o?.a==='pray'&&u.o.id===c.i)list.push(u)"
    assert s.count(old)==1,('prayer assignment anchor',s.count(old))
    return s.replace(old,new,1)

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_prayer_assignment_guard(p.read_text()))
