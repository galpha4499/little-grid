"""Optional render-only arithmetic simplification for the Para turn thresholds."""
def apply_para_turn_cost(html):
    marker = 'function paraAngleDistance(angle)'
    if marker in html:
        return html
    start = html.index('function paraTravelFacing(')
    end = html.index('function paraFacing(', start)
    body = html[start:end]
    for name in ('delta', 'd'):
        original = f'Math.abs(Math.atan2(Math.sin({name}),Math.cos({name})))'
        if body.count(original) != 1:
            raise ValueError('Unexpected Para threshold')
        body = body.replace(original, f'paraAngleDistance({name})')
    helper = """function paraAngleDistance(angle){
  // Distance only. Signed steering and its half-turn tie still use faceStep.
  const wrapped=Math.abs(angle%TAU);
  return Math.min(wrapped,TAU-wrapped)
 }
 """
    return html[:start]+helper+body+html[end:]
