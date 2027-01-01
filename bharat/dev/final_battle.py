"""Two historical strongholds on existing Map2; new royal scenes only."""
from pathlib import Path
import re
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_FINAL_BATTLE_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 rep('if(royalIntro)royalEncounter()','if(royalIntro){royalEncounter();finalStronghold(q)}')
 rep('function march(L,t){','''// BHARAT_FINAL_BATTLE_V1
function finalStronghold(q){
 const X=S.sc,x=820,y=390,b=erect(1,'city',x,y,1);b.name='Umayyad eastern outpost';b.mx=b.hp=3400;X.finalBases=[q.i,b.i];
 let n=[24,32,40][S.diff??1];for(let i=0;i<n;i++){let u=muster(1,['uspear','ubow','uhorse','ucamel'][i%4],x,y+70,i);u.guard=1}territory();rehash()
}
function march(L,t){''')
 rep("let g=goal(),at=g&&g.at();if(S.sc?.royalIntro&&!S.sc.dahirSafe)","""let g=goal(),at=g&&g.at();if(S.sc?.safe&&S.sc.finalBases?.length&&at?.k==='city'&&at.s===1){let count=S.sc.finalBases.filter(i=>byId.get(i)?.s===0).length;return [at.hp<=0?'Walls down at '+at.name+'. Send Paras or Sindhi spearmen to occupy it.':'Final battle · '+(count+1)+'/'+S.sc.finalBases.length+' · Capture '+at.name,'see:'+at.i]}if(S.sc?.royalIntro&&!S.sc.dahirSafe)""")
 rep("X.united=1;let i=0;","X.united=1;if(X.finalBases?.length)narrative('Major Meghnadh',cities(1).length===2?'Sindh stands with us. Break the northern camp and eastern outpost. Take back our land.':cities(1).length===1?'Sindh stands with us. Break the last invading stronghold.':'Sindh stands with us. The invading strongholds have fallen.');let i=0;")
 # Story beats at first capture and irreversible final victory, using actual saved state.
 rep("let ch=chapter();if(ch.goals.every(g=>g.done())){if(CHAPTERS[X.ch+1]){X.ch++;chapter().start()}else win(0,'sindh')}","""if(X.safe&&X.finalBases?.length&&!X.firstBaseReported&&X.finalBases.some(i=>byId.get(i)?.s===0)&&cities(1).length){X.firstBaseReported=1;narrative('Major Meghnadh','The first stronghold has fallen. One remains. Finish the liberation of Sindh.')}
 let ch=chapter();if(ch.goals.every(g=>g.done())){if(CHAPTERS[X.ch+1]){X.ch++;chapter().start()}else{if(X.finalBases?.length&&!X.epilogue){X.epilogue=1;narrative('Raja Dahir','Sindh is free. My people owe you their lives.');narrative('Major Meghnadh','The gate closed behind us, but the road ahead is open. We have saved Sindh. Bharatvarsh awaits.');narrative('Paras','Jai Bhawani!')}win(0,'sindh')}}""")
 # Victory modal features a short original closing line even if all cards are dismissed.
 rep("Dahir lives. His daughters are free. Sindh stands. <strong>Paras: Jai Bhawani!</strong>","Dahir lives. His daughters are free. The invading strongholds have fallen. Sindh stands. <strong>Paras: Jai Bhawani!</strong>")
 p.write_text(s)
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'32'",sw.read_text(),count=1))
