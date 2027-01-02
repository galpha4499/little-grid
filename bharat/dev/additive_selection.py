"""v50: make the existing Select more command actually add army units."""
MARK='// BHARAT_ADDITIVE_SELECTION_V1'

def apply_additive_selection(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:180],s.count(a))
        s=s.replace(a,b,1)
    rep("function choose(ids,keep){fold(false);sel=ids;if(!keep)mode=null;boxMode=false;menuPage='';ui(true)}",
        """function choose(ids,keep){fold(false);sel=ids;if(!keep)mode=null;boxMode=false;menuPage='';ui(true)}
// BHARAT_ADDITIVE_SELECTION_V1 — no queued orders or saved fields; explicit UI mode only.
const selectableArmy=u=>u?.s===0&&u.hp>0&&!u.q&&!civ(u.k)&&!royalUnit(u);
function beginAddSelection(){
 const existing=units().filter(selectableArmy);
 if(!existing.length)return toast('Select an army unit first');
 sel=existing.map(u=>u.i);mode=null;menuPage='';boxMode=true;drag=null;lastTap={t:0,x:0,y:0};fold(false);ui(true)
}
function cancelAddSelection(){
 boxMode=false;drag=null;lastTap={t:0,x:0,y:0};fold(false);ui(true)
}
function finishAddSelection(L){
 const old=units().filter(selectableArmy),extra=L.filter(u=>selectableArmy(u)&&!sel.includes(u.i));
 if(!extra.length){toast('No additional army units there');return ui(true)}
 choose([...old,...extra].map(u=>u.i));toast(extra.length+' added · '+sel.length+' selected')
}""")
    rep("function tap(sx,sy,dbl,right){\n if(openingLocked())return", "function tap(sx,sy,dbl,right){\n if(openingLocked())return\n if(boxMode)return")
    rep("if(boxMode)drag.box=true;else if(!drag.mouse&&!mode)",
        "if(boxMode)drag.box=!drag.mouse||drag.btn===0;else if(!drag.mouse&&!mode)")
    rep("if(drag.moved&&!drag.box){if(!mode)fold(true);",
        "if(drag.moved&&!drag.box){if(!mode&&!boxMode)fold(true);")
    rep("choose(L.map(u=>u.i));if(!L.length)toast('No units there');return}",
        "if(boxMode)return finishAddSelection(L);choose(L.map(u=>u.i));if(!L.length)toast('No units there');return}")
    rep("if(d.moved||d.box)return;let now=performance.now()",
        "if(d.moved||d.box||boxMode)return;let now=performance.now()")
    rep("else if(k==='Escape'){choose([])}",
        "else if(k==='Escape'){if(boxMode)cancelAddSelection();else choose([])}")
    rep("let o=one(),L=units(),h='',a=''\n if(mode?.m==='build'&&mode.k==='wall')",
        """let o=one(),L=units(),h='',a=''
 if(boxMode){let count=L.filter(selectableArmy).length;h=headline('troops',count?'Add to '+count+' selected':'Select army units','Drag across additional army units.',null,'<button data-a=boxcancel aria-label="Cancel adding to selection">Cancel</button>');a=''}
 else if(mode?.m==='build'&&mode.k==='wall')""")
    rep("+btn('box','Select more','troops')}", "+(L.some(selectableArmy)?btn('box','Select more','troops'):'')}")
    rep("else if(v==='box'){choose([]);boxMode=true;if(boxMode)toast('Drag across units to select them');ui(true)}",
        "else if(v==='box')beginAddSelection();else if(v==='boxcancel'){if(boxMode)cancelAddSelection()}")
    # Escape/cancel visible even with a folded action panel, no additional rows.
    css='''/* BHARAT_ADDITIVE_SELECTION_V1 */
#head>button[data-a=boxcancel]{flex:none;min-height:44px;min-width:44px;height:44px;white-space:nowrap}
'''
    assert s.count('</style></head>')==1
    return s.replace('</style></head>',css+'</style></head>',1)
