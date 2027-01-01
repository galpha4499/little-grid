# Sindhi villagers source and licence

These two trimmed WebP atlases are derived from **0 A.D.** game art; the derived artwork is distributed under CC BY-SA 3.0, with all applicable upstream terms. The game code and other art are not part of this folder's licensed derivative material.

- Original author: Wildfire Games — http://www.wildfiregames.com/ (Copyright (C) 2009 Wildfire Games)
- Licence: Creative Commons Attribution-ShareAlike 3.0, https://creativecommons.org/licenses/by-sa/3.0/
- Source: https://github.com/0ad/0ad/tree/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art
- Upstream art licence: https://github.com/0ad/0ad/blob/61a3b9507d974084e6badb88a0826bd89a6d5b8b/binaries/data/mods/public/art/LICENSE.txt
- Some 0 A.D. source textures incorporate CGTextures material, distributed by special permission in altered form under the same licence.

## Used in these village sprites

- `meshes/skeletal/new/m_pants_loose_02.dae`, `meshes/props/new/head_beard_small.dae`, `meshes/props/helmet/maur_inf_big_turban_a.dae`
- `animation/biped/citizen/idle_relax_m.dae`, `animation/biped/citizen/walk_relax_m.dae`
- Texture inputs in `textures/skins/`: `skeletal/maur/skirt_leather_01_01.png`, `skeletal/maur/skirt_01_01.png`, `props/head/maur_face_b.png`, `props/helmet/maur_inf_turban_a.png`

## Adaptations

Retain the approved earlier Sindhi spearman/archer body, cloth recolours, legs, scale, lighting and camera by reusing the handover renderer. Remove bows, arrows, quivers, spears, shields and pennants. Use civilian idle and walk clips, with a white head-wrap or saffron head-wrap. Render using Blender Cycles across 16 bearings, two idle frames and eight walk frames. Pack trimmed cells and foot anchors into two independent WebP sheets at 2.5 pixels per game unit; use the established game draw scale `.65` without changing unit proportions. Local rendering disabled OpenImageDenoise because this Blender build does not support it; the source samples were increased and then downscaled.

No model purchases or third-party music. The existing approved spear and war-elephant sheets were not modified.
