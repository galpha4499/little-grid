from pathlib import Path
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
ROOT=Path('/tmp/umayyad-round2')
sources={'art':"https://raw.githubusercontent.com/0ad/0ad/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art/",'millart':"https://raw.githubusercontent.com/0ADMods/millenniumad/91636b405ee8d0088ec3a34fba6074dbd5c9d0f3/art/"}
paths={'art':[
'meshes/skeletal/horse_persian.dae','meshes/skeletal/camel.dae','meshes/skeletal/new/m_armor_pants_tunic_long.dae',
'meshes/props/horse/blanket_pers.dae','meshes/props/horse/blanket_camel_01.dae','meshes/props/horse/rein_01.dae','meshes/props/horse/rein_camel_01.dae',
'meshes/structural/siege_onager.dae','meshes/structural/siege_onager_pivot.dae','textures/skins/structural/rome_siege_onager.png',
'animation/mechanical/siege_onager_idle.dae','animation/mechanical/siege_onager_attack.dae',
*['animation/biped/infantry/siege_operators/onager_'+mode+'_'+a+'.dae' for mode in ('idle','attack') for a in ('a','b','c')],
*['animation/quadraped/horse_'+n+'.dae' for n in ('idle_01','trot','attack_01','death')],
*['animation/quadraped/camel_'+n+'.dae' for n in ('idle_01','trot','attack_melee_01','death')],
*['animation/biped/rider/cavalry/spearman/'+n+'.dae' for n in ('idle_shield_relax_shoulder_01','trot_shield_relax','attack_melee_shield_01','death_2h_01')],
*['animation/biped/rider/camelry/spearman/'+n+'.dae' for n in ('idle_relax_2h_01','trot_relax_2h','attack_melee_2h_01','death_2h_01')],
'animation/biped/infantry/spearman/idle_relax_shield_01.dae','animation/biped/infantry/spearman/walk_relax_shield.dae','animation/biped/infantry/spearman/attack_melee_01.dae','animation/biped/infantry/spearman/run_relax_shield.dae','animation/biped/infantry/archer/run_ready.dae'],
'millart':['meshes/props/helmet/byza_coif_open_face_short.dae']}
def get(job):
 group,path=job; p=ROOT/group/path
 if p.exists():return (group,path,'exists')
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_bytes(urlopen(sources[group]+path,timeout=30).read())
 return (group,path,p.stat().st_size)
if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=8) as ex:
  for x in ex.map(get,[(g,p) for g,L in paths.items() for p in L]): print(*x,flush=True)
if __name__=='__main__':
 extra=['meshes/props/weapons/bow_recurve_pers.dae','meshes/props/quiver_hip.dae','meshes/props/quiver_hip_arrows.dae','textures/skins/props/spart_sail_a.png','textures/skins/props/quiver_dark.png','textures/skins/props/prop_weap.dds']
 with ThreadPoolExecutor(max_workers=6) as ex:
  for x in ex.map(get,[('art',p) for p in extra]): print(*x,flush=True)
