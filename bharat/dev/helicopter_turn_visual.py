"""Draw-only helicopter curve accent, using the existing separated image layers."""
def apply_helicopter_turn_visual(html):
    before="""function drawCampaignHeliAirframe(u,a,b,lift,bearing){
 const p=helicopterPlanes(u.s,bearing),v=VSIZE.heli;
 if(!p)return false;
 heliLayer(x,p.shadow,a,b,v);heliLayer(x,p.body,a,b-lift,v);return true
}"""
    after="""// BHARAT_HELICOPTER_TURN_VISUAL_V1: screen-space character animation.
// The approved atlas has separate airframe and ground shadow layers.
// During visible travel and a curved pose, apply the same restrained
// screen-space tilt to the airframe and rotor around their original hub.
// This is entirely visual: no flight, movement or game mechanics change.
const heliTurnCache=new WeakMap();
function helicopterTurnPose(u,a,b,yaw,now){
 let p=heliTurnCache.get(u);
 if(!p||now<p.t||now-p.t>.4){p={a,b,yaw,t:now,lean:0};heliTurnCache.set(u,p);return p}
 const dt=now-p.t;if(dt<=0)return p;
 const d=Math.hypot(a-p.a,(b-p.b)/.574),angle=Math.atan2(Math.sin(yaw-p.yaw),Math.cos(yaw-p.yaw));
 p.a=a;p.b=b;p.yaw=yaw;p.t=now;
 if(d>40||d>dt*140+5){p.lean=0;return p}
 const target=d>.018?clamp(angle/dt*.085,-.105,.105):0;
 p.lean+=(target-p.lean)*(1-Math.exp(-dt*12));
 if(Math.abs(p.lean)<.001)p.lean=0;
 return p
}
function heliScreenTilt(g,a,b,v,lean){
 if(!lean)return;
 const hub=b-16.54*v;g.translate(a,hub);g.rotate(lean);g.translate(-a,-hub);
}
function drawCampaignHeliAirframe(u,a,b,lift,bearing){
 const p=helicopterPlanes(u.s,bearing),v=VSIZE.heli;
 if(!p){heliTurnCache.delete(u);return false}
 const pose=helicopterTurnPose(u,a,b,headings.get(u)?.yaw??bearing*TAU/16,t);
 heliLayer(x,p.shadow,a,b,v);
 if(pose.lean){x.save();heliScreenTilt(x,a,b-lift,v,pose.lean);heliLayer(x,p.body,a,b-lift,v);x.restore()}
 else heliLayer(x,p.body,a,b-lift,v);
 return true
}"""
    assert html.count(before)==1
    html=html.replace(before,after)
    # Preserve old regression's exact campaign art hook, and keep fallback unchanged.
    before=""" let lift=u.k==='heli'?Math.sin(t*2+u.i)*1.2:0
 if(old"""
    after=""" let lift=u.k==='heli'?Math.sin(t*2+u.i)*1.2:0,campaignAirframe=false;
 if(old"""
    assert html.count(before)==1
    html=html.replace(before,after)
    before=""" else if(k==='heli'&&campaignHeliArt()&&drawCampaignHeliAirframe(u,a,b,lift,bearing)){}"""
    after=""" else if(k==='heli'&&campaignHeliArt()&&drawCampaignHeliAirframe(u,a,b,lift,bearing)){campaignAirframe=true}"""
    assert html.count(before)==1
    html=html.replace(before,after)
    before=""" if(u.k==='heli'){const v=VSIZE.heli;x.save();x.translate(a,b-lift);x.scale(v,v);rotor(0,0,bearing*TAU/16,u.i);x.restore()}"""
    after=""" if(u.k==='heli'){const v=VSIZE.heli;x.save();if(campaignAirframe)heliScreenTilt(x,a,b-lift,v,heliTurnCache.get(u)?.lean||0);x.translate(a,b-lift);x.scale(v,v);rotor(0,0,bearing*TAU/16,u.i);x.restore()}"""
    assert html.count(before)==1
    html=html.replace(before,after)
    # Drop any previously tracked visual lean while using the existing cinematic rope path.
    before="""function drawRopeHeli(u,f){
 let F=u.rope"""
    after="""function drawRopeHeli(u,f){
 if(campaignHeliArt())heliTurnCache.delete(u);
 let F=u.rope"""
    assert html.count(before)==1
    return html.replace(before,after)
