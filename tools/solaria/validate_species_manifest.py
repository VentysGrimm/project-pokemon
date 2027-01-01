#!/usr/bin/env python3
"""Audit design-manifest entries against pokeemerald species registrations and art."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = ROOT / "tools" / "solaria" / "species_manifest.json"
REQUIRED_GRAPHICS = ("anim_front.png", "back.png", "icon.png", "normal.pal", "shiny.pal")


def load_manifest() -> dict:
    try:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read {MANIFEST_PATH.relative_to(ROOT)}: {exc}") from exc
    if manifest.get("schema_version") != 1 or not isinstance(manifest.get("species"), list):
        raise ValueError("Manifest must use schema_version 1 and contain a species array.")
    return manifest


def audit(manifest: dict) -> tuple[list[str], list[str]]:
    constants_path = ROOT / "include" / "constants" / "species.h"
    info_root = ROOT / "src" / "data" / "pokemon"
    constants_text = constants_path.read_text(encoding="utf-8") if constants_path.exists() else ""
    info_files = [info_root / "species_info.h", *sorted((info_root / "species_info").glob("*.h"))]
    info_text = "\n".join(path.read_text(encoding="utf-8") for path in info_files if path.exists())

    errors: list[str] = []
    findings: list[str] = []
    seen_symbols: set[str] = set()
    seen_names: set[str] = set()
    symbols = {
        match.group(1)
        for match in re.finditer(r"^\\s*(SPECIES_[A-Z0-9_]+)\\s*=", constants_text, re.MULTILINE)
    }

    for entry in manifest["species"]:
        symbol = entry.get("symbol", "")
        name = entry.get("name", "")
        slug = entry.get("slug", "")
        types = entry.get("types", [])
        if not isinstance(symbol, str) or not re.fullmatch(r"SPECIES_[A-Z0-9_]+", symbol):
            errors.append(f"Invalid species symbol: {symbol!r}")
            continue
        if symbol in seen_symbols:
            errors.append(f"Duplicate species symbol: {symbol}")
        if not isinstance(name, str) or not name or name in seen_names:
            errors.append(f"Missing or duplicate species name: {name!r}")
        if not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9_]+", slug):
            errors.append(f"Invalid graphics slug for {name}: {slug!r}")
        if not isinstance(types, list) or not types or any(
            not isinstance(value, str) or not re.fullmatch(r"[A-Z][A-Z0-9_]*", value)
            for value in types
        ):
            errors.append(f"Invalid type list for {name}: {types!r}")
        seen_symbols.add(symbol)
        seen_names.add(name)

        missing: list[str] = []
        if symbol not in symbols:
            missing.append("species constant")
        if not re.search(rf"\\[\\s*{re.escape(symbol)}\\s*\\]\\s*=", info_text):
            missing.append("SpeciesInfo entry")

        graphics_dir = ROOT / "graphics" / "pokemon" / slug
        absent_graphics = [
            filename for filename in REQUIRED_GRAPHICS if not (graphics_dir / filename).is_file()
        ]
        if absent_graphics:
            missing.append("graphics: " + ", ".join(absent_graphics))

        findings.append(
            f"{name} ({symbol}): " + ("registered" if not missing else "missing " + "; ".join(missing))
        )
        open_items = entry.get("open_design_items", [])
        if open_items:
            findings.append("  Design decisions still open: " + "; ".join(open_items))

    manifest_symbols = {entry.get("symbol") for entry in manifest["species"]}
    for entry in manifest["species"]:
        target = entry.get("evolves_to")
        if target and target not in manifest_symbols:
            errors.append(f"{entry.get('name', '<unnamed>')} evolves_to unknown manifest symbol {target}")

    return errors, findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--strict",
        action="store_true",
        help="return failure while any game registration or required art is missing",
    )
    args = parser.parse_args()

    try:
        manifest = load_manifest()
        errors, findings = audit(manifest)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    print(f"Solaria species audit — {manifest.get('region', 'unknown region')}")
    for finding in findings:
        print(f"- {finding}")
    if errors:
        print("Manifest errors:")
        for error in errors:
            print(f"- {error}")
        return 2

    incomplete = any("missing " in finding for finding in findings)
    if args.strict and incomplete:
        print("Strict audit failed: species integration is incomplete.", file=sys.stderr)
        return 1
    print("Manifest structure: valid")
    if incomplete:
        print("Integration status: work in progress (use --strict to enforce completion)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
