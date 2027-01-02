"""Discard obsolete render-only pose data while the existing Para is carried."""
def apply_scout_ride_pose_reset(html):
    old=""" for(let u of S.u){if(carriedPara(u)||carriage&&(u===carriage.a||u===carriage.b))continue;if(u.s&&!S.reveal&&(!vis[tcell(u.x,u.y)]||hidden(u,0)))continue;if(onscreen(u.x,u.y,60))list.push([u.k==='heli'?9999+u.y:u.y,1,u])}"""
    new=""" // BHARAT_SCOUT_RIDE_POSE_RESET_V1 — a hidden passenger has no
 // valid ground interpolation or previous walking/recovery pose.
 // Discard only display caches, even when the scout is offscreen.
 for(let u of S.u){if(carriedPara(u)){eased.delete(u);poses.delete(u);continue}if(carriage&&(u===carriage.a||u===carriage.b))continue;if(u.s&&!S.reveal&&(!vis[tcell(u.x,u.y)]||hidden(u,0)))continue;if(onscreen(u.x,u.y,60))list.push([u.k==='heli'?9999+u.y:u.y,1,u])}"""
    assert html.count(old)==1
    return html.replace(old,new)
