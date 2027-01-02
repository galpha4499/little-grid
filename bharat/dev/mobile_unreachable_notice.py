"""Mobile UX: surface unreachable land-route notice briefly in the status message area
so phone players notice it without relying only on floating unit text.
"""
from pathlib import Path

p = Path('bharat/index.html')
s = p.read_text()

old = '''if(campaignActive()&&u.s===0&&dry&&step(dom,c)&&u.o?.a==='go'&&u.o.x===x&&u.o.y===y){const txt='No land route to that destination';if(!news.some(q=>q.txt===txt&&S.t-q.t<2))say(0,txt,u.x,u.y)}'''

new = '''if(campaignActive()&&u.s===0&&dry&&step(dom,c)&&u.o?.a==='go'&&u.o.x===x&&u.o.y===y){const txt='No land route to that destination';if(!news.some(q=>q.txt===txt&&S.t-q.t<2)){say(0,txt,u.x,u.y);try{const m=document.getElementById?.('msg')||document.querySelector?.('#msg');if(m){const b=document.createElement('button');b.className='tip';b.textContent=txt;b.style.pointerEvents='none';(m.prepend||m.appendChild).call(m,b);setTimeout(()=>b.remove?.(),2200)}}catch(e){}}}'''

if old in s:
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    print('mobile_unreachable_notice applied')
else:
    print('already applied or anchor changed')
