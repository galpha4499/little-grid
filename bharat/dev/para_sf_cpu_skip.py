"""Conservative material CPU preparation: no canvas storage changes.

Use the existing v62 native source scratch and default-context destination
pages exactly as before. Skip transparent pixels early and avoid repeated
callback/destructuring allocations in the material mask geometry. All original
RGBA pixels, cache footprint, source transfers, draw calls and context policy
remain unchanged.
"""
MARK='BHARAT_PARA_SF_CPU_SKIP_V1'
def apply_para_sf_cpu_skip(html):
    if MARK in html:return html
    def rep(a,b):
        nonlocal html
        assert html.count(a)==1,(a[:120],html.count(a))
        html=html.replace(a,b,1)
    rep("  return (x,y)=>edges.every(([a,b,dx,dy,t])=>dx*(y+.5-b)-dy*(x+.5-a)>=-t)","""  // BHARAT_PARA_SF_CPU_SKIP_V1: same authored half-plane test,
  // no per-pixel callback or edge-array destructuring.
  return (x,y)=>{
   for(let i=0;i<edges.length;i++){
    const e=edges[i];
    if(e[2]*(y+.5-e[1])-e[3]*(x+.5-e[0]) < -e[4])return false
   }
   return true
  }""")
    rep(""" for(let y=0;y<70;y++)for(let a=0;a<80;a++){
  const i=(y*80+a)*4,r=p[i],g=p[i+1],b=p[i+2],alpha=p[i+3],l=.24*r+.65*g+.11*b;
  if(alpha<145)continue;
  opaque++;""",""" for(let y=0,i=0;y<70;y++)for(let a=0;a<80;a++,i+=4){
  if(p[i+3]<145)continue;
  const r=p[i],g=p[i+1],b=p[i+2],l=.24*r+.65*g+.11*b;
  opaque++;""")
    return html
