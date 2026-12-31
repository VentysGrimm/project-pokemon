#!/usr/bin/env python3
"""Validate and export the Solaria starter-home semantic tile grids.

The output is a planning CSV, not a Porymap map.bin. Numeric metatile IDs must
be mapped only after the interior tileset has been inspected in Porymap.
"""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent
WIDTH, HEIGHT = 12, 10
GRIDS = {
    "SolariaStarterHome_1F": [
        "WWWWWWWWWWWW", "WLLLLLLKKKWW", "WLLLLLLKKKWW",
        "WLLLLLFFFKWW", "WLLLFFFTTTWW", "WLLLFFFFFKWW",
        "WLLLLFFFFKWW", "WFFFFSSFFFFW", "WFFFFSSFFFFW",
        "WWWWDDWWWWWW",
    ],
    "SolariaStarterHome_2F": [
        "WWWWWWWWWWWW", "WBBBBBPPPPWW", "WBBBBBPPPPWW",
        "WBBBBBFFFFWW", "WCCCCCFFFFWW", "WCCCCCFFFFWW",
        "WFFFFFFFFFWW", "WFFFFSSFFFFW", "WFFFFSSFFFFW",
        "WWWWWWWWWWWW",
    ],
}

def main():
    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    for name, rows in GRIDS.items():
        if len(rows) != HEIGHT or any(len(row) != WIDTH for row in rows):
            raise ValueError(f"{name}: expected exactly {WIDTH}x{HEIGHT}")
        with (out / f"{name}.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["x", "y", "symbol"])
            for y, row in enumerate(rows):
                for x, symbol in enumerate(row):
                    writer.writerow([x, y, symbol])
        print(f"Validated {name}: {WIDTH}x{HEIGHT}")

if __name__ == "__main__":
    main()
