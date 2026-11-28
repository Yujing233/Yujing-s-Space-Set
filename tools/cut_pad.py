"""Cut PAD.png into its 64x128 cells, number them and say where each is used.

Writes pad_cells/PAD_r<row>c<col>.png for every non-empty cell, two labelled
contact sheets (rows 0-2 and 3-5 at 2x) and pad_cells_index.md so the numbering
can be quoted back when a cell is being misused.
"""
import os
from PIL import Image, ImageDraw

COLS, ROWS = 12, 6
OUT = "pad_cells"


def keep(p):
    r, g, b = p[:3]
    return not (b > 150 and r < 90 and g < 90) and not (r > 240 and g > 240 and b > 240)


def art(im):
    return sum(1 for p in im.getdata() if keep(p))


pic = Image.open("gfx/PAD.png").convert("RGB")
os.makedirs(OUT, exist_ok=True)

cells = {}
for r in range(ROWS):
    for c in range(COLS):
        im = pic.crop((c * 65, r * 129, c * 65 + 64, r * 129 + 128))
        n = art(im)
        cells[(r, c)] = n
        if n:
            im.save(os.path.join(OUT, "PAD_r%dc%d.png" % (r, c)))

# where my current build puts each cell
ROLE = {}
for c in range(9):
    ROLE[(0, c)] = "发射台静态地砖 %d" % c
for r in range(1, 6):
    for c in (0, 2, 4, 6):
        ROLE[(r, c)] = "火箭就位帧 %d" % ((r - 1) * 4 + c // 2)
    for c in (1, 3, 5, 7):
        ROLE[(r, c)] = "坡道帧 %d" % ((r - 1) * 4 + (c - 1) // 2)

for half, rows in enumerate(((0, 1, 2), (3, 4, 5))):
    S, LAB = 2, 15
    w, h = 64 * S, 128 * S
    sheet = Image.new("RGB", (COLS * (w + 4) + 4, len(rows) * (h + LAB + 4) + 4),
                      (40, 40, 40))
    d = ImageDraw.Draw(sheet)
    for i, r in enumerate(rows):
        for c in range(COLS):
            x = 4 + c * (w + 4)
            y = 4 + i * (h + LAB + 4)
            im = pic.crop((c * 65, r * 129, c * 65 + 64, r * 129 + 128))
            sheet.paste(im.resize((w, h), Image.NEAREST), (x, y + LAB))
            d.text((x + 2, y + 2), "r%dc%d  %dpx" % (r, c, cells[(r, c)]),
                   fill=(255, 255, 120) if cells[(r, c)] else (120, 120, 120))
    sheet.save("pad_cells_rows%d-%d.png" % (rows[0], rows[-1]))

lines = ["# PAD.png 单元格编号", "",
         "图集 800x773，格宽 65（画 64），格高 129（画 128），共 12 列 × 6 行。",
         "编号 `r<行>c<列>`，切片图在 `pad_cells/PAD_r<行>c<列>.png`。", "",
         "| 编号 | 非透明像素 | 当前用途 |", "|---|---|---|"]
for r in range(ROWS):
    for c in range(COLS):
        n = cells[(r, c)]
        lines.append("| r%dc%d | %d | %s |" % (r, c, n, ROLE.get((r, c), "**未使用**")))
open("pad_cells_index.md", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("cells written:", sum(1 for v in cells.values() if v), "of", COLS * ROWS)
print("unused non-empty:", [(r, c) for (r, c), n in cells.items()
                            if n and (r, c) not in ROLE])
