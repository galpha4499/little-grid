"""Only the existing Para sprite stance selection, based on rendered gait."""
def apply_para_stance_continuity(html):
    old="""  let row=paraArt?paraLocomotionRow(pose,p,now,fast,idle,offset):moving?(fast?20:4)+D((pose.step+offset)*16)%16:D((idle+offset)*4)%4
  if(shot>=0&&shot<.21)row=37+D(shot/.07)
  else if(brace&&(!paraArt||row<4))row=36
  const kneel=sheet.height>=44*70&&row>=36&&!moving&&(p.j===1||p.j===2)"""
    new="""  let row=paraArt?paraLocomotionRow(pose,p,now,fast,idle,offset):moving?(fast?20:4)+D((pose.step+offset)*16)%16:D((idle+offset)*4)%4
  // BHARAT_PARA_STANCE_CONTINUITY_V1: use the approved per-member
  // rendered gait before selecting a decorative lower-body stance.
  // The simulation can stop one tick before the eased sprite does.
  // Avoid a crouching miniature sliding into place; all event timing,
  // bearings, ranks and game state are unchanged.
  const groundedPose=!moving&&(!paraArt||row<4);
  if(shot>=0&&shot<.21)row=37+D(shot/.07)
  else if(brace&&(!paraArt||row<4))row=36
  const kneel=sheet.height>=44*70&&row>=36&&groundedPose&&(p.j===1||p.j===2)"""
    assert html.count(old)==1
    return html.replace(old,new)
