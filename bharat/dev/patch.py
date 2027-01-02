import re,shutil,sys
p='bharat/index.html'
s=open('earth-lite/index.html').read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f'{c} matches, want {n}: {a[:90]}')
    s=s.replace(a,b)
eng=open('bharat/dev/engine.js').read();drw=open('bharat/dev/draw.js').read()
# engine
r("const mult=(a,b,d)=>",eng+"const mult=(a,b,d)=>")
r("const names=['United States','China']","const names=['The Expedition','The Umayyad army']")
r("civ=k=>['citizen','van','merchant'].includes(k)","civ=k=>['citizen','van','merchant','surya','parimal'].includes(k)")
r("[['Washington','New York','Chicago','Houston','Denver','Atlanta','Seattle','Boston'],['Beijing','Shanghai','Shenzhen','Wuhan','Chengdu','Harbin','Guangzhou','Nanjing']","[SCEN.town,[SCEN.camp]")
r("if(k==='city'&&s===2)b.h=undefined","if(k==='city'&&s)b.h=undefined")
r("if(c.k==='city'&&c.s<2&&c.done>=1){growCity(c)" if "if(c.k==='city'&&c.s<2&&c.done>=1){growCity(c)" in s else "for(let c of S.b)if(c.k==='city'&&c.s<2&&c.done>=1){growCity(c)","for(let c of S.b)if(c.k==='city'&&c.s<1&&c.done>=1){growCity(c)" if "for(let c of S.b)if(c.k==='city'&&c.s<2&&c.done>=1){growCity(c)" not in s else "if(c.k==='city'&&c.s<1&&c.done>=1){growCity(c)")
# speed: a squad sprints, slows while firing, and never waits for the slowest
r("return u.pace?min(v,u.pace):v}","if(u.k==='para')return v*(u.show>2.3?.68:1);return u.pace?min(v,u.pace):v}")
r("give(u,{a:'go',x:a,y:b,gx,gy,atk:mode==='attack'&&!civ(u.k),pace:slow})","if(u.k==='para')[a,b]=cover(a,b);give(u,{a:'go',x:a,y:b,gx,gy,atk:mode==='attack'&&!civ(u.k),pace:slow})")
r("let row={armour:0,","let row={eleph:0,foot:0,horse:0,bow:2,siege:3,vip:3,armour:0,")
r("if(war&&(!o||o.atk)){","if(u.panic>0)return stampede(u,dt)\n if(u.stun>0){u.stun-=dt;return}\n if(war&&(!o||o.atk&&u.k!=='para')){")
r("const room=u=>","const room=u=>cls(u.k)==='eleph'?34:cls(u.k)==='siege'?34:cls(u.k)==='horse'?28:cls(u.k)==='foot'||cls(u.k)==='bow'?20:")
# damage
r("g.k==='general'&&g.s===t.s&&g!==t&&gap(g,t)<130))v*=.75","(g.k==='general'||g.k==='qasim')&&g.s===t.s&&g!==t&&gap(g,t)<130))v*=.75\n  if(t.s===1&&S.sc?.down)v*=1.25")
r("if((cls(t.k)==='inf'||cls(t.k)==='at')&&t.still>4&&!t.boat)v*=.6","if((cls(t.k)==='inf'||cls(t.k)==='at')&&(t.still>4||t.k==='para'&&t.still>.6&&covered(t.x,t.y))&&!t.boat)v*=.6")
r("  t.hp-=v;t.hit=S.t;if(t.s===0&&!(S.alarm>S.t)){","  t.hp-=v;t.hit=S.t;if(t.k==='eleph'&&!t.pdone&&t.hp>0&&t.hp<maxHp(t.s,t.k)*SCEN.panic.below){t.pdone=1;t.panic=SCEN.panic.time;t.pa=from?Math.atan2(t.x-from.x,-(t.y-from.y)):Math.random()*TAU;if(!t.s)say(0,LINES.panic,t.x,t.y,'war')}\n  if(t.s===0&&!(S.alarm>S.t)){")
r("area=k==='mlrs'?34:k==='mech'?26:0","area=k==='mlrs'?34:k==='mech'?26:k==='tank'||k==='heavy'?20:k==='gun'?26:k==='usiege'?18:0")
r("*mult(k,t.q?'bld':targetClass(t))\n","*mult(k,t.q?'bld':targetClass(t))*(SINDH.includes(k)&&S.u.some(g=>g.k==='dahir'&&g.s===u.s&&gap(g,u)<150)?1.3:1)\n if(k==='usiege'&&!t.q&&cls(t.k)==='armour'&&Math.random()<.08){t.stun=5;if(!t.s)say(0,'A lucky stone has stopped your tank for a moment',t.x,t.y,'war')}\n")
r(" fx.push({k:cls(k)==='arty'?'shell':"," if(['foot','horse'].includes(cls(k)))return\n fx.push({k:cls(k)==='arty'||cls(k)==='siege'?'shell':cls(k)==='bow'||cls(k)==='eleph'?'arrow':")
r("l:cls(k)==='arty'?.8:.36,m:cls(k)==='arty'?.8:.36})\n}","l:cls(k)==='arty'||cls(k)==='siege'?.8:.36,m:cls(k)==='arty'||cls(k)==='siege'?.8:.36})\n}")
r("*(cls(best.v.k)==='armour'?.65:1),b,b.s)","*(cls(best.v.k)==='armour'?b.s?.02:.65:b.s&&flies(best.v.k)?0:1),b,b.s)")
r("fx.push({k:'shot',a:b.x,b:b.y-26","fx.push({k:b.s||b.old?'arrow':'shot',a:b.x,b:b.y-26")
r("(cls(u.k)==='inf'||cls(u.k)==='at'||zed(u.k))&&gap(u,b)<78)","(['inf','at','foot','horse'].includes(cls(u.k))||zed(u.k))&&gap(u,b)<78)")
# hand to hand: bodies keep units apart, so reach counts from the edge of the other one
r("let d=gap(u,t)-radius(t),r=reach(u);if(naval","let d=gap(u,t)-radius(t),r=reach(u)+(U[u.k][7]<30&&ANCIENT.has(u.k)&&!t.q?(room(u)+room(t))/2-9:0);if(naval")
# turns
r("for(let s of [0,1])if(S.demo||s&&!S.calm&&S.tut==null)brain(s)","if(S.demo)brain(0);if(!S.calm)host();story()")
r("win(s,'conquest')","s&&win(s,'conquest')")
r("let m=B.city[2]*(1+","if(c.s)continue;let m=B.city[2]*(1+")
r("u.cd=U[u.k][6]*(arty?.72:1);shoot(u,t)","u.cd=U[u.k][6]*(arty?.72:1)*(thirsty(u)?2.5:1);shoot(u,t)")
r("if(u.boat)v=26;if(N(u.s).march","if(u.boat)v=26;if(thirsty(u))v*=.3;if(N(u.s).march")
# start
r("for(let s of [0,1]){\n  let f=y=>s?H-y:y,c=erect(s,'city',470,f(1330),1);c.cap0=s+1;territory()","for(let s of [0,1]){\n  let f=y=>s?H-y:y,c=erect(s,'city',470,f(1330),1);c.cap0=s+1;territory();if(s)continue")
r("spawn(s,LITE?'troops':'scout',520,f(1290));spawn(s,'troops',430,f(1285));spawn(s,'troops',462,f(1280))","")
r("for(let c of S.b)if(c.k==='city')for(let i=0;i<4;i++)growCity(c,1);survey();fog()","for(let c of S.b)if(c.k==='city'&&!c.s)for(let i=0;i<4;i++)growCity(c,1);survey();territory();budget=60;setScene();rewire();budget=60;wireUp(99);rehash();territory();fog()")
r("S.zed={on:0,n:0,start:ZED.start[diff]","S.zed={on:0,n:ZED.rounds,start:1e9")
r("&&!['transport','merchant','van'].includes(k)),i=0,j=0","&&!['transport','merchant','van'].includes(k)&&!(ANCIENT.has(k)&&U[k][1]==='none')),i=0,j=0")
r("if(!S.b.length&&0)","",0)
# page
r("HOME_='singularityEarthLite'","HOME_='akhandBharat711'")
r("const TOWNX=",drw+"const TOWNX=")
r(" if(zed(u.k))return drawDead(u,f)\n"," if(zed(u.k))return drawDead(u,f)\n const old=ANCIENT.has(u.k)\n")
r("u.k==='atgm'||u.k==='sf'){let e=ease_","u.k==='atgm'||u.k==='sf'||u.k==='para'){let e=ease_")
r("const human=k==='citizen'||k==='troops'||k==='sf',yaw=human","const human=k==='citizen'||k==='troops'||k==='sf'||k==='para',yaw=human||old")
r("&&u.k!=='mech'&&at(a,b)!==1)for(let j=0;j<2;j++)","&&u.k!=='mech'&&(!old||cls(u.k)==='horse'||u.panic>0)&&at(a,b)!==1)for(let j=0;j<2;j++)")
r(" if(k==='mech')drawMech(x,a,b,yaw,u.s,"," if(old&&!u.boat)drawAncient(u,a,b,f)\n else if(k==='mech')drawMech(x,a,b,yaw,u.s,")
r("u.k==='heli'?34:k==='troops'?28:","u.k==='heli'?34:cls(u.k)==='eleph'?u.k==='dahir'?58:46:cls(u.k)==='siege'?38:k==='troops'||k==='para'||old?28:")
r("&&!civ(u.k)&&cls(u.k)!=='inf')smoke(","&&!civ(u.k)&&cls(u.k)!=='inf'&&!old)smoke(")
r(" if(k==='sf')k='troops'\n"," if(k==='sf'||k==='para')k='troops'\n if(ANCIENT.has(k)){let big=cls(k)==='eleph'?.52:cls(k)==='siege'?.66:cls(k)==='vip'||k==='qasim'?1.2:.8;g.save();g.translate(a,b+10);g.scale(big,big);figure(g,k,s,0,0,1);g.restore();return}\n")
r("else if(MOTOR.includes(k)||k==='troops'||k==='sf'||k==='citizen')","else if(MOTOR.includes(k)||k==='troops'||k==='sf'||k==='para'||ANCIENT.has(k)||k==='citizen')")
r("if((g.k==='troops'||g.k==='sf')&&ART","if(ANCIENT.has(g.k)){drawFallenAncient(g);continue}\n  if((g.k==='troops'||g.k==='sf'||g.k==='para')&&ART")
r(" let f=.8+.08*level(b),era=age(N(b.s)),lay=b.lay||0;townGround("," if(b.s===1)return drawCamp(b)\n let f=.8+.08*level(b),era=age(N(b.s)),lay=b.lay||0;townGround(")
r(" if(f.k==='gunfire'){mote("," if(f.k==='arrow')return\n if(f.k==='gunfire'){mote(")
r(" if(f.k==='gunfire'){x.globalComp"," if(f.k==='arrow'){for(let j=0;j<5;j++){let e=q*1.15-j*.05;if(e<0||e>1)continue;let o=(j-2)*3,h=Math.sin(e*Math.PI)*16,X=f.a+(f.c-f.a)*e+o,Y=f.b+(f.d-f.b)*e-3-h,e2=min(1,e+.05),h2=Math.sin(e2*Math.PI)*16;stroke([[X,Y],[f.a+(f.c-f.a)*e2+o,f.b+(f.d-f.b)*e2-3-h2]],'#3b2a18',.9)}return}\n if(f.k==='gunfire'){x.globalComp")
# words
r("<p>Build a nation and reach the Singularity before '+nameOf(1)+'.</p>'","'+(on?'<p>'+SCEN.name+'. Demo</p>':'<p><b>'+SCEN.name+'. Demo</b></p>'+LINES.open.split('\\n\\n').map(q=>'<p>'+q+'</p>').join(''))")
s=s.replace("page('The Singularity: Earth',NOTE_+''+(on","page('Akhand Bharat',NOTE_+(on")
r("<h3>Your nation</h3>","<h3>Your people</h3>")
r("""<button class="btn big" data-a=teach>Tutorial</button>""","")
r("'Nation name')+'<div","'Name')+'<div")
r("let learnt=false,lesson_={i:-1};try{learnt=!!localStorage.getItem(TKEY)}catch{}","let learnt=true,lesson_={i:-1}")
r(" if(S.test||!home_)return ''\n"," if(S.test||!home_)return ''\n let G=goal(),T_=G&&G.at();if(T_&&(!S.sc.safe||S.sec%40<14))return [G.t,'see:'+T_.i]\n")
r("conquest:'Every city has fallen.'","conquest:'Your last town has fallen. Sindh is lost, as it was the first time.',sindh:'The Umayyad camp is broken, Raja Dahir lives, and his daughters are home. Sindh did not fall.',dahir:'Raja Dahir has fallen, and Sindh falls with him.'")
r("['The plague','Some minutes in, a hive rises","['Old weapons and new','Rifles go through mail and shields, and your squad outranges every bow. Arrows do nothing to a tank, but a crowd of spearmen can overrun one left alone, and a catapult stone may stop it for a moment. Tanks and helicopters burn oil whenever they move or fire, so drill a well early. Their strength is numbers, and horsemen who catch soldiers in the open. Special forces fire on the run and settle behind the nearest cover by themselves. A badly hurt elephant panics and tramples both sides.'],\n['Dahir and his daughters','Keep Raja Dahir alive: if he falls, Sindh is lost. His men strike harder near him. Send special forces to the old fort and Surya Devi and Parimal Devi will follow them. Once they are home, spearmen come in to join them.'],\n['The plague','Not in this scenario. In the main game, some minutes in, a hive rises")
r("'Take every enemy city, or reach the Singularity and hold it for two minutes.'","'Bring Dahir’s daughters home, then break the Umayyad camp: bring its defences down and stand soldiers beside it. You lose if Raja Dahir falls, or your last town.'")
s=re.sub(r'<title>.*?</title>','<title>Akhand Bharat</title>',s,count=1)
open(p,'w').write(s)
d='bharat/'
m=open(d+'manifest.json').read().replace('The Singularity: Earth','Akhand Bharat').replace('"short_name":"Earth"','"short_name":"Bharat"');open(d+'manifest.json','w').write(m)
w=open('earth-lite/sw.js').read();w=re.sub(r"prefix='singularity-lite-',version=prefix\+'\d+'","prefix='akhand-bharat-',version=prefix+'1'",w);open(d+'sw.js','w').write(w)
print(len(s))

# Apply scenario-only creative palette and roster restoration.
exec(compile(open('bharat/dev/theme.py').read(),'bharat/dev/theme.py','exec'))

# Apply the expedition HQ and period settlements.
exec(compile(open('bharat/dev/settlements.py').read(),'bharat/dev/settlements.py','exec'))

# Apply demo UI, roster naming and test-ground display polish.
exec(compile(open('bharat/dev/demo_polish.py').read(),'bharat/dev/demo_polish.py','exec'))

# Preserve campaign-only victory, rescue loss, and tutorial deadlines.
exec(compile(open('bharat/dev/campaign_guard.py').read(),'bharat/dev/campaign_guard.py','exec'))

# Draw the elephant and spearmen from their sheets. Must run last, it sets the cache version.
exec(compile(open('bharat/dev/past_units.py').read(),'bharat/dev/past_units.py','exec'))
# Fold in the menu label fix and additional UI/offline polish after the sprite layer.
exec(compile(open('bharat/dev/handover_polish.py').read(),'bharat/dev/handover_polish.py','exec'))
# Campaign mission remains visible and protected; underwater centre stays in Earth Lite only.
exec(compile(open('bharat/dev/mission_handover.py').read(),'bharat/dev/mission_handover.py','exec'))
# Two-map campaign opening, compact river village and explicit progression.
exec(compile(open('bharat/dev/arrival.py').read(),'bharat/dev/arrival.py','exec'))
# Traditional workers, expedition research and direct metal fortifications.
exec(compile(open('bharat/dev/expedition_economy.py').read(),'bharat/dev/expedition_economy.py','exec'))
# Draw the historical civilian worker atlases.
exec(compile(open('bharat/dev/villager_render.py').read(),'bharat/dev/villager_render.py','exec'))
# Map 2 protection and rescue, with short in-game dialogue.
exec(compile(open('bharat/dev/royal_encounter.py').read(),'bharat/dev/royal_encounter.py','exec'))
# Elite game units and engineer release after first village.
exec(compile(open('bharat/dev/elite_expedition.py').read(),'bharat/dev/elite_expedition.py','exec'))
# Period village industries and wooden bridge styling using existing assets.
exec(compile(open('bharat/dev/period_villages.py').read(),'bharat/dev/period_villages.py','exec'))
# Completed generic Umayyad unit atlases, shared commander sheet.
exec(compile(open('bharat/dev/umayyad_render.py').read(),'bharat/dev/umayyad_render.py','exec'))
# Meghnadh Squad: distinct lead helmet, unchanged sprite scale and stats.
exec(compile(open('bharat/dev/leaders.py').read(),'bharat/dev/leaders.py','exec'))
# Owner's post-test historical/faith-menu refinements.
exec(compile(open('bharat/dev/owner_polish.py').read(),'bharat/dev/owner_polish.py','exec'))
# Reuse proven series refinements for UI consistency, movement and objectives.
exec(compile(open('bharat/dev/final_refinement.py').read(),'bharat/dev/final_refinement.py','exec'))
# Original Devi temple at the heart of each village.
exec(compile(open('bharat/dev/devi_temple.py').read(),'bharat/dev/devi_temple.py','exec'))
# Reference-inspired clustered period compounds and earthen lanes.
exec(compile(open('bharat/dev/village_texture.py').read(),'bharat/dev/village_texture.py','exec'))
# Royal carriage and final independent editorial consistency corrections.
exec(compile(open('bharat/dev/royal_carriage.py').read(),'bharat/dev/royal_carriage.py','exec'))
# Live-playtest corrections (held on draft branch pending owner publication).
exec(compile(open('bharat/dev/opening_gate.py').read(),'bharat/dev/opening_gate.py','exec'))
exec(compile(open('bharat/dev/sindhi_script.py').read(),'bharat/dev/sindhi_script.py','exec'))
exec(compile(open('bharat/dev/invasion_scale.py').read(),'bharat/dev/invasion_scale.py','exec'))
exec(compile(open('bharat/dev/dialogue_layout.py').read(),'bharat/dev/dialogue_layout.py','exec'))
exec(compile(open('bharat/dev/cinematic_story.py').read(),'bharat/dev/cinematic_story.py','exec'))
exec(compile(open('bharat/dev/bridge_detail.py').read(),'bharat/dev/bridge_detail.py','exec'))
exec(compile(open('bharat/dev/para_rope.py').read(),'bharat/dev/para_rope.py','exec'))
exec(compile(open('bharat/dev/campaign_help.py').read(),'bharat/dev/campaign_help.py','exec'))
exec(compile(open('bharat/dev/expedition_roster.py').read(),'bharat/dev/expedition_roster.py','exec'))
# Bump only the scenario cache for this complete unpublished draft.
from pathlib import Path
import re
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'29'",sw.read_text(),count=1))
exec(compile(open('bharat/dev/rescue_guidance.py').read(),'bharat/dev/rescue_guidance.py','exec'))
exec(compile(open('bharat/dev/rescue_stakes.py').read(),'bharat/dev/rescue_stakes.py','exec'))
exec(compile(open('bharat/dev/cinematic_dialogue.py').read(),'bharat/dev/cinematic_dialogue.py','exec'))
exec(compile(open('bharat/dev/sindh_rally_scene.py').read(),'bharat/dev/sindh_rally_scene.py','exec'))
exec(compile(open('bharat/dev/cinematic_ui_polish.py').read(),'bharat/dev/cinematic_ui_polish.py','exec'))
exec(compile(open('bharat/dev/royal_landmark_polish.py').read(),'bharat/dev/royal_landmark_polish.py','exec'))
exec(compile(open('bharat/dev/umayyad_camp_polish.py').read(),'bharat/dev/umayyad_camp_polish.py','exec'))
exec(compile(open('bharat/dev/village_road_polish.py').read(),'bharat/dev/village_road_polish.py','exec'))
exec(compile(open('bharat/dev/story_cutaways.py').read(),'bharat/dev/story_cutaways.py','exec'))
exec(compile(open('bharat/dev/final_battle.py').read(),'bharat/dev/final_battle.py','exec'))
exec(compile(open('bharat/dev/flourishing_village.py').read(),'bharat/dev/flourishing_village.py','exec'))
exec(compile(open('bharat/dev/postproduction_consistency.py').read(),'bharat/dev/postproduction_consistency.py','exec'))
exec(compile(open('bharat/dev/period_mine.py').read(),'bharat/dev/period_mine.py','exec'))
exec(compile(open('bharat/dev/local_supply_depiction.py').read(),'bharat/dev/local_supply_depiction.py','exec'))
exec(compile(open('bharat/dev/royal_village_safety.py').read(),'bharat/dev/royal_village_safety.py','exec'))
# P2: hand-built original Blender finale camp assets.
exec(compile(open('bharat/dev/grand_camps.py').read(),'bharat/dev/grand_camps.py','exec'))
# P3/P4: retain shore profiles and add native-light home cast shadows.
from runpy import run_path
p=Path('bharat/index.html')
p.write_text(run_path('bharat/dev/bridge_banks.py')['apply_bridge_banks'](p.read_text()))
p.write_text(run_path('bharat/dev/home_shadows.py')['apply_home_shadows'](p.read_text()))
exec(compile(open('bharat/dev/story_consistency.py').read(),'bharat/dev/story_consistency.py','exec'))
# Reviewed small visual and reliability corrections from Claude's two review branches.
exec(compile(open('bharat/dev/visual_review.py').read(),'bharat/dev/visual_review.py','exec'))
exec(compile(open('bharat/dev/save_notice.py').read(),'bharat/dev/save_notice.py','exec'))
exec(compile(open('bharat/dev/plague_art_on_demand.py').read(),'bharat/dev/plague_art_on_demand.py','exec'))
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/checkpoint_restore.py')['apply_checkpoint_restore'](p.read_text()))
exec(compile(open('bharat/dev/campaign_scope.py').read(),'bharat/dev/campaign_scope.py','exec'))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'35'",sw.read_text(),count=1))
exec(compile(open('bharat/dev/qasim_distinct.py').read(),'bharat/dev/qasim_distinct.py','exec'))
# Claude browser review: objective taps retain soldiers; royals excluded from Army.
exec(compile(open('bharat/dev/browser_review_controls.py').read(),'bharat/dev/browser_review_controls.py','exec'))
exec(compile(open('bharat/dev/arrival_discovery.py').read(),'bharat/dev/arrival_discovery.py','exec'))
# Contextual/onboarding resource guidance, with no economy change.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/resource_guidance.py')['apply_resource_guidance'](p.read_text()))
# Portrait-phone first battle framing, Normal-only balance, same-map retry.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/phone_opening_battle.py')['apply_phone_opening_battle'](p.read_text()))
exec(compile(open('bharat/dev/balance_wave.py').read(),'bharat/dev/balance_wave.py','exec'))
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/chapter_retry.py')['apply_chapter_retry'](p.read_text()))
exec(compile(open('bharat/dev/civic_labels.py').read(),'bharat/dev/civic_labels.py','exec'))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'36'",sw.read_text(),count=1))
# Landscape story panel and separate victory elapsed time for review.
exec(compile(open('bharat/dev/story_landscape_polish.py').read(),'bharat/dev/story_landscape_polish.py','exec'))
# Owner playtest: automatic one-shot story focus and explicit camera control.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/cinematic_camera_autofocus.py')['apply_cinematic_camera_autofocus'](p.read_text()))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'37'",sw.read_text(),count=1))
# Map2 begins with the already-established Map1 expedition supply capability.
exec(compile(open('bharat/dev/map2_supply_continuity.py').read(),'bharat/dev/map2_supply_continuity.py','exec'))
# Smaller local coal and expedition generator, art only.
exec(compile(open('bharat/dev/compact_infrastructure.py').read(),'bharat/dev/compact_infrastructure.py','exec'))
sw=Path('bharat/sw.js');t=sw.read_text().replace("const files=[","const files=['./past/period-coal.webp','./past/field-generator.webp',",1);sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'38'",t,count=1))
# Owner playtest refinement: nimble scout cars without changing mixed-group pacing.
exec(compile(open('bharat/dev/scout_speed.py').read(),'bharat/dev/scout_speed.py','exec'))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'39'",sw.read_text(),count=1))
# Owner's final pacing feedback and Claude's v36 retest: easier siege + full preparation pause.
exec(compile(open('bharat/dev/base_health.py').read(),'bharat/dev/base_health.py','exec'))
exec(compile(open('bharat/dev/second_wave_pause.py').read(),'bharat/dev/second_wave_pause.py','exec'))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'40'",sw.read_text(),count=1))
# Owner requested scouts use industrial resources, just like helicopters.
exec(compile(open('bharat/dev/scout_resource_cost.py').read(),'bharat/dev/scout_resource_cost.py','exec'))
# Physical aircraft cap (active + queued); no scout-specific cap.
exec(compile(open('bharat/dev/helicopter_cap.py').read(),'bharat/dev/helicopter_cap.py','exec'))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'41'",sw.read_text(),count=1))
# Claude's guarded-stronghold orders fix, exact source from 114a4bf; final frozen candidate.
exec(compile(open('bharat/dev/stronghold_advance.py').read(),'bharat/dev/stronghold_advance.py','exec'))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'42'",sw.read_text(),count=1))
# Continuous branch: player acknowledges the village's rebuilding pledge before modernization.
exec(compile(open('bharat/dev/arrival_rebuild_gate.py').read(),'bharat/dev/arrival_rebuild_gate.py','exec'))
# Live supply milestone and shared royal escort: verified actual-game faults.
exec(compile(open('bharat/dev/arrival_live_supply.py').read(),'bharat/dev/arrival_live_supply.py','exec'))
exec(compile(open('bharat/dev/shared_royal_escort.py').read(),'bharat/dev/shared_royal_escort.py','exec'))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'43'",sw.read_text(),count=1))
# Protect newer saves opened in other tabs, without changing save format.
exec(compile(open('bharat/dev/multitab_save_guard.py').read(),'bharat/dev/multitab_save_guard.py','exec'))
# Keep ground-domain units dry across all legal bridge routes.
exec(compile(open('bharat/dev/dry_bridge_routes.py').read(),'bharat/dev/dry_bridge_routes.py','exec'))
# Reduce avoidable crossing among Para slots while retaining the same formation.
exec(compile(open('bharat/dev/para_formation_slots.py').read(),'bharat/dev/para_formation_slots.py','exec'))
# Guide offscreen Paras, preserve locator-only action, and track actual royal guards.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/continuous_onboarding.py')['apply_continuous_onboarding'](p.read_text()))
# Calibrate visual Para footfall, directional animation and fortification.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/para_locomotion.py')['apply_para_locomotion'](p.read_text()))
# Local Sindhi metal labor and committed wave timing; regular-wave cap without changing scripted pursuit.
exec(compile(open('bharat/dev/local_mine_workers.py').read(),'bharat/dev/local_mine_workers.py','exec'))
exec(compile(open('bharat/dev/arrival_wave_commitment.py').read(),'bharat/dev/arrival_wave_commitment.py','exec'))
exec(compile(open('bharat/dev/regular_wave_capacity.py').read(),'bharat/dev/regular_wave_capacity.py','exec'))
# Original monumental civic assets and period worker movement; render only.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh_living_city.py')['apply_sindh_living_city'](p.read_text()))
sw=Path('bharat/sw.js');sw.write_text(run_path('bharat/dev/sindh_living_city.py')['apply_sindh_living_city_sw'](sw.read_text()))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'44'",sw.read_text(),count=1))
# Do not revive a save legitimately deleted in another tab.
exec(compile(open('bharat/dev/multitab_deletion_guard.py').read(),'bharat/dev/multitab_deletion_guard.py','exec'))
# Keep idle ground units from being shunted along a friendly convoy path.
exec(compile(open('bharat/dev/idle_lane_yield.py').read(),'bharat/dev/idle_lane_yield.py','exec'))
# Expose actual royal escort and safe/occupation progress without issuing orders.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/royal_rescue_feedback.py')['apply_royal_rescue_feedback'](p.read_text()))
# Historical mount/wagon gait tracks actual rendered displacement.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/historical_locomotion.py')['apply_historical_locomotion'](p.read_text()))
# Make the existing opt-in army automation respect the campaign roster.
exec(compile(open('bharat/dev/campaign_automation.py').read(),'bharat/dev/campaign_automation.py','exec'))
# Original period building variants and small job/market animation details.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh_market_life.py')['apply_sindh_market_life'](p.read_text()))
sw=Path('bharat/sw.js');sw.write_text(run_path('bharat/dev/sindh_market_life.py')['apply_sindh_market_life_sw'](sw.read_text()))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'45'",sw.read_text(),count=1))
# Render-only historical foot gait calibrated to actual travel; planted ranks during turns.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/historical_foot_motion.py')['apply_historical_foot_motion'](p.read_text()))
# Recover one-cell lookahead only when a ground convoy encounters an actual wet corner.
exec(compile(open('bharat/dev/corner_route_recovery.py').read(),'bharat/dev/corner_route_recovery.py','exec'))
# Keep founding new settlements a deliberate player choice in the royal chapter.
exec(compile(open('bharat/dev/royal_manual_expansion.py').read(),'bharat/dev/royal_manual_expansion.py','exec'))
# Period grain field furrows, varied maturation and small sheaves are draw-only.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh_grain_fields.py')['apply_sindh_grain_fields'](p.read_text()))
# Make existing worker recruitment roles and queue feedback explicit; no rules changes.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/production_menu_clarity.py')['apply_production_menu_clarity'](p.read_text()))
# Live oil/metal unlock precedes new helicopter training, and milestone reward respects global cap.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/arrival_helicopter_milestone.py')['apply_arrival_helicopter_milestone'](p.read_text()))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'46'",sw.read_text(),count=1))
# Keep final individual-slot routing stable for an actual active group go order.
exec(compile(open('bharat/dev/formation_final_route.py').read(),'bharat/dev/formation_final_route.py','exec'))
# Make selected resource site output/status truthful to the current economy.
exec(compile(open('bharat/dev/resource_site_status.py').read(),'bharat/dev/resource_site_status.py','exec'))
# Expedition engineer gait and tool contact use rendered ground motion and individual phases.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/engineer_motion.py')['apply_engineer_motion'](p.read_text()))
# Do not advance the checkpoint modal to an unsaved Map 2 on storage failure.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/chapter_transition_save.py')['apply_chapter_transition_save'](p.read_text()))
# Protect required story sites, make locked opening and title controls explicit.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/campaign_ui_guardrails.py')['apply_campaign_ui_guardrails'](p.read_text()))
# Period royal residence and courtyard depth at the exact existing sites; draw-only.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh_royal_court.py')['apply_sindh_royal_court'](p.read_text()))
sw=Path('bharat/sw.js');sw.write_text(run_path('bharat/dev/sindh_royal_court.py')['apply_sindh_royal_court_sw'](sw.read_text()))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'47'",sw.read_text(),count=1))
# On resource site completion prefer the nearest eligible already-assigned builder.
exec(compile(open('bharat/dev/local_completion_staffing.py').read(),'bharat/dev/local_completion_staffing.py','exec'))
# Show actual build eligibility and affordable wall pieces; replace walls only after gate success.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/construction_feedback.py')['apply_construction_feedback'](p.read_text()))
# Separate worker rally from army rally; only valid role-specific worksite targets.
exec(compile(open('bharat/dev/city_worker_rally.py').read(),'bharat/dev/city_worker_rally.py','exec'))
# Weathered compacted camp ground beneath the original finale tent artwork.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/umayyad_camp_ground.py')['apply_umayyad_camp_ground'](p.read_text()))
# Explicit friendly campaign moves recover if coarse gate lookahead would cut a blocked wall tile.
exec(compile(open('bharat/dev/fort_gate_corner.py').read(),'bharat/dev/fort_gate_corner.py','exec'))
# Do not discard a real active campaign before a nondestructive practice excursion saves.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/preserve_practice_save.py')['apply_preserve_practice_save'](p.read_text()))
# Ground the original helicopter atlas shadow independently of its rope/hover lift; cosmetic rotor trace.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/helicopter_visuals.py')['apply_helicopter_visuals'](p.read_text()))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'48'",sw.read_text(),count=1))
# Existing stone upgrade uses a real available settlement queue; truthful blocked actions.
exec(compile(open('bharat/dev/stone_upgrade_queue.py').read(),'bharat/dev/stone_upgrade_queue.py','exec'))
# A replacement escort must physically approach the princesses before leading them.
exec(compile(open('bharat/dev/local_royal_replacement.py').read(),'bharat/dev/local_royal_replacement.py','exec'))
# Preserve the active cinematic story card across unrelated objective updates.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/story_reading_continuity.py')['apply_story_reading_continuity'](p.read_text()))
# Refined Devi temple with exact old geometry, source and fallback.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/devi_temple_polish.py')['apply_devi_temple_polish'](p.read_text()))
sw=Path('bharat/sw.js');sw.write_text(run_path('bharat/dev/devi_temple_polish.py')['apply_devi_temple_polish_sw'](sw.read_text()))
# Locked engineers cannot be counted as assigned worshippers; preserve first-contact gate.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/prayer_assignment_guard.py')['apply_prayer_assignment_guard'](p.read_text()))
# Existing scout and convoy vehicle sprites follow travel with grounded, stable dust and bearing.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/road_vehicle_visuals.py')['apply_road_vehicle_visuals'](p.read_text()))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'49'",sw.read_text(),count=1))
# Both royal carriage slots share their escort route around walls instead of splitting flow fields.
exec(compile(open('bharat/dev/royal_shared_route.py').read(),'bharat/dev/royal_shared_route.py','exec'))
# Actual additive army selection with persistent cancel rather than clearing existing group.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/additive_selection.py')['apply_additive_selection'](p.read_text()))
# Ground the Para impact/rise animation, then reconnect standing gait to its exact rank.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/para_recovery.py')['apply_para_recovery'](p.read_text()))
# Original period timbercraft detail within the existing bridge decals.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/bridge_timber_craft.py')['apply_bridge_timber_craft'](p.read_text()))
# Implicit building crews preserve a last live oil or metal producer when alternatives exist.
exec(compile(open('bharat/dev/keep_supply_crew.py').read(),'bharat/dev/keep_supply_crew.py','exec'))
# Defer action input until genuine startup readiness and allow intended optional camp fallback.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/startup_input_gate.py')['apply_startup_input_gate'](p.read_text()))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'50'",sw.read_text(),count=1))
# Original weathered civic paving and market details within existing art footprints.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh_civic_streets.py')['apply_sindh_civic_streets'](p.read_text()))
# Finished-site workers hand off only to compatible existing construction jobs.
exec(compile(open('bharat/dev/role_safe_build_handoff.py').read(),'bharat/dev/role_safe_build_handoff.py','exec'))
# Dahir rescue contact requires a grounded Para, as with the existing carriage escort.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/grounded_royal_contact.py')['apply_grounded_royal_contact'](p.read_text()))
# Ordinary campaign worker build/work paths recover from actual impassable wall/terrain corners.
exec(compile(open('bharat/dev/worker_corner_routes.py').read(),'bharat/dev/worker_corner_routes.py','exec'))
# Worker dock and Idle reflect existing engineer release and real job availability.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/worker_dock_truth.py')['apply_worker_dock_truth'](p.read_text()))
# Original Qasim cloth standard, attached to the existing mounted escort.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/qasim_regalia.py')['apply_qasim_regalia'](p.read_text()))
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'51'",sw.read_text(),count=1))

# Global role shortcuts pick the available settlement with earliest existing FIFO completion.
exec(compile(open('bharat/dev/role_training_queue.py').read(),'bharat/dev/role_training_queue.py','exec'))

# Tactical dock labels and explicit retreat follow actual grounded unit eligibility.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/command_dock_truth.py')['apply_command_dock_truth'](p.read_text()))

# Original warm royal gate sandstone and woven ornament on the existing facade.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/royal_gate_craft.py')['apply_royal_gate_craft'](p.read_text()))

# Existing dry local recovery for non-attacking formation terrain corners before the final slot.
exec(compile(open('bharat/dev/formation_terrain_corner.py').read(),'bharat/dev/formation_terrain_corner.py','exec'))

# Cache the final continuous candidate including the carriage material derivative.
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'52'",sw.read_text(),count=1))

# Production shortcuts open genuinely ready existing queues.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/production_shortcut_ready.py')['apply_production_shortcut_ready'](p.read_text()))

# Tap identity and release target remain valid across action dock redraws.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/action_press_integrity.py')['apply_action_press_integrity'](p.read_text()))

# Original period timber yard detail at the existing stack footprint.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh_timber_yard.py')['apply_sindh_timber_yard'](p.read_text()))

# Existing dry-corner recovery for explicit non-attacking solo scout terrain.
exec(compile(open('bharat/dev/solo_scout_terrain.py').read(),'bharat/dev/solo_scout_terrain.py','exec'))

# Failed storage on retry remains visible, instead of false success.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/retry_save_truth.py')['apply_retry_save_truth'](p.read_text()))

# Cache the next independently tested refinement.
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'53'",sw.read_text(),count=1))

# Existing render-only ground-motion timing for the historical siege crew.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/historical_siege_motion.py')['apply_historical_siege_motion'](p.read_text()))

# Keep actual paid queue row identity through HUD redraws.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/queue_action_identity.py')['apply_queue_action_identity'](p.read_text()))
# Guide player to working already-paid resource capacity before extra purchases.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/supply_existing_capacity.py')['apply_supply_existing_capacity'](p.read_text()))

# Original painted Sindhi granary loading-court detail at existing anchors.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh_granary_court.py')['apply_sindh_granary_court'](p.read_text()))

# Airborne rope passenger does not push grounded units before landing.
exec(compile(open('bharat/dev/grounded_collision_rope.py').read(),'bharat/dev/grounded_collision_rope.py','exec'))

# Start only persists the chosen new campaign, not the stale/default world first.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/start_save_transaction.py')['apply_start_save_transaction'](p.read_text()))
# Cache the next independently tested refinement.
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'54'",sw.read_text(),count=1))

# Live airborne helicopter passengers retain their legitimate midflight saved positions.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/airborne_save_position.py')['apply_airborne_save_position'](p.read_text()))
# Show actual production pause reasons and partial grid power.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/production_pause_reason.py')['apply_production_pause_reason'](p.read_text()))

# Explicit in-game rope insertion supersedes stale return posts.
exec(compile(open('bharat/dev/rope_clears_return_post.py').read(),'bharat/dev/rope_clears_return_post.py','exec'))

# Cosmetic ground travel and steadier orientation of existing expedition support/logistics art.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/modern_ground_visuals.py')['apply_modern_ground_visuals'](p.read_text()))

# Discoverable game helicopter/Para rope command and revalidated placement.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/rope_deploy_discovery.py')['apply_rope_deploy_discovery'](p.read_text()))

# Render actual embarked groups in the existing game drop phase.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/heli_rope_cinema.py')['apply_heli_rope_cinema'](p.read_text()))
# Cache the next independently tested build.
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'55'",sw.read_text(),count=1))

# Devotional attribution of the existing fictional Bolt, without mechanics changes.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/chamunda_bolt_guidance.py')['apply_chamunda_bolt_guidance'](p.read_text()))

# Trade feedback reflects existing exact costs and blockers.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/campaign_trade_feedback.py')['apply_campaign_trade_feedback'](p.read_text()))

# Original courtyard water sheen and existing foliage visual motion.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh_courtyard_life.py')['apply_sindh_courtyard_life'](p.read_text()))

# Preserve Major's existing gold helmet trim in approved fall poses.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/meghnadh_fall_identity.py')['apply_meghnadh_fall_identity'](p.read_text()))
# Persist campaign fog discovery during simulation, not drawing.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/render_fog_save_isolation.py')['apply_render_fog_save_isolation'](p.read_text()))
# Non-tap canvas gestures end the previous tap series.
exec(compile(open('bharat/dev/canvas_tap_series.py').read(),'bharat/dev/canvas_tap_series.py','exec'))

# Cache the next independently verified candidate.
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'56'",sw.read_text(),count=1))

# Grok's independently reviewed exact original research worker label.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/research_worker_label.py')['apply_research_worker_label'](p.read_text()))
# Grok's independently reviewed portrait Build category touch targets.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/mobile_build_tabs.py')['apply_mobile_build_tabs'](p.read_text()))

# Consistent mixed local/expedition worker appearance through resource assignment.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/mixed_crew_continuity.py')['apply_mixed_crew_continuity'](p.read_text()))
# Gesture of existing royal cloth, with original mounts and masonry.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh_royal_banners.py')['apply_sindh_royal_banners'](p.read_text()))
# Lightweight moving existing story thumbnails without changing story.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/story_vignette_motion.py')['apply_story_vignette_motion'](p.read_text()))
# Reject false successful HTML fallbacks for non-HTML offline assets.
sw=Path('bharat/sw.js');sw.write_text(run_path('bharat/dev/offline_asset_response.py')['apply_offline_asset_response'](sw.read_text()))

# Cache the next independently verified candidate.
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'57'",sw.read_text(),count=1))

# Lost pointer capture cancels a tracked map touch; normal release remains unchanged.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/canvas_capture_recovery.py')['apply_canvas_capture_recovery'](p.read_text()))
# Grok's independently reviewed exact campaign worker preference label.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/campaign_idle_workers_label.py')['apply_campaign_idle_workers_label'](p.read_text()))
# Explain impossible dry land routes without changing legal movement or access.
exec(compile(open('bharat/dev/unreachable_move_notice.py').read(),'bharat/dev/unreachable_move_notice.py','exec'))
# Preserve essential supply crews when existing prayer alternatives are available.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/prayer_supply_continuity.py')['apply_prayer_supply_continuity'](p.read_text()))
# Grok's independently reviewed exact single modern expedition route improvement.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/solo_modern_terrain.py')['apply_solo_modern_terrain'](p.read_text()))
# Restrained cosmetic curve motion using existing helicopter visual layers.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/helicopter_turn_visual.py')['apply_helicopter_turn_visual'](p.read_text()))
# Cache the next independently verified candidate.
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'58'",sw.read_text(),count=1))

# Owner-approved series/edition branding (unchanged chapter and saves).
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh711_edition_branding.py')['apply_sindh711_edition_branding'](p.read_text()))
p=Path('bharat/manifest.json');p.write_text(run_path('bharat/dev/sindh711_edition_branding.py')['apply_sindh711_edition_manifest'](p.read_text()))
# A rejected river tap preserves an active Explore task and explains the valid land route.
exec(compile(open('bharat/dev/rejected_water_order.py').read(),'bharat/dev/rejected_water_order.py','exec'))
# Existing stronghold recapture visibility and accurate status; no engine rule changes.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/stronghold_recapture_feedback.py')['apply_stronghold_recapture_feedback'](p.read_text()))
# Original period tent fabric details with unchanged standing silhouettes.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/umayyad_camp_cloth.py')['apply_umayyad_camp_cloth'](p.read_text()))
# Anchored travel-based ground dust for existing mounted invader units.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/invader_mounted_dust.py')['apply_invader_mounted_dust'](p.read_text()))
# Cache the next independently verified candidate.
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'59'",sw.read_text(),count=1))

# Grok's independently reviewed original fictional campaign tracer rendering.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/campaign_crisp_tracers.py')['apply_campaign_crisp_tracers'](p.read_text()))
# Scout ground transport: actual optional passenger identity and dry carrier route.
exec(compile(open('bharat/dev/scout_ride_state.py').read(),'bharat/dev/scout_ride_state.py','exec'))
# Explicit one-group Board and Disembark actions, no new training or costs.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/scout_transport_actions.py')['apply_scout_transport_actions'](p.read_text()))
# Lived-in standing camp courtyards, original footprints and inherited silhouette.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/umayyad_camp_court.py')['apply_umayyad_camp_court'](p.read_text()))
# Small contextual Board/Disembark UI and hide carried records from map selection.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/scout_transport_ui.py')['apply_scout_transport_ui'](p.read_text()))
# Use rendered per-member gait rather than a transient movement flag for existing pose art.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/para_stance_continuity.py')['apply_para_stance_continuity'](p.read_text()))
# Cache the next independently verified candidate.
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'60'",sw.read_text(),count=1))

# Existing north royal sanctuary is the fictional Multan Sun Temple; causal story only.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/multan_sun_temple_story.py')['apply_multan_sun_temple_story'](p.read_text()))
# Original symbolic relief on exact current north court, legacy/devi unchanged.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/multan_sun_temple_art.py')['apply_multan_sun_temple_art'](p.read_text()))
# Local scout transport action may succeed while storage fails; preserve the warning.
exec(compile(open('bharat/dev/scout_transport_save_notice.py').read(),'bharat/dev/scout_transport_save_notice.py','exec'))
# Discard only hidden passenger render caches, not the actual group or release.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/scout_ride_pose_reset.py')['apply_scout_ride_pose_reset'](p.read_text()))
# Exact Grok reviewed original campaign worship wording.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/campaign_worship_wording.py')['apply_campaign_worship_wording'](p.read_text()))
# Actual visible speaking units receive one cinematic close-up, wide otherwise.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/speaker_camera_focus.py')['apply_speaker_camera_focus'](p.read_text()))
# Cache the next independently verified candidate.
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'61'",sw.read_text(),count=1))

# Owner's natural elder/Major/engineer fuel conversation, preserving the existing rebuilding gate.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/arrival_fuel_conversation.py')['apply_arrival_fuel_conversation'](p.read_text()))
# Grok-reviewed original focused fixes; preserve exact source and tests.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/scout_transport_help.py')['apply_scout_transport_help'](p.read_text()))
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/campaign_district_settlement_wording.py')['apply_campaign_district_settlement_wording'](p.read_text()))
# Actual Indian Army nomenclature in player-facing campaign labels, no saved identity change.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/para_sf_nomenclature.py')['apply_para_sf_nomenclature'](p.read_text()))
# Actual carried groups cannot supply an escort or capture hint; precise sanctuary/fuel captions.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/transport_objective_accuracy.py')['apply_transport_objective_accuracy'](p.read_text()))
# Existing local cinematic focus for the new conversation, no remotely cut-away commander.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/arrival_fuel_camera.py')['apply_arrival_fuel_camera'](p.read_text()))
# Grok's separately authored and sourced optional, default-off non-explicit narrative layer.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh711_mature_narrative.py')['apply_sindh711_mature_narrative'](p.read_text()))
# Original hand-crafted stone and textile details in existing Sindhi settlement art.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh_architectural_craft.py')['apply_sindh_architectural_craft'](p.read_text()))
# Campaign Para (SF) original material/pose-cell presentation, retaining original anchors.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/para_sf_materials.py')['apply_para_sf_materials'](p.read_text()))
# Cache the next independently verified candidate.
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'62'",sw.read_text(),count=1))

# Cycle21 dock_context_scroll
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/dock_context_scroll.py')['apply_dock_context_scroll'](p.read_text()))

# Cycle21 campaign_supply_agency
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/campaign_supply_agency.py')['apply_campaign_supply_agency'](p.read_text()))

# Cycle21 sindh_gateway_relief
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh_gateway_relief.py')['apply_sindh_gateway_relief'](p.read_text()))

# Cycle21 para_sf_cpu_skip
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/para_sf_cpu_skip.py')['apply_para_sf_cpu_skip'](p.read_text()))

# Cycle21 mobile_topbar_fit
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/mobile_topbar_fit.py')['apply_mobile_topbar_fit'](p.read_text()))

# v63 verified scenario cache.
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'63'",sw.read_text(),count=1))

# Consume a confirmed replacement once even if touch/click events repeat before close.
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/confirmed_reset_modal.py')['apply_confirmed_reset_modal'](p.read_text()))

p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/story_autoscroll.py')['apply_story_autoscroll'](p.read_text()))

p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/multan_monumental_precinct.py')['apply_multan_monumental_precinct'](p.read_text()))

p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/royal_escort_pacing.py')['apply_royal_escort_pacing'](p.read_text()))

p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/royal_escort_marker.py')['apply_royal_escort_marker'](p.read_text()))

p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/heli_vehicle_plant.py')['apply_heli_vehicle_plant'](p.read_text()))

p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/campaign_unit_economy.py')['apply_campaign_unit_economy'](p.read_text()))

p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindhi_training_stacks.py')['apply_sindhi_training_stacks'](p.read_text()))

p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/multan_title_clearance.py')['apply_multan_title_clearance'](p.read_text()))

p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/camp_rescue_cinema.py')['apply_camp_rescue_cinema'](p.read_text()))



p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/title_source.py')['apply_title_source'](p.read_text()))

sw=Path('bharat/sw.js');sw.write_text(sw.read_text().replace("version=prefix+'63'","version=prefix+'64'"))
p=Path('bharat/index.html');p.write_text(run_path('bharat/dev/sindh_rally_cinema.py')['apply_sindh_rally_cinema'](p.read_text()))

# v65: restrained render-only suspension and grounded contact shadows for existing modern ground vehicles.
sw=Path('bharat/sw.js');sw.write_text(sw.read_text().replace("version=prefix+'64'","version=prefix+'65'"))

# Offline material and cached campaign graphics refinements.
for visual in ('para_travel_facing', 'expedition_vehicle_materials', 'multan_torana_gateway'):
    transform = run_path(f'bharat/dev/{visual}.py')['apply_' + visual]
    p.write_text(transform(p.read_text()))
sw.write_text(sw.read_text().replace("version=prefix+'65'","version=prefix+'66'"))

# Expand the existing Multan walls around the original shrine.
p=Path('bharat/index.html')
p.write_text(run_path('bharat/dev/multan_wide.py')['apply_multan_wide'](p.read_text()))

# Render-only turn simplification, sanctuary framing and campaign transport.
for layer in ('para_turn_cost','multan_camera_fit','heli_pickup_cinema','auto_ground_transport','rope_committed_orders','rope_six_descent','drone_scan','historical_archer_cadence'):
    p.write_text(run_path('bharat/dev/'+layer+'.py')['apply_'+layer](p.read_text()))

# v67: narrow pointer fallback, optional civilian districts and reload guard.
p.write_text(run_path('bharat/dev/narrow_fine_topbar.py')['apply_narrow_fine_topbar'](p.read_text()))
for layer in ('riverside_liberation','riverside_visual_continuity','east_village_liberation','settlement_save_guard','sindh_history_opening'):
    p.write_text(run_path('bharat/dev/'+layer+'.py')['apply_'+layer](p.read_text()))
sw.write_text(sw.read_text().replace("version=prefix+'66'","version=prefix+'67'"))

# v68: four existing historical sprite sheets, same paths and dimensions.
sw.write_text(sw.read_text().replace("version=prefix+'67'","version=prefix+'68'"))

# v69: reuse only the static minimap terrain and known influence.
p.write_text(run_path('bharat/dev/mini_territory_cache.py')['apply_mini_territory_cache'](p.read_text()))
sw.write_text(sw.read_text().replace("version=prefix+'68'","version=prefix+'69'"))
p.write_text(run_path('bharat/dev/world_shake_reset.py')['apply_world_shake_reset'](p.read_text()))
for layer in ('grain_path_cache','historical_slow_pause'):
    p.write_text(run_path('bharat/dev/'+layer+'.py')['apply_'+layer](p.read_text()))

# v70: keep the existing second seat reachable, and preserve valid worker rallies.
for layer in ('ground_transport_second_seat','worker_rally_water'):
    p.write_text(run_path('bharat/dev/'+layer+'.py')['apply_'+layer](p.read_text()))
sw.write_text(sw.read_text().replace("version=prefix+'69'","version=prefix+'70'"))

# v71: ground notices, rally bounds and selected helicopter validation.
p.write_text(run_path('bharat/dev/ground_transport_feedback.py')['apply_ground_transport_feedback'](p.read_text()))
sw.write_text(sw.read_text().replace("version=prefix+'70'","version=prefix+'71'"))
for layer in ('worker_rally_edge','rope_selected_craft'):
    p.write_text(run_path('bharat/dev/'+layer+'.py')['apply_'+layer](p.read_text()))

# v72: keep the first playable frame on the correct side of Continue.
p.write_text(run_path('bharat/dev/monotonic_frame_clock.py')['apply_monotonic_frame_clock'](p.read_text()))
sw.write_text(sw.read_text().replace("version=prefix+'71'","version=prefix+'72'"))

# v73: subtle selection pulse for mobile feedback.
p.write_text(run_path('bharat/dev/selection_pulse.py')['apply_selection_pulse'](p.read_text()))
sw.write_text(sw.read_text().replace("version=prefix+'72'","version=prefix+'73'"))
