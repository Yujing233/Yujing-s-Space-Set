# Yujing-s-Space-Set
**English** | [简体中文](README.zh-CN.md)

# Yujing's Space Set

The **Apollo Rocket Industry Set** rebuilt as *placeable objects* for OpenTTD.

This NewGRF gives you the same buildings in AIRS as objects: you place them wherever you like, and one of them — the Launch Complex — runs a full animated launch rollout on a timer.

Artwork © 2019 **Erato Nysiad**, from the Apollo Rocket Industry Set, used and
modified under the **GNU General Public License v3**. Object code and animation
sequencing © 2026 **Yujing**, also GPL v3. See [LICENSE.txt](LICENSE.txt).

---

### Launch Complex animation

A 253-step looping animation (`animation_speed: 4`, i.e. 16 ticks per step,
so one full cycle is about 1.8 game months). In order:

1. **idle** — doors shut (87 steps)
2. **side doors** slide open (3 steps)
3. **main door** opens, 17 frames, the side doors shut during it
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

## Installation

1. Copy `dist/yujing_space_set.grf` into your OpenTTD `newgrf` folder
   (`~/.local/share/openttd/newgrf` on Linux, `Documents/OpenTTD/newgrf` on
   Windows).
2. In OpenTTD: **NewGRF Settings → Add**, pick the set, apply.
3. In game, open the **Object** toolbar and choose the *Yujing's Space Set*
   heading; the buildings are in the **Apollo** sub-category.

## Building from source

Requirements: Python 3, [Pillow](https://python-pillow.org/), and
[NML](https://github.com/OpenTTD/nml) (`nmlc` 0.8.0 or newer).

```sh
python gen_space_objects.py
nmlc -l lang --default-lang=english.lng yujing_space_set.nml
```

That regenerates `yujing_space_set.nml` from the PNG sheets and compiles it to
`yujing_space_set.grf`. 

To rebuild the licence file (NOTICE block + verbatim GNU GPL v3 text):

```sh
python tools/make_license.py --fetch
```

## Changes from the upstream Apollo Rocket Industry Set

The upstream set is an **industry** NewGRF. This is a re-cut of its artwork as
**objects**, so the sprites are unchanged except where noted:

1. The Launch Complex is merged into one 3×7 object with a 253-step animation
   cycle.
2. Animation frames that shipped in the upstream PNG sheets but were never
   referenced are now used: the 22-frame crawler sequence in `MLPT.png`, the
   20 rocket-on-pad plus 20 ramp cells in `PAD.png` rows 1–5, the 8 lift-off
   frames in `PAD-launch.png`, and the sliding-shutter variants on `VAB.png`
   row 1.
3. New sprites `MLPT-empty.png` , `PAD-empty.png` and `PAD-launch.png`were added.
4. Object-menu class names and descriptions are new.
5. Not included from upstream: Rare Earth Metal Mine, Sand Pit.

## Licence

**GNU General Public License v3.0 or later** — <https://www.gnu.org/licenses/gpl-3.0.html>

- **Artwork**: © 2019 Erato Nysiad, from the Apollo Rocket Industry Set
- **Object code / animation sequencing / build scripts / translations**: © 2026 Yujing

Full legal text, the upstream attribution block and the complete list of
changes: [LICENSE.txt](LICENSE.txt).

**Source code** (required by GPL v3 §6 and by BaNaNaS TOS §1.3):
<https://github.com/YOUR-ACCOUNT/yujing-space-set>

The upstream set's compiled description string still reads "CC BY-NC 4.0",
while the author's release post declares GPL v3. This set follows the release
post — see LICENSE.txt §2 for the full note.

## Credits

- **Artwork**: Erato (Erato Nysiad) — *Apollo Rocket Industry Set 1.0*, 16 July 2019
- **Object code, animation sequencing, tooling**: Yujing
- **Inherited upstream credits**: the makers of OpenGFX (primary-industry
  graphics), andythenorth and WoozyDragon4018 (barge), and Gwyd, jfs, Eddi and
  Andrew350 (thanks). The barge and primary-industry sprites are not used here.
- **Built with**: [NML](https://github.com/OpenTTD/nml) by the OpenTTD team
