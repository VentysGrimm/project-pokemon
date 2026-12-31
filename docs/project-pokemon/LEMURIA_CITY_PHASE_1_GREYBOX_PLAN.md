# Lemuria City — Phase 1 Greybox Map Plan

**Project:** Project Pokemon / Solaria  
**Repository:** `VentysGrimm/project-pokemon`  
**Target branch:** `development/solaria-foundation`  
**Porymap reported by developer:** 6.3.1 (`6c0da124`)  
**Qt runtime:** 6.9.0 (x86_64)  
**Porymap build date:** 2025-12-26

## Goal

Create the first walkable slice of Lemuria City, establishing the visual scale and navigation language of a major island metropolis. The first slice is a greybox: readable streets, building footprints, plazas, coast-facing urban edges and functional navigation. Final Solaria tileset art is a later pass.

## Map A — Lemuria City: Residential/Civic Quarter

**Proposed layout:** 40 × 40 metatiles.  
**Purpose:** Player spawn, opening story beats, home access and first view of the city's urban scale.

### Spatial plan

- Main public avenue runs east–west through the central band of the map.
- Player home sits on the western/northwestern residential block, visibly accessible from the street.
- A civic building or public notice frontage occupies the opposite side of the avenue to establish the district's institutional character.
- A small landscaped square or transit forecourt anchors the street intersection.
- North and south edges use continuation streets or controlled exits so the area reads as part of a larger city rather than an isolated village.
- The east edge connects to Central Exchange.
- Spawn point is on the public street immediately outside the player home, with a clear route toward the district's main avenue.

### Required gameplay elements

- Player-home entrance and return warp.
- Rival introduction staging area, initially represented by an unoccupied interaction location until the opening script is implemented.
- At least two non-blocking pedestrian routes through the district.
- One clear connection to Central Exchange.
- Collision and elevation checked for every walkable surface.

## Map B — Lemuria City: Central Exchange

**Proposed layout:** 48 × 40 metatiles.  
**Purpose:** The first major public hub, containing essential services and orienting the player toward the wider metropolis.

### Spatial plan

- A broad central plaza forms the map's visual and navigational anchor.
- Pokémon Center occupies a prominent plaza frontage with an obvious entrance.
- Poké Mart occupies a separate frontage across or adjacent to the plaza.
- A main boulevard continues east toward a future waterfront/transit district.
- The west edge connects back to Residential/Civic.
- Additional street mouths at the north and south edges imply larger city districts but remain gated or non-interactive in this first slice.
- Keep a continuous pedestrian loop around the plaza; avoid forcing the player through narrow dead ends.

### Required gameplay elements

- Pokémon Center exterior entrance and interior return warp.
- Poké Mart exterior entrance and interior return warp.
- Bidirectional connection to Residential/Civic.
- Clearly readable plaza circulation and collision.
- Reserved, non-blocking space for future NPCs, signage and story events.

## First playable cluster

The initial target remains five maps:

1. Lemuria City — Residential/Civic Quarter (exterior).
2. Player Home (interior).
3. Lemuria City — Central Exchange (exterior).
4. Pokémon Center (interior).
5. Poké Mart (interior).

The two exterior maps are the first Porymap authoring targets. Interior maps follow once the exterior navigation and building entrance positions are settled.

## Greybox art and layout rules

- Use a compatible existing tileset temporarily, selected by visual inspection in the installed Porymap workspace.
- Do not alter existing Hoenn tileset definitions or overwrite their assets.
- Use placeholder building footprints and road/plaza surfaces only where the selected tileset supports them.
- Do not create map JSON registrations until Porymap has saved valid layout and border binaries.
- Do not invent binary layout data, script labels, map constants or event IDs.
- Preserve space for a later custom Solaria urban tileset pass.

## Integration sequence

1. In Porymap, create and save the Residential/Civic layout and border.
2. Create and save the Central Exchange layout and border.
3. Reopen both maps to confirm Porymap loads the saved assets.
4. Capture screenshots of both layouts and note their selected primary/secondary tilesets.
5. Integrate map definitions, layout registrations, map-group membership, region-map metadata and constants using the repository's existing generation conventions.
6. Add entrances, warps, connections and minimal event data.
7. Build the ROM and test spawn, movement, transitions, collision, save/load and return warps.
8. Commit in small steps on `development/solaria-foundation`; never modify `legacy-backup`.

## Validation status

- **Porymap compatibility:** Confirmed by the developer on 2026-12-31. Existing Hoenn maps open and render correctly in Porymap 6.3.1 (`6c0da124`) with Qt 6.9.0 (x86_64).
- **Local Git state:** The active local branch and working-tree status have not yet been confirmed. Verify that the local checkout is on `development/solaria-foundation` and that the working tree is clean before authoring or committing map assets.

