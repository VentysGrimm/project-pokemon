#!/usr/bin/env python3
"""Validate and export the Solaria starter-home 12x10 semantic layouts.

CSV output is a tile-placement guide. It is intentionally not written as a
Porymap map.bin: that binary must be generated from verified metatile IDs.
"""
from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parent
SPEC = ROOT / "starter_home.json"
SYMBOLS = {
    "W": "perimeter wall",
    "F": "walkable interior floor",
    "D": "front door threshold",
    "S": "staircase",
    "L": "living-room furnishing zone",
    "K": "kitchen furnishing zone",
    "T": "table",
    "B": "bed",
    "P": "desk / PC",
    "C": "cabinet / decoration",
}

def main():
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    width = spec["tile_dimensions"]["width"]
    height = spec["tile_dimensions"]["height"]
    out = ROOT / "output"
    out.mkdir(exist_ok=True)

    for floor in ("ground", "upper"):
        name = spec["floors"][floor]["map_name"]
        rows = spec["floors"][floor]["grid"]
        if len(rows) != height:
            raise ValueError(f"{name}: expected {height} rows, got {len(rows)}")
        for y, row in enumerate(rows):
            if len(row) != width:
                raise ValueError(f"{name}: row {y} expected {width} columns, got {len(row)}")
            unknown = set(row) - SYMBOLS.keys()
            if unknown:
                raise ValueError(f"{name}: unknown symbols {sorted(unknown)}")

        with (out / f"{name}.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["x", "y", "symbol", "meaning"])
            for y, row in enumerate(rows):
                for x, symbol in enumerate(row):
                    writer.writerow([x, y, symbol, SYMBOLS[symbol]])

        print(f"Validated {name}: {width}x{height}; {width * height} cells")

if __name__ == "__main__":
    main()
