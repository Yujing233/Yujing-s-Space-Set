"""Remap a sprite sheet onto the OpenTTD palette that nmlc accepts.

    python fix_palette.py <target.png> [reference.png]

Why this exists
---------------
Image editors (GIMP/Aseprite/Photoshop "export for web", re-quantise, etc.)
rewrite a PNG's palette.  The RGB values usually survive, but the 256-entry
palette table no longer byte-matches the DOS/Windows palette OpenTTD uses, so
nmlc refuses the file with:

    nmlc ERROR: Image file "xxx.png": Palette is not recognized as a valid palette.

This script rewrites <target.png> so it carries *exactly* the palette of a
known-good reference sheet -- by default ``salt_evaporator_1.png``, which nmlc
accepts -- while keeping every pixel the same colour.  Each source colour is
matched to its exact palette entry when possible and to the nearest entry
otherwise.

The file is rewritten in place; the original is kept as ``<name>.bak.png`` the
first time it is converted.
"""

import os
import shutil
import sys

from PIL import Image

DEFAULT_REFERENCE = "gfx/PAD.png"


def palette_rgb(palette, index):
    return (palette[3 * index], palette[3 * index + 1], palette[3 * index + 2])


def remap(target_path, reference_path=DEFAULT_REFERENCE):
    reference = Image.open(reference_path)
    if reference.mode != "P":
        raise SystemExit(f"{reference_path}: reference must be a palette (P) image")
    ref_palette = reference.getpalette()[:768]

    source = Image.open(target_path)
    if source.mode != "P":
        source = source.convert("RGB").quantize(colors=256, method=Image.MEDIANCUT)
    src_palette = source.getpalette()[:768]

    # exact RGB -> palette index of the reference.  setdefault keeps the first
    # (lowest) index, which is what nmlc's own tables use for duplicate colours.
    exact = {}
    for i in range(256):
        exact.setdefault(palette_rgb(ref_palette, i), i)

    ref_entries = [palette_rgb(ref_palette, i) for i in range(256)]

    def nearest(rgb):
        r, g, b = rgb
        best = 0
        best_distance = 1 << 30
        for i, (pr, pg, pb) in enumerate(ref_entries):
            distance = (r - pr) ** 2 + (g - pg) ** 2 + (b - pb) ** 2
            if distance < best_distance:
                best_distance = distance
                best = i
        return best

    cache = {}
    exact_hits = 0
    approximated = 0

    output = Image.new("P", source.size)
    output.putpalette(ref_palette)
    src_pixels = source.load()
    out_pixels = output.load()
    width, height = source.size

    for y in range(height):
        for x in range(width):
            rgb = palette_rgb(src_palette, src_pixels[x, y])
            mapped = cache.get(rgb)
            if mapped is None:
                if rgb in exact:
                    mapped = exact[rgb]
                    exact_hits += 1
                else:
                    mapped = nearest(rgb)
                    approximated += 1
                cache[rgb] = mapped
            out_pixels[x, y] = mapped

    backup = os.path.splitext(target_path)[0] + ".bak.png"
    if not os.path.exists(backup):
        shutil.copyfile(target_path, backup)
        print(f"  kept original as {os.path.basename(backup)}")

    output.save(target_path)
    print(
        f"  {os.path.basename(target_path)}: {len(cache)} colours, "
        f"{exact_hits} exact + {approximated} approximated -> palette of "
        f"{os.path.basename(reference_path)}"
    )
    if approximated:
        print("  WARNING: some colours had no exact match; check the result visually.")


def main(argv):
    if len(argv) < 2:
        raise SystemExit(__doc__.strip().splitlines()[2].strip())
    target = argv[1]
    reference = argv[2] if len(argv) > 2 else DEFAULT_REFERENCE
    remap(target, reference)


if __name__ == "__main__":
    main(sys.argv)
