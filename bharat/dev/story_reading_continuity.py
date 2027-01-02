"""v49 cinematic reading continuity: retain the active card during HUD updates."""
MARK='// BHARAT_STORY_READING_CONTINUITY_V1'

def apply_story_reading_continuity(s):
    if MARK in s:return s
    old="""const put=(q,s)=>{if(q.dataset.h!==s){let l=q.scrollLeft;q.innerHTML=s;q.dataset.h=s;paint(q);q.scrollLeft=l;if(q.id==='acts')requestAnimationFrame(()=>more(q));return true}}"""
    assert s.count(old)==1
    s=s.replace(old,'''// BHARAT_STORY_READING_CONTINUITY_V1
let readingWorld=null,readingCard=null,readingMarkup='';
function putMessage(q,html){
 // Preserve the real story element (including prose scroll and focused Continue)
 // while the objective/progress changes. S/dialogue remains the source of truth.
 const markup=html.includes('class="story cinematic-card')?storyHtml():'';
 const at=markup?html.indexOf(markup):-1,card=at>=0?S.dialogue?.[0]:null;
 const same=!!card&&readingWorld===S&&readingCard===card&&readingMarkup===markup;
 if(q.dataset.h===html&&(same||!card&&!readingCard))return;
 let l=q.scrollLeft,old=same?q.querySelector?.('.story'):null;
 if(old&&old.parentNode===q&&old.insertAdjacentHTML){
  // Keep the active card connected, replacing only the messages on either side.
  while(old.previousSibling)old.previousSibling.remove();
  while(old.nextSibling)old.nextSibling.remove();
  const before=html.slice(0,at),after=html.slice(at+markup.length);
  if(before)old.insertAdjacentHTML('beforebegin',before);
  if(after)old.insertAdjacentHTML('afterend',after);
 }else q.innerHTML=html;
 readingWorld=card?S:null;readingCard=card;readingMarkup=card?markup:'';
 q.dataset.h=html;paint(q);q.scrollLeft=l;return true
}
const put=(q,s)=>{if(q.id==='msg')return putMessage(q,s);if(q.dataset.h!==s){let l=q.scrollLeft;q.innerHTML=s;q.dataset.h=s;paint(q);q.scrollLeft=l;if(q.id==='acts')requestAnimationFrame(()=>more(q));return true}}''',1)
    css="""/* BHARAT_STORY_READING_CONTINUITY_V1: preserve the rail, give prose clear type. */
#msg .cinematic-card>p:not(.ancient-sindhi){font-weight:500}
@media(orientation:portrait) and (min-width:375px){
 #msg>.cinematic-card{width:min(280px,100%);max-width:min(280px,100%)}
 #msg .cinematic-card>p:not(.ancient-sindhi){font-size:14px;line-height:1.4;max-height:min(156px,24vh)}
}
"""
    assert s.count('</style></head>')==1
    return s.replace('</style></head>',css+'</style></head>',1)
