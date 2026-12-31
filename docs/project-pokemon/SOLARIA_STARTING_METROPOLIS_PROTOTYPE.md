# Tsingy Spire City — Porymap Prototype Specification

**Status:** First implementation specification; district names and exact geometry remain provisional.  
**Target:** Existing pokeemerald-expansion project in this repository.  
**Official city name:** Tsingy Spire City.  
**Design anchor:** The starting city occupies the Madagascar-equivalent island position in the Indian Ocean, west of the Australia-inspired Solaria mainland. It is a major city, not a village.

## 1. Prototype objective

Create the first small, playable Solaria map cluster in the existing engine. The prototype should prove that the player can start inside a convincing urban environment, navigate a small section of the metropolis, enter essential buildings, encounter the opening story, and reach a controlled mainland-travel gate.

The first prototype is deliberately a vertical slice, not the entire metropolis or continent. Its map geometry should be expandable without discarding the initial work.

## 2. City structure

The metropolis is planned as a collection of connected exterior maps rather than one enormous map. This supports readable navigation, manageable Porymap editing, and later expansion.

| District / map role | Purpose | Prototype priority |
|---|---|---|
| Civic & Residential Quarter | Player home, opening streets, neighborhood life, first rival encounter | **Phase 1** |
| Central Exchange | Pokémon Center, Poké Mart, public square, transit signage | **Phase 1** |
| Waterfront & Harbor | Docks, passenger terminal, mainland ferry gateway | Phase 2 |
| Old City / Cultural Quarter | Museum, archives, historic architecture, early regional lore | Phase 3 |
| Research & Civic Campus | Halcyon-facing public institution and later story access | Phase 3 |
| Outer Ring / Coastal Promenade | Scenic boundary, city approaches, optional shops and side activities | Phase 4 |

These are functional district labels; district names remain provisional. Tsingy Spire City is the approved city name.

## 3. First playable map cluster

Build the opening as a compact connected cluster:

1. **Starting City — Residential/Civic map:** Player spawn, home entrance, neighborhood streets, opening NPCs, rival introduction, and the first story trigger.
2. **Player Home interior:** Arrival scene and initial movement tutorial if required by the selected opening sequence.
3. **Central Exchange map:** Pokémon Center and Poké Mart entrances, plaza, and a clear route back to the residential quarter.
4. **Pokémon Center interior:** Standard healing/service functionality.
5. **Poké Mart interior:** Standard shop functionality.

The first prototype may temporarily gate the waterfront and all mainland exits. The harbor should be represented in the city plan and connected in a later phase, not faked with a nonfunctional exit.

### Initial navigation graph

`Residential/Civic ↔ Central Exchange`

`Residential/Civic ↔ Player Home`

`Central Exchange ↔ Pokémon Center`

`Central Exchange ↔ Poké Mart`

Later extension:

`Central Exchange ↔ Waterfront/Harbor ↔ Mainland Arrival`

The player should always be able to return to the residential quarter and central services after the opening sequence.

## 4. Suggested spatial composition

Use a broad coastal-island city silhouette. The first two maps should establish the city's scale through distant streets, skyline/building clusters, waterfront glimpses, and visible roads that imply districts beyond the playable boundary.

- Residential/Civic should be a medium-sized exterior map with several street segments, a small neighborhood green, the player's home, and at least one visible blocked continuation toward the wider city.
- Central Exchange should be a denser, more public-facing map with a central plaza and clearly legible building entrances.
- Keep major roads aligned at map boundaries so later districts can attach cleanly.
- Reserve one obvious east/southeast or coastal-facing corridor for the eventual harbor connection; exact compass orientation is subject to the regional map composition.
- Use the existing engine's established map dimensions and connection conventions as a technical reference, but do not copy Hoenn's map IDs, region identifiers, or story scripts into Solaria.

## 5. Story and progression hooks

The first cluster should support, but not prematurely implement, these story beats:

- Establish the player’s home and everyday life in a major city.
- Introduce the rival naturally in a public or neighborhood space.
- Present the Journey-versus-Team decision only when the story is ready for it.
- Keep the two paths on the same physical city map; branch through flags, dialogue, missions, and access changes rather than duplicate maps.
- Introduce Team Lockout as a visible local presence only when the opening script calls for it.
- Keep Halcyon Trust's public-facing presence plausible and non-villainous in the opening.
- Gate the harbor/mainland trip behind the opening progression flag.

Do not add placeholder dialogue, unapproved faction leaders, or unfinalized player-choice mechanics simply to populate the prototype.

## 6. Porymap and engine implementation sequence

### Phase 0 — Technical preparation
- Confirm the current development branch and clean baseline.
- Inspect the exact map JSON, map-group registration, layout metadata, map-section registration, object-event conventions, and available tileset assets.
- Identify which existing tileset assets can support a temporary blockout without changing their ownership or silently redefining their visual style.
- Confirm the Porymap version and project configuration used by the local workspace.

### Phase 1 — Greybox opening cluster
- Create the Residential/Civic and Central Exchange exterior layouts in Porymap.
- Create or adapt only the minimum required interiors.
- Register maps and layouts using the repository's current conventions.
- Add only the essential warps, map connections, spawn point, and simple placeholder NPC events.
- Compile and open the maps in Porymap; verify connections, warps, collision, elevations, and map dimensions.
- Build the ROM and test entering, leaving, saving, and reloading the cluster.

### Phase 2 — Harbor connection
- Add the waterfront/harbor map and passenger terminal.
- Add a gated mainland arrival map once the mainland's first playable route has been specified.
- Verify the player can travel out and return without losing story state.

### Phase 3 — Visual pass
- Replace temporary blockout tiles with the approved Solaria urban tileset.
- Establish city palette, architecture language, signage, street furniture, and waterfront identity.
- Add detail only after navigation and collision are stable.

## 7. Technical constraints and safeguards

- Preserve the existing pokeemerald-expansion engine and all unrelated Hoenn content.
- Work only on `development/solaria-foundation`; never modify `legacy-backup`.
- Do not create map JSON in isolation and call it a working map. Layout binaries, registrations, constants, assets, connections, and scripts must all agree.
- Do not invent binary layout data or tileset identifiers. Use Porymap to author valid layouts.
- Avoid modifying shared engine systems until the map prototype demonstrates a specific need.
- Keep each phase in a small, reviewable commit and retain a buildable baseline.

## 8. Prototype acceptance checklist

- [ ] Player spawns in the city, not on a rural route.
- [ ] The opening exterior reads as part of a major metropolis.
- [ ] Player can enter and exit the home.
- [ ] Residential/Civic and Central Exchange connect in both directions.
- [ ] Pokémon Center and Poké Mart warps work.
- [ ] Collision prevents walking through buildings, walls, water, and blocked streets.
- [ ] Map names, warps, and connections behave correctly in-game.
- [ ] Save/load preserves the player's position and opening progression.
- [ ] The harbor extension can be attached without rebuilding the first two maps.

## 9. Decisions intentionally left open

- Official city and district names.
- Exact island coastline and city orientation.
- Exact map dimensions and number of maps per district.
- Final Solaria urban tileset and palette.
- Whether the opening home is a standalone map or part of a multi-floor residence.
- The precise Journey-versus-Team decision scene and its story flag architecture.
- Mainland arrival location and first biome.

These decisions should be settled against the concept map and the first Porymap greybox, not guessed in code.
