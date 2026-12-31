# Solaria World Map Blueprint

**Status:** First-pass regional structure; geography and progression are proposals for review, not finalized map data.  
**Target engine:** Existing pokeemerald-expansion engine in this repository.  
**Design reference:** `SOLARIA_MASTER.md`.

## 1. Design constraints
- Solaria is a large, Australia-inspired landmass.
- **The game begins in a major city positioned at the Madagascar-equivalent location on the world map.** This is a large urban starting hub, not a small starting town.
- The first playable region contains four core biomes: Desert, Jungle, Volcanic Wastelands, and Monsoon Wetlands.
- The main campaign supports eight Gym Badges.
- The world should feel interconnected rather than like four isolated biome zones.
- Routes should allow backtracking and later traversal upgrades where practical.
- Weather, terrain, Origin Energies, regional variants, and habitat-based evolutions should be introduced through geography and story.
- The regional layout must leave room for optional subregions and later expansion.
- The Journey and Team story paths should use the same underlying world map where possible, with alternate access, events, dialogue, and missions rather than maintaining two separate continents.

## 2. Starting location: Tsingy Spire City

The opening location is anchored to the real-world map position of Madagascar in the Indian Ocean, west of the Australia-inspired Solaria mainland. The major city on this island is officially named **Tsingy Spire City**. Represent it as a substantial island metropolis, not a rural village.

### Starting city design requirements
- The city is large enough to feel like a regional capital or major commercial center, with multiple distinct districts and several explorable city maps.
- The player begins inside the city. The first playable sequence should establish the urban environment, introduce the rival and key institutions, and lead into the Journey-versus-Team decision.
- Include essential early-game services in a readable central district: Pokémon Center, Poké Mart, residential area, public transport or harbor access, and the player's initial home or equivalent starting point.
- Give the city a clear waterfront/harbor identity because of its island setting and its relationship to the Solaria mainland.
- The city should connect to the mainland through a deliberate travel gate, such as a ferry or other story-controlled transport.
- Early exploration should remain accessible and paced for a first-time player despite the city's scale. Use district gates and story events to guide the player without making the city feel artificially empty.
- District names, exact map count, and transport method remain undecided.

### Opening progression
1. Begin in the starting city, not on a rural route.
2. Introduce the player's home life and the city's everyday activity.
3. Establish the rival and the early story conflict.
4. Present the Journey-versus-Team choice as a major player decision.
5. Unlock the first outbound route or harbor connection after the opening sequence.
6. Move the player toward the first mainland biome and the first Gym chapter.

The first mainland biome and the exact badge order remain open design decisions; the starting city location does not force the first Gym to be in the Desert.

## 3. Proposed macro-geography

The following is a planning arrangement only. It deliberately avoids assigning final map coordinates or town names before the route graph and level curve are approved.

| Region zone | Primary biome | Secondary features | Intended gameplay identity |
|---|---|---|---|
| Starting island | Urban/coastal | Major harbor, waterfront, residential and commercial districts, surrounding coastal routes | Opening hub, player introduction, rival setup, Journey/Team decision, mainland gateway |
| Arid interior | Desert | Red-rock ranges, oasis chains, fossil beds, ancient ruins | Early-to-mid exploration, sand and dry-lightning conditions, ancient evolution lore |
| Green heartland | Jungle | Canopy forests, rivers, overgrown temples, hidden settlements | Dense branching routes, exploration tools, hidden paths, Verdant Origin research |
| Ashen highlands | Volcanic Wastelands | Obsidian fields, lava channels, ash plains, crater settlements | Hazard routes, fire/rock encounters, Scoria Origin facilities, Mokibi's sealed location |
| Eastern lowlands | Monsoon Wetlands | Floodplains, mangroves, storm channels, marsh settlements | Water traversal, changing weather, flood puzzles, Deluge Origin research |
| Coastal fringe | Transitional | Ports, beaches, cliffs, reefs, shipping lanes | Connects the continent, supports sea travel and interregional endgame routes |

The four major biomes should meet through transitional routes. Avoid hard biome borders where a river valley, foothills, scrubland, or coastal plain would create a more natural transition.

## 4. Progression structure

A non-linear regional silhouette can still support a readable eight-badge campaign. The recommended progression is a broad loop with optional branches that reconnect:

1. **Opening city:** starting island metropolis, introductory city districts, first story sequence, rival introduction, and the Journey-versus-Team decision.
2. **Mainland arrival:** first outbound travel connection and first mainland route; introduce the first wild encounters and the region's environmental identity.
3. **First badge region:** accessible biome edge; introduces local climate and the first visible signs of unusual Pokémon behavior.
4. **Second badge region:** transition toward a neighboring biome; introduces denser route navigation and the first Origin Energy clues.
5. **Third badge region:** deeper biome exploration; introduces ancient sites and the first major Origin thread.
6. **Fourth badge region:** central crossing toward the Volcanic Wastelands; raises the stakes around Halcyon and Team Lockout.
7. **Fifth badge region:** Volcanic Wastelands; introduces heat/ash hazards and the Scoria Origin thread.
8. **Sixth badge region:** coastal or highland transition; opens broader traversal and the main regional travel loop.
9. **Seventh badge region:** Monsoon Wetlands; introduces flood/weather systems and the Deluge Origin thread.
10. **Eighth badge region:** final regional approach; brings the four Origin Energy threads together before the League and climax.

This is a pacing proposal, not a locked Gym-type or town assignment. Gym types, leaders, town names, route numbers, and exact level bands remain undecided.

## 5. World connectivity rules
- Every required Gym should be reachable through the main campaign without optional legendary content.
- The starting island must have a clear, reliable connection to the mainland, with travel availability controlled by opening-story progression.
- Each major biome should have at least one primary route chain and one optional exploration branch.
- Use caves, passes, river crossings, bridges, ferries, and coastal paths to connect zones.
- Traversal upgrades should open shortcuts and optional areas without making earlier routes obsolete.
- The map should support meaningful backtracking to earlier biomes after new traversal abilities or story flags are acquired.
- Place Pokémon Centers and healing access according to route length and expected encounter difficulty.
- Avoid long mandatory stretches with no healing, exits, or clear landmarks.
- Each Origin Energy facility should be a distinct story location, not simply a reskinned dungeon.

## 6. Story placement principles
- Halcyon Trust should be visible early as a credible humanitarian presence.
- Team Lockout should be encountered as a visible disruptive faction opposing the Gym/Elite Four structure; its anti-League objective must remain distinct from Halcyon's hidden agenda.
- Halcyon's Origin Institute facilities should appear as legitimate research or conservation sites before their true purpose is exposed.
- The four biome chapters should each reveal a different consequence of Origin Energy extraction.
- Mokibi's sealed volcanic location should be foreshadowed before the player can reach or free it.
- The final regional crisis should connect all four Origin Energy sites and the wider control network.

## 7. Proposed mapping work units
Build the world as a sequence of map clusters rather than attempting the whole continent at once:

| Work unit | Scope | Completion gate |
|---|---|---|
| A. Starting city cluster | Several city districts, player home, service district, harbor, opening story locations | Player can start in the city, complete opening choice, access services, leave and return, and save/load safely |
| B. Mainland arrival cluster | Arrival port, first route, first encounter area, first field landmark | Travel connection and progression gates work in-game |
| C. First biome cluster | First Gym town, adjacent routes, first Origin site | Route connections and progression gates work in-game |
| D. Jungle cluster | Jungle town, canopy/river routes, first Origin site | Tileset and traversal tests pass |
| E. Volcanic cluster | Wasteland settlement, hazard routes, sealed legendary approach | Hazard rules and story gates pass |
| F. Wetland cluster | Wetland settlement, flood routes, Origin site | Weather and water traversal tests pass |
| G. League and late-game | Eighth Gym approach, League complex, postgame access | Full badge progression and endgame access pass |

## 8. Porymap and engine implementation notes
The current repository uses:
- `data/maps/map_groups.json` to define map groups and map membership.
- `data/maps/<MapName>/map.json` for map metadata, connections, warps, object events, coordinate events, and background events.
- `data/layouts/layouts.json` to register layout IDs, dimensions, tilesets, and binary file paths.
- `data/layouts/<LayoutName>/map.bin` and `border.bin` for the actual layout tile data.
- `src/data/region_map/region_map_sections.json` and its generated constants template for region-map section definitions.

A valid new map requires more than a JSON metadata file. Layout binaries must be generated/edited with the supported map workflow, and every referenced ID, tileset, script, map group, map section, and connection must resolve. The first implementation should be authored and checked in Porymap, then compiled before more maps are added.

## 9. Decisions required before map implementation
- [ ] Name the starting island; its major city is Tsingy Spire City.
- [ ] Define the city's districts and approximate number of individual maps.
- [ ] Confirm the exact harbor/mainland travel method and opening unlock.
- [ ] Confirm the macro placement of the four biomes around the continent.
- [ ] Choose the starting settlement and its biome/transition zone.
- [ ] Name the eight Gym towns and determine the Gym order.
- [ ] Approve the main route loop and optional branches.
- [ ] Decide which traversal abilities gate each major shortcut.
- [ ] Set approximate level bands for each badge segment.
- [ ] Choose the first cluster for the playable vertical slice.
