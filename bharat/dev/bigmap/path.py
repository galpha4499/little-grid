"""Path-finding that stops as soon as it has the answer. apply(html) -> html.

Today every route is worked out over the whole map. Here a route grows outward from its goal only until it reaches
whoever asked, keeps its edge, and carries on from there when someone further away asks. Every distance it hands out
is the same number as before (see path.test.cjs), so behaviour on today's map does not change.
"""

OLD_SURVEY = "for(let c=0;c<GW*GH;c++){let p=(D(c/GW)+1)*FW+c%GW+1;wetp[p]=ground[c]===1?1:0;for(let d=0;d<8;d++)terrain[d][p]=step(d,c)}}\n"

# Only cells whose use has changed are worked out again. A route keeps the ground it was started on.
NEW_SURVEY = r"""let T=terrain.slice(),own=0
 for(let c=0;c<GW*GH;c++){let k=bl[c]|wl[c]<<1|gl[c]<<2|shun[c]<<3|hm[c]<<4|laidOn[c]<<5|way[c]<<6;if(k===used[c])continue;used[c]=k
  for(let d=0;d<8;d++){let v=step(d,c);if(v===T[d][c])continue;if(!(own>>d&1)){own|=1<<d;T[d]=T[d].slice()}T[d][c]=v}}
 terrain=T}
"""

FIELD = r"""// Distances from a goal, grown only as far as cell c (or everywhere, when c is left out). Any cell nearer than c is
// final too, so walking downhill from c is safe. On a large map one tick may visit VISITS cells in all; when they run
// out the answer is null, as when the budget is spent, and the next tick carries on from the same edge.
const VISITS=60000,HUGE=GW*GH>30000;let quota=Infinity
function grow(f,c){
 let g=f,T0=f.T,n=0,left=0,d=f.d;heads.fill(-1)
 for(let k of f.edge){let b=g[k]&127;pool[n]=k;link[n]=heads[b];heads[b]=n++;left++}
 while(left>0){
  if(c>=0&&g[c]<=d||quota<=0)break
  let q=d&127
  while(heads[q]>=0){let e=heads[q];heads[q]=link[e];left--;let c=pool[e];if(g[c]!==d)continue;quota--
   let rim_=rim[c]
   for(let i=0;i<8;i++){if(rim_>>i&1)continue;let k=c+NB[i],s=T0[k];if(!s)continue;if(i>3&&(!T0[c+SA[i]]||!T0[c+SB[i]]))continue
    let v=d+(i>3?7:5)*s;if((f.dom===1||f.dom===5)&&(ground[k]===1)!==(ground[c]===1))v+=28
    if(v<g[k]&&n<pool.length){g[k]=v;let b=v&127;pool[n]=k;link[n]=heads[b];heads[b]=n++;left++}}}
  d++}
 f.d=d;let m=0;if(left>0)for(let q=0;q<128;q++)for(let e=heads[q];e>=0;e=link[e]){let k=pool[e];if(g[k]>=d&&(g[k]&127)===q&&mark[k]!==1){mark[k]=1;keep_[m++]=k}}
 for(let i=0;i<m;i++)mark[keep_[i]]=0
 f.edge=keep_.slice(0,m)
}
function field(dom,x,y,c=-1){
 let goal=cell(x,y),key=dom*GW*GH+goal,f=fields.get(key)
 // Fields stay useful after new buildings appear, so they simply expire.
 if(!(f&&S.t-f.born<70)){
  if(budget<=0){if(!f)return null}
  else{budget--;f=new Int32Array(GW*GH).fill(OUT);f[goal]=0;f.d=0;f.dom=dom;f.T=terrain[dom];f.edge=[goal];f.born=S.t
   fields.delete(key);if(fields.size>110)fields.delete(fields.keys().next().value);fields.set(key,f)}}
 if(f.edge.length&&(c<0||f[c]>f.d))grow(f,c)
 return f.edge.length&&(c<0||f[c]>f.d)?null:f
}
"""


def once(s, a, b):
    n = s.count(a)
    assert n == 1, f'expected once, found {n} times: {a[:90]!r}'
    return s.replace(a, b)


def between(s, a, z, new):
    assert s.count(a) == 1, a
    i = s.index(a); j = s.index(z, i)
    return s[:i] + new + s[j:]


def apply(s):
    s = between(s, '// Costs per cell with a solid rim', 'const shun=new', r"""// Costs per cell for each kind of traveller. rim has a bit for every neighbour that would fall off the map.
let terrain=[0,1,2,3,4,5,6,7].map(()=>new Uint8Array(GW*GH))
const used=new Uint8Array(GW*GH).fill(255),mark=new Uint8Array(GW*GH),keep_=new Int32Array(GW*GH),heads=new Int32Array(128),pool=new Int32Array(max(400000,GW*GH*6)),link=new Int32Array(pool.length)
const NB=[1,-1,GW,-GW,GW+1,-GW+1,GW-1,-GW-1],SA=[0,0,0,0,1,1,-1,-1],SB=[0,0,0,0,GW,-GW,GW,-GW]
const rim=(()=>{let r=new Uint8Array(GW*GH);for(let c=0;c<r.length;c++){let a=c%GW,b=D(c/GW);for(let i=0;i<8;i++){let u=a+DX[i],v=b+DY[i];if(u<0||v<0||u>=GW||v>=GH)r[c]|=1<<i}}return r})()
""")
    s = once(s, OLD_SURVEY, NEW_SURVEY)
    s = between(s, 'function field(dom,x,y){', 'const domain=u=>', FIELD)
    # Each caller says how far it needs to see.
    s = once(s, 'let c=cell(u.x,u.y),f=field(dom,gx,gy);if(!f)return false', 'let c=cell(u.x,u.y),f=field(dom,gx,gy,c);if(!f)return false')
    s = once(s, 'f[c]<70&&!(f=field(dom,x,y)))return false', 'f[c]<70&&!(f=field(dom,x,y,c)))return false')
    s = once(s, "f=field(6,u,v),[x,y]=doorway(a,b);if(!f)return null", "[x,y]=doorway(a,b),f=field(6,u,v,cell(x,y));if(!f)return null")
    s = once(s, "f=field(dom,u,v);if(!f)return null\n let c=cell(x,y),cells", "f=field(dom,u,v,cell(x,y));if(!f)return null\n let c=cell(x,y),cells")
    s = once(s, 'let f=field(3,x,y),c=cell(u.x,u.y)\n', 'let c=cell(u.x,u.y),f=field(3,x,y,c)\n')
    s = once(s, "let [u,v]=gate_(a),f=field(6,u,v),dx=", "let [u,v]=gate_(a),f,dx=")
    s = once(s, "[x,y]=snap(6,b.x+dx/m*h,b.y+dy/m*h*.78);if(!f||", "[x,y]=snap(6,b.x+dx/m*h,b.y+dy/m*h*.78);f=field(6,u,v,cell(x,y));if(!f||")
    # An explorer only needs the nearest few unseen places, so its search widens in steps until it has them.
    s = once(s, "dom=domain(u),f=field(dom,u.x,u.y);if(!f){u.idle=.3;return}\n let best=[]\n for(let i=0;",
             "dom=domain(u),f=field(dom,u.x,u.y,cell(u.x,u.y));if(!f){u.idle=.3;return}\n let best=[]\n for(let far=600;;far*=2){if(f.edge.length&&!reachTo(f,far)){u.idle=.3;return}best=[]\n for(let i=0;")
    s = once(s, "d=f[cell(x0,y0)];if(d>=OUT)continue;if(owner[i]===1-u.s)d+=4000;", "d=f[cell(x0,y0)];if(d>=OUT||f.edge.length&&d>f.d)continue;if(owner[i]===1-u.s)d+=4000;")
    s = once(s, "if(best.length>6)best.pop()}}\n if(!best.length){u.explore=0", "if(best.length>6)best.pop()}}\n if(!f.edge.length||best.length>5&&best[5][0]<=f.d)break}\n if(!best.length){u.explore=0")
    s = once(s, 'const domain=u=>', "// Widen a field to a distance. False when this tick's share of work is spent.\nfunction reachTo(f,far){while(f.edge.length&&f.d<far){let was=f.d;grow(f,-2-far);if(quota<=0)return false;if(f.d===was)break}return true}\nconst domain=u=>")
    s = once(s, "if(c>=0&&g[c]<=d||quota<=0)break", "if(c>=0?g[c]<=d:c<-1&&d>=-2-c||quota<=0)break")
    s = once(s, "S.wards.filter(w=>w.end>S.t)}budget=5;rehash()", "S.wards.filter(w=>w.end>S.t)}budget=5;quota=HUGE?VISITS:Infinity;rehash()")
    s = once(s, "acc1+=dt;if(acc1>=1){acc1-=1;second()}\n}", "acc1+=dt;if(acc1>=1){acc1-=1;second()}\n quota=Infinity\n}")
    # The lists of who stands where are emptied and used again, not made afresh ten times a second.
    s = once(s, 'function rehash(){hash=Array.from({length:HW*HH},()=>[]);', 'function rehash(){if(hash.length!==HW*HH)hash=Array.from({length:HW*HH},()=>[]);else for(let q of hash)q.length=0;')
    assert 'wetp' not in s and 'FW' not in s.split('</script>')[0]
    return s
