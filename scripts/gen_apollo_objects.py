#!/usr/bin/env python3
"""
gen_apollo_objects.py -- generate apollo_objects.nml

Turns the industries of "Apollo Source" (by Erato Nysiad, CC BY-NC 4.0) into
NML objects.  SAND and GOLD are skipped on request; GOLD has no industry in the
source at all, SAND is excluded on purpose.

Mapping rules (derived from the source and verified with PIL composites):
  * source sprite box is TEMP_FULLTILE(x,y) = [x*65, y*129, 64, 128, -31, -97]
  * an industry tile (tx,ty) sits on screen at ((ty-tx)*32, (tx+ty)*16):
    OpenTTD's RemapCoords maps map+Y to screen right and map+X to screen left,
    and both industry tilelayout x and object relative_x are map X.
    So industry tile (tx,ty) becomes object tile relative_coord(tx, ty).
  * object size is [max_tx+1, max_ty+1] after normalising tx/ty to start at 0
"""

SHEET_BOX = "[{x}, {y}, 64, 128, -31, -97, NOCROP]"

# Sprite sheets live in gfx/ so the repository root stays readable.  The
# generators are run from the repository root, so this is a relative prefix.
GFX = "gfx/"
CONCRETE = "apollo_concrete"
GRASS = "GROUNDSPRITE_NORMAL"

# ---------------------------------------------------------------------------
# industry data
#   name      : NML identifier stem
#   sheet     : PNG file name
#   ground    : ground sprite expression
#   height    : object height property
#   purchase  : (tx,ty) of the tile to show in the object picker
#   tiles     : (tx, ty, cell_col, cell_row) -- cell_* are sheet grid coords
# ---------------------------------------------------------------------------
INDUSTRIES = [
    dict(name="elec", sheet="ELEC.png", ground=CONCRETE, height=8, purchase=(1, 0),
         tiles=[(1, 0, 0, 0), (0, 0, 1, 0)]),

    dict(name="silc", sheet="SILC.png", ground=GRASS, height=8, purchase=(1, 0),
         tiles=[(2, 0, 0, 0), (1, 0, 1, 0), (0, 0, 2, 0)]),

    dict(name="reng", sheet="RENG.png", ground=CONCRETE, height=8, purchase=(1, 0),
         tiles=[(1, 0, 0, 0), (0, 0, 1, 0), (1, 1, 2, 0), (0, 1, 3, 0)]),

    dict(name="lndr", sheet="LNDR.png", ground=CONCRETE, height=8, purchase=(1, 0),
         tiles=[(1, 0, 0, 0), (0, 0, 1, 0), (1, 1, 2, 0), (0, 1, 3, 0)]),

    dict(name="apol", sheet="APOL.png", ground=CONCRETE, height=8, purchase=(0, 1),
         tiles=[(1, 0, 0, 0), (0, 0, 1, 0), (1, 1, 2, 0), (0, 1, 3, 0),
                (1, 2, 4, 0), (0, 2, 5, 0)]),

    # 3 wide x 4 tall, one corner tile (0,3) is not part of the industry
    dict(name="rstg", sheet="RSTG.png", ground=CONCRETE, height=8, purchase=(1, 0),
         tiles=[(0, 0, 1, 0), (1, 0, 0, 0), (2, 0, 0, 1),
                (0, 1, 3, 0), (1, 1, 2, 0), (2, 1, 0, 1),
                (0, 2, 1, 0), (1, 2, 0, 0), (2, 2, 0, 1),
                (1, 3, 2, 1), (2, 3, 1, 1)]),

]

# ---------------------------------------------------------------------------
# Launch Complex: the Vehicle Assembly Building, the mobile launch platform and
# the launch pad merged into one 3 wide x 7 tall object.
#
# Sprite sources (every entry is a 64x128 "full tile" box at -31,-97):
#   VAB.png  row 0, cells 0..5   the six VAB tiles
#   VAB.png  row 2, cells 0..16  the doorway opening progressively
#   MLPT.png cell (1,0)          the mobile launch platform
#   PAD.png  row 0, cells 0..8   the nine pad tiles
#
# Timing.  Half a game year = 182.5 days * 74 ticks/day = 13505 ticks, and one
# month is a sixth of that (2251 ticks).  animation_speed is a power of two, so
# take 2^6 = 64 ticks per step and 211 steps: 211 * 64 = 13504 ticks (off by
# one tick per cycle).
#   steps   0..151   idle            152 steps =  9728 ticks = 4.3 months
#   steps 152..167   doors           16 steps  =  1024 ticks = 0.45 months
#   steps 168..188   platform rolls out  21 steps = 1344 ticks = 0.60 months
#   steps 189..208   rocket is erected   20 steps = 1280 ticks = 0.57 months
#   steps 209..210   hold             2 steps  =   128 ticks = 0.06 months
# The active part is 59 steps = 3776 ticks = 1.7 months.
# ---------------------------------------------------------------------------
LC_GROUND_FOR = {"VAB.png": CONCRETE, "MLPT.png": CONCRETE, "PAD.png": CONCRETE}

LC_TILES = [  # (tx, ty, sheet, cell_col, cell_row, role)
    (2, 0, "VAB.png", 0, 0, "sdoor"), (1, 0, "VAB.png", 1, 0, "static"),
    (0, 0, "VAB.png", 2, 0, "static"),
    (2, 1, "VAB.png", 3, 0, "sdoor2"), (1, 1, "VAB.png", 4, 0, "bdoor"),
    (0, 1, "VAB.png", 5, 0, "static"),
    (1, 2, "MLPT.png", 1, 0, "mover0"), (1, 3, "MLPT.png", 1, 0, "mover1"),
    (0, 4, "PAD.png", 0, 0, "static"), (0, 5, "PAD.png", 1, 0, "static"),
    (0, 6, "PAD.png", 2, 0, "static"),
    (1, 4, "PAD.png", 3, 0, "rampcell"), (1, 5, "PAD.png", 4, 0, "trenchcell"),
    (1, 6, "PAD.png", 5, 0, "smokecell"),
    (2, 4, "PAD.png", 6, 0, "static"), (2, 5, "PAD.png", 7, 0, "static"),
    (2, 6, "PAD.png", 8, 0, "static"),
]

# The building front carries TWO small sliding doors, one on each of the two
# tiles that draw the lower storey.  VAB.png row 1 holds four progressive
# states of each: the shutter ends up slid to the far left in c6 r1 and c7 r1.
# Row 0 cell 0 / cell 3 are the same two tiles with the doors shut, and they
# match the idle sprites exactly, so the loop boundary stays seamless.
LC_SD_CLOSED = (0, 0)
LC_SD_OPEN = [(0, 1), (2, 1), (4, 1), (6, 1)]
LC_SD2_CLOSED = (3, 0)
LC_SD2_OPEN = [(1, 1), (3, 1), (5, 1), (7, 1)]

# VAB.png row 2, cells 0..16 open the main doorway.  Row 0 cell 4 is the shut
# state; frame 0 still leaves a 134 pixel sliver open, which is why the door
# used to look ajar once the cycle had finished.
LC_BD_CLOSED = (4, 0)
LC_BD_OPEN = [(c, 2) for c in range(17)]

# MLPT.png has 23 columns: column 0 is the bare track/apron, columns 1..22 are
# the crawler driving out.  They are used as pure frame switching -- every frame
# already carries its own stretch of rails and the tractor creeps right and down
# inside its own cell, so any extra pixel offset just dragged the rails along with
# it.  LC_MLPT_YMIN only exists to document how far each frame has crept.
LC_MLPT_FIRST = 1
LC_MOVE_FIRST = 6      # f172 sits five frames into the crawl; the frames before it
                       # barely move, so the roll-out starts there
# Roll-out legs in drive order: (column, row, sheet the frames come from).  The
# last leg sits on the pad centre and uses the PAD frames, which already carry
# the crawler climbing the ramp and the rocket ending up on the pad, so it also
# does the job the old separate "rocket" phase did.
# The third leg is the ramp tile just north of the flame trench: PAD's odd
# columns are that ramp seen from behind, so the crawler climbs there and the
# trench tile itself keeps its own art until the rocket takes it over.
# (a) track tile 1 crawls through MLPT frames from LC_MOVE_FIRST on, (b) track
# tile 2 then runs the *whole* run of MLPT frames before falling back to bare
# rail, (c) the ramp and trench tiles switch in pairs, (d) the ramp goes empty
# while the trench finishes on PAD row 5.
LC_MOVE_LEGS = [(1, 2, "MLPT"), (1, 3, "MLPT")]
LC_LEG_START = [6, 1]
LC_LEG_COUNT = [12, 22]   # tile 1 stops at MLPT cell 17 (18th from the left)
LC_PAIR_GROUPS = [((row, c), (row, c + 1))
                  for row in range(1, 5) for c in (0, 2, 4, 6)]  # 16 pairs
LC_TAIL_CELLS = [(5, c) for c in range(8)]                       # 8 frames
LC_SHEETS = {"PAD": "PAD.png", "PADE": "PAD-empty.png",
             "MLPT": "MLPT.png", "MLPTE": "MLPT-empty.png",
             "PADL": "PAD-launch.png"}
LC_PAD_SHEETS = ("PAD", "PADE")
LC_CRAWLER_SHEETS = ("MLPT", "MLPTE")

# The launch artwork lives on its own sheet and is NOT on the 64x128 cell
# grid: the artist drew dark red slice guides onto it.  The vertical guides
# sit at x = 64, 129, 194, ... (one 64 px frame per column) and the two
# horizontal guides at y = 128 and y = 267, which carve the sheet into three
# bands:
#   y   0..127   the nine pad tiles, identical to PAD.png row 0
#   y 129..266   eight 64x138 frames = the animated version of pad tile r0c5
#   y 268..772   eight 64x505 frames of the climb, rocket leaving the top
# A 64xH sprite whose bottom 31 rows hold the pad diamond needs yrel -(H-31).
LC_LAUNCH_SHEET = "PADL"
LC_LAUNCH_STEPS = 8
LC_ASCENT_BOXES = [(c * 65, 268, 64, 505, -31, -474) for c in range(8)]
LC_SMOKE_BOXES = [(c * 65, 129, 64, 138, -31, -107) for c in range(8)]
LC_SEC_A_STEPS = len(LC_PAIR_GROUPS)                            # 16
LC_SEC_B_STEPS = len(LC_TAIL_CELLS)                             # 8
LC_BLANK_CELL = (0, 9)      # (row, col) of a fully transparent PAD cell
LC_MLPT_YMIN = [9, 10, 11, 12, 13, 14, 15, 16, 17, 18,
                19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]

LC_SD_OPEN_STEPS = 3                    # one frame shorter: the doors are a
LC_SD_CLOSE_STEPS = 3                   # folded into the main door opening
LC_BD_OPEN_STEPS = len(LC_BD_OPEN)      # 17 frames: the last one is fully open
LC_BD_CLOSE_STEPS = 16
LC_ROLL_STEPS = sum(LC_LEG_COUNT) + LC_SEC_A_STEPS + LC_SEC_B_STEPS   # 63
LC_HOLD_STEPS = 6                       # the rocket sits on the pad a while
LC_BACK_TAIL = LC_SEC_B_STEPS           # empty crawler backs off the pad
LC_BACK_STEPS = (LC_BACK_TAIL + LC_SEC_A_STEPS
                 + LC_LEG_COUNT[1] + LC_LEG_COUNT[0])                 # 58
LC_ACTIVE = (LC_SD_OPEN_STEPS + LC_BD_OPEN_STEPS
             + LC_ROLL_STEPS + LC_HOLD_STEPS + LC_LAUNCH_STEPS
             + LC_BACK_STEPS + LC_BD_CLOSE_STEPS)                     # 158
LC_STEPS = 253                          # hard cap on object animation frames
LC_IDLE_STEPS = LC_STEPS - LC_ACTIVE    # 95
LC_SPEED = 4                             # 2^4 = 16 ticks per step
LC_BD_CLOSE_AT = 12     # roll-out step at which the main door starts shutting


def lc_state(f):
    """Animation frame -> what every animated tile shows right now.

    Crawler values are None (bare rail) or ``(sheet key, frame index)``; the
    pad values are "static" or ``(sheet key, row, col)``.  The sheet key picks
    the original artwork or the rocket-free redraw, so the return trip runs on
    PAD-empty/MLPT-empty without any extra switch.
    """
    def out(sd, bd, mv0=None, mv1=None, ramp="static", trench="static"):
        return {"sd": sd, "bd": bd, "mv0": mv0, "mv1": mv1,
                "ramp": ramp, "trench": trench, "ascent": None}

    if f < LC_IDLE_STEPS:
        return out("sd_c", "bd_c")
    d = f - LC_IDLE_STEPS
    if d < LC_SD_OPEN_STEPS:
        return out("sd_%d" % d, "bd_c")
    d -= LC_SD_OPEN_STEPS
    if d < LC_BD_OPEN_STEPS:
        # The small door shuts while the main door is already rolling open.
        sd = ("sd_%d" % (LC_SD_OPEN_STEPS - 1 - d)
              if d < LC_SD_CLOSE_STEPS else "sd_c")
        return out(sd, "bd_%d" % d)
    d -= LC_BD_OPEN_STEPS
    open_bd = "bd_%d" % (LC_BD_OPEN_STEPS - 1)
    if d < LC_ROLL_STEPS:
        if d < LC_LEG_COUNT[0]:
            return out("sd_c", open_bd, ("MLPT", d))
        d -= LC_LEG_COUNT[0]
        if d < LC_LEG_COUNT[1]:
            return out("sd_c", open_bd, None, ("MLPT", d))
        d -= LC_LEG_COUNT[1]
        if d < LC_SEC_A_STEPS:
            ramp, trench = LC_PAIR_GROUPS[d]
            return out("sd_c", open_bd, ramp=("PAD",) + ramp,
                       trench=("PAD",) + trench)
        d -= LC_SEC_A_STEPS
        return out("sd_c", open_bd,
                   trench=("PAD",) + LC_TAIL_CELLS[min(d, LC_SEC_B_STEPS - 1)])
    d -= LC_ROLL_STEPS
    if d < LC_HOLD_STEPS:
        return out("sd_c", open_bd,
                   trench=("PAD",) + LC_TAIL_CELLS[LC_SEC_B_STEPS - 1])
    d -= LC_HOLD_STEPS
    if d < LC_LAUNCH_STEPS:
        # Liftoff: the pad centre shows the smoke left behind, with the rising
        # rocket drawn on top of it as a second sprite.
        s = out("sd_c", open_bd)
        s["ascent"] = d
        return s
    d -= LC_LAUNCH_STEPS
    if d < LC_BACK_STEPS:
        tail = LC_BACK_TAIL
        if d < tail:
            k = LC_SEC_B_STEPS - 1 - min(d, LC_SEC_B_STEPS - 1)
            return out("sd_c", open_bd, trench=("PADE",) + LC_TAIL_CELLS[k])
        d -= tail
        if d < LC_SEC_A_STEPS:
            ramp, trench = LC_PAIR_GROUPS[LC_SEC_A_STEPS - 1 - d]
            return out("sd_c", open_bd, ramp=("PADE",) + ramp,
                       trench=("PADE",) + trench)
        d -= LC_SEC_A_STEPS
        if d < LC_LEG_COUNT[1]:
            return out("sd_c", open_bd, None,
                       ("MLPTE", LC_LEG_COUNT[1] - 1 - d))
        d -= LC_LEG_COUNT[1]
        return out("sd_c", open_bd, ("MLPTE", LC_LEG_COUNT[0] - 1 - d))
    d -= LC_BACK_STEPS
    i = min(d, LC_BD_CLOSE_STEPS - 1)
    return out("sd_c", "bd_%d" % (LC_BD_OPEN_STEPS - 1 - i))


def normalise(tiles):
    """Shift tile coordinates so the minimum tx and ty are 0."""
    min_tx = min(t[0] for t in tiles)
    min_ty = min(t[1] for t in tiles)
    out = []
    for tx, ty, *rest in tiles:
        out.append((tx - min_tx, ty - min_ty, *rest))
    return out, (min_tx, min_ty)


def sprite_name(ind, i):
    return f"sp_{ind['name']}_{i}"


def layout_name(ind, i):
    return f"lay_{ind['name']}_{i}"


def emit_sprite(fh, name, sheet, col, row):
    fh.write("spriteset (%s, \"%s%s\") {\n" % (name, GFX, sheet))
    fh.write("    %s\n" % SHEET_BOX.format(x=col * 65, y=row * 129))
    fh.write("}\n")


def emit_sprite_box(fh, name, sheet, box):
    """Spriteset for a cut that is not on the uniform 64x128 cell grid."""
    x, y, w, h, xrel, yrel = box
    fh.write("spriteset (%s, \"%s%s\") {\n" % (name, GFX, sheet))
    fh.write("    [%d, %d, %d, %d, %d, %d, ANIM | NOCROP]\n"
             % (x, y, w, h, xrel, yrel))
    fh.write("}\n")


def emit_layout(fh, name, sprite, ground, hide=False):
    fh.write("spritelayout %s {\n" % name)
    fh.write("    ground { sprite: %s; }\n" % ground)
    fh.write("    building {\n")
    fh.write("        sprite: %s;\n" % sprite)
    if hide:
        fh.write("        hide_sprite: 1;\n")
    fh.write("        xextent: 16;\n")
    fh.write("        yextent: 16;\n")
    fh.write("        zextent: 16;\n")
    fh.write("        recolour_mode: RECOLOUR_REMAP;\n")
    fh.write("        palette: PALETTE_USE_DEFAULT;\n")
    fh.write("    }\n")
    fh.write("}\n")


def emit_static_object(fh, ind, number):
    tiles, (off_x, off_y) = normalise([(t[0], t[1], t[2], t[3]) for t in ind["tiles"]])
    size_x = max(t[0] for t in tiles) + 1          # rel_x == tx
    size_y = max(t[1] for t in tiles) + 1          # rel_y == ty

    fh.write("\n// " + "=" * 68 + "\n")
    fh.write("//  %s  --  %dx%d tiles, sheet %s\n" % (ind["name"].upper(), size_x, size_y, ind["sheet"]))
    fh.write("// " + "=" * 68 + "\n")

    for i, (tx, ty, col, row) in enumerate(tiles):
        emit_sprite(fh, sprite_name(ind, i), ind["sheet"], col, row)
    fh.write("\n")
    for i, _ in enumerate(tiles):
        emit_layout(fh, layout_name(ind, i), sprite_name(ind, i), ind["ground"])
    fh.write("\n")

    # a layout for tiles inside the bounding box that carry no artwork
    emit_layout(fh, layout_name(ind, "empty"), sprite_name(ind, 0), ind["ground"], hide=True)
    fh.write("\n")

    fh.write("switch (FEAT_OBJECTS, SELF, sw_%s, relative_pos) {\n" % ind["name"])
    for i, (tx, ty, col, row) in enumerate(tiles):
        fh.write("    relative_coord(%d, %d): %s;   // sheet cell (%d,%d)\n"
                 % (tx, ty, layout_name(ind, i), col, row))
    fh.write("    %s;\n" % layout_name(ind, "empty"))
    fh.write("}\n\n")

    # purchase-menu icon: single tile, no relative_pos / animation available
    px, py = ind["purchase"]
    px -= off_x
    py -= off_y
    pick = None
    for i, (tx, ty, col, row) in enumerate(tiles):
        if (tx, ty) == (px, py):
            pick = i
    if pick is None:
        pick = 0
    emit_layout(fh, layout_name(ind, "purchase"), sprite_name(ind, pick), ind["ground"])
    fh.write("\n")

    fh.write("item (FEAT_OBJECTS, obj_%s, %d) {\n" % (ind["name"], number))
    fh.write("    property {\n")
    fh.write("        class:                  \"APOL\";\n")
    fh.write("        classname:              string(STR_APOL_CLASS);\n")
    fh.write("        name:                   string(STR_OBJ_%s);\n" % ind["name"].upper())
    fh.write("        climates_available:     ALL_CLIMATES;\n")
    fh.write("        size:                   [%d, %d];\n" % (size_x, size_y))
    fh.write("        build_cost_multiplier:  2;\n")
    fh.write("        remove_cost_multiplier: 2;\n")
    fh.write("        introduction_date:      date(1920, 1, 1);\n")
    fh.write("        end_of_life_date:       0xFFFFFFFF;\n")
    fh.write("        object_flags:           bitmask(\n")
    fh.write("            OBJ_FLAG_ANYTHING_REMOVE,\n")
    fh.write("            OBJ_FLAG_ALLOW_BRIDGE\n")
    fh.write("        );\n")
    fh.write("        height:                 %d;\n" % ind["height"])
    fh.write("        num_views:              1;\n")
    fh.write("    }\n")
    fh.write("    graphics {\n")
    fh.write("        default:            sw_%s;\n" % ind["name"])
    fh.write("        purchase:           %s;\n" % layout_name(ind, "purchase"))
    fh.write("        autoslope:          return(CB_RESULT_AUTOSLOPE);\n")
    fh.write("    }\n")
    fh.write("}\n")


def emit_frame_switch(fh, name, per_frame):
    """per_frame[f] = layout name; consecutive equal layouts collapse to ranges."""
    fh.write("switch (FEAT_OBJECTS, SELF, %s, animation_frame) {\n" % name)
    run_start, run_layout = 0, per_frame[0]
    for f in range(1, len(per_frame) + 1):
        if f == len(per_frame) or per_frame[f] != run_layout:
            if run_start == f - 1:
                fh.write("    %d: %s;\n" % (run_start, run_layout))
            else:
                fh.write("    %d..%d: %s;\n" % (run_start, f - 1, run_layout))
            if f < len(per_frame):
                run_start, run_layout = f, per_frame[f]
    fh.write("}\n\n")


def emit_launch_complex(fh, number):
    size_x = max(t[0] for t in LC_TILES) + 1
    size_y = max(t[1] for t in LC_TILES) + 1
    bd_end = LC_SD_OPEN_STEPS + LC_BD_OPEN_STEPS
    mv_end = bd_end + LC_ROLL_STEPS

    fh.write("\n// " + "=" * 70 + "\n")
    fh.write("//  LAUNCH COMPLEX  --  %dx%d tiles, VAB + crawler + pad\n" % (size_x, size_y))
    fh.write("// " + "=" * 70 + "\n")
    fh.write("//  %d steps x 2^%d = %d ticks per cycle (half a game year).\n"
             % (LC_STEPS, LC_SPEED, LC_STEPS * (1 << LC_SPEED)))
    fh.write("//  idle 0..%d,\n" % (LC_IDLE_STEPS - 1))
    fh.write("//  small doors open %d..%d, then shut during the main door run,\n"
             % (LC_IDLE_STEPS, LC_IDLE_STEPS + LC_SD_OPEN_STEPS - 1))
    fh.write("//  main door %d..%d,\n"
             % (LC_IDLE_STEPS + LC_SD_OPEN_STEPS, LC_IDLE_STEPS + bd_end - 1))
    fh.write("//  roll-out %d..%d.\n"
             % (LC_IDLE_STEPS + bd_end, LC_IDLE_STEPS + mv_end - 1))
    tail = LC_IDLE_STEPS + mv_end
    for name, n in (("hold", LC_HOLD_STEPS), ("launch", LC_LAUNCH_STEPS),
                    ("crawler returns", LC_BACK_STEPS),
                    ("main door shuts", LC_BD_CLOSE_STEPS)):
        fh.write("//  %s %d..%d.\n" % (name, tail, tail + n - 1))
        tail += n
    fh.write("\n")

    # --- sprites -----------------------------------------------------------
    for i, (tx, ty, sheet, col, row, role) in enumerate(LC_TILES):
        if role in ("static", "rampcell", "trenchcell", "smokecell"):
            emit_sprite(fh, "sp_lc_%d" % i, sheet, col, row)
    emit_sprite(fh, "sp_lc_sd_c", "VAB.png", *LC_SD_CLOSED)
    for k, (c, r) in enumerate(LC_SD_OPEN):
        emit_sprite(fh, "sp_lc_sd_%d" % k, "VAB.png", c, r)
    emit_sprite(fh, "sp_lc_sd2_c", "VAB.png", *LC_SD2_CLOSED)
    for k, (c, r) in enumerate(LC_SD2_OPEN):
        emit_sprite(fh, "sp_lc_sd2_%d" % k, "VAB.png", c, r)
    emit_sprite(fh, "sp_lc_bd_c", "VAB.png", *LC_BD_CLOSED)
    for k, (c, r) in enumerate(LC_BD_OPEN):
        emit_sprite(fh, "sp_lc_bd_%d" % k, "VAB.png", c, r)
    # Frame switching only.  Every MLPT frame already carries its own stretch of
    # apron and rails and the crawler creeps right-and-down inside the cell by
    # itself, so adding a pixel offset on top just dragged the rails along.
    # Column 0 of the sheet is the bare track, which stays on the tile whenever
    # the crawler is not out.
    fh.write('spriteset (sp_lc_track, "%sMLPT.png") {\n' % GFX)
    fh.write("    [0, 0, 64, 128, -31, -97, NOCROP]\n")
    fh.write("}\n")
    for sk in LC_CRAWLER_SHEETS:
        for leg, (lx, ly, sheet) in enumerate(LC_MOVE_LEGS):
            for m in range(LC_LEG_COUNT[leg]):
                emit_sprite(fh, "sp_lc_mv_%s_%d_%d" % (sk, leg, m),
                            LC_SHEETS[sk], LC_LEG_START[leg] + m, 0)
    pad_used = []
    for a, b in LC_PAIR_GROUPS:
        pad_used.extend([a, b])
    pad_used.extend(LC_TAIL_CELLS)
    for sk in LC_PAD_SHEETS:
        for cell in dict.fromkeys(pad_used):
            emit_sprite(fh, "sp_lc_pad_%s_r%dc%d" % ((sk,) + cell),
                        LC_SHEETS[sk], cell[1], cell[0])
    for k, box in enumerate(LC_ASCENT_BOXES):
        emit_sprite_box(fh, "sp_lc_lch_%d" % k,
                        LC_SHEETS[LC_LAUNCH_SHEET], box)
    for j, box in enumerate(LC_SMOKE_BOXES):
        emit_sprite_box(fh, "sp_lc_smk_%d" % j,
                        LC_SHEETS[LC_LAUNCH_SHEET], box)
    fh.write("\n")

    # --- layouts -----------------------------------------------------------
    for i, (tx, ty, sheet, col, row, role) in enumerate(LC_TILES):
        if role in ("static", "rampcell", "trenchcell", "smokecell"):
            emit_layout(fh, "lay_lc_%d" % i, "sp_lc_%d" % i, LC_GROUND_FOR[sheet])
    emit_layout(fh, "lay_lc_sd_c", "sp_lc_sd_c", CONCRETE)
    for k in range(LC_SD_OPEN_STEPS):
        emit_layout(fh, "lay_lc_sd_%d" % k, "sp_lc_sd_%d" % k, CONCRETE)
    emit_layout(fh, "lay_lc_sd2_c", "sp_lc_sd2_c", CONCRETE)
    for k in range(LC_SD_OPEN_STEPS):
        emit_layout(fh, "lay_lc_sd2_%d" % k, "sp_lc_sd2_%d" % k, CONCRETE)
    emit_layout(fh, "lay_lc_bd_c", "sp_lc_bd_c", CONCRETE)
    for k in range(LC_BD_OPEN_STEPS):
        emit_layout(fh, "lay_lc_bd_%d" % k, "sp_lc_bd_%d" % k, CONCRETE)
    emit_layout(fh, "lay_lc_track", "sp_lc_track", CONCRETE)
    for sk in LC_CRAWLER_SHEETS:
        for leg in range(len(LC_MOVE_LEGS)):
            for m in range(LC_LEG_COUNT[leg]):
                nm = "lay_lc_mv_%s_%d_%d" % (sk, leg, m)
                emit_layout(fh, nm, "sp_lc_mv_%s_%d_%d" % (sk, leg, m), CONCRETE)
    for sk in LC_PAD_SHEETS:
        for cell in dict.fromkeys(pad_used):
            nm = "lay_lc_pad_%s_r%dc%d" % ((sk,) + cell)
            emit_layout(fh, nm, "sp_lc_pad_%s_r%dc%d" % ((sk,) + cell), CONCRETE)
    # liftoff: the climbing rocket takes over the pad centre.  The exhaust
    # smoke is the animated version of the r0c5 pad tile, so it plays on that
    # tile instead of being stacked here.
    for k in range(LC_LAUNCH_STEPS):
        fh.write("spritelayout lay_lc_lch_%d {\n" % k)
        fh.write("    ground { sprite: %s; }\n" % CONCRETE)
        fh.write("    building {\n")
        fh.write("        sprite: sp_lc_lch_%d;\n" % k)
        fh.write("        xextent: 16;\n        yextent: 16;\n        zextent: 16;\n")
        fh.write("        recolour_mode: RECOLOUR_REMAP;\n")
        fh.write("        palette: PALETTE_USE_DEFAULT;\n    }\n")
        fh.write("}\n")
    for j in range(len(LC_SMOKE_BOXES)):
        emit_layout(fh, "lay_lc_smk_%d" % j, "sp_lc_smk_%d" % j, CONCRETE)
    emit_layout(fh, "lay_lc_empty", "sp_lc_sd_c", CONCRETE, hide=True)
    fh.write("\n")

    # --- per-tile animation switches ---------------------------------------
    # idle layout of each leg's tile: bare track on the two track tiles, and the
    # tile's own static pad art on the pad centre
    idx = {(t[0], t[1]): i for i, t in enumerate(LC_TILES)}
    ramp_static = "lay_lc_%d" % idx[(1, 4)]
    trench_static = "lay_lc_%d" % idx[(1, 5)]

    def pick(v, static):
        if v == "static":
            return static
        return "lay_lc_pad_%s_r%dc%d" % v

    sd_per_frame, bd_per_frame = [], []
    ramp_per_frame, trench_per_frame = [], []
    smoke_per_frame = []
    mv_per_frame = [[] for _ in LC_MOVE_LEGS]
    for f in range(LC_STEPS):
        s = lc_state(f)
        sd_per_frame.append("lay_lc_" + s["sd"])
        bd_per_frame.append("lay_lc_" + s["bd"])
        ramp_per_frame.append(pick(s["ramp"], ramp_static))
        if s.get("ascent") is not None:
            trench_per_frame.append("lay_lc_lch_%d" % s["ascent"])
            k = s["ascent"]
            smoke_per_frame.append(
                "lay_lc_smk_%d" % min(k * len(LC_SMOKE_BOXES) // LC_LAUNCH_STEPS,
                                      len(LC_SMOKE_BOXES) - 1))
        else:
            trench_per_frame.append(pick(s["trench"], trench_static))
            smoke_per_frame.append("lay_lc_%d" % idx[(1, 6)])
        for leg in range(len(LC_MOVE_LEGS)):
            mv = s["mv%d" % leg]
            mv_per_frame[leg].append(
                "lay_lc_track" if mv is None
                else "lay_lc_mv_%s_%d_%d" % (mv[0], leg, mv[1]))
    emit_frame_switch(fh, "sw_lc_sd", sd_per_frame)
    # the second small door animates in lockstep with the first
    emit_frame_switch(fh, "sw_lc_sd2",
                      ["lay_lc_sd2_c" if s == "lay_lc_sd_c"
                       else "lay_lc_sd2_" + s[len("lay_lc_sd_"):]
                       for s in sd_per_frame])
    emit_frame_switch(fh, "sw_lc_bd", bd_per_frame)
    for leg in range(len(LC_MOVE_LEGS)):
        emit_frame_switch(fh, "sw_lc_mv_%d" % leg, mv_per_frame[leg])
    emit_frame_switch(fh, "sw_lc_ramp", ramp_per_frame)
    emit_frame_switch(fh, "sw_lc_trench", trench_per_frame)
    emit_frame_switch(fh, "sw_lc_smk", smoke_per_frame)

    # --- position switch ---------------------------------------------------
    targets = {"static": None, "sdoor": "sw_lc_sd", "sdoor2": "sw_lc_sd2",
               "bdoor": "sw_lc_bd",
               "mover0": "sw_lc_mv_0", "mover1": "sw_lc_mv_1",
               "rampcell": "sw_lc_ramp", "trenchcell": "sw_lc_trench"}
    targets["smokecell"] = "sw_lc_smk"
    fh.write("switch (FEAT_OBJECTS, SELF, sw_lc, relative_pos) {\n")
    for i, (tx, ty, sheet, col, row, role) in enumerate(LC_TILES):
        target = targets[role] or ("lay_lc_%d" % i)
        fh.write("    relative_coord(%d, %d): %s;   // %s cell (%d,%d)\n"
                 % (tx, ty, target, sheet, col, row))
    fh.write("    lay_lc_empty;\n")
    fh.write("}\n\n")

    emit_layout(fh, "lay_lc_purchase", "sp_lc_sd_c", CONCRETE)
    fh.write("\n")

    fh.write("item (FEAT_OBJECTS, obj_lncx, %d) {\n" % number)
    fh.write("    property {\n")
    fh.write("        class:                  \"APOL\";\n")
    fh.write("        classname:              string(STR_APOL_CLASS);\n")
    fh.write("        name:                   string(STR_OBJ_LNCX);\n")
    fh.write("        climates_available:     ALL_CLIMATES;\n")
    fh.write("        size:                   [%d, %d];\n" % (size_x, size_y))
    fh.write("        build_cost_multiplier:  2;\n")
    fh.write("        remove_cost_multiplier: 2;\n")
    fh.write("        introduction_date:      date(1920, 1, 1);\n")
    fh.write("        end_of_life_date:       0xFFFFFFFF;\n")
    fh.write("        object_flags:           bitmask(\n")
    fh.write("            OBJ_FLAG_ANYTHING_REMOVE,\n")
    fh.write("            OBJ_FLAG_ALLOW_BRIDGE,\n")
    fh.write("            OBJ_FLAG_ANIMATED\n")
    fh.write("        );\n")
    fh.write("        animation_info:         [ANIMATION_LOOPING, %d];\n" % LC_STEPS)
    fh.write("        animation_speed:        %d;   // 2^%d = %d ticks per step\n"
             % (LC_SPEED, LC_SPEED, 1 << LC_SPEED))
    fh.write("        animation_triggers:     ANIM_TRIGGER_OBJ_TILELOOP | ANIM_TRIGGER_OBJ_256_TICKS;\n")
    fh.write("        height:                 16;\n")
    fh.write("        num_views:              1;\n")
    fh.write("    }\n")
    fh.write("    graphics {\n")
    fh.write("        default:            sw_lc;\n")
    fh.write("        purchase:           lay_lc_purchase;\n")
    fh.write("        autoslope:          return(CB_RESULT_AUTOSLOPE);\n")
    fh.write("        anim_control:       return CB_RESULT_NEXT_FRAME;\n")
    fh.write("        anim_next_frame:    return (animation_frame + 1) %% %d;\n" % LC_STEPS)
    fh.write("    }\n")
    fh.write("}\n")


def main():
    with open("apollo_objects.nml", "w", encoding="utf-8", newline="\n") as fh:
        fh.write("""/*
 *  apollo_objects.nml
 *  "Apollo Source" industries turned into buildable NML objects.
 *
 *  Artwork: Apollo Rocket Industry Set by Erato Nysiad, GPL v3 or later.
 *  Generated by gen_apollo_objects.py -- edit that script, not this file.
 *
 *  Skipped on request: SAND (Sand Pit) and GOLD (no industry exists in the
 *  source set; grf/GOLD.png is unreferenced art).
 *
 *  Layout note: the source sheet box is [x*65, y*129, 64, 128, -31, -97], and
 *  an industry tile (tx,ty) maps onto object relative_coord(tx, ty).
 */

grf {
    grfid:                  "APOL";
    name:                   string(STR_GRF_NAME);
    desc:                   string(STR_GRF_DESC);
    version:                1;
    min_compatible_version: 1;
}

// Concrete ground used by most industries: TILE.png is a 64x128 box whose
// diamond sits in the bottom 31 rows, exactly like the source industries.
spriteset (%s, "gfx/TILE.png") {
    [0, 0, 64, 128, -31, -97, NOCROP]
}
""" % CONCRETE)

        for number, ind in enumerate(INDUSTRIES):
            emit_static_object(fh, ind, number)

        emit_launch_complex(fh, len(INDUSTRIES))

    print("wrote apollo_objects.nml")


if __name__ == "__main__":
    main()
