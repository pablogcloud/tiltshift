"""77 Water Street: white office ribbons, an open thirteenth floor and a
glass apartment crown with angled balconies.

Local +Y faces Water Street, -Y Front Street, -X Old Slip, +X Gouverneur Lane.
"""
from random import Random

from art import (clear_glass, edges, glass, leaf, metal, pavers, rectangle,
                 silvered, warm, window)

PLACE = dict(name="77 Water Street", at=[-74.0082396, 40.7042087], angle=41.72,
             group="building", view=[0, 0, 74, 17.95, 54, 12], detail=70,
             anchor=[0, 0, 131], replace=[[0, 0, 8, 8]])

W, D = 52.65, 35.16              # survey footprint
SOFFIT, PITCH = 10.2, 3.66
ROWS, OPEN = 26, 12              # ribbons above the arcade, open level index
ROOF = 106.6                     # survey roof height
DECK = 105.5
TOP = 130.76                     # 429 ft in the enlargement filing
BAYS = (6, 4, 6, 4)

WHITE = "d6dad9"
SHADE = "a9afb0"
FRAME = metal("4b5960")
PANE = glass("3d566a")
DARK = glass("202e39")
CROWN = silvered("5d8199")
LAMP = ("66747a", "75777a", "5b6f7c")


def turned(half):
    """Close a plan by repeating its Water Street half on the rear."""
    return half + [(-x, -y) for x, y in half]


GLAZING = turned([(18.5, 9.5), (.5, 9.5), (-2, 11.5), (-18.5, 11.5)])
SLAB = turned([(21.3, 12), (17.5, 12), (14.5, 10.1), (.2, 10.1), (-2.3, 12.1),
               (-8.5, 12.1), (-12.5, 14.6), (-21.3, 14.6)])
EAVES = turned([(19.1, 10.1), (.3, 10.1), (-2.2, 12.1), (-19.1, 12.1)])


def ribbons(m, low, high, seed):
    """White shaft between two ribbon indices, with one dark strip per floor."""
    z = SOFFIT + PITCH*low
    top = ROOF if high == ROWS else SOFFIT + PITCH*high
    ring = rectangle(0, 0, W, D)
    m.prism(ring, z, top, WHITE, cap=False, bottom=True)
    for side, wall in enumerate(m.walls(ring)):
        rooms = Random(seed + side)
        bays = BAYS[side]
        clear = wall.length - 1.3
        step = clear/bays
        for row in range(low, high):
            sill = SOFFIT + PITCH*row + 1.18
            wall.panel(wall.length/2, sill, clear, 1.94, PANE, .05)
            if m.detail:
                # Narrow shadow joint below each spandrel panel.
                wall.panel(wall.length/2, sill-.62, clear, .16, DARK, .05)
            for room in range(bays*2):
                if rooms.random() < .15:
                    s = .65 + step*(room+.5)/2
                    wall.panel(s, sill, step/2-.3, 1.94,
                               window(rooms.choice(LAMP)), .1)
            if m.detail:
                for j in range(bays*6):
                    if j % 6:
                        wall.panel(.65+step*j/6, sill, .13, 1.94, FRAME, .15)
        for j in range(1, bays):
            s = .65 + step*j
            if m.detail:
                wall.box(s, z, .34, .4, top-z, WHITE, .1, top=False)
            else:
                wall.panel(s, z, .34, top-z, WHITE, .2)


def open_floor(m):
    """Planted terrace cut through the former mechanical level."""
    z = SOFFIT + PITCH*OPEN
    m.cap(rectangle(0, 0, W, D), z, SHADE)
    m.box(0, 0, z, W-7, D-7, PITCH, DARK, top=False, bottom=False)
    for side, wall in enumerate(m.walls(rectangle(0, 0, W, D))):
        step = (wall.length-1.3)/BAYS[side]
        for j in range(BAYS[side]):
            wall.box(.65+step*j if j else .55, z, .8, .8, PITCH, WHITE, -.5, top=False)
        if m.detail:
            wall.panel(wall.length/2, z+.05, wall.length-1.6, 1.05,
                       clear_glass("a9c4cb"), -.2)
            for j in range(BAYS[side]):
                wall.box(.65+step*(j+.5), z, step*.45, .8, .85, leaf("5d7a4a"), -1.4)
                if (j+side) % 3 == 0:
                    s = step*(j+.5)-2.85
                    wall.panel(min(max(s, 2), wall.length-9), z+.3, 2.6, 2.5,
                               warm("cda878"), -3.44)


def arcade(m):
    m.prism(rectangle(0, 0, W, D), -.6, .12, pavers("aeb0ad"))
    # Lobby below, with a wider glazed mezzanine. The Old Slip bay stays open.
    m.box(4.5, -3.2, .12, 33, 26.6, 5, DARK, top=False, bottom=False)
    m.box(3.4, -1.3, 5.1, 41, 30.4, 1, WHITE)
    m.box(3.4, -1.3, 6.1, 40.4, 29.8, SOFFIT-6.1, glass("4c6878"), top=False, bottom=False)
    ring = rectangle(0, 0, W, D)
    for side, wall in enumerate(m.walls(ring)):
        n = BAYS[side]
        step = (wall.length-1.5)/n
        for j in range(n):
            wall.box(.75+step*j, .12, 1.5, 1.5, SOFFIT-.12, WHITE, -.75, top=False)
        if side == 0:
            # Service and shop wall between the Front Street columns.
            for j in range(1, n):
                wall.box(.75+step*(j+.5), .12, step-1.5, .3, SOFFIT-.12, DARK, -1.2, top=False)
                if m.detail:
                    wall.panel(.75+step*(j+.5), 5, step-1.5, .35, FRAME, -1)
    lobby = m.walls(rectangle(4.5, -3.2, 33, 26.6))
    upper = m.walls(rectangle(3.4, -1.3, 40.4, 29.8))
    for side in (1, 2, 3):
        for wall, z, h, step in ((lobby[side], .3, 4.3, 3.3), (upper[side], 6.4, 3.2, 3.4)):
            count = int(wall.length/step)
            for j in range(count):
                s = wall.length*(j+.5)/count
                if (j*5+side+int(z)) % 4 == 0:
                    wall.panel(s, z, wall.length/count-.35, h, warm("c8a87e"), .06)
                if m.detail:
                    wall.panel(wall.length*j/count, z-.1, .14, h+.2, FRAME, .1)


def crown(m):
    m.cap(rectangle(0, 0, W, D), ROOF, WHITE, [rectangle(0, 0, W-1.4, D-1.4)[::-1]])
    inner = rectangle(0, 0, W-1.4, D-1.4)
    m.sides(inner[::-1], DECK, inner[::-1], ROOF, SHADE)
    m.cap(inner, DECK, pavers("a9a79f"))
    # Amenity floor stands back below the first projecting slab.
    m.box(0, 0, DECK, 33, 17, 4.1, DARK, top=False, bottom=False)
    for wall in m.walls(rectangle(0, 0, W-3.4, D-3.4)):
        wall.box(wall.length/2, DECK, wall.length-1.2, .9, 1.55, leaf("5a7748"))
        if m.detail:
            for j in range(round(wall.length/4)):
                s = 2+j*4
                m.ellipsoid(*wall.pt(s, DECK+1.6), .85, .75, .75+.25*(j % 3),
                            leaf("68874f" if j % 2 else "527243"), 6, 4)
    if m.detail:
        for x in (-14, -5, 5, 14):
            for y in (-9.2, 9.2):
                for lean in (-2, 2):
                    m.beam((x, y, DECK), (x+lean, y, DECK+4.1), .22, FRAME, 4)
    base, pitch = DECK+4.1, 3.3
    for floor in range(6):
        z = base + pitch*floor
        m.prism(SLAB, z, z+.75, WHITE, cap=SHADE, bottom=True)
        m.sides(GLAZING, z+.75, GLAZING, z+pitch, CROWN)
        rooms = Random(770 + floor)
        for wall in m.walls(GLAZING):
            count = max(1, round(wall.length/3))
            step = wall.length/count
            for j in range(count):
                if wall.length > 4 and rooms.random() < .17:
                    wall.panel(step*(j+.5), z+.8, step-.25, pitch-.9,
                               window(rooms.choice(LAMP)), .06)
                if m.detail:
                    wall.panel(max(.08, step*j), z+.75, .13, pitch-.75, FRAME, .1)
        if m.detail:
            for i, (a, b) in enumerate(edges(SLAB)):
                # Glass guards at the projecting ends only.
                if i % 8 in (0, 1, 5, 6, 7):
                    wall = m.wall(a, b)
                    wall.panel(wall.length/2, z+.75, wall.length, 1.05,
                               clear_glass("a9c8d2"), -.12)
    z = base + 6*pitch
    m.prism(EAVES, z, TOP, WHITE, cap=False, bottom=True)
    inside = [(x*.965, y*.94) for x, y in EAVES]
    m.cap(EAVES, TOP, WHITE, [inside[::-1]])
    m.sides(inside[::-1], TOP-1, inside[::-1], TOP, SHADE)
    m.cap(inside, TOP-1, "a4a7a5")
    # Low schematic plant, wholly behind the coping.
    for x, y, w, d in ((-9, 2, 9, 7), (3, -2, 10, 8), (12, 1, 4, 5)):
        m.box(x, y, TOP-1, w, d, .8, "858d90", bottom=False)
        if m.detail:
            m.column(x, y, TOP-.2, 1.3, .12, FRAME, 10)


def build(m):
    arcade(m)
    ribbons(m, 0, OPEN, 77)
    open_floor(m)
    ribbons(m, OPEN+1, ROWS, 177)
    crown(m)
