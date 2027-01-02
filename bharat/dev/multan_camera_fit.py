"""Fit only the visible royal Multan courtyard into current unobscured game view."""
from pathlib import Path
def apply_multan_camera_fit(s):
    if 'BHARAT_MULTAN_CAMERA_FIT_V1' in s:return s
    def r(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:140],s.count(a))
        s=s.replace(a,b,1)
    r("function storyFocus(d){",'''// BHARAT_MULTAN_CAMERA_FIT_V1 — one-shot framing, never a gameplay camera.
// Conservative bounds include the enlarged temple, upper title and approach.
const MULTAN_FRAME_BOUNDS={l:-82,r:82,t:-84,b:64};
const multanCameraSite=b=>!!(campaignActive()&&S.sc?.royalIntro&&S.sc.map!==1&&b?.old&&S.sc.fort===b.i&&storyVisible(b));
function multanFraming(b){
 if(!multanCameraSite(b)||typeof document.querySelectorAll!=='function')return null;
 const bounds=MULTAN_FRAME_BOUNDS,bw=bounds.r-bounds.l,bh=bounds.b-bounds.t;
 const a=8,edge=12,ob=[];
 // The message rail itself may have transparent unused space. Measure only
 // its real cards, not its giant invisible layout container.
 for(const q of document.querySelectorAll('#top,#mini,#msg > *,#side,#panel,#divine,#confirm,#toast')){
  if(q.hidden||!q.getClientRects?.().length)continue;
  const css=typeof getComputedStyle==='function'?getComputedStyle(q):null;
  if(css&&(css.visibility==='hidden'||css.display==='none'||Number(css.opacity)===0))continue;
  const r=q.getBoundingClientRect();
  if(r.width<1||r.height<1||r.right<=0||r.bottom<=0||r.left>=vw||r.top>=vh)continue;
  ob.push({l:max(edge,r.left-a),r:min(vw-edge,r.right+a),t:max(edge,r.top-a),b:min(vh-edge,r.bottom+a)})
 }
 const ys=[edge,vh-edge,...ob.flatMap(o=>[o.t,o.b])].filter(y=>y>=edge&&y<=vh-edge).sort((a,b)=>a-b);
 const [x0,y0,x1,y1]=region(),w=x1-x0,h=y1-y0;
 const lo=min(2.6,max(vw/w,vh/h,.42)),hi=phoneOpeningScreen()?2.2:1.85;
 let best=null;
 const fit=(l,r,t,bt)=>{
  if(r-l<1||bt-t<1)return;
  // Camera clamping matters near the map edge. Try progressively wider
  // shots rather than returning an unclamped target which hides the gate.
  const highest=min(hi,(r-l)/bw,(bt-t)/bh);
  if(highest<lo-1e-6)return;
  for(let i=0;i<=7;i++){
   const zz=max(lo,highest-(highest-lo)*i/7);
   const xx=(l+r)/2,yy=(t+bt)/2,
   wa=vw/2/zz,ha=vh/2/zz;
   const targetX=b.x+(bounds.l+bounds.r)/2+(vw/2-xx)/zz,
         targetY=b.y+(bounds.t+bounds.b)/2+(vh/2-yy)/zz;
   const px=clamp(targetX,x0+min(wa,w/2),x0+max(w-wa,w/2)),
         py=clamp(targetY,y0+min(ha-90/zz,h/2),y0+max(h-ha+100/zz,h/2));
   const sx=vw/2+(b.x-px)*zz,sy=vh/2+(b.y-py)*zz;
   if(sx+bounds.l*zz<l-.1||sx+bounds.r*zz>r+.1||sy+bounds.t*zz<t-.1||sy+bounds.b*zz>bt+.1)continue;
   const score=zz-.04*Math.hypot((xx-vw/2)/vw,(yy-vh/2)/vh);
   if(!best||score>best.score)best={x:px,y:py,z:zz,story:true,target:b.i,score};break
  }
 };
 // Each vertical band leaves disjoint horizontal gaps. Testing these
 // maximal rectangles is small and deterministic; only on explicit focus
 // or the one-shot story transition, never on every render/frame.
 for(let i=0;i<ys.length;i++)for(let j=i+1;j<ys.length;j++){
  const t=ys[i],bt=ys[j];if(bt-t<bh*lo-.1)continue;
  const row=ob.filter(o=>o.b>t+.01&&o.t<bt-.01).sort((a,b)=>a.l-b.l);let x=edge;
  for(const o of row){if(o.l>x)fit(x,o.l,t,bt);x=max(x,o.r)}
  if(x<vw-edge)fit(x,vw-edge,t,bt)
 }
 if(best){delete best.score;return best}
 // Tiny or fully covered views keep the existing camera fallback.
 return null
}
function storyFocus(d){''')
    r("if(!storyVisible(p))return null;\n // Close-ups","if(!storyVisible(p))return null;\n if(wide&&multanCameraSite(p)){const shot=multanFraming(p);if(shot)return shot}\n // Close-ups")
    r("else{if(!(S.sc&&!S.test&&S.tut==null))choose([o.i]);look(o.x,o.y)}}}else{let o=byId.get(+g);","else{if(!(S.sc&&!S.test&&S.tut==null))choose([o.i]);const temple=S.sc?.dahirSafe&&!S.sc.met&&VIPS.includes(o.k)?byId.get(S.sc.fort):null,shot=multanFraming(temple);if(shot){cancelCine();cx=shot.x;cy=shot.y;z=shot.z;clampCam()}else look(o.x,o.y)}}}else{let o=byId.get(+g);")
    return s
if __name__=='__main__':
 p=Path('bharat/index.html');p.write_text(apply_multan_camera_fit(p.read_text()))
