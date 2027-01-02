"""Further understated campaign bullet and tracer visuals; no simulation changes."""
from pathlib import Path

def apply_campaign_crisp_tracers_v2(s):
    marker = "BHARAT_CAMPAIGN_CRISP_TRACERS_V2"
    if marker in s:
        return s
    old = " // BHARAT_CAMPAIGN_CRISP_TRACERS_V1 — thin, tapered fictional tracers.\n if(f.k==='gunfire'&&campaignActive()){\n  const dx=f.c-f.a,dy=f.d-f.b,nx=far?-dy/far:0,ny=far?dx/far:0;\n  x.save();\n  try{\n   x.globalCompositeOperation='source-over';\n   const alpha=x.globalAlpha;\n   for(let j=0;j<4;j++){\n    const e=q*1.3-j*.13;if(e<0||e>1)continue;\n    const head=min(1,e+.09),o=(j%2?1:-1)*(.7+j*.25);\n    const tail=far?head-min(far*(head-e),10)/far:e;\n    const mid=tail+(head-tail)*.6;\n    const at=v=>[f.a+dx*v+nx*o,f.b+dy*v-3+ny*o];\n    x.globalAlpha=alpha*.42;stroke([at(tail),at(head)],'#34291e',1.65);\n    x.globalAlpha=alpha*.72;stroke([at(tail),at(mid)],'#c7aa80',.7);\n    x.globalAlpha=alpha*.94;stroke([at(mid),at(head)],'#f0dfb8',.95);\n   }\n  }finally{x.restore()}\n  return;\n }"
    new = " // BHARAT_CAMPAIGN_CRISP_TRACERS_V2 — thinner, more faded fictional tracers for historical consistency.\n if(f.k==='gunfire'&&campaignActive()){\n  const dx=f.c-f.a,dy=f.d-f.b,nx=far?-dy/far:0,ny=far?dx/far:0;\n  x.save();\n  try{\n   x.globalCompositeOperation='source-over';\n   const alpha=x.globalAlpha;\n   for(let j=0;j<4;j++){\n    const e=q*1.3-j*.13;if(e<0||e>1)continue;\n    const head=min(1,e+.09),o=(j%2?1:-1)*(.7+j*.25);\n    const tail=far?head-min(far*(head-e),10)/far:e;\n    const mid=tail+(head-tail)*.6;\n    const at=v=>[f.a+dx*v+nx*o,f.b+dy*v-3+ny*o];\n    x.globalAlpha=alpha*.32;stroke([at(tail),at(head)],'#2a2218',1.4);\n    x.globalAlpha=alpha*.58;stroke([at(tail),at(mid)],'#b89a70',.55);\n    x.globalAlpha=alpha*.82;stroke([at(mid),at(head)],'#e8d4a8',.8);\n   }\n  }finally{x.restore()}\n  return;\n }"
    assert s.count(old) == 1
    s = s.replace(old, new, 1)
    old_shot = " if(f.k==='shot'&&campaignActive()){\n  const tail=max(0,q-.12),start=far?max(tail,q-11/far):tail,mid=start+(q-start)*.6;\n  x.save();\n  try{\n   x.globalCompositeOperation='source-over';\n   const alpha=x.globalAlpha;\n   x.globalAlpha=alpha*.42;stroke([at_(start),[a,b]],'#34291e',1.8);\n   x.globalAlpha=alpha*.72;stroke([at_(start),at_(mid)],'#c7aa80',.8);\n   x.globalAlpha=alpha*.94;stroke([at_(mid),[a,b]],'#f0dfb8',1.05);\n  }finally{x.restore()}\n  return;\n }"
    new_shot = " if(f.k==='shot'&&campaignActive()){\n  const tail=max(0,q-.12),start=far?max(tail,q-11/far):tail,mid=start+(q-start)*.6;\n  x.save();\n  try{\n   x.globalCompositeOperation='source-over';\n   const alpha=x.globalAlpha;\n   x.globalAlpha=alpha*.32;stroke([at_(start),[a,b]],'#2a2218',1.5);\n   x.globalAlpha=alpha*.58;stroke([at_(start),at_(mid)],'#b89a70',.6);\n   x.globalAlpha=alpha*.82;stroke([at_(mid),[a,b]],'#e8d4a8',.85);\n  }finally{x.restore()}\n  return;\n }"
    assert s.count(old_shot) == 1
    s = s.replace(old_shot, new_shot, 1)
    return s

if __name__ == "__main__":
    p = Path("bharat/index.html")
    p.write_text(apply_campaign_crisp_tracers_v2(p.read_text()))
