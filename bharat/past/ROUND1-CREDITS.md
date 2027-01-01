# Historical allied units — round one

These four local draft atlases derive from **0 A.D.** and are distributed under CC BY-SA 3.0, with attribution and equivalent terms on the derived art. Keep the assets separate from the game's own art/code. All source models and source motion clips were taken from the pinned commit below. No music is included.

- Original author: Wildfire Games, http://www.wildfiregames.com/ (Copyright (C) 2009 Wildfire Games)
- Licence: Creative Commons Attribution-ShareAlike 3.0 — https://creativecommons.org/licenses/by-sa/3.0/
- Exact source: https://github.com/0ad/0ad/tree/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art
- Licence text: https://github.com/0ad/0ad/blob/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art/LICENSE.txt
- The 0 A.D. source textures sometimes incorporate CGTextures material, distributed in altered form under this same licence per Wildfire Games' special permission.
- Source handover: user's `galpha4499/little-grid` branch `claude/sindh-units-trial`, commit `ec353b10fde086baf38c75f242902434db093c7f`, `trial-0ad/unfinished/bake4.py`, `tex4.py`, `dae.py`, `camera_and_light.py` and `render-v2/tex3.py`, `pm.py`. Their prior adaptations are credited in the handover CREDITS.md.

## Models, motions and textures by unit

**Sindhi archer**
- `meshes/skeletal/new/m_pants_loose_02.dae`, `meshes/props/new/head_beard_small.dae`, `meshes/props/helmet/maur_inf_big_turban_a.dae`, `meshes/props/bow_long_indian_a.dae`
- `animation/biped/infantry/archer/idle_relax_01.dae`, `walk_relax.dae`, `attack_ranged.dae`, and `animation/biped/infantry/death_a.dae`
- Base textures in `textures/skins/`: `skeletal/maur/skirt_01_01.png`, `skirt_leather_01_01.png`; `props/head/maur_face_b.png`, `props/helmet/maur_inf_turban_a.png`, `props/maur_props_1.png`.
- Handover adaptation: same scale and dhoti-like cream trousers/saffron turban as spearman, archer sash, longbow and locally added quiver; no shield or spear.

**Raja Dahir (pale Asian elephant)**
- `meshes/skeletal/elephant_asian_armored_01.dae`, `meshes/skeletal/new/m_robe.dae`, `meshes/props/new/head_beard.dae`, `meshes/props/helmet/maur_inf_big_turban_a.dae`
- `animation/quadraped/elephant_asian_idle_01.dae`, `elephant_asian_walk.dae`, `elephant_asian_attack_melee_01.dae`, `elephant_asian_run.dae`, `elephant_asian_death.dae`; `animation/biped/rider/elephantry/hero_maurya_idle.dae`, `hero_maurya_walk.dae`
- Base textures in `textures/skins/`: `skeletal/maur/elephant_archer.png`; `props/head/maur_face_b.png`, `props/helmet/maur_inf_turban_a.png`.
- Handover adaptation: repainted pale hide, ornate red-gold cloth, own seat/howdah and parasol; royal robe/turban; panic trunk and ear pose; no specific historical portrait claimed. The seated figure follows the elephant's fall motion.

**Surya Devi and Parimal Devi (adult royal women)**
- `meshes/skeletal/new/f_dress.dae`, `meshes/props/new/head_female_c.dae`
- `animation/biped/citizen/idle_relax_f_long.dae`, `walk_relax_f.dae`
- Base texture `textures/skins/props/head/maur_fem_b.png`.
- Handover adaptation: position-painted fully covering royal garments and custom long shawl, jewelry; ochre vs maroon colours; calmer shorter civilian walk and arms settled. Idle/walk only, no fall or attack poses.

## Rendering and packing

Rendered in Blender 4.3.2 Cycles using the handover's established camera (35°), sun, world-size multiplier and 16 clockwise bearings. Disable OIDN because local build does not support it; source strips supersample to preserve detail before 2.5 px/game unit foot sprites and 2 px/game unit elephant sprites. `round1_full.py` makes the same original trial poses, `pack_round1.py` applies premultiplied resampling, brightness correction, same alpha trim and foot anchors as approved sheets, optimizes atlas packing. Game display continues to use `.65`; no changes to proportions. These are draft local assets for owner review, not integrated game art.
