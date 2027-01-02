def apply_selection_pulse(html):
    # Add a subtle pulse to selection rings for better mobile feedback
    old = "if(sel.includes(u.i))halo(e.x,e.y+1,10*k,'#ff8a74',1.6)"
    new = "if(sel.includes(u.i)){let p=1+.08*Math.sin(t*6);halo(e.x,e.y+1,10*k*p,'#ff8a74',1.6)}"
    if old not in html:
        raise SystemExit('selection pulse anchor not found')
    return html.replace(old, new, 1)
