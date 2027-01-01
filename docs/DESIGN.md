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

## The game: `earth-lite/`

This is the working copy. `earth/` is the version shared with friends (see `CLAUDE.md`).

Built on the existing Singularity, whose look, units, cities and controls are kept. The player is the United States and the rival is China. War, worship and AI run throughout.

The plague is a third side, hostile to both nations. On Normal it breaks out at 10:00. Hives rise in unowned country and send hordes at each nation in turn. Burning every hive ends an outbreak, and it can return twice. Nuclear strikes and rogue AI wake it early.

If the dead overrun China, the player must still burn the last hive to win.

### Industry and energy

Two industrial nations race to the Singularity, so industry and electricity are part of everything, for both sides.

- **Moving goods:** loose rock (metal ore and coal) rides on belts, oil runs in pipes, and crops, timber, circuits and servers go by lorry on a road. An underwater data centre is reached by cable. A farm, camp or mine earns nothing until it is joined to a storehouse, or to the factory or station that uses its goods. Each joins itself to the nearest one, and the player can change it. Each city needs a storehouse nearby.
- **Hatches and roads:** each works yard has fixed hatches, two on a side, and a belt meets one squarely. A storehouse keeps its front bays for lorries, which leave by road. Roads and lorries are scenery and do not affect the rules or the save.
- **Trade** happens at the storehouse. There is no market. A caravan sets out by itself for each pair of cities, up to six.
- **Electricity:** a power station makes 40 MW from coal. One coal mine with two citizens supplies it. Cities carry power across their own land and to neighbouring cities, and pylons reach further. A short grid slows everything on it.
- **Nuclear plant**, from the Modern Age: 120 MW with no coal. If it is destroyed, the ground around it burns.
- **Dark cities:** a city that has had light and loses it for 90 seconds turns restless. Its workers slow by 30%, growth stops and homes empty until the lights return.
- **Underwater data centre**, from the Modern Age with a dock: takes over from the one on land. It needs 12 MW rather than 20 and no land there, and gets its power through the dock. Ships and aircraft can reach it. Armies cannot.
- **Needs power:** auto plants, factories, airbases, silos, refineries, workshops, circuit and server factories, the data centre, the satellite buildings, the space elevator, and city shops, parks and clock towers. Farms, mines, barracks and libraries do not, so nobody can be locked out.
- **Chain:** mine, circuit factory, server factory, data centre. One of each keeps the next busy.
- **AI stages** use 4, 8, 14, 20 and 30 servers, as well as knowledge and power.

### Satellites and the space elevator

Seeing the whole map is the reward of a late programme, in three steps. Figures are in `ORBIT` in `earth-lite/index.html`.

- **Tracking station** (Modern Age) charts all the land, but no enemy movement. The satellites' pictures come down through it, so losing it closes the view.
- **Launch complex** (Information Age) launches up to three satellites. Each opens the whole map for 15 seconds in every minute.
- **Control centre** (after the first satellite) links three satellites, and the whole map then stays in view.
- **Space elevator** (Information Age, at sea within reach of a dock) halves the cost and time of every satellite while it has power. It costs about as much as one satellite, so it pays for itself on the second and third.
- The rival already sees the whole map, so satellites give it something else: while one is overhead it may aim a cruise missile at a launch site or power station, at most once every 150 seconds, and not on Easy unless attacked first.
- Colonising other planets is a later phase. Its art is kept in the library.

### Cities and space

- Homes are laid one at a time while there is food. Past ten homes a city needs electricity.
- Each age lets a city hold more, 16, 34, then 56 homes, and reach further out.
- Homes take real ground. Building there clears them, and the housing is lost.
- A full city stops growing, so more people need a new city. Civics and each new age raise the number allowed.

### Learning by playing

- **Tutorial:** seven short cards, with a ring on what to tap. It opens on a player's first game and can be skipped from every card. A step ends when the player has done it. China waits and the plague clock stands still until it is over. Started beside a game in progress, it runs as practice and never touches that game.
- The start page asks only for a name and a difficulty. The player always has Industry.
- One short goal shows at a time, and tapping it does the next step.
- A building joins the list once the one before it stands. This hides buttons only. The rules are the same for both sides.
- The testing ground opens everything, free and quick. It is never saved.

## Next

**The base comes first, then scenarios.** The owner wants a strong set of assets and rules, and then scenarios built on them, such as Russia and Ukraine, or China, Taiwan and semiconductors. A scenario should be data, not a new game: the nations, map, starting forces, supply lines and aims, on the same rules and artwork. New work on the base should keep that possible.

## Balance

Plague numbers are in `ZED`, power needs in `LOAD` and servers per AI stage in `NEED`, all in `earth-lite/index.html`. This section records only the reasoning.

- One circuit factory exactly supplies one server factory.
- The plague begins at 10:00 on Easy and Normal, and 8:00 on Hard, because building a power supply delays the first tanks.
- Slowing coal mines during a shortage would cause a blackout nobody could escape, so mines never need power.

## Open decisions for the owner

- Which other countries should appear first?
