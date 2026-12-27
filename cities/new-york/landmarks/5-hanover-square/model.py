"""5 Hanover Square, white brick offices with dark fins. +X east, +Y north."""
from math import atan2, hypot

from art import brick, glass, metal, pavers, room_window, standing_seam, warm

PLACE = dict(name="5 Hanover Square", at=[-74.00924, 40.70508], angle=0,
             group="building", view=[2, -3, 50, 18.65, 42, 20],
             detail=70, anchor=[0, 0, 93], replace=[[0, 0, 5, 5]])

# City survey outlines. Every ring starts at the southwest and runs counterclockwise.
LOT = [(-12.63, -21.24), (21.6, -11.23), (14.4, 19.58), (-21.35, 11.74)]
MID = [(-12.63, -21.24), (21.6, -11.23), (15.07, 16.72), (-20.2, 7.4)]
UPPER = [(-14.4, -15.3), (-9.7, -14), (-9.2, -15.6), (16, -8.5), (10.7, 15.5), (-20.3, 7.4)]
HOUSE = [(-5, -7.8), (10, -3.8), (6.3, 8.7), (-8.3, 4.8)]
PLANT = [(-15.6, -10.6), (-5, -7.8), (-7.55, 2), (-9.45, 1.55), (-9, .2), (-17.8, -2.1)]
SHAFTS = [([(-14.4, -15.3), (-11.3, -14.5), (-12.5, -9.8), (-15.6, -10.6)], 83.0),
          ([(-17.8, -2.1), (-15.1, -1.4), (-16.5, 4), (-19.2, 3.3)], 83.1)]
# The city's cooling tower outline.
TOWER = [(-14.16, -8.42), (-7.3, -6.68), (-8.65, -1.4), (-15.5, -3.14)]

STREET, STEP, SETBACK, DECK, TOP = 7.5, 29.7, 61.4, 80.3, 92.2
FLOOR0, PITCH = 7.7, 3.135       # 23 office storeys above the glazed base
BAY, SILL, PANE = 2.33, 1.42, 1.5

WHITE = brick("e6e4dc")
COPING = "d6d5ce"
FIN = metal("343a41")
FRAME = metal("a4aaa9")
HEAD = metal("30363d")
SPANDREL = glass("a9cbc6")
STRIP = glass("677a86")
PANES = ("677a86", "72848d", "5c6f7c")
SHOP = glass("4b6666")
ZINC = metal("a9adac")
DARK = metal("41464a")
TILE = pavers("a9786c")
GRAVEL = pavers("b3a58e")
TAR = "77736d"


def offices(m, wall, first, last, bays, start, top):
    """One street front. Rooms keep the same lights in both levels of detail."""
    width = bays*BAY
    middle = start+width/2
    for floor in range(first, last):
        z = FLOOR0+floor*PITCH+SILL
        if not m.detail:
            wall.panel(middle, z, width, PANE+.13, STRIP, .06)
        else:
            wall.panel(middle, z+PANE, width, .13, HEAD, .07)
            wall.panel(middle, z-.09, width, .09, FRAME, .1)
        for bay in range(bays):
            s = start+(bay+.5)*BAY
            tint = PANES[(floor*7+bay*5+floor*bay) % 3]
            paint = room_window(tint, *wall.pt(s, z))
            if m.detail:
                wall.panel(s, z, BAY, PANE, paint, .07)
                wall.panel(s, z, .1, PANE, FRAME, .12)
            elif paint != glass(tint):
                wall.panel(s, z, BAY-.2, PANE, paint, .16)
    # Dark fins stop partway down the lowest spandrel and rise past the parapet.
    low = FLOOR0+first*PITCH+(.55 if first == 0 else .1)
    for i in range(bays+1):
        x, y = wall.xy(start+i*BAY, .17)
        m.box(x, y, low, .19, .34, top-low, FIN, wall.angle, top=None if m.detail else False,
              bottom=m.detail)


def parapet(m, a, b, z, height=.95):
    wall = m.wall(a, b)
    wall.box(wall.length/2, z, wall.length, .3, height, WHITE, -.15, COPING)


def street(m):
    """Two storeys of flush glass under the brick, with blank fascia panels."""
    m.prism(LOT, 0, STREET, SPANDREL, cap=False)
    for face, wall in enumerate(m.walls(LOT)[:3]):
        n = round(wall.length/BAY)
        step = wall.length/n
        wall.panel(wall.length/2, 5.12, wall.length, 2.13, STRIP, .05)
        for i in range(n):
            s = (i+.5)*step
            service = face == 0 and i < 3 or face == 2 and i in (3, 4, 5, 6)
            lobby = face == 0 and i in (7, 8)
            if service:
                paint, z, h = metal("a5b1af"), .05, 3.35
            elif lobby:
                paint, z, h = warm("b67a4d"), .05, 3.35
            else:
                paint, z, h = (warm("9a8871") if (i*5+face*3) % 7 < 2 else SHOP), .55, 2.85
            wall.panel(s, z, step-.1, h, paint, .06)
            if (i*3+face) % 7 == 1:
                wall.panel(s, 5.2, step-.1, 1.97, warm("8b8a78"), .1)
        if m.detail:
            for i in range(n+1):
                wall.box(min(max(i*step, .05), wall.length-.05), 0, .08, .1, STREET, FRAME, .09)
            for z in (3.45, 5.08, 7.24):
                wall.box(wall.length/2, z, wall.length, .1, .07, FRAME, .1)
            if face == 0:
                # Doors in the relocated central lobby.
                for i in (7, 8):
                    s = (i+.5)*step
                    wall.box(s, .05, .07, .07, 2.45, FRAME, .11)
                    wall.box(s, 2.5, step, .09, .08, FRAME, .11)
                # Two bare flagpoles angle out over the square.
                for i in (9, 11):
                    s = i*step+BAY/2
                    m.beam(wall.pt(s, 8.35, 0), wall.pt(s, 11.2, 2.5), .05, ZINC, 5)


def roof(m):
    m.prism(HOUSE, DECK, TOP, WHITE, standing_seam("b5b7b5"))
    m.prism(PLANT, DECK, 85.2, WHITE, TAR)
    for ring, top in SHAFTS:
        m.prism(ring, DECK, top, WHITE, TAR)
    # Twin-fan cooling tower, kept below the surveyed 89.8 m plane.
    m.prism(TOWER, 85.2, 89.1, ZINC, metal("8d9492"))
    a, b = TOWER[0], TOWER[1]
    angle = atan2(b[1]-a[1], b[0]-a[0])
    cx, cy = (sum(p[k] for p in TOWER)/4 for k in (0, 1))
    ux, uy = (b[0]-a[0])/hypot(b[0]-a[0], b[1]-a[1]), (b[1]-a[1])/hypot(b[0]-a[0], b[1]-a[1])
    n = 20 if m.detail else 8
    for side in (-1, 1):
        x, y = cx+side*1.72*ux, cy+side*1.72*uy
        m.column(x, y, 89.1, 1.6, .7, ZINC, n, cap=DARK)
        if m.detail:
            for k in range(3):
                m.box(x, y, 89.81, 2.8, .3, .05, "c3c7c5", angle+k*1.0472, bottom=False)
            m.column(x, y, 89.86, .3, .12, ZINC, 8)
    if m.detail:
        for wall in m.walls(TOWER):
            for z in (85.7, 86.5, 87.3, 88.1):
                wall.panel(wall.length/2, z, wall.length-.5, .42, DARK, .05)
    # Slatted smoke vent in the machine-room roof.
    if m.detail:
        for i in range(8):
            t = i*.72-2.5
            m.box(-2.2-t*.26, 1.1+t*.96, TOP, 2.1, .4, .12, DARK, .26, bottom=False)
    else:
        m.box(-2.2, 1.1, TOP, 2.1, 5.5, .1, DARK, .26, bottom=False)
    if m.detail:
        front = m.wall(HOUSE[0], HOUSE[1])
        front.panel(12.7, 88.3, .8, 1.3, DARK, .05)
        # Small equipment on the terrace beside the party wall, and on the roof.
        m.box(-9.3, -17.9, SETBACK, 2.3, 1.7, 1.7, ZINC, .28)
        m.box(-6.4, -17.2, SETBACK, 1.2, 1.2, 1.1, "b8b7b0", .28)
        m.box(3.5, -7.6, DECK, 1.7, 1.1, .9, ZINC, .28)


def build(m):
    street(m)
    m.prism(LOT, STREET, STEP, WHITE, TAR, bottom=True)
    m.prism(MID, STEP, SETBACK, WHITE, TILE)
    m.prism(UPPER, SETBACK, DECK, WHITE, GRAVEL)

    south, east, north, _ = m.walls(LOT)
    offices(m, south, 0, 17, 14, 1.5, SETBACK+1.15)
    offices(m, east, 0, 7, 12, 1.5, STEP+.1)
    offices(m, north, 0, 7, 14, 2, STEP+1.15)
    _, east, north, _ = m.walls(MID)
    offices(m, east, 7, 17, 11, 1.5, SETBACK+1.15)
    # The setback wall continues from the eighth storey into the upper block.
    offices(m, north, 7, 17, 14, 1.95, SETBACK+.1)
    walls = m.walls(UPPER)
    offices(m, walls[2], 17, 23, 10, 1.45, DECK+1.15)
    offices(m, walls[3], 17, 23, 10, .65, DECK+1.15)
    offices(m, walls[4], 17, 23, 12, 2.05, DECK+1.15)

    parapet(m, LOT[2], LOT[3], STEP)
    parapet(m, MID[2], LOT[2], STEP)
    parapet(m, MID[0], MID[1], SETBACK)
    parapet(m, MID[1], MID[2], SETBACK)
    for a, b in list(zip(UPPER, UPPER[1:]+UPPER[:1]))[1:]:
        parapet(m, a, b, DECK)
    roof(m)
