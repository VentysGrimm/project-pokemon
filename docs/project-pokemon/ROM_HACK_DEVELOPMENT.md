# ROM-Hack Development Plan

## 1. Direction established in the planning conversations
The project aims to build a full Pokémon ROM hack with a new region, new Pokémon, and modern Pokémon mechanics. The gameplay direction is to include almost all modern Pokémon mechanics, while the graphics direction is a completely new pixel-art style inspired by GBA Pokémon.

The project uses the existing **pokeemerald-expansion engine already present in this repository**. Preserve that engine and its current configuration. Do not replace it, migrate to another base, or reset the repository as part of Solaria development.

## 2. Repository and source-control workflow
- Repository: `VentysGrimm/project-pokemon`.
- Active development branch: `development/solaria-foundation`.
- Backup branch: `legacy-backup`. Treat this as a protected recovery point; do not develop on or rewrite it.
- Keep project work on the development branch until it is ready for review.
- Make changes in small, reviewable commits and keep the project buildable.
- Use the existing GitHub Actions build workflow as the primary remote build signal.
- The local Porymap installation is the visual map editor and validation surface; repository edits do not substitute for opening and inspecting maps locally.

## 3. Staged implementation plan

| Stage | Goal | Expected outputs |
|---|---|---|
| 1. Baseline and technical inventory | Preserve the current engine, identify generated data formats, confirm build workflow and tooling | Baseline record, verified build, map/species implementation notes |
| 2. Region prototype | Block out Solaria's landmass, four biomes, towns, routes, gates, and level curve | World map blueprint, route graph, town list, badge order |
| 3. Core mechanics | Implement biome evolutions, weather regions, Origin Energy events, and Journey/Team flags | Scripts, event flags, test maps, evolution logic |
| 4. Pokédex implementation | Add species, stats, typings, movesets, abilities, cries, sprites, and Pokédex text | Working in-game species roster |
| 5. Story scripting | Build both player paths, Halcyon Trust reveal, legendary events, and rival arc | Playable story sequence |
| 6. Battle and balance | Tune encounters, boss teams, Gym levels, move availability, item economy, and difficulty | Balanced alpha |
| 7. Art pass | Create Pokémon and trainer sprites, overworld sprites, icons, tilesets, and UI edits | Consistent original visual identity |
| 8. QA and release preparation | Test progression, softlocks, dialogue, evolution requirements, save safety, and compatibility | Bug tracker, release candidate, release documentation |

## 4. Feature architecture principles

### Separate content from engine changes
Where practical, keep Solaria species data, maps, scripts, text, and assets organized separately from broad engine modifications. This makes future engine maintenance easier and helps identify project content versus infrastructure changes.

### Build mechanics as small vertical slices
For each new mechanic, implement one complete test case before expanding it. For example, prove one biome evolution from map condition through evolution prompt and save/load behavior before adding the full Eeveelution set.

### Preserve a playable baseline
Keep the project buildable after each stage. Introduce large features in reviewable increments, and avoid combining unrelated mechanics, assets, and story changes in a single pull request.

### Test both narrative paths
The Journey and Team routes should be tested independently for progression locks, flags, access to required items, Gym/mission order, and story-state consistency.

## 5. Current technical inventory (2026-12-31)
- The repository contains the pokeemerald-expansion codebase and its existing Hoenn map content.
- Porymap map definitions are stored as JSON under `data/maps/<MapName>/map.json`.
- Map groups are configured in `data/maps/map_groups.json`.
- Layout metadata is stored in `data/layouts/layouts.json`.
- Layout tile data and border data are binary files under `data/layouts/<LayoutName>/`.
- Region-map section metadata is maintained under `src/data/region_map/`.
- Existing map JSON references layout IDs, map-section IDs, music IDs, weather constants, map types, and object/event scripts. A new map cannot be made playable by adding JSON alone; its layout binaries, registration, constants, assets, and connections must also be valid.
- No Solaria map implementation has been added in this initial development pass.
- The active branch head at the start of this pass was `195377889d9745bdb1cbd4ce042d65dd82392da2`.

## 6. First implementation sequence
1. Finalize a macro-level Solaria geography and progression graph in the world-map blueprint.
2. Choose the first playable vertical slice (recommended: starting settlement, opening route, first wild encounters, starter selection, and first story beat).
3. Build the required Porymap layouts and tileset assets for that slice.
4. Register the maps, layouts, map sections, connections, scripts, and encounter data.
5. Build the ROM and inspect the maps in Porymap; only then expand outward.

## 7. Outstanding technical decisions
- Exact Solaria town names, route names, map geometry, and eight-Gym order.
- Exact Gym types and themes.
- Final starter roster and names, typings, stats, abilities, and evolution methods.
- Final Pokédex size and species numbering.
- Exact rules and UI for Origin Energies and biome evolution.
- Journey-versus-Team route differences and convergence.
- Official villain gang name, leader, and detailed Halcyon Trust reveal sequence.
- Exact modern mechanics to include and any exclusions.
- Sprite formats, dimensions, palette and animation standards.
- Map/tileset workflow and asset licensing/credit requirements.
- CI build/test workflow and release artifact process.

## 8. Historical planning notes
Earlier planning notes discussed starting from a fresh expansion base and tracking upstream history. The current implementation decision supersedes any suggestion to replace the engine already in this repository: preserve the current engine and build Solaria on top of it. Historical Git line-ending warnings and a reported fatal Git error were not sufficiently documented to diagnose; preserve full terminal output if they recur.
