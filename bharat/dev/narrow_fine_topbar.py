"""Fine-pointer portrait fallback for the compact stocks/automation strip.
Do not change phone/tablet touch targets, landscape or normal desktop layout.
"""
MARK='/* BHARAT_NARROW_FINE_TOPBAR_V1'
END='/* END BHARAT_NARROW_FINE_TOPBAR_V1 */'
CSS=r'''/* BHARAT_NARROW_FINE_TOPBAR_V1 */
@media (max-width:420px) and (orientation:portrait) and (pointer:fine){
 #top{padding:3px 4px;gap:4px}
 #top #res{min-width:0}
 #top #res button{min-width:0;flex-direction:column;gap:1px;padding:1px 2px;align-items:center;justify-content:center;height:36px}
 #top #res button svg{width:14px;height:14px}
 #top #res button span{font-size:12.5px;line-height:1.12;min-width:0;max-width:100%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
 #top #stat button{box-sizing:border-box;width:40px;min-width:40px;flex:none;height:36px}
 #top #stat button.auto{width:46px;min-width:46px}
}
@media (max-width:360px) and (orientation:portrait) and (pointer:fine){
 #top:not(.opening-stock):has(#stat .auto){flex-wrap:wrap;justify-content:flex-end;row-gap:4px}
 #top:not(.opening-stock):has(#stat .auto) #res{flex:1 0 100%}
 :root:has(#top:not(.opening-stock) #stat .auto){--hud-msg-top:98px}
}
@media (max-width:330px) and (orientation:portrait) and (pointer:fine){
 #top:not(.opening-stock){flex-wrap:wrap;justify-content:flex-end;row-gap:4px}
 #top:not(.opening-stock) #res{flex:1 0 100%}
 :root:has(#top:not(.opening-stock)){--hud-msg-top:98px}
}
/* END BHARAT_NARROW_FINE_TOPBAR_V1 */
'''
def apply_narrow_fine_topbar(s):
    if MARK in s:return s
    anchor='/* END BHARAT_MOBILE_TOPBAR_FIT_V1 */'
    assert s.count(anchor)==1
    return s.replace(anchor,anchor+'\n'+CSS,1)
