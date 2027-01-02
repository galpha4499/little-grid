"""Responsive portrait touch top bar, preserving actual actions and HUD rail.
Revises the idea from Grok draft #106: accommodate all five resources plus
Automation at narrow phone widths instead of forcing an overfull single row.
"""
MARK = '/* BHARAT_MOBILE_TOPBAR_FIT_V1'
END = '
@media (max-width:480px) and (pointer:fine){
 /* Narrow desktop-pointer toolbars: reduce gap to prevent 9px overflow without wrapping or changing coarse touch targets. */
 #top{gap:2px;padding:3px 3px}
 #top #res button{padding:2px 4px}
}
/* END BHARAT_MOBILE_TOPBAR_FIT_V1 */'

CSS = r'''/* BHARAT_MOBILE_TOPBAR_FIT_V1: all portrait touch controls remain reachable. */
@media (max-width:600px) and (orientation:portrait) and (pointer:coarse){
 :root{--hud-msg-top:62px}
 #top{padding:3px 4px;gap:4px}
 #top #res{min-width:0}
 #top #res button{box-sizing:border-box;min-width:44px;min-height:44px;height:44px;touch-action:manipulation}
 #top #res span{min-width:0;max-width:100%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
 #top #stat button:is(*){box-sizing:border-box;width:44px;min-width:44px;min-height:44px;height:44px;flex:none;touch-action:manipulation}
}
@media (max-width:450px) and (orientation:portrait) and (pointer:coarse){
 /* Stack icon over value within the same existing 44px button, avoiding
    cramped or overlapping numbers. No new menu or hidden resource. */
 #top #res button{flex-direction:column;gap:1px;padding:2px 3px;align-items:center;justify-content:center}
 #top #res button svg{width:14px;height:14px}
 #top #res button span{font-size:13px;line-height:1.12}
}
@media (max-width:410px) and (orientation:portrait) and (pointer:coarse){
 /* Automation adds a third 44px command. Give those controls their own row
    rather than allowing the five resource buttons to overflow. */
 #top:not(.opening-stock):has(#stat .auto){flex-wrap:wrap;justify-content:flex-end;row-gap:4px}
 #top:not(.opening-stock):has(#stat .auto) #res{flex:1 0 100%}
 :root:has(#top:not(.opening-stock) #stat .auto){--hud-msg-top:110px}
}
@media (max-width:340px) and (orientation:portrait) and (pointer:coarse){
 #top:not(.opening-stock){flex-wrap:wrap;justify-content:flex-end;row-gap:4px}
 #top:not(.opening-stock) #res{flex:1 0 100%}
 :root:has(#top:not(.opening-stock)){--hud-msg-top:110px}
}

@media (max-width:480px) and (pointer:fine){
 /* Narrow desktop-pointer toolbars: reduce gap to prevent 9px overflow without wrapping or changing coarse touch targets. */
 #top{gap:2px;padding:3px 3px}
 #top #res button{padding:2px 4px}
}
/* END BHARAT_MOBILE_TOPBAR_FIT_V1 */
'''

def apply_mobile_topbar_fit(s):
    if MARK in s:return s
    # Keep existing Build category layer last: it is independently tested.
    anchor='/* BHARAT_MOBILE_BUILD_TABS_V1'
    assert s.count(anchor)==1,s.count(anchor)
    return s.replace(anchor,CSS+anchor,1)
