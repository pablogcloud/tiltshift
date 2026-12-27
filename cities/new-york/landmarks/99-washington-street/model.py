"""99 Washington Street. A silver panel-clad slab above two street wings.

Local axes follow the surveyed lot. +X runs east along Rector Street and +Y
runs north along Washington Street. Units are metres.
"""
from math import hypot

from art import edges, glass, metal, room_window, warm

PLACE = dict(name="99 Washington Street", at=[-74.0141, 40.70827], angle=-18.55,
             group="tower", detail=85, view=[0, 0, 85, 17.6, 55, 85],
             anchor=[0, 0, 152], replace=[[-.5, 0, 9, 8]])

SKIN = "bfc6ca"
WING = "acb3b8"
STREET = "979ea2"
SEAM = "8c959b"
TRIM = "ccd2d5"
FRAME = "5d3632"
VENT = "2b2527"
DECK = "a9a8a2"
STONE = "4d4f52"
DARK = metal("394147")

BASE, FLOOR, TOP = 11.2, 2.79, 143.87  # podium, 47 room floors, 472 ft roof
WINGTOP = 29.7
# Podium on the survey outline, carried to the street line at the northwest.
SITE = [(-13.51, -7.62), (12.12, -9.24), (12.24, -7.32), (12.27, 8.16), (-13.46, 8.21)]
TOWER = [(-11.08, -3.6), (2.2, -3.6), (2.2, -6.5), (5.6, -6.5), (5.6, -6.9),
         (11.2, -6.9), (11.2, 1.3), (12.26, 1.3), (12.27, 8.16), (-11.08, 8.21)]
WEST = [(-13.51, -7.62), (-.9, -8.42), (-.9, -3.6), (-11.08, -3.6), (-11.08, .87), (-13.49, .88)]
EAST = [(5.6, -8.83), (11.2, -9.18), (11.2, -6.9), (5.6, -6.9)]


def room(w, s, z):
    """Paired sash with a wall unit below, in one dark red frame."""
    m = w.model
    pane = room_window("8fa3ae", *w.pt(s, z+.8))
    w.panel(s, z+.34, 2.1, 1.92, FRAME, .04)
    if m.detail:
        w.panel(s, z+.42, 1.94, .34, VENT, .075)
        for side in (-.49, .49):
            w.panel(s+side, z+.86, .9, 1.32, pane, .075)
    else:
        w.panel(s, z+.86, 1.88, 1.32, pane, .09)


def seams(w, z, top, rows, columns):
    if not w.model.detail:
        return
    for i in range(1, rows):
        w.panel(w.length/2, z+(top-z)*i/rows, w.length, .055, SEAM, .02)
    for s in columns:
        w.panel(s, z, .055, top-z, SEAM, .022)


def inset(ring, t):
    """Mitered inner ring at distance t from a counterclockwise outline."""
    out = []
    for (ax, ay), (x, y), (bx, by) in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        u, v = hypot(x-ax, y-ay), hypot(bx-x, by-y)
        p, q = (-(y-ay)/u, (x-ax)/u), (-(by-y)/v, (bx-x)/v)
        k = t/(1+p[0]*q[0]+p[1]*q[1])
        out.append((x+k*(p[0]+q[0]), y+k*(p[1]+q[1])))
    return out


def parapet(m, ring, deck, top, skin, t=.32):
    """Raised rim with an open roof behind it."""
    for (a, b), (c, d) in zip(edges(ring), edges(inset(ring, t))):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), TRIM)
        m.quad((*d, deck), (*c, deck), (*c, top), (*d, top), skin)


def tower(m):
    m.prism(TOWER, BASE, TOP, SKIN, cap=False)
    m.cap(TOWER, TOP-1.15, DECK)
    parapet(m, TOWER, TOP-1.15, TOP, SKIN)
    walls = m.walls(TOWER)
    # Wall index: (distance along the wall, first room floor clear of a wing).
    bays = {0: ((2.05, 7), (8.2, 7), (11.7, 0)), 2: ((1.75, 0),), 4: ((1.8, 7),),
            5: ((6.55, 1),), 7: ((1.75, 1),), 9: ((2.0, 0), (5.9, 0), (9.75, 7))}
    for i, w in enumerate(walls):
        for s, first in bays.get(i, ()):
            for f in range(first, 47):
                room(w, s, BASE+f*FLOOR)
        if w.length > 2:
            n = max(2, round(w.length/3.1))
            taken = [s for s, _ in bays.get(i, ())]
            seams(w, BASE, TOP, 48, [w.length*j/n for j in range(1, n)
                  if all(abs(w.length*j/n-s) > 1.12 for s in taken)])
    # The lot-line wall is blank apart from a file of small openings.
    for f in range(4, 46, 4):
        walls[8].panel(16.2, BASE+f*FLOOR+.9, .75, .8, VENT, .04)


def wings(m):
    for ring in (WEST, EAST):
        m.prism(ring, BASE, WINGTOP, WING, cap=False)
        m.cap(ring, WINGTOP-.5, DECK)
        if m.detail:
            parapet(m, ring, WINGTOP-.5, WINGTOP, WING, .25)
        else:
            m.cap(ring, WINGTOP, DECK)
    west, east = m.walls(WEST), m.walls(EAST)
    for f in range(6):
        z = BASE+f*FLOOR+.12
        for j in range(4):
            room(west[0], 1.95+j*3.0, z)
        room(west[5], 1.85, z)
        for s in (1.55, 4.2):
            room(east[0], s, z)
    for w, cuts in ((west[0], (3.45, 6.45, 9.45)), (west[1], (2.4,)),
                    (west[5], (3.6, 5.2, 6.9)), (east[0], (2.87,)), (east[1], (1.1,))):
        seams(w, BASE, WINGTOP, 14, cuts)


def podium(m):
    south, west = m.wall(SITE[0], SITE[1]), m.wall(SITE[4], SITE[0])
    # Sheltered entrance arcade behind the Rector Street piers.
    a, b = 4.0, 18.6
    ground = [SITE[0], south.xy(a), south.xy(a, -2.8), south.xy(b, -2.8), south.xy(b), *SITE[1:]]
    m.prism(ground, 0, 5.5, STREET, cap=False)
    m.prism(SITE, 5.5, BASE, STREET, cap=DECK, bottom=True)
    for j in range(1, 4):
        south.box(a+(b-a)*j/4, 0, 1.05, 1.0, 5.5, STREET, -.52, False)
        south.box(a+(b-a)*j/4, 0, 1.12, 1.07, .95, STONE, -.52)
    back = m.wall(south.xy(a, -2.8), south.xy(b, -2.8))
    for j in range(4):
        s = back.length*(j+.5)/4
        back.panel(s, .25, 2.8, 3.7, warm("6b6257") if j in (1, 2) else glass("35434b"), .05)
        if m.detail:
            back.panel(s, .25, .09, 3.7, DARK, .09)
            back.panel(s, 2.75, 2.8, .09, DARK, .09)
    # Tall plant louvers above the arcade.
    for j in range(4):
        s = a+(b-a)*(j+.5)/4
        south.panel(s, 6.7, 2.25, 3.3, DARK, .05)
        if m.detail:
            for k in range(9):
                south.panel(s, 6.88+k*.35, 2.13, .1, SEAM, .08)
    # Ground windows. The dark stone plinth stops at doors and the arcade.
    for w, s, width in ((south, 2.15, 2.4), (west, 2.6, 1.3), (west, 5.65, 4.0), (west, 10.0, 3.1)):
        w.panel(s, 1.1, width, 3.0, glass("3f525b") if s in (2.15, 10.0) else warm("5e605b"), .05)
        if m.detail and width > 2:
            for q in (-width/6, width/6):
                w.panel(s+q, 1.1, .08, 3.0, DARK, .08)
    for w, s, width in ((south, 2.0, 4.0), (south, 22.1, 7.1), (west, 5.9, 11.8)):
        w.panel(s, 0, width, .98, STONE, .06)
    west.panel(13.8, .08, 2.7, 3.8, warm("727069"), .05)
    if m.detail:
        for q in (-1.35, -.45, .45, 1.35):
            west.panel(13.8+q, .08, .1, 3.8, TRIM, .09)
        west.panel(13.8, 2.8, 2.7, .1, TRIM, .09)
        south.panel(22.3, 1.1, 1.2, 2.3, DARK, .08)
        west.panel(3.4, 5.15, 1.3, .5, DARK, .05)
        west.panel(6.9, 9.5, .7, .85, DARK, .05)
        west.panel(4.1, 7.3, .95, .95, TRIM, .09)  # blank sign plate
        for z in (4.6, 6.1, 7.6, 9.1, 10.55):
            west.panel(west.length/2, z, west.length, .055, SEAM, .02)
        for z in (5.75, 6.4, 10.45):
            south.panel(south.length/2, z, south.length, .055, SEAM, .02)
        for w in m.walls(SITE):
            w.box(w.length/2, BASE, w.length, .3, .16, TRIM, -.15)
    west.box(13.7, 5.0, 4.1, 2.1, 1.1, TRIM, 1.05)
    # Three blank flags lean out above Rector Street.
    for s in (19.6, 21.4, 23.2):
        foot, tip = south.pt(s, 7.4, .05), south.pt(s, 10.1, 2.9)
        m.beam(foot, tip, .07, TRIM, 5 if m.detail else 3)
        c, d = south.pt(s, 9.75, 2.5), south.pt(s, 8.35, 1.05)
        lo, hi = (d[0], d[1], d[2]-1.15), (c[0], c[1], c[2]-1.35)
        m.quad(d, c, hi, lo, "c9ced0")
        m.quad(c, d, lo, hi, "c9ced0")


def roof(m):
    z = TOP-1.15
    # Tank room, stair bulkhead and the raised cedar tank above the parapet.
    m.box(-3.2, 3.1, z, 6.8, 6.4, 4.0, SKIN, top=DECK, bottom=False)
    m.box(4.1, 4.4, z, 4.8, 5.2, 3.0, SKIN, top="bdb8ac", bottom=False)
    x, y, foot, n = -3.2, 3.1, z+4, 18 if m.detail else 10
    m.column(x, y, foot, 2.05, .55, DARK, n, cap=False)
    m.column(x, y, foot+.55, 2.3, 4.0, "8c7a68", n)
    m.column(x, y, foot+4.55, 2.45, .95, "b39878", n, .06)
    # Condensers at the southeast corner.
    m.box(6.3, -4.2, z, 4.0, 2.2, 1.05, "d9dcda", bottom=False)
    m.box(9.7, 4.6, z, 2.4, 3.4, 1.35, metal("8b9498"), bottom=False)
    m.box(9.4, -.9, z, 1.5, 1.7, 1.5, metal("a4abae"), bottom=False)
    if m.detail:
        for i in range(4):
            for j in range(2):
                m.column(4.8+i, -4.7+j, z+1.05, .38, .1, DARK, 10)
        for k in range(1, 5):
            m.column(x, y, foot+.55+k*.8, 2.33, .07, DARK, n, cap=False)
        m.box(4.6, 4.0, z+3, 1.7, 1.5, .8, metal("9ba3a7"), bottom=False)
        m.box(-9.1, 3.1, z, 2.0, 7.6, .3, "cbc9c1", bottom=False)
        for q in (3.6, 5.8):
            m.column(9.7, q, z+1.35, .72, .16, DARK, 12)


def build(m):
    podium(m)
    wings(m)
    tower(m)
    roof(m)
