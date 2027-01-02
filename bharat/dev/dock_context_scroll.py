"""Keep the contextual command dock's leading action visible after selection changes.

Preserve horizontal reading position for live status redraws in the same context.
Campaign presentation only: no changes to saved state, commands or controls.
"""
from pathlib import Path

def apply_dock_context_scroll(s):
    marker = '// BHARAT_DOCK_CONTEXT_SCROLL_V1'
    if marker in s:
        return s
    anchor = "function ui(force){"
    assert s.count(anchor) == 1
    layer = """// BHARAT_DOCK_CONTEXT_SCROLL_V1 — new context starts at the leading action.
let dockWorld=null,dockContext='';
function putDock(ac,html){
 if(!campaignActive()){dockWorld=null;dockContext='';return put(ac,html)}
 const key=sel.join(',')+'|'+menuPage+'|'+(mode?.m||'')+'|'+(mode?.k||'')+'|'+(boxMode?1:0)+'|'+(menuPage==='build'?buildTab:'');
 const changed=dockWorld!==S||dockContext!==key;
 if(changed){dockWorld=S;dockContext=key;ac.scrollLeft=0}
 const updated=put(ac,html);
 if(changed){ac.scrollLeft=0;if(!updated)more(ac)}
 return updated
}
"""
    s = s.replace(anchor, layer + anchor, 1)
    old = "let ac=$('#acts');put(ac,a);ac.hidden=!a;"
    assert s.count(old) == 1
    return s.replace(old, "let ac=$('#acts');putDock(ac,a);ac.hidden=!a;", 1)

if __name__ == '__main__':
    p = Path('bharat/index.html')
    p.write_text(apply_dock_context_scroll(p.read_text()))
