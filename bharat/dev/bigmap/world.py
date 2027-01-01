"""Puts a map made of plain data (akhand.json) into the game's rules. apply(html, world) -> html.

Only positions and sizes change: prices, units, waves and chapters are left as they are. With world=None nothing changes.
"""
import json, re


def once(s, a, b):
    n = s.count(a)
    assert n == 1, f'expected once, found {n} times: {a[:90]!r}'
    return s.replace(a, b)


def sub(s, pat, rep, want=1):
    s, n = re.subn(pat, rep, s)
    assert n == want, f'expected {want}, changed {n}: {pat[:90]}'
    return s


def body(s, head, fn):
    """Change the text of one function only."""
    assert s.count(head) == 1, head
    i = s.index(head); j = s.index('\n}\n', i)
    return s[:i] + fn(s[i:j]) + s[j:]


def apply(s, w):
    if not w:
        return s
    W, H, C = w['W'], w['H'], w['C']
    assert C == 10 and W % 100 == 0 and H % 100 == 0
    js = lambda v: json.dumps(v, separators=(',', ':'), ensure_ascii=False)
    start = w['starts']
    fort = w.get('fort') or [round((start[0][k] + start[1][k]) / 2) for k in (0, 1)]
    data = (f"const MAP='{w['ground']}',WOODS={js(w['woods'])},HILLS={js(w['hills'])},OILS={js(w['oils'])},RIGS={js(w['rigs'])},RARE=[],"
            f"STARTS={js(start)},FORT={js(fort)},SITES={js([[q['x'], q['y'], q['name'], q['region']] for q in w['sites']])}")
    s, n = re.subn(r"const MAP='[a-d\d]+',WOODS=.*", lambda _: data, s)
    assert n == 1
    s = once(s, 'const W=1400,H=1600,C=10,GW=140,GH=160,', f'const W={W},H={H},C=10,GW={W//10},GH={H//10},')
    s = once(s, 'const TW=70,TH=80,TC=20', f'const TW={W//20},TH={H//20},TC=20')
    s = once(s, 'const HC=50,HW=28,HH=32', f'const HC=50,HW={W//50},HH={H//50}')
    # Open sea is water with more water all round it, so a river is never taken for a harbour. landOf numbers the land masses.
    s = once(s, '\nconst RAREKIND=', r"""
const salt=(()=>{let o=new Uint8Array(GW*GH),near=(c,r,f)=>{let a=c%GW,b=D(c/GW);for(let v=max(0,b-r);v<=min(GH-1,b+r);v++)for(let u=max(0,a-r);u<=min(GW-1,a+r);u++)if(f(v*GW+u))return true;return false}
 let core=o.map((_,c)=>ground[c]===1&&!near(c,2,k=>ground[k]!==1)?1:0);for(let c=0;c<o.length;c++)if(ground[c]===1&&(core[c]||near(c,3,k=>core[k])))o[c]=1;return o})(),isSea=(x,y)=>salt[cell(x,y)]===1
const landOf=(()=>{let o=new Uint8Array(GW*GH),n=0;for(let c=0;c<o.length;c++){if(o[c]||ground[c])continue;n=min(255,n+1);let q=[c];o[c]=n;while(q.length){let k=q.pop(),a=k%GW;for(let j of [a?k-1:-1,a<GW-1?k+1:-1,k-GW,k+GW])if(j>=0&&j<o.length&&!o[j]&&!ground[j]){o[j]=n;q.push(j)}}}return o})()
const RAREKIND=""")
    s = sub(s, re.escape('!==1||x<800)return'), '!==1||!isSea(x,y))return', 2)
    s = once(s, 'y+Math.sin(i*TAU/16)*30)===1&&x>800)sea++', 'y+Math.sin(i*TAU/16)*30)===1&&isSea(x+Math.cos(i*TAU/16)*40,y+Math.sin(i*TAU/16)*30))sea++')
    # Rivers and passes are narrow. Someone about to clip a bank or a rock slides along it instead of stepping in.
    s = once(s, " let a=u.x+vx/m*s,b=u.y+vy/m*s/YK\n if(!flies(u.k)&&!naval(u.k)){let w=at(a,b)===1;", """ let a=u.x+vx/m*s,b=u.y+vy/m*s/YK
 if(!flies(u.k)&&!naval(u.k)){let q=domain(u),wet=at(u.x,u.y)===1,dry=at(tx,ty)===1===wet,ok=(p,r)=>step(q,cell(p,r))>0&&(!dry||(at(p,r)===1)===wet)
  if(ok(u.x,u.y)&&!ok(a,b)){if(abs(a-u.x)>.05&&ok(a,u.y))b=u.y;else if(abs(b-u.y)>.05&&ok(u.x,b))a=u.x;else{let p=D(u.x/C)*C+5-u.x,r=D(u.y/C)*C+5-u.y,n=Math.hypot(p,r)||1,k=min(s,n);a=u.x+p/n*k;b=u.y+r/n*k}}}
 if(!flies(u.k)&&!naval(u.k)){let w=at(a,b)===1;""")
    # Where everyone begins
    def begin(t):
        t = once(t, 'let f=y=>s?H-y:y,', 'let [X0,Y0]=STARTS[s],f=y=>s?Y0-y+1330:Y0+y-1330,g=a=>X0+a-470,')
        return re.sub(r'(?<![\d.])(\d{3})(\+i\*14)?,f\(', r'g(\1)\2,f(', t)
    s = body(s, 'function newGame(', begin)
    s = once(s, '||{x:470,y:1330},a=Math.atan2', '||{x:STARTS[0][0],y:STARTS[0][1]},a=Math.atan2')
    # A computer nation settles the nearest city spots on its own land mass.
    s = sub(s, r'let spots=\[\[470,1080\].*?\]\.map\(\(\[x,y\]\)=>s\?\[x,H-y\]:\[x,y\]\);',
            "let spots=SITES.filter(q=>landOf[cell(q[0],q[1])]===landOf[cell(...snap(0,main.x,main.y+40))]).sort((p,q)=>dist(p[0],p[1],main.x,main.y)-dist(q[0],q[1],main.x,main.y));")
    s = once(s, "else if(k==='dock')p=suggest(s,k,980,main.y,420)", "else if(k==='dock')for(let h of homes){p=suggest(s,k,h.x,h.y,300);if(p)break}")
    s = once(s, '(p.x>1050?600:0)-gap(q,mx)-q.hp*.08-(q.x>1050?600:0)', '(landOf[cell(p.x,p.y)]===landOf[cell(mx.x,mx.y)]?0:600)-gap(q,mx)-q.hp*.08-(landOf[cell(q.x,q.y)]===landOf[cell(mx.x,mx.y)]?0:600)')
    s = once(s, 'for(let y=110;y<H-110;y+=28)for(let x=140;x<980;x+=28)', 'for(let y=110;y<H-110;y+=28)for(let x=140;x<W-140;x+=28)')
    # Testing ground
    s = once(s, "suggest(0,'city',900,1340,260)", "suggest(0,'city',...SITES.filter(q=>dist(q[0],q[1],c.x,c.y)>200).sort((p,q)=>dist(p[0],p[1],c.x,c.y)-dist(q[0],q[1],c.x,c.y))[0].slice(0,2),260)")
    s = once(s, "suggest(0,k,980,c.y,700)", "suggest(0,k,c.x,c.y,700)")
    s = once(s, "snap(2,1090+j%2*70,c.y-250+D(j++/2)*75)", "snap(2,(built(0,'dock')[0]||c).x+j%2*70,(built(0,'dock')[0]||c).y+D(j++/2)*75)")
    # The Sindh scenario, where this page has it
    if 'function setScene(' in s:
        s = body(s, 'function setScene(', lambda t: once(t, "[['barracks',560,1390],['coal',330,1400],['power',390,1230],['airbase',640,1330]]", "[['barracks',90,60],['coal',-140,70],['power',-80,-100],['airbase',170,0]].map(([k,a,b])=>[k,c.x+a,c.y+b])"))
        s = once(s, 'let x=700+Math.cos(i*TAU/16)*r,y=850+Math.sin(i*TAU/16)*r/YK,ok=x>90&&x<1000&&y>520&&y<1090;', 'let x=FORT[0]+Math.cos(i*TAU/16)*r,y=FORT[1]+Math.sin(i*TAU/16)*r/YK,ok=x>90&&x<W-90&&y>90&&y<H-90;')
        s = once(s, 'field(0,470,1290)', 'field(0,...snap(0,STARTS[0][0],STARTS[0][1]-40))')
        s = once(s, 'return [640,900]', 'return snap(0,...FORT)')
        s = once(s, 'const xs=[450,500,400,550,350,610,280,680],ys=[1010,960,1060,900,1110,840,1160]', 'const xs=[-20,30,-70,80,-120,140,-190,210].map(a=>a+STARTS[0][0]),ys=[-320,-370,-270,-430,-220,-490,-170].map(a=>a+STARTS[0][1])')
    # The view
    s = s.replace('look(470,1325)', 'look(STARTS[0][0],STARTS[0][1]-5)')
    s = once(s, 'z=1,cx=470,cy=1290,', 'z=1,cx=STARTS[0][0],cy=STARTS[0][1]-40,')
    s = once(s, '[cx,cy]:[470,1330]', '[cx,cy]:STARTS[0]')
    left = re.findall(r'.{30}\b(?:470|1330)\b.{20}', re.sub(r"const MAP=.*|data:image[^']*", '', s.split('<script id=engine>')[1]))
    left = [q for q in left if 'g(470)' not in q and 'f(1330)' not in q and '-1330' not in q and '+1330' not in q and '-470' not in q]
    assert not left, left
    return s
