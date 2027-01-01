const fs=require('fs'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8'),engine=h.split('<script id=engine>')[1].split('</script>')[0];
let layer=h.slice(h.indexOf('// BHARAT_GROK_MATURE_DIALOGUE_V1'),h.indexOf('function storyLine(d,safe,tag){'));
assert(layer.startsWith('// BHARAT_GROK_MATURE_DIALOGUE_V1')&&layer.includes('window.MATURE_LINES=MATURE_LINES'));
const cues=[
 'You have saved our homes and our families. Our hands and our harvest are yours to rely on. We will work alongside your engineers.',
 'Hajjaj awaits word of our conquest. Bring me Dahir’s daughters. The Caliph shall receive them as captives.',
 'Surya Devi: “Our carriage is ready. Please lead us to our father.”',
 'Umayyad troops are closing in on the carriage. Keep it moving!',
 'The gate closed behind us, but the road ahead is open. We have saved Sindh. Bharatvarsh awaits.'
];
for(const cue of cues)assert(engine.includes(cue),'Missing canonical event cue: '+cue);
new Function('window','cues',engine+layer+`
const ck=(v,m)=>{if(!v)throw Error(m)};
newGame(0,1,0,1);while(openingLocked())dismissStory();
ck(window.MATURE_LINES===MATURE_LINES&&Object.keys(MATURE_LINES).length===5,'Disconnected window assignment');
let rally='Jai Bhawani! We will fight for our motherland!',before=pack();
ck(cues.every(t=>matureStoryLine(t)===t),'Default not off');
window.MATURE=true;
ck(cues.every(t=>matureStoryLine(t)!==t),'Enabled variants missing');
ck(matureStoryLine(rally)===rally&&matureStoryLine('Switch on the translator.')==='Switch on the translator.','Unrelated/owner-approved dialogue altered');
ck(pack()===before,'Display projection mutated saved data');
window.MATURE=false;ck(cues.every(t=>matureStoryLine(t)===t),'Off did not restore pending dialogue');
window.MATURE=true;testGame(1);ck(cues.every(t=>matureStoryLine(t)===t),'Optional treatment leaked into testing ground');
console.log('Mature dialogue: canonical event cues, fixed window assignment, off/on/off, untouched rally, immutable saves, campaign only PASS');
`)({},cues);
assert(h.includes(":matureStoryLine(d.text);return '<'+tag+")&&h.includes("+matureStoryLine(q.txt)+'</button>').join('')"),'Projection hooks absent');
assert(h.includes("storyLine(d,safe,'span')")&&h.includes("storyLine(d,safe,'p')"),'Recap or card bypass');
for(const m of h.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g))new Function(m[1]);
console.log('Story card + recap + contact news render wiring and script parse PASS');
