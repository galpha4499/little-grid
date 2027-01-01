"""Short scenario-specific help. The full Singularity help remains in testing."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_CAMPAIGN_HELP_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:110],s.count(a))
        s=s.replace(a,b,1)
    rep('function help(){paused=true;page(\'How to play\',[','''// BHARAT_CAMPAIGN_HELP_V1
function help(){paused=true;
 if(S.sc&&!S.test){const entries=[
 ['The mission','First, liberate both villages and establish the expedition base. Then protect Raja Dahir, reunite his family at the fort, and capture the invading army’s camp.'],
 ['Controls','Drag the map and pinch or scroll to zoom. Select a unit, then tap open ground to move or an enemy to attack. Hold or drag to select a group.'],
 ['The Paras','Small, mobile and exceptionally capable. Select Fortify when defending a position; moving releases it. Scout cars help reveal terrain.'],
 ['Fuel and engineers','Engineers stay in the fort until the first village is safe. Work the mine and oil well, then bring vehicles and the helicopter into service. Keep the oil flowing; vehicles slow when fuel runs out.'],
 ['The helicopter','After the first village and resource base, a nearby available helicopter can deploy selected Paras to dry ground already seen.'],
 ['The villages','Sindhi farmers and timber workers provide supplies. Protect the Devi temple, build gates and strengthen the village palisades with mined metal.'],
 ['Take the camp','Wear down enemy forces and camp defences, then send special forces or allied spearmen to occupy it. Keep all three royals alive.'],
 ['Jai Chamunda','Worshippers replenish divine power. Mend heals allies and Bolt strikes visible enemy troops.']
 ];return page('How to play',entries.map(([a,b])=>'<h3>'+a+'</h3><p>'+b+'</p>').join('')+'<button class="btn big go" data-a='+(started?'resume':'new')+'>'+(started?'Back to the campaign':'Back')+'</button>')}
 page('How to play',[''')
    rep('Fast eyes. Hunts missile teams and artillery.','Fast, agile scout. Reveals the terrain and supports the expedition.')
    rep('Ignores terrain. Beats tanks and artillery.','Fast air support. Uses oil and can deploy nearby Paras.')
    p.write_text(s)
