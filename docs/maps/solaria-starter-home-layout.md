# Solaria Starter Home — 12×10 floor plans

Coordinates are zero-based: x increases right, y increases down. Each floor is exactly 12 columns × 10 rows.

## Verified Emerald tileset pairing

The existing Hoenn starter-home maps use:
- Primary: `gTileset_Building`
- Secondary: `gTileset_BrendansMaysHouse`

This pairing is confirmed in `data/layouts/layouts.json` for both `LittlerootTown_BrendansHouse_1F` and `LittlerootTown_BrendansHouse_2F`. Those layouts are 11×9 and 9×8 respectively; Solaria's planned rooms deliberately remain 12×10.

## Ground floor (1F)

```
WWWWWWWWWWWW
WLLLLLLKKKWW
WLLLLLLKKKWW
WLLLLLFFFKWW
WLLLFFFTTTWW
WLLLFFFFFKWW
WLLLLFFFFKWW
WFFFFSSFFFFW
WFFFFSSFFFFW
WWWWDDWWWWWW
```

## Upper floor (2F)

```
WWWWWWWWWWWW
WBBBBBPPPPWW
WBBBBBPPPPWW
WBBBBBFFFFWW
WCCCCCFFFFWW
WCCCCCFFFFWW
WFFFFFFFFFWW
WFFFFSSFFFFW
WFFFFSSFFFFW
WWWWWWWWWWWW
```

## Legend

| Symbol | Meaning |
|---|---|
| W | Perimeter wall |
| F | Walkable interior floor |
| D | Front door threshold |
| S | Staircase |
| L | Living-room furnishing zone |
| K | Kitchen furnishing zone |
| T | Table |
| B | Bed |
| P | Desk / PC |
| C | Cabinet / decoration |

## Generator

Run from the repository root:

```sh
python tools/solaria-map-generator/generate.py
```

The script validates both 12×10 grids and writes one coordinate CSV per floor into `tools/solaria-map-generator/output/`. CSVs are tile-placement guides, not Porymap binary layouts.

## Remaining implementation

The next step is to inspect the selected tileset's metatile definitions and assign verified numeric metatile IDs. Only then should the generator emit Porymap-compatible `map.bin` and `border.bin` data, and the two maps be registered with reciprocal stair warps. No map binary or game map registration is created by this planning-stage generator.
