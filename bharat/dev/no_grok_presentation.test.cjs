const fs=require('node:fs'),assert=require('node:assert/strict');
const h=fs.readFileSync('bharat/index.html','utf8'),patch=fs.readFileSync('bharat/dev/patch.py','utf8'),sw=fs.readFileSync('bharat/sw.js','utf8');
for(const token of ['BHARAT_MATURE_PREFERENCE_V1','BHARAT_MATURE_VISUAL_ADAPTER_V1','BHARAT_GROK_MATURE_DIALOGUE_V1','window.MATURE','MATURE_LINES','matureStoryLine(','drawMatureAftermath(','setMature(','Mature presentation (blood'])
  assert(!h.includes(token),'Excluded optional presentation still active: '+token);
for(const token of ['mature_preference.py','mature_visual_adapter.py','grok_mature_dialogue.py'])assert(!patch.includes(token),'Regeneration reinstates excluded layer');
assert(!/grok|mature/i.test(sw),'Excluded asset remains in service-worker cache list');
assert(h.includes("HOME_='akhandBharat711',KEY=HOME_+'.world.v1'")&&h.includes("HOME_+'.arrival.complete'"),'World/arrival save key changed');
assert(h.includes(":d.text;return '<'+tag+")&&h.includes("+q.txt+'</button>').join('')"),'Canonical story/news projection missing');
assert(h.includes('BHARAT_MULTITAB_SAVE_GUARD_V1'),'Unrelated cross-tab fix removed');
for(const m of h.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g))new Function(m[1]);
console.log('Excluded optional mature preference, dialogue, effects, regeneration and cache hooks absent; canonical story, saves and multitab guard preserved; JS parses.');
