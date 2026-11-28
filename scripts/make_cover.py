"""Draw the object-menu cover tiles for "Yujing's Industry Object".

Produces cover.png: a strip of four 64x31 isometric diamonds that sit exactly
on a map tile, each carrying one word of the pack title ("YUJING'S SPACE SET").

    python make_cover.py

The palette is copied from TILE.png so nmlc accepts the result without the
remap step in fix_palette.py; every colour is picked from the existing palette
by nearest match, restricted to the normal (non-special) range.
"""

from PIL import Image, ImageDraw, ImageFont

PALETTE_SOURCE = "gfx/TILE.png"
OUTPUT = "gfx/cover.png"

CELL_W, CELL_H = 64, 31
PITCH = 65
LABELS = ["YUJING'S", "SPACE", "SET", ""]

FILL_RGB = (96, 176, 88)
EDGE_RGB = (56, 112, 48)
TEXT_RGB = (255, 255, 255)


def load_palette(path):
    img = Image.open(path)
    if img.mode != "P":
        raise SystemExit("%s is not a paletted PNG" % path)
    return img.getpalette()[: 256 * 3]


def nearest(palette, rgb, limit=208):
    """Index of the closest normal palette entry."""
    best, best_i = None, 0
    for i in range(limit):
        pr, pg, pb = palette[3 * i : 3 * i + 3]
        d = (pr - rgb[0]) ** 2 + (pg - rgb[1]) ** 2 + (pb - rgb[2]) ** 2
        if best is None or d < best:
            best, best_i = d, i
    return best_i


def diamond_rows():
    """For each row, the inclusive x range of the 64x31 iso diamond."""
    for r in range(CELL_H):
        hw = 2 * min(r, CELL_H - 1 - r) + 2
        yield r, 32 - hw, 31 + hw


def text_font():
    try:
        return ImageFont.load_default(size=9)
    except TypeError:
        return ImageFont.load_default()


def draw_label(draw, x0, y0, text, font, fill_i, edge_i, text_i):
    rows = list(diamond_rows())
    for r, xa, xb in rows:
        draw.line([(x0 + xa, y0 + r), (x0 + xb, y0 + r)], fill=fill_i)
    for r, xa, xb in rows:
        if r in (0, CELL_H - 1):
            draw.line([(x0 + xa, y0 + r), (x0 + xb, y0 + r)], fill=edge_i)
    if not text:
        return
    mask = Image.new("1", (CELL_W, CELL_H), 0)
    md = ImageDraw.Draw(mask)
    box = md.textbbox((0, 0), text, font=font)
    tw, th = box[2] - box[0], box[3] - box[1]
    md.text(((CELL_W - tw) // 2 - box[0], (CELL_H - th) // 2 - box[1]),
            text, font=font, fill=1)
    for py in range(CELL_H):
        for px in range(CELL_W):
            if mask.getpixel((px, py)):
                draw.point((x0 + px, y0 + py), fill=text_i)


def main():
    palette = load_palette(PALETTE_SOURCE)
    fill_i = nearest(palette, FILL_RGB)
    edge_i = nearest(palette, EDGE_RGB)
    text_i = nearest(palette, TEXT_RGB)

    img = Image.new("P", (PITCH * len(LABELS), CELL_H), 0)
    img.putpalette(palette)
    draw = ImageDraw.Draw(img)
    font = text_font()

    for i, label in enumerate(LABELS):
        draw_label(draw, i * PITCH, 0, label, font, fill_i, edge_i, text_i)
        if label:
            box = draw.textbbox((0, 0), label, font=font)
            print("  cell %d %-10s width=%d px" % (i, label, box[2] - box[0]))

    img.save(OUTPUT)
    print("wrote %s (%dx%d), colours %d/%d/%d"
          % (OUTPUT, img.size[0], img.size[1], fill_i, edge_i, text_i))


if __name__ == "__main__":
    main()
