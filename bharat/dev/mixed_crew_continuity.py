"""Keep the approved expedition/local mixed crew appearance through a resource job."""
def apply_mixed_crew_continuity(html):
    before="""  const engineerMove=engineerArt?engineerGait(u,a,b,now,k):null
  // The three workers"""
    after="""  const engineerMove=engineerArt?engineerGait(u,a,b,now,k):null
  // BHARAT_MIXED_CREW_CONTINUITY_V1. The approved local assistants
  // accompany the expedition engineer on the existing resource assignment.
  // Draw them walking en route and working only on actual rendered arrival,
  // rather than changing two uniforms whenever the transient dig bit flips.
  const assignedSite=engineerArt&&u.o?.a==='work'?byId.get(u.o.id):null;
  const localAssist=assignedSite&&assignedSite.s===u.s&&assignedSite.done>=1&&assignedSite.hp>0&&['mine','farm','camp','coal'].includes(assignedSite.k)&&PAST.village1?.i&&PAST.village2?.i;
  // The three workers"""
    assert html.count(before)==1
    html=html.replace(before,after)
    before="""   if(n>0&&S.sc&&!S.test&&!u.s&&site&&u.o?.a==='work'&&['mine','farm','camp','coal'].includes(site.k)&&PAST.village1?.i&&PAST.village2?.i){
    let key=(u.i+n)%2?'village1':'village2';if(!moving&&u.at&&site.done>=1&&site.hp>0)drawPeriodWorker(x,u,key,a+ox,b+oy,facing,now,n,site.k);else pastFrame(x,key,0,'idle',D(idle*2+n)%2,facing,a+ox,b+oy);continue
   }"""
    after="""   if(n>0&&localAssist){
    const key=(u.i+n)%2?'village1':'village2',ax=a+ox,ay=b+oy;
    if(engineerMove.moving){
     pastFrame(x,key,0,'walk',D((engineerMove.phase+n*.173)%1*8),facing,ax,ay);
    }else if(site&&u.at&&site.done>=1&&site.hp>0)drawPeriodWorker(x,u,key,ax,ay,facing,now,n,site.k);
    else drawPeriodIdle(x,u,key,ax,ay,facing,now,n);
    continue
   }"""
    assert html.count(before)==1
    return html.replace(before,after)
