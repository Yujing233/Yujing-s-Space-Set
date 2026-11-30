# Yujing's Space Set

**English** | [简体中文](README.zh-CN.md)

The **Apollo Rocket Industry Set** (AIRS) rebuilt as *placeable objects* for OpenTTD.

This NewGRF gives you the same buildings in AIRS as objects: you place them
wherever you like, and one of them — the Launch Complex — runs a full animated
launch rollout on a timer.

- **Artwork**: © 2019 Erato Nysiad, from the Apollo Rocket Industry Set
- **Launch sprite sheet (`PAD-launch.png`), object code, animation
  sequencing, build scripts, translations**: © 2026 Yujing

---

## Launch Complex animation

A 253-step looping animation (`animation_speed: 4`, i.e. 16 ticks per step, so
one full cycle is about 1.8 game months). In order:

1. **idle** — doors shut (87 steps)
2. **side doors** slide open (3 steps)
3. **main door** opens, 17 frames; the side doors shut during it
4. **roll-out** (58 steps) — the crawler carries the rocket out of the
   assembly building along the track, across the ramp, and onto the pad
5. **hold** (6 steps) — the rocket stands on the pad
6. **lift-off** (8 steps) — the rocket climbs and leaves the screen, with the
   exhaust plume left in the flame trench
7. **return** (58 steps) — the *empty* crawler drives back to the building
8. **main door shuts** (16 steps)

Steps 4 and 7 use two sprite variants: `MLPT.png` / `PAD.png` for the loaded
crawler, `MLPT-empty.png` / `PAD-empty.png` for the empty one. The lift-off
frames come from `PAD-launch.png`.

## Download

Download the latest
[release](https://github.com/Yujing233/Yujing-s-Space-Set/releases/latest):

- `yujing_space_set.grf` — the compiled NewGRF.
- `Yujings-Space-Set-1.0.zip` — the same GRF plus `readme.txt`, `license.txt`
  and `changelog.txt` (the BaNaNaS upload package).
- `Yujings-Space-Set-1.0-source.zip` — the complete buildable source, required
  by GPL v3 §6.

## Installation

1. Copy `yujing_space_set.grf` into your OpenTTD `newgrf` folder
   (`~/.local/share/openttd/newgrf` on Linux, `Documents/OpenTTD/newgrf` on
   Windows). If you installed the set from BaNaNaS this is already done.
2. In OpenTTD: **NewGRF Settings → Add**, pick the set, apply.
3. In game, open the **Object** toolbar and choose the *Yujing's Space Set*
   heading; the buildings are in the **Apollo** sub-category.

## Repository layout

```
gfx/                      sprite sheets (one PNG per building or effect)
lang/                     english.lng, chinese_simplified.lng
scripts/                  build scripts that generate the .nml
  gen_space_objects.py      driver: cover column + the seven objects
  gen_apollo_objects.py     sprite tables and the Launch Complex sequencer
  make_cover.py             draws gfx/cover.png (the object-menu title tiles)
tools/                    maintenance helpers, not needed to build
  make_dist.py              assembles the BaNaNaS upload package in dist/
  fetch_license.py          refreshes the verbatim GPL v3 text in LICENSE
  fix_palette.py            remaps a re-quantised PNG onto the OpenTTD palette
  cut_pad.py                slices a sheet into numbered cells for inspection
yujing_space_set.nml      generated — see scripts/, do not edit by hand
yujing_space_set.grf      compiled NewGRF
```

## Building from source

Requirements: Python 3, [Pillow](https://python-pillow.org/), and
[NML](https://github.com/OpenTTD/nml) (`nmlc` 0.8.0 or newer). Run from the
repository root:

```sh
python scripts/gen_space_objects.py
nmlc -l lang --default-lang=english.lng yujing_space_set.nml
```

The first command regenerates `yujing_space_set.nml` from the PNG sheets in
`gfx/`; the second compiles it to `yujing_space_set.grf`. **Never edit the
`.nml` by hand** — it is overwritten on every build.

To assemble the BaNaNaS upload package (one `.grf` plus `readme.txt`,
`license.txt` and `changelog.txt` in `dist/`):

```sh
python tools/make_dist.py
```

## Changes from the upstream Apollo Rocket Industry Set

The upstream set is an **industry** NewGRF. This is a re-cut of its artwork as
**objects**, so the sprites are unchanged except where noted:

1. The Launch Complex is merged into one 3×7 object with a 253-step animation
   cycle.
2. Animation frames that shipped in the upstream PNG sheets but were never
   referenced are now used: the 22-frame crawler sequence in `MLPT.png`, the
   20 rocket-on-pad plus 20 ramp cells in `PAD.png` rows 1–5, and the
   sliding-shutter variants on `VAB.png` row 1.
3. New sprites `MLPT-empty.png` (the empty crawler), `PAD-empty.png` and
   `PAD-launch.png` were added.
4. Object-menu class names and descriptions are new.
5. Not included from upstream: Rare Earth Metal Mine, Sand Pit. The "Rocket
   Fuel Factory" strings in the upstream language file never had an industry
   definition or artwork, so there was nothing to convert.

## Licence

**GNU General Public License v3.0 or later** —
<https://www.gnu.org/licenses/gpl-3.0.html>

- **Artwork**: © 2019 Erato Nysiad, from the Apollo Rocket Industry Set
- **Launch sprite sheet (`PAD-launch.png`), object code / animation
  sequencing / build scripts / translations**: © 2026 Yujing

[LICENSE](LICENSE) is the unmodified GPL v3 text. [NOTICE](NOTICE) carries the
upstream attribution and the full list of changes made for this set.

**Source code** (required by GPL v3 §6 and by BaNaNaS TOS §1.3):
<https://github.com/Yujing233/Yujing-s-Space-Set>

## Credits

- **Artwork**: Erato (Erato Nysiad) — *Apollo Rocket Industry Set 1.0*, 16 July
  2019
- **Inherited upstream credits**: the makers of OpenGFX (primary-industry
  graphics), andythenorth and WoozyDragon4018 (barge), and Gwyd, jfs, Eddi and
  Andrew350 (thanks). The barge and primary-industry sprites are not used here.
- **Built with**: [NML](https://github.com/OpenTTD/nml) by the OpenTTD team
