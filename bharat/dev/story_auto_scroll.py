"""v64 mobile UX: slowly auto-scroll genuinely long overflowing cinematic prose after a readable pause.
Stops on manual interaction, new card, Continue, or reduced motion. Preserves Grok-authored text.
"""
MARK = '// BHARAT_STORY_AUTO_SCROLL_V1'

def apply_story_auto_scroll(s):
    if MARK in s:
        return s
    # Inject after the putMessage function ends, before the const put=
    old = " q.dataset.h=html;paint(q);q.scrollLeft=l;return true\n}\nconst put=(q,s)=>{if(q.id==='msg')return putMessage(q,s);"
    assert s.count(old) == 1, 'anchor not found uniquely'
    insert = ''' q.dataset.h=html;paint(q);q.scrollLeft=l;
  // BHARAT_STORY_AUTO_SCROLL_V1 — long prose auto-scroll
  if (card && markup) {
    const p = q.querySelector('.story.cinematic-card > p');
    if (p && p.scrollHeight > p.clientHeight + 8) {
      storyAutoScroll(p);
    } else {
      storyAutoScroll(null); // cancel previous
    }
  } else {
    storyAutoScroll(null);
  }
  return true
}
let storyAutoTimer = null, storyAutoRaf = null, storyAutoTarget = null;
function storyAutoScroll(p) {
  if (storyAutoTimer) { clearTimeout(storyAutoTimer); storyAutoTimer = null; }
  if (storyAutoRaf) { cancelAnimationFrame(storyAutoRaf); storyAutoRaf = null; }
  if (storyAutoTarget) {
    storyAutoTarget.removeEventListener('pointerdown', stopStoryAuto);
    storyAutoTarget.removeEventListener('wheel', stopStoryAuto);
    storyAutoTarget.removeEventListener('touchstart', stopStoryAuto);
  }
  storyAutoTarget = null;
  if (!p || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  storyAutoTarget = p;
  const stopStoryAuto = () => storyAutoScroll(null);
  p.addEventListener('pointerdown', stopStoryAuto, {once: true});
  p.addEventListener('wheel', stopStoryAuto, {once: true, passive: true});
  p.addEventListener('touchstart', stopStoryAuto, {once: true, passive: true});
  storyAutoTimer = setTimeout(() => {
    storyAutoTimer = null;
    if (storyAutoTarget !== p) return;
    const max = p.scrollHeight - p.clientHeight;
    if (max <= 0) return;
    const start = p.scrollTop, dist = max - start;
    if (dist <= 4) return;
    const duration = Math.min(8000, Math.max(2500, dist * 12)); // ~12ms per px, capped
    const t0 = performance.now();
    function step(now) {
      if (storyAutoTarget !== p) return;
      const t = Math.min(1, (now - t0) / duration);
      p.scrollTop = start + dist * (1 - Math.pow(1 - t, 3)); // ease-out
      if (t < 1) storyAutoRaf = requestAnimationFrame(step);
      else storyAutoRaf = null;
    }
    storyAutoRaf = requestAnimationFrame(step);
  }, 1600); // readable initial pause
}
const put=(q,s)=>{if(q.id==='msg')return putMessage(q,s);'''
    s = s.replace(old, insert, 1)
    return s
