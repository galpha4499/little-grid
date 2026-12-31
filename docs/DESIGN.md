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

The plague is a third side, hostile to both nations. On Normal it breaks out at 10:00. Hives rise in unowned country and send hordes at each nation in turn. Burning every hive ends an outbreak, and it can return twice. Nuclear strikes and rogue AI wake it early.

If the dead overrun China, the player must still burn the last hive to win.

### Industry and energy

Two industrial nations race to the Singularity, so industry and electricity are part of everything, for both sides.

- **Belts:** a farm, camp, mine or coal mine earns nothing until a belt joins it to a storehouse, or to the factory or station that uses its goods. Each city needs a storehouse nearby. Oil wells use a pipe. Each lays its own first belt, and the player can move it. China lays all of its own.
- **Hatches and roads:** each works yard has fixed hatches, two on a side, and a belt meets one squarely. A storehouse keeps its front bays for lorries, which leave by road. Roads and lorries are scenery and do not affect the rules or the save.
- **Trade** happens at the storehouse. There is no market. A caravan sets out by itself for each pair of cities, up to six.
- **Electricity:** a power station makes 40 MW from coal. One coal mine with two citizens supplies it. Cities carry power across their own land and to neighbouring cities, and pylons reach further. A short grid slows everything on it.
- **Needs power:** auto plants, factories, airbases, silos, refineries, workshops, circuit and server factories, the data centre, and city shops, parks and clock towers. Farms, mines, barracks and libraries do not, so nobody can be locked out.
- **Chain:** mine, circuit factory, server factory, data centre. One of each keeps the next busy.
- **AI stages** use 4, 8, 14, 20 and 30 servers, as well as knowledge and power.

### Cities and space

- Homes are laid one at a time while there is food. Past ten homes a city needs electricity.
- Each age lets a city hold more, 16, 34, then 56 homes, and reach further out.
- Homes take real ground. Building there clears them, and the housing is lost.
- A full city stops growing, so more people need a new city. Civics and each new age raise the number allowed.

### Learning by playing

- The start page asks only for a name and a difficulty. The player always has Industry.
- One short goal shows at a time, and tapping it does the next step.
- A building joins the list once the one before it stands. This hides buttons only. The rules are the same for both sides.
- The testing ground opens everything, free and quick. It is never saved.

## Next

Power demand that shapes strategy more: other fuels, and unrest during long blackouts.

## Balance

Plague numbers are in `ZED`, power needs in `LOAD` and servers per AI stage in `NEED`, all in `earth/index.html`. This section records only the reasoning.

- One circuit factory exactly supplies one server factory.
- The plague begins at 10:00 on Easy and Normal, and 8:00 on Hard, because building a power supply delays the first tanks.
- Slowing coal mines during a shortage would cause a blackout nobody could escape, so mines never need power.

## Open decisions for the owner

- Should a long blackout cause unrest in the player's cities?
- Which other countries should appear first?
