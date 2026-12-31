# Solaria World Map Blueprint

**Status:** First-pass regional structure; geography and progression are proposals for review, not finalized map data.  
**Target engine:** Existing pokeemerald-expansion engine in this repository.  
**Design reference:** `SOLARIA_MASTER.md`.

## 1. Design constraints
- Solaria is a large, Australia-inspired landmass.
- The first playable region contains four core biomes: Desert, Jungle, Volcanic Wastelands, and Monsoon Wetlands.
- The main campaign supports eight Gym Badges.
- The world should feel interconnected rather than like four isolated biome zones.
- Routes should allow backtracking and later traversal upgrades where practical.
- Weather, terrain, Origin Energies, regional variants, and habitat-based evolutions should be introduced through geography and story.
- The regional layout must leave room for optional subregions and later expansion.
- The Journey and Team story paths should use the same underlying world map where possible, with alternate access, events, dialogue, and missions rather than maintaining two separate continents.

## 2. Proposed macro-geography

The following is a planning arrangement only. It deliberately avoids assigning final map coordinates or town names before the route graph and level curve are approved.

| Region zone | Primary biome | Secondary features | Intended gameplay identity |
|---|---|---|---|
| Arid interior | Desert | Red-rock ranges, oasis chains, fossil beds, ancient ruins | Early-to-mid exploration, sand and dry-lightning conditions, ancient evolution lore |
| Green heartland | Jungle | Canopy forests, rivers, overgrown temples, hidden settlements | Dense branching routes, exploration tools, hidden paths, Verdant Origin research |
| Ashen highlands | Volcanic Wastelands | Obsidian fields, lava channels, ash plains, crater settlements | Hazard routes, fire/rock encounters, Scoria Origin facilities, Mokibi's sealed location |
| Eastern lowlands | Monsoon Wetlands | Floodplains, mangroves, storm channels, marsh settlements | Water traversal, changing weather, flood puzzles, Deluge Origin research |
| Coastal fringe | Transitional | Ports, beaches, cliffs, reefs, shipping lanes | Connects the continent, supports sea travel and interregional endgame routes |

The four major biomes should meet through transitional routes. Avoid hard biome borders where a river valley, foothills, scrubland, or coastal plain would create a more natural transition.

## 3. Progression structure

A non-linear regional silhouette can still support a readable eight-badge campaign. The recommended progression is a broad loop with optional branches that reconnect:

1. **Opening district:** starting settlement, introductory route, first encounter/tutorial sequence, and the Journey-versus-Team decision.
2. **First badge region:** accessible edge of the Desert; introduces dry climate and the first visible signs of unusual Pokémon behavior.
3. **Second badge region:** transition toward the Jungle; introduces dense-route navigation and the first Origin Energy clues.
4. **Third badge region:** deeper Jungle; introduces exploration gates, ancient sites, and the Verdant Origin thread.
5. **Fourth badge region:** central crossing toward the Volcanic Wastelands; raises the stakes around Halcyon and the proxy gang.
6. **Fifth badge region:** Volcanic Wastelands; introduces heat/ash hazards and the Scoria Origin thread.
7. **Sixth badge region:** coastal or highland transition; opens broader traversal and the main regional travel loop.
8. **Seventh badge region:** Monsoon Wetlands; introduces flood/weather systems and the Deluge Origin thread.
9. **Eighth badge region:** final regional approach; brings the four Origin Energy threads together before the League and climax.

This is a pacing proposal, not a locked Gym-type or town assignment. Gym types, leaders, town names, route numbers, and exact level bands remain undecided.

## 4. World connectivity rules
- Every required Gym should be reachable through the main campaign without optional legendary content.
- Each major biome should have at least one primary route chain and one optional exploration branch.
- Use caves, passes, river crossings, bridges, ferries, and coastal paths to connect zones.
- Traversal upgrades should open shortcuts and optional areas without making earlier routes obsolete.
- The map should support meaningful backtracking to earlier biomes after new traversal abilities or story flags are acquired.
- Place Pokémon Centers and healing access according to route length and expected encounter difficulty.
- Avoid long mandatory stretches with no healing, exits, or clear landmarks.
- Each Origin Energy facility should be a distinct story location, not simply a reskinned dungeon.

## 5. Story placement principles
- Halcyon Trust should be visible early as a credible humanitarian presence.
- Team Lockout should be encountered as a visible disruptive faction opposing the Gym/Elite Four structure; its anti-League objective must remain distinct from Halcyon's hidden agenda.
- Halcyon's Origin Institute facilities should appear as legitimate research or conservation sites before their true purpose is exposed.
- The four biome chapters should each reveal a different consequence of Origin Energy extraction.
- Mokibi's sealed volcanic location should be foreshadowed before the player can reach or free it.
- The final regional crisis should connect all four Origin Energy sites and the wider control network.

## 6. Proposed mapping work units
Build the world as a sequence of map clusters rather than attempting the whole continent at once:

| Work unit | Scope | Completion gate |
|---|---|---|
| A. Starting cluster | Starting settlement, first route, first encounter area, opening story location | Player can start, receive the first Pokémon, exit and re-enter, and save/load safely |
| B. First biome cluster | First Gym town, adjacent routes, first field landmark | Route connections and progression gates work in-game |
| C. Jungle cluster | Jungle town, canopy/river routes, first Origin site | Tileset and traversal tests pass |
| D. Volcanic cluster | Wasteland settlement, hazard routes, sealed legendary approach | Hazard rules and story gates pass |
| E. Wetland cluster | Wetland settlement, flood routes, Origin site | Weather and water traversal tests pass |
| F. League and late-game | Eighth Gym approach, League complex, postgame access | Full badge progression and endgame access pass |

## 7. Porymap and engine implementation notes
The current repository uses:
- `data/maps/map_groups.json` to define map groups and map membership.
- `data/maps/<MapName>/map.json` for map metadata, connections, warps, object events, coordinate events, and background events.
- `data/layouts/layouts.json` to register layout IDs, dimensions, tilesets, and binary file paths.
- `data/layouts/<LayoutName>/map.bin` and `border.bin` for the actual layout tile data.
- `src/data/region_map/region_map_sections.json` and its generated constants template for region-map section definitions.

A valid new map requires more than a JSON metadata file. Layout binaries must be generated/edited with the supported map workflow, and every referenced ID, tileset, script, map group, map section, and connection must resolve. The first implementation should be authored and checked in Porymap, then compiled before more maps are added.

## 8. Decisions required before map implementation
- [ ] Confirm the macro placement of the four biomes around the continent.
- [ ] Choose the starting settlement and its biome/transition zone.
- [ ] Name the eight Gym towns and determine the Gym order.
- [ ] Approve the main route loop and optional branches.
- [ ] Decide which traversal abilities gate each major shortcut.
- [ ] Set approximate level bands for each badge segment.
- [ ] Choose the first cluster for the playable vertical slice.
