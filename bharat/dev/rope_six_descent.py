"""Four real loaded squads, six cinematic figures, then their original ranks."""
def apply_rope_six_descent(s):
    if 'BHARAT_ROPE_SIX_DESCENT_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep('function drawRopeCinematic(u,a,b,p,lift,bearing,phase){','''// BHARAT_ROPE_SIX_DESCENT_V1 — four *real* squads are represented by six
// miniatures. Three staggered pairs descend on the existing two ropes.
// Earlier pairs step to the side as each later pair arrives.
function ropeSixFrame(p,lift,phase){
 const lines=[],figures=[],top=-lift-4,length=lift+7,reach=Math.min(1,.35+5*p);
 for(let lane=0;lane<2;lane++){
  const offset=lane?-5:5,bend=Math.sin(phase*3.6+lane*1.4)*.82;
  lines.push(Array.from({length:6},(_,j)=>{const v=reach*j/5;return [offset+bend*Math.sin(Math.PI*v),top+v*length]}));
  for(let rank=0;rank<3;rank++){
   const start=.035+rank*.16+lane*.028,end=.42+rank*.16+lane*.028;
   if(p<start)continue;
   const q=clamp((p-start)/(end-start),0,1),g=q*q*(3-2*q);
   const step=clamp((p-end)/.16,0,1),v=clamp((12+g*(lift-8))/length,0,1);
   // Never overlap subsequent rope positions: first pair clears farthest.
   const aside=(15-rank*5)*step;
   figures.push({a:offset+bend*Math.sin(Math.PI*v)*(1-step)+(lane?-1:1)*aside,
    b:-lift+8+g*(lift-8)+(rank===1?5:rank===0?2:0)*step,
    row:step>0&&step<1?4+Math.floor(step*15):Math.floor((q*3+lane*.7)%4),
    lean:(lane?1:-1)*.075*Math.sin(Math.PI*q)*(1-step),ground:g,
    opacity:1-ropeRankBlend(p),rank,lane})
  }
 }
 return {lines,figures}
}
// Actual passenger ranks become visible before the existing landing tick.
// They converge on their real landing positions. This is presentation only:
// no extra soldiers, no manipulation of the flight or movement descriptor.
function ropeRankBlend(p){const k=clamp((p-.72)/.28,0,1);return k*k*(3-2*k)}
function drawRopeCinematic(u,a,b,p,lift,bearing,phase){''')
    rep('const F=ropeCinematicFrame(n,p,lift,phase);','const F=n===4?ropeSixFrame(p,lift,phase):ropeCinematicFrame(n,p,lift,phase);')
    rep("for(const v of F.figures){\n  x.save();x.translate(a+v.a,b+v.b);x.rotate(v.lean);","for(const v of F.figures){\n  if(v.opacity===0)continue;x.save();x.globalAlpha=v.opacity??1;x.translate(a+v.a,b+v.b);x.rotate(v.lean);")
    rep('''   drawPeople(u,a,b,f,false);
  }
  return;
 }
 let F=u.fly,''','''   drawPeople(u,a,b,f,false);
  }else if(F.t>=F.T-1.5){
   const h=byId.get(F.rope),phase=clamp((F.t+.1*f-(F.T-1.5))/1.5,0,1);
   // Only the new four-squad presentation mixes representative and real ranks.
   if(h&&ropeCinematicGroups(h)===4){
    const blend=ropeRankBlend(phase);
    if(blend>0){
     const a=u.px+(u.x-u.px)*f,b=u.py+(u.y-u.py)*f;
     x.save();x.globalAlpha=blend;
     drawPeople(u,h.x+(a-h.x)*blend,h.y+(b-h.y)*blend,f,false);
     x.restore()
    }
   }
  }
  return;
 }
 let F=u.fly,''')
    return s
