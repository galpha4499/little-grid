# The Singularity: Earth

## Vision

One unified game in one persistent world. Industry, military, worship and the divine hand, cities, AI and geopolitics run together, with no separate modes. The earlier modes were experiments. Little Grid and The Singularity stay preserved as standalone games.

- The setting is a scaled 3D Earth with the USA and the BRICS countries.
- Other countries act like small city-states to trade with or take over.
- The first scenario is a USA and China race to the data centre singularity.
- Industry grows slowly, from belts and factories up to data centres.
- AI and nuclear weapons are powerful but must not unbalance play.
- An integrated version should be playable early, even if limited to one region.
- Keep it simple first and refine later. The map stays visible and menus stay out of the way.

## The game: `earth/`

Built on the existing Singularity, whose look, units, cities and controls are kept. The player is the United States and the rival is China. War, worship and AI run throughout.

The plague is a third side, hostile to both nations. On Normal it breaks out at 8:00. Hives rise in unowned country and send hordes at each nation in turn. Burning every hive ends an outbreak, and it can return twice. Nuclear strikes and rogue AI wake it early.

If the dead overrun China, the player must still burn the last hive to win.

## Next: factories

Bring the chain from `singularity-earth/` into this world: coal power, belts, refining, circuits and servers feeding the data centre. That Stage 1 page is the reference for the rules and stays playable until then.

## Balance

Plague numbers are in `ZED` in `earth/index.html`, and factory numbers are in `rules` in `singularity-earth/index.html`. This section records only the reasoning.

- An outbreak at 6:00 on Normal let the dead overrun a nation in half of ten unattended games. At 8:00 it happened in one of ten.

- One circuit factory exactly supplies one server factory.
- One server factory needs at least 20 minutes to make the 150 servers for the final stage. That stage then trains for at least 130 seconds. Hard, at 28 minutes, therefore rewards a second line.

## Open decisions for the owner

- Should a power shortage cause unrest in the player's cities once factories arrive?
- Which other countries should appear first?
