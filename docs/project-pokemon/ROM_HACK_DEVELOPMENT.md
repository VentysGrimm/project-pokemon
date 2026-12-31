# ROM-Hack Development Plan

## 1. Direction established in the planning conversations
The project aims to build a full Pokémon ROM hack with a new region, new Pokémon, and modern Pokémon mechanics. The gameplay direction is to include almost all modern Pokémon mechanics, while the graphics direction is a completely new pixel-art style inspired by GBA Pokémon.

The planning conversation moved toward using a fresh **pokeemerald-expansion** base rather than continuing to layer major changes onto an uncertain existing project. The conversation identified the current released version as the starting point and noted that the project compiled the last time it was checked. The exact release tag or commit SHA was not preserved in the available conversation summary; record it explicitly before implementation.

## 2. Repository and source-control workflow
The project conversations emphasized establishing a clean Git workflow and preserving the upstream history.

Recommended working model captured from that discussion:
- Use GitHub's fork/clone workflow rather than downloading a ZIP when commit history is needed.
- Keep the upstream source remote available for updates.
- Keep the project-owned repository as the origin for project work.
- Use feature branches for discrete changes.
- Build and test before merging.
- Review pull requests and changed files before accepting outside contributions.
- Keep upstream changes separate from Solaria-specific work so future engine updates can be evaluated deliberately.

A ZIP download does not preserve Git commit history and makes upstream merging and update work harder. Do not use a ZIP as the basis for a repository that needs to track upstream development.

### Git line-ending warnings
The conversation included Git warnings that LF would be replaced by CRLF in the working copy for several files. These are line-ending conversion warnings, not by themselves proof of a failed build or a fatal Git operation.

A separate “Git failed with a fatal error” message was also reported. The complete fatal error text and the command that triggered it are not present in the available material, so its cause cannot be diagnosed from the warning lines alone. Preserve the full terminal output when investigating it.

## 3. Staged implementation plan

| Stage | Goal | Expected outputs |
|---|---|---|
| 1. Scope lock and baseline | Confirm engine, exact base release/commit, supported mechanics, feature limits, and target Pokédex size | Project charter, feature list, asset list, technical constraints, reproducible clean build |
| 2. Region prototype | Block out Solaria's landmass, biomes, towns, routes, gates, and level curve | World map draft, route list, town list, badge order |
| 3. Core mechanics | Implement biome evolutions, weather regions, Origin Energy events, and Journey/Team flags | Scripts, event flags, test maps, evolution logic |
| 4. Pokédex implementation | Add species, stats, typings, movesets, abilities, cries, sprites, and Pokédex text | Working in-game species roster |
| 5. Story scripting | Build both player paths, Halcyon Trust reveal, legendary events, and rival arc | Playable story sequence |
| 6. Battle and balance | Tune encounters, boss teams, Gym levels, move availability, item economy, and difficulty | Balanced alpha |
| 7. Art pass | Create Pokémon and trainer sprites, overworld sprites, icons, tilesets, and UI edits | Consistent original visual identity |
| 8. QA and release preparation | Test progression, softlocks, dialogue, evolution requirements, save safety, and compatibility | Bug tracker, release candidate, release documentation |

## 4. Recommended stage-one completion criteria
Before building major features, record and verify:
- Exact upstream repository URL.
- Exact release tag and commit SHA used as the baseline.
- Project repository URL and default branch.
- The upstream remote and project origin remote.
- Compiler/toolchain versions and setup instructions.
- A clean build command and successful baseline build result.
- A known-good baseline ROM artifact kept out of Git if repository policy requires it.
- A repeatable way to compare project changes against upstream.

The prior conversation says the base compiled at the time, but that statement should be revalidated from a clean checkout. Do not infer a successful current build from an earlier local build.

## 5. Feature architecture principles

### Separate content from engine changes
Where practical, keep Solaria species data, maps, scripts, text, and assets organized separately from broad engine modifications. This makes upstream merges easier and helps identify which changes are project content versus engine infrastructure.

### Build mechanics as small vertical slices
For each new mechanic, implement one complete test case before expanding it. For example, prove one biome evolution from map condition through evolution prompt and save/load behavior before adding the full Eeveelution set.

### Preserve a playable baseline
Keep the project buildable after each stage. Introduce large features in reviewable increments, and avoid combining unrelated mechanics, assets, and story changes in a single pull request.

### Test both narrative paths
The Journey and Team routes should be tested independently for progression locks, flags, access to required items, Gym/mission order, and story-state consistency.

## 6. Outstanding technical decisions
- Exact pokeemerald-expansion release and commit SHA.
- Whether the intended target is the project repository project-pokemon, the earlier-mentioned project-solaria, or a clearly defined relationship between them.
- Exact Git remotes and branch policy.
- Exact modern mechanics to include and any exclusions.
- Pokédex capacity and data-structure constraints.
- Sprite formats, dimensions, palette and animation standards.
- Map/tileset workflow and asset licensing/credit requirements.
- CI build/test workflow and release artifact process.

## 7. Development log notes preserved from conversation context
The ROM-hacking discussion threads visible in the current workspace are titled:
- Pokémon ROM Hacking Programs
- Pokémon ROM Hacking Programs (1)
- Pokémon ROM Hacking Programs (2)
- Pokémon ROM Hacking Programs (3)

The visible summaries record these milestones: a clean Git workflow was requested; the project was reported to compile previously; pull requests and contribution history were reviewed; the user asked whether the repository was a fork; the possibility of starting from a fresh Emerald Expansion base was considered and selected; and the distinction between forking and downloading a ZIP was discussed.

The most recent visible report includes LF-to-CRLF warnings and a separate fatal Git error. This document preserves the known information but does not claim the error was resolved.
