// Basic presence and reduced-motion safety for story auto-scroll (mobile UX).
const fs = require('fs');
const html = fs.readFileSync('bharat/index.html', 'utf8');
if (!html.includes('// BHARAT_STORY_AUTO_SCROLL_V1')) throw new Error('marker missing');
if (!html.includes('function storyAutoScroll(p)')) throw new Error('function missing');
if (!html.includes('prefers-reduced-motion: reduce')) throw new Error('reduced-motion guard missing');
if (!html.includes('setTimeout(() => {')) throw new Error('pause timer missing');
console.log('story auto-scroll source markers and reduced-motion guard present');
