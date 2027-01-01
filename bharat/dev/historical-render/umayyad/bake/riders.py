# Cosmetic game sprites only. Geometry and movements from the pinned 0 A.D. art pack.
# Reuses exact prior camera, sun, K=4.3 and trimmed-foot origin.
def mounted(mode,t,camel=False):
    animal='camel' if camel else 'horse_persian'
    am='camel_' if camel else 'horse_'
    qd='animation/quadraped/'+am+({'idle':'idle_01.dae','walk':'trot.dae','hit':'attack_melee_01.dae','fall':'death.dae'} if camel else {'idle':'idle_01.dae','walk':'trot.dae','hit':'attack_01.dae','fall':'death.dae'})[mode]
    pieces,p=parts('meshes/skeletal/'+animal+'.dae',qd,t)
    out=[(q,tex('camel' if camel else 'horse_bay',.9,.4)) for q in pieces]
    propset=['blanket_camel_01','rein_camel_01'] if camel else ['blanket_pers','rein_01']
    for m,n in zip(propset,['horsecloth','leather']):
        out.extend((o,tex(n,.92,.15)) for o in parts('meshes/props/horse/'+m+'.dae',qd,t)[0])
    r=p['prop_rider']
    # Source rider falls exported in mount-local coordinates; place the rider at the source mount rider attachment, with seat fixed.
    rd=A+'rider/'+('camelry' if camel else 'cavalry')+'/spearman/'+({
         'idle':'idle_relax_2h_01.dae','walk':'trot_relax_2h.dae','hit':'attack_melee_2h_01.dae','fall':'death_2h_01.dae'} if camel else {
         'idle':'idle_shield_relax_shoulder_01.dae','walk':'trot_shield_relax.dae','hit':'attack_melee_shield_01.dae','fall':'death_2h_01.dae'})[mode]
    meshpath=SK+'m_armor_pants_tunic_long.dae';o,p0=parts(meshpath,rd,t,r)
    out += [(q,tex('ucamel' if camel else 'uhorse')) for q in o]
    head=[(P_+'new/head_beard_small.dae','prop-head','face_p'),SPEAR]
    if camel:head.append(hat('maur_inf_big_turban_a','turban_red'))
    props(out,p0,r,head)
    if not camel:
        mailhood(out,rd,t,r);cone(out,r@p0['prop-head'])
    out+=bigshield(r@p0['prop-shield'])
    out.append(pennon(r@p0['prop-weapon_R']))
    return out
def uhorse(mode,t):return mounted(mode,t)
def ucamel(mode,t):return mounted(mode,t,True)
def archer_source(mode,t):
    an={'idle':A+'infantry/archer/idle_relax_01.dae','walk':A+'infantry/archer/walk_relax.dae','hit':A+'infantry/archer/attack_ranged.dae','fall':A+'infantry/death_a.dae'}[mode];I=np.eye(4)
    out=man(I,SK+'m_armor_tunic_long_sleeves.dae','uarch',an,t,[(P_+'new/head_beard_small.dae','prop-head','face_p'),hat('maur_inf_big_turban_a','turban_red')],pn=False);p=parts(SK+'m_armor_tunic_long_sleeves.dae',an,t)[1]
    # Existing Persian recurve bow and hip quiver assets, used at their game-rig attachment points.
    worn(out,P_+'helmet/byza_coif_open_face_short.dae',an,t,I,'redcloth')
    props(out,p,I,[(P_+'weapons/bow_recurve_pers.dae','prop-weapon_bow','recurve'),(P_+'quiver_hip.dae','prop-sheath_L','quiver'),(P_+'quiver_hip_arrows.dae','prop-sheath_L','weap')])
    return out
# Existing stock 0 A.D. onager sprite with its crew. This is a visual stand-in for traction catapults, not a reconstruction.
def usiege(mode,t):
    pivot=load('meshes/structural/siege_onager_pivot.dae').pose()
    # The actor's pivot exporter has a scale factor; normalize it for the frozen unit-scale sprite.
    pivot={name:M.copy() for name,M in pivot.items()}
    for M in pivot.values(): M[:3,:3]/=np.maximum(np.linalg.norm(M[:3,:3],axis=0),1e-8)
    active=mode=='hit'
    clip='animation/mechanical/siege_onager_'+('attack' if active else 'idle')+'.dae'
    out=[(q,tex('onager',.91,.35)) for q in parts('meshes/structural/siege_onager.dae',clip,t,pivot['prop_weapon'])[0]]
    for j in ('a','b','c'):
        M=pivot['prop-engineer_'+j]
        ra=A+'infantry/siege_operators/onager_'+('attack' if active else 'idle')+'_'+j+'.dae'
        if mode=='fall':continue
        out+=man(M,SK+'m_armor_tunic_long_sleeves.dae','uarch',ra,t,[(P_+'new/head_beard_small.dae','prop-head','face_p'),hat('maur_inf_big_turban_a','turban_red')],pn=False)
    return out
UNITS['uspear']=(uspear,(44,40,28),0,f8('idle',2)+f8('walk',8)+f8('hit',4)+[('fall',v) for v in(.2,.45,.7,.97)])
UNITS['uarcher']=(archer_source,(44,40,28),0,f8('idle',2)+f8('walk',8)+f8('hit',4)+[('fall',v) for v in(.2,.45,.7,.97)])
UNITS['uhorse']=(uhorse,(76,68,49),0,f8('idle',2)+f8('walk',8)+f8('hit',3)+[('fall',v) for v in(.3,.6,.97)])
UNITS['ucamel']=(ucamel,(84,76,55),0,f8('idle',2)+f8('walk',8)+f8('hit',3)+[('fall',v) for v in(.3,.6,.97)])
UNITS['usiege']=(usiege,(104,96,66),0,[('idle',0),('walk',0),('walk',.5)]+f8('hit',4)+[('fall',.97)])
