# Changelog

**English** | [简体中文](CHANGELOG.zh-CN.md)

All notable changes to *Yujing's Space Set* are recorded here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0] — 2026-11-28

First public release.

### Added

- Seven Apollo industries re-cut as multi-tile placeable objects:
  Electronics Factory (2×1), Chemical Purification Plant (3×1),
  Rocket Engine Factory (2×2), Lander Factory (2×2), Spacecraft Factory (2×3),
  Rocket Factory (3×4), Launch Complex (3×7).
- Launch Complex as a single 3×7 object with a 253-step animation cycle:
  side doors → main door (17 frames) → loaded crawler roll-out → hold →
  8-frame lift-off → empty crawler return → main door shuts.
- Cover column: four flat title tiles ("YUJING'S" / "SPACE" / "SET" / blank)
  giving the object menu a yellow heading row with the objects indented under
  an `Apollo` sub-category.
- English (`##grflangid 0x01`) and Simplified Chinese (`##grflangid 0x56`)
  language files.
- `LICENSE` — the unmodified GNU GPL v3 text — plus `NOTICE`, which carries the
  copyright holders, upstream provenance, seven-item change list and the
  source-code statement.
- `tools/fetch_license.py` to refresh `LICENSE` from the FSF reproducibly.
- `tools/make_dist.py` to assemble the BaNaNaS upload package in `dist/`
  (one `.grf` plus `readme.txt`, `license.txt`, `changelog.txt`).

### Changed

- `PAD-launch.png` re-quantised to the OpenTTD palette; the delivered file used
  a palette `nmlc` rejects. 43 of 44 colours mapped exactly, one approximated.
- `make_cover.py` labels switched to the new pack title, and
  `gen_apollo_objects.py` reused unchanged apart from the sprite sheets it
  reads.

### Removed

- Rare Earth Metal Mine, Sand Pit, and the unused Rocket Fuel Plant
  strings/sprites are not carried over from upstream.
- The unused `LC_ROCKET_CELLS` / `LC_ROCKET_STEPS` constants — dead after the
  roll-out was split into per-tile legs. Removing them leaves the compiled GRF
  byte-identical.

### Known issues

- The lift-off plume is a fixed set of 8 painted frames — OpenTTD cannot fade a
  sprite out, so the rocket leaves by climbing off the top of its own sprite
  rather than by dissolving.
- The rocket is drawn per tile, so a building north-west of the pad can clip
  its exhaust trail.
- The object is a static decoration: it carries no cargo and produces nothing.
