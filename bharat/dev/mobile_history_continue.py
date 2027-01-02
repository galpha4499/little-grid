"""Ensure the historical opening Continue is full-width on narrow portrait phones for easier reach."""
MARK = '/* BHARAT_MOBILE_HISTORY_CONTINUE_V1'
END = '/* END BHARAT_MOBILE_HISTORY_CONTINUE_V1 */'

CSS = r'''/* BHARAT_MOBILE_HISTORY_CONTINUE_V1: full-width Continue on narrow phones. */
@media (max-width:400px) and (orientation:portrait) and (pointer:coarse){
 #dlg[data-k=history-opening] .btn.big.go{width:100%;min-height:48px;font-size:16px}
}
/* END BHARAT_MOBILE_HISTORY_CONTINUE_V1 */
'''

def apply_mobile_history_continue(s):
    if MARK in s: return s
    # Insert after other mobile CSS anchors if present, else near end of style.
    anchor = '/* END BHARAT_MOBILE_TOPBAR_FIT_V1 */'
    if anchor in s:
        return s.replace(anchor, anchor + '\n' + CSS, 1)
    # Fallback
    return s.replace('</style>', CSS + '</style>', 1)
