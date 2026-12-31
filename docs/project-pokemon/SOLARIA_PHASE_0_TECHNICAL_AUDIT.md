# Solaria Phase 0 — Technical Preparation Audit

**Audit date:** 2026-12-31  
**Repository:** `VentysGrimm/project-pokemon`  
**Branch inspected:** `development/solaria-foundation`  
**Inspected branch head:** `e6d0f27f8687d5750e4506118adeb35936db993b`  
**Scope:** Prepare the existing pokeemerald-expansion project for the Lemuria City opening-map prototype.

## 1. Baseline and safeguards

- The development branch exists and contains the current Solaria planning documents.
- The repository tree at the inspected branch head contains the existing pokeemerald-expansion engine and Hoenn map content.
- No Solaria map implementation is present in the inspected tree.
- All implementation work remains scoped to `development/solaria-foundation`.
- `legacy-backup` remains a protected recovery branch and must not be modified.
- A GitHub tree inspection confirms the committed remote tree; it cannot establish whether the user's local clone has uncommitted changes.

## 2. Confirmed map data conventions

### Map definitions

- Map definitions are individual JSON files at `data/maps/<MapName>/map.json`.
- Map-group membership and ordering are declared in `data/maps/map_groups.json`.
- The existing `SlateportCity` and `LittlerootTown` map JSON files demonstrate the schema for:
  - map ID and display name;
  - layout ID;
  - music, region and region-map section;
  - weather and map type;
  - map connections;
  - object events, warp events, coordinate events and background events.
- Map definitions reference named constants and scripts. New maps must not borrow Hoenn identifiers, scripts or map-section identifiers as if they were Solaria content.

### Layouts

- Layout metadata is registered in `data/layouts/layouts.json`.
- Each layout entry defines an ID, name, width, height, primary and secondary tilesets, binary file paths and layout version.
- Binary layout assets are stored under `data/layouts/<LayoutName>/`.
- The inspected tree confirms both `data/layouts/SlateportCity/map.bin` and `border.bin`, and the corresponding Littleroot Town binaries.
- Porymap must author or validate the actual layout and border binaries. Do not fabricate these binary files or create a map JSON without its corresponding registered layout assets.

### Region map sections

- Region-map section metadata is in `src/data/region_map/region_map_sections.json`.
- The repository also contains `src/data/region_map/region_map_sections.constants.json.txt` and `region_map_sections.json.txt`; inspect their generation/update conventions before adding Solaria constants.
- Existing section coordinates are Hoenn-specific. Solaria needs its own deliberate region-map treatment rather than reusing those coordinates.

### Tilesets

- Tileset declarations are implemented in `src/data/tilesets/headers.h`.
- Existing primary tilesets include `gTileset_General`; city-specific secondary tilesets include `gTileset_Slateport`, `gTileset_Rustboro`, `gTileset_Lilycove` and others.
- Existing tile image and metatile assets are present under `data/tilesets/primary/` and `data/tilesets/secondary/`.
- For a temporary greybox, select an existing compatible tileset only after checking it in the local Porymap workspace. Do not redefine or overwrite an existing tileset to represent Solaria.
- The final Solaria urban tileset remains a separate art task and should not be conflated with the greybox.

## 3. Porymap workspace status

- The repository tree does not expose an obvious project-specific Porymap configuration file or a pinned Porymap version.
- The user's local Porymap installation is the required visual authoring and validation surface.
- The exact local Porymap version and project-open configuration remain unverified by this remote repository audit.

## 4. Phase 0 result

<badge>Partially complete</badge>

The repository-side conventions needed to plan new map registrations and layouts are confirmed. The audit does not create maps or modify engine data.

Before Phase 1 map authoring, confirm the local editor setup:
1. Open the cloned `project-pokemon` repository root in Porymap.
2. Confirm Porymap opens the existing Hoenn maps and displays their tilesets/layouts without errors.
3. Report the Porymap version shown by the application.
4. Confirm the local checkout is on `development/solaria-foundation` and has no unrelated uncommitted edits.

## 5. Phase 1 implementation gate

Once the local editor setup is confirmed, author the first two exterior layouts in Porymap:

1. Lemuria City — Residential/Civic.
2. Lemuria City — Central Exchange.

The first playable cluster remains five maps as defined in `SOLARIA_STARTING_METROPOLIS_PROTOTYPE.md`: the two exteriors, player home, Pokémon Center and Poké Mart interiors.

Do not register incomplete maps or commit placeholder binaries. After Porymap saves valid layouts, integrate their map JSON, layout registrations, map-group entries, region-map metadata, required constants and event data in small reviewable commits. Then compile and validate the map cluster in Porymap and in-game.
