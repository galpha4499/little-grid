# Sindh 711 demo: state of the code

A separate copy of `earth-lite/` (from commit 9a8d65b, before the lighter worker pictures). Not published, not merged, and paused on the owner's word.

- `engine.js` is the scenario itself: units, damage tables, numbers, lines, chapters. `draw.js` holds the plain stand-in figures. `patch.py` applies both to `earth-lite/index.html` and writes `bharat/index.html`. Run everything from the repository root.
- `node bharat/dev/sim.cjs <seed> <0|1|2> <seconds>` plays a computer match. `node bharat/dev/rescue.cjs` tests the rescue and single fights.
- Works in Node: all units fight, the rescue, waves, oil use, win and loss, and saves.
- Not done: never opened in a browser, so the stand-ins, panels and touch are unseen. Balance is too easy for an early all-out attack: in 8 computer matches the camp fell in 7, after about 4.5 to 8.6 minutes, and Dahir was lost in one.

## Dot visual demo pass
- `theme.css` and `theme.py` apply a weathered bronze/charcoal UI and terrain-only ochre grading. Units and their scale are untouched.
- The scenario restores all previously developed non-plague modern and historical stand-in units to the test-ground roster. The optional plague remains a separate test action. Aircraft remain stationed in the airbase. This is a demo, not a claim that #84's finished sprite sheets exist.
- `patch.py` regenerates the original scenario and applies the theme. `node bharat/dev/smoke.cjs` checks both scripts, roster, save namespace and restore; the original rescue and simulation tests remain available.
- Approved main-branch worker WebPs from #83 are reused at half source resolution; drawing code detects the compact atlas by aspect ratio, retaining on-screen size.
- The expedition capital is now displayed as a modern fortified HQ rather than a city. Its internal capital node remains intact for territory, power, industry and compatibility; it no longer grows residential lots. Train engineers, scout cars and supply trucks here; heavier equipment stays at its normal production buildings.
- Separate civilian towns use original period-style artwork: mud-brick/reed dwellings, courtyard homes, merchant houses, bazaar, well/tree and a civic tower. The 792×180 alpha atlas adds only ~27 KB to runtime. All modern unit sprites and industrial assets remain unchanged.
- `python bharat/dev/pack_past_town.py` reproduces the artwork atlas from the saved original generated reference. `node bharat/dev/settlements.test.cjs` checks HQ production, civilian growth, old-save migration and drawing/cache setup.

## Independent demo polish
- Distinguishes Expedition special forces and Airborne special forces and re-enables the previously hidden airborne training unlock.
- Testing ground has an unobstructed allied/Indian unit display area and an enlarged roster gallery; test mode remains unsaved.
- Scenario tutorial, report and menu now refer to Sindh objectives rather than the former plague/Singularity win condition. The optional plague test and modern AI systems remain independently available.
- `node bharat/dev/demo_polish.test.cjs` verifies the new test lineup, names and scenario UI copy.

## Campaign rules and safeguards
- Enemy tutorial deadlines are deferred until the tutorial ends; the delay survives saves without requiring a migration.
- The scenario can only be won after protecting both royal sisters and Dahir and capturing the invaders' camp. A missing royal family member causes a visible defeat rather than an unwinnable mission.
- `node bharat/dev/campaign_guard.test.cjs` checks three difficulties, tutorial deadlines, save compatibility, victory gating, VIP loss and the normal win path.

## Handover integration
- The owner-approved Sindhi spearmen and war elephant from 0 A.D. are separate WebP sheets in `past/`; retain `past/CREDITS.md` and the in-game CC BY-SA 3.0 credit. Other historical units still use stand-ins.
- `past_units.py` and `past_units.test.cjs` recreate and check their integration. `handover_polish.py` names the game correctly, applies bronze dialogue styling, fits gallery portraits and displays a fallback status if offline cache setup stalls.
- `mission_handover.py` makes the active mission permanently visible, gates escort orders before expedition contact, and disables new underwater centres in this scenario alone while existing saves remain compatible. `mission_handover.test.cjs` verifies each rule.

## Two compact maps
- Map 1 uses a bounded river valley (about one quarter of the original world), a small expedition fort, four para squads and two scouts, and two traditional villages with timber palisades/gates. Engineers remain in the fort until the first village is secured. Mine, oil well and barracks construction follows; the functioning resource base restores a tank and helicopter. The second wave is then available. The saved, explicit chapter transition preserves the completed settlement checkpoint.
- Map 2 retains the established Sindh terrain and campaign, adds a cornered Raja Dahir encounter before the royal daughters' rescue, and then the alliance and final objective. Older direct-start and saved games remain compatible. Narrative cards, mission state and dialogue queue are saved.
- Library/university construction is disabled; fort-based research preserves existing upgrade rules and legacy queues. Villagers work farms/timber, engineers use original modern citizen art and work the modern facilities. Stone upgrade uses mined metal directly. Standard infantry is excluded from new scenario armies, but historical units and other existing systems retain their art.
- Elite special forces gain modest health and speed, can explicitly fortify (same existing dug-in game damage modifier), and leave fortification on movement.
- Villager atlases are two separate 0 A.D.-derived WebPs with 320 total frames and 845,824 decoded pixels. See `past/VILLAGER-CREDITS.md`.
- Regression tests: `arrival.test.cjs`, `royal_encounter.test.cjs`, `expedition_economy.test.cjs`, campaign guard/mission handover, past units, settlement, demo polish, smoke. Headless engine tests do not substitute for real phone testing.

## Final historical roster
- All 13 unique historical atlases (including two unarmed villager variants) use 23,194,464 decoded pixels, under the 32M cap. Al-Qasim aliases the generic horseman sheet and displays three mounted figures with a small banner; no duplicate decode.
- Meghnadh Squad is named and only its point man's existing blue helmet band is recoloured to muted ochre using a bounded per-frame cache. No leader-specific stats or separate atlas.
- `final_art.test.cjs` verifies all loaded art tables, cache entries, aliases and credit lines.
- `python bharat/dev/offline_preview.py OUTPUT.html` creates the self-contained portable build, including all past artwork and embedded source/credit information. It retains the separate preview save namespace.

## Owner post-test corrections
- Unsecured historical villages do not show modern lorries. Visual traffic resumes at the corresponding secured village or after the Sindh alliance, without changing underlying goods/income.
- Historical Umayyad units use land-only movement, may still use land bridges, and migrate old boat flags back onto land. Historical combat uses arrow/spear/stone/dust effects without modern explosions.
- Divine controls are labelled Jai Chamunda and expose only Bolt and Mend; existing saved faith is preserved. The first-village dialogue adds the engineer/farmer collaboration and farmer gratitude.
- `owner_polish.test.cjs` checks vehicle gating, water restrictions, historical effects, and the revised menu/dialogue.

## Final visual refinement
- Applied the existing Singularity refinement approach: environment coherence (#21/#24), untouched cell preservation (#45), single objectives/compact controls (#13/#25/#33), objective markers (#69), easing (#15), lorry spacing (#88), and compact atlases (#83). No expansion to larger, visually sparse maps (#77).
- The original Devi shrine uses a separate transparent 132×180 WebP and appears in period settlements without changing footprint or mechanics. Source and attribution: `dev/temple/` and `past/TEMPLE-CREDITS.md`. Render source uses the existing Singularity `lf.py` lighting/camera helper; set the helper/output locations in the source before rendering with Blender. The texture packer expects the resulting temple-raw.png beside it.
- Period farms, timber buildings, old sandstone fortress and timber bridges remain historical until allied modernization. The translator, temple defense and village gratitude provide the story's first trust-building encounter.
- Reference-inspired village composition adds a cached decorative dirt-and-greenery ground texture, clustered courtyard homes, varied roof silhouettes and narrower earthen paths. No change to navigation, footprint, unit scale or settlement economics.

## Final editorial and carriage pass
- Original paired-horse covered carriage uses the same 16-bearing atlas conventions with an authentic horse walking gait. It is drawn only when both sisters are alive, near one another and being escorted; individual VIP coordinates, orders, health, selection, rescue rules and save schema remain intact. See `past/CARRIAGE-CREDITS.md`.
- First contact and translator now precede temple defence dialogue even for slow discovery; rescuers explain the existing royal guards before the wider alliance. Sisters' safety is credited at the expedition fort, and optional unread story recap survives the completion screens.
- No electrical wires/poles before village modernization; visual gating does not change the underlying grid. Locked engineers give meaningful construction feedback.
- `royal_carriage.test.cjs` covers pair eligibility and fallback states, dialogue ordering, correct rescue destination, utility wire gating and asset registration.

## Owner live-playtest corrections (draft, not published)
- All three opening narration cards must be continued before the game clock, enemy movement, and gameplay controls activate; save/resume preserves partial completion.
- First contact displays Sindhi in period-inspired Siddham with an embedded, open-licensed font (including old saved dialogue), and the translation remains unchanged. This is a historically plausible display approximation, not an exact attested script for Sindhi in 711.
- Map 1 first wave 18/22/26 and second 24/30/36 squads, Easy/Normal/Hard. Map 2 initial army and 170-unit cap stay unchanged; later waves grow by 30–40%. No player stat changes. Two Normal and one Hard playthrough passed enlarged Map 1 armies; Normal and Hard Map 2 wins also tested before integration.
- Dialogue and Jai Chamunda controls share a responsive layout with separate rails at phone and laptop widths; story action targets minimally 44px.
- Cinematic opening montage uses the already-locked story gate and original game map: three distinct framing shots with dark dissolves, chapter tag, optional manually invoked camera focus of revealed narrative subjects during play. No forced camera movement in battle; touch/scroll/keys cancel, reduced-motion snaps. See narrative reference notes.
- Refined bridge deck and original terrain masking with individual timber planks, weathered grain, pegged side beams, stone-and-earth approaches and restrained shadows. The path/collision geometry remains identical.
- Campaign production narrowed to Paras, scout, missile team, helicopter, engineers and support logistics; tanks, artillery and SAMs are not available in new campaign starts. Original assets, unrestricted test-ground art and old saved units/queues remain. Sindhi spearmen, archers and elephants become trainable after the alliance. Operational oil well triggers the scout, missile-team and helicopter reinforcement and engineer story beat.
- Existing helicopter can visually deploy nearby Paras with two restrained rope silhouettes. Requires the actual available aircraft and visible dry destination, preserves the existing cooldown, does not duplicate any logical helicopter, and safely resumes from saved deployment. Existing SF parachute animation remains in the testing ground.
- Scenario-specific help now describes this smaller expedition rather than the full Singularity military tree.
- Regression additions: `opening_gate.test.cjs`, `invasion_scale.test.cjs`, `cinematic_story.test.cjs`, `expedition_roster.test.cjs`, `para_rope.test.cjs`. PWA cache 29; draft publication only when owner approves.

## Rescue guidance hotfix (draft v10)
- Mixed-army formation can settle Paras just beyond the original 75-unit contact radius even after clearing the king's besiegers. Contact now tolerates 110 for the king and princesses, but requires living Paras and still requires the same guard victory. Subsequent escort movement stays unchanged. Actual mixed-army order tests reproduced and then resolved the issue.
- Split the rescue into five explicit goals: defeat besiegers/contact the king, escort to Expedition Fort, contact princesses, escort both to Expedition Fort, capture invading camp. The gold ring now marks the actual return destination; tapping the objective locates it without deselecting Paras.
- Updated king-safe and carriage dialogue to explain escort controls. `rescue_guidance.test.cjs` covers guard gating, initial contact, five stages, destination markers, legacy save reload and selection-safe hint. Cache 30; still draft only.

## v32 cinematic campaign and post-production (draft)
- Royal village moved to clear north bank; a period riverside settlement along the route communicates geography without extra production. A one-time pursuit of 24/30/36 Umayyad groups starts after princess contact, from existing camp; active chase is called out in the objective. No artificial capture timer; normal escort remained winnable. Old saves do not spawn new raid or bases retroactively.
- After reunion, the actual Sindhi 4 spear/3 bow/1 elephant rally has the requested villagers' line, then the two-stronghold finale (main camp 5200 HP and eastern outpost 3400 HP). New scenes have 24/32/40 outpost defenders. First capture does not win; both require all royal goals. Final epilogue closes the demo while leaving the future Bharat story open.
- Cinematic dialogue polish, restrained chapter and result typography, original in-card Qasim and rally vignettes use existing art without exposing fog. Fortified royal village uses original homes, shrine and low protective walls; shaded Umayyad tents and stakes replace flat placeholders. Flowering village jars/baskets and greenery details remain subtle.
- Mine now visually period stone/wood excavation, farms/timber work remain period even at HQ, with local worker depiction and dirt routes. Exact economy, jobs, income, resource gates, game balance and ore/oil links retained. Modern oil well remains story's key technological milestone.
- Normal actual runs both passed (Map1 124.1s, Map2 265.1s, all royals alive). Mixed-army contact, 30-group pursuit, 2-capture save/resume and 22 independent regression processes plus smoke passed. Hard rescues succeed but prolonged attack can still lose Dahir; no forced win. Cache 32. No sound, no live publication. Unit refinement studies documented separately in ART-POSTPRODUCTION.md.
