"""A tan brick slab with teal glass corners, set back above a stone base."""
from art import (brick, ashlar, glass, metal, pavers, rectangle,
                 room_window, turf, warm)

# +X follows Gold Street northeast. +Y faces Gold Street.
SITE = [(-27.6, -13.5), (-8.5, -13.4), (-8.5, -8.7), (8.5, -8.8), (8.5, -9.6),
        (22.8, -9.6), (23.0, -5.1), (31.6, -5.1), (31.6, 10.3), (-27.6, 10.3)]
TOWER = [(-23.2, -13.5)] + SITE[1:-1] + [(-23.2, 10.3)]

PLACE = dict(name="2 Gold Street", at=[-74.0069785, 40.7073453], angle=45.15,
             group="tower", detail=84, view=[2, 0, 88, 17.6, 50, 184],
             anchor=[2, 0, 168], replace=[SITE])

BRICK = brick("cfbca0")
STONE = ashlar("cabda8")
TRIM = "d5cab7"
PANE = "49636b"
TEAL = metal("9dbcba")
FRAME = metal("55605f")
GRILLE = "4d4943"

LOW, ROOF = 19.7, 147.7
FLOORS = 46
RISE = (ROOF-LOW)/FLOORS
SHELF = 12  # Projecting bays begin on this tower floor.


def openings(m, w, z, rise, count, columns, band=1.05, wall=BRICK, out=0):
    """Tall glazed columns behind floor bands. Lit rooms match in both meshes."""
    top = z+count*rise
    corners = [c for c in columns if c[2]]
    # One brick band crosses the flush piers between glass corners.
    spans, start = [], 0
    for s, width, _ in corners:
        spans.append((start, s-width/2))
        start = s+width/2
    spans.append((start, w.length))
    spans = [(a, b) for a, b in spans if any(a < c[0] < b for c in columns if not c[2])]
    for j in range(count+1):
        low = max(z, z+j*rise-band*.28)
        high = min(top, z+j*rise+band*.72)
        for a, b in spans:
            w.panel((a+b)/2, low, b-a, high-low, wall, out+.16)
    for s, width, corner in columns:
        w.panel(s, z, width, top-z, glass(PANE), out+.05)
        for j in range(count):
            sill = z+j*rise+band*.72
            tint = room_window(PANE, *w.pt(s, sill))
            if tint != glass(PANE):
                w.panel(s, sill, width, rise-band, tint, out+.10)
            if m.detail and not corner:
                w.panel(s, sill-.34, min(1.1, width*.7), .24, GRILLE, out+.21)
            if corner:
                w.panel(s, z+j*rise, width, band*.72, TEAL, out+.16)
        if m.detail:
            n = max(2, round(width/1.5))
            for k in range(1, n):
                w.panel(s-width/2+width*k/n, z, .09, top-z, FRAME, out+.13)


def parapet(m, ring, z, height, tint, thick=.34):
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, thick, height, tint, -thick/2, top=TRIM)


def base(m):
    m.prism(SITE, -3, LOW, BRICK, cap=False)
    m.cap([(-27.6, -13.5), (-23.2, -13.5), (-23.2, 10.3), (-27.6, 10.3)], LOW, pavers("9a948a"))
    walls = m.walls(SITE)
    # Maiden Lane, Gold Street, and the plaza at Platt Street.
    for i, bays in ((9, 4), (8, 11), (7, 3)):
        w = walls[i]
        step = w.length/bays
        w.panel(w.length/2, -3, w.length, 16.8, STONE, .06)
        for z, h in ((.75, 3.75), (5.75, 3.2), (10.15, 3.0)):
            for j in range(bays):
                s, width = step*(j+.5), step*.70
                if i == 8 and j == 5 and z < 1:
                    continue
                w.panel(s, z, width, h, room_window(PANE, *w.pt(s, z)), .12)
                if m.detail:
                    for k in (1, 2):
                        w.panel(s-width/2+width*k/3, z, .10, h, FRAME, .19)
                    w.panel(s, z+h*.70, width, .11, FRAME, .22)
                    if z > 5:
                        w.panel(s, z-.62, width, .52, TEAL if z < 9 else GRILLE, .12)
        for z in (5.0, 9.4, 13.7):
            w.box(w.length/2, z, w.length, .30, .22, TRIM, .10)
    w = walls[9]
    openings(m, w, 13.92, 2.89, 2, [(1.3, 2.6, True), (5.0, 1.5, False), (8.1, 1.9, False),
             (11.5, 2.2, False), (14.9, 2.5, False), (18.3, 2.2, False), (21.7, 2.6, False)])
    parapet(m, [(-27.6, -13.5), (-23.2, -13.5), (-23.2, 10.3), (-27.6, 10.3)], LOW, .9, BRICK)
    # The unbroken part of the Gold Street wall continues into the tower.
    openings(m, walls[8], 13.92, 2.89, 2,
             [(1.47, 2.94, True)]+[(31.6-u, 2.0, False) for u in WINDOWS]
             + [(57.73, 2.94, True)])
    openings(m, walls[7], 13.92, 2.89, 2, PLAZA)
    for i in (2, 4, 6):
        openings(m, walls[i], 8.14, 2.89, 4, COURT[i])
    # Main entrance. The broad fascia is blank.
    s = 31.6-2
    w = walls[8]
    w.panel(s, .1, 4.9, 4.4, warm("936b43"), .14)
    w.box(s, 4.75, 8.4, 3.6, .24, metal("665243"), 1.86)
    w.box(s, 4.99, 8.6, 3.8, 1.65, metal("a3b8b5"), 1.96, top="7c8986")
    if m.detail:
        for k in (-1.6, -.8, .8, 1.6):
            w.panel(s+k, .1, .12, 4.4, FRAME, .2)
        m.column(*w.xy(s, .9), .05, 1.05, 2.9, glass("6d675b"), 10)
        for k in (-2.4, 0, 2.4):
            m.light(*w.xy(s+k, 2), 4.6, 2.2, "ffc47b", True)


# Centers of the ordinary windows along Gold Street, measured in X.
WINDOWS = [26.0, 22.9, 19.8, 16.5, 13.5, 9.8, 6.3, 2.5, -.5, -4.2, -7.8, -11.5, -14.5, -18.2]
GLAZED = [15, 1, -13]
PLAZA = [(1.9, 2.1, False), (4.3, .9, False), (7.2, 2.9, False), (10.2, .9, False), (13.45, 3.9, True)]


COURT = {0: [(1.37, 2.74, True), (5.3, 1.9, False), (8.8, 1.9, False), (12.4, 2.2, False)],
         2: [(2+3.25*j, 1.9, False) for j in range(5)],
         4: [(2.4, 4.2, True), (6.9, 1.9, False), (12.0, 4.0, True)],
         6: [(2.2, 1.9, False), (6.9, 2.8, True)]}


def tower(m):
    m.prism(TOWER, LOW, ROOF, BRICK, cap=pavers("b9ab98"))
    w = m.walls(TOWER)
    # Maiden Lane has a blank brick pier beside its western glass corner.
    openings(m, w[9], LOW, RISE, FLOORS, [(1.37, 2.74, True), (6.8, 1.1, False),
             (9.5, 1.8, False), (12.5, 2.4, False), (15.4, 1.7, False),
             (18.4, 2.2, False), (22.37, 2.86, True)])
    openings(m, w[7], LOW, RISE, FLOORS, PLAZA)
    gold = w[8]
    ends = [(1.47, 2.94, True), (53.33, 2.94, True)]
    openings(m, gold, LOW, RISE, SHELF, ends+[(31.6-u, 2.0, False) for u in WINDOWS])
    split = LOW+SHELF*RISE
    plain = [u for u in WINDOWS if min(abs(u-c) for c in GLAZED) > 3]
    openings(m, gold, split, RISE, FLOORS-SHELF, ends+[(31.6-u, 2.0, False) for u in plain])
    for u in GLAZED:
        gold.box(31.6-u, split, 6.0, .42, ROOF-split, BRICK, .21)
        openings(m, gold, split, RISE, FLOORS-SHELF,
                 [(31.6-u-1.42, 2.8, True), (31.6-u+1.42, 2.8, True)], out=.42)
    # Court elevations above the low connecting building.
    for i, columns in COURT.items():
        openings(m, w[i], LOW, RISE, FLOORS, columns)


def roof(m):
    parapet(m, TOWER, ROOF, 1.2, BRICK)
    # The higher western plant court keeps an open top behind its screen.
    plant = [(-22.8, -8.4), (-9, -8.4), (-9, 9.9), (-22.8, 9.9)]
    m.prism(plant, ROOF, 151.6, ashlar("aaa294"), "8f8d86")
    parapet(m, plant, 151.6, 2.1, ashlar("aaa294"))
    for x, y, a, b, h in ((-20, 6.2, 3.4, 3.3, 1.5), (-15, 5.4, 4.1, 3.6, 1.7),
                          (-20.2, 1.6, 2.6, 3.5, 1.3), (-20, -4.5, 3, 4, 1.1)):
        m.box(x, y, 151.62, a, b, h, metal("a9afae"), bottom=False)
        if m.detail:
            m.column(x, y, 151.62+h, .9, .22, "4f5a5e", 10)
    # Lit masonry screen around the round water tank.
    cx, cy, top = -12.9, -5.0, 165.4
    screen = rectangle(cx, cy, 8.8, 9.3)
    m.prism(screen, ROOF, top, ashlar("bfb29c"), cap=False)
    well = [(cx+a*3.85, cy+b*4.05) for a, b in
            ((1, -.45), (1, .45), (.45, 1), (-.45, 1), (-1, .45), (-1, -.45), (-.45, -1), (.45, -1))]
    m.cap(screen, top, TRIM, holes=[well])
    m.sides(well[::-1], 161.5, well[::-1], top, "777168")
    m.cap(well, 161.5, "4f4d49")
    n = 20 if m.detail else 10
    m.column(cx, cy, 161.5, 3.1, 4.4, "a88661", n, cap=False)
    m.column(cx, cy, 165.9, 3.2, 1.4, "b99a78", n, upper=0)
    # The enclosure glows softly after dark.
    m.light(cx, cy, top+.6, 6, "ffcf96")
    if m.detail:
        for w in m.walls(screen):
            for z in (152.9, 157.1, 161.3):
                w.panel(w.length/2, z, w.length, .18, TRIM, .08)
    # Glass solarium and the taller stair and lift housing.
    m.box(-2.6, -1.8, ROOF, 9.0, 6.4, 4.9, glass("6d8587"), top="a4a69f", bottom=False)
    m.box(5.5, -1.1, ROOF, 7.0, 7.8, 8.9, ashlar("b1a797"), top="7e7e79", bottom=False)
    parapet(m, rectangle(5.5, -1.1, 7.0, 7.8), 156.6, .5, ashlar("b1a797"))
    m.box(5.5, -1.1, 156.62, 3.6, 3.6, .8, metal("8e989a"), bottom=False)
    # Lawn on the Gold Street side, open trellis and seating beyond it.
    m.box(4.8, 6.6, ROOF, 26.0, 4.4, .16, turf("5f7d48"), bottom=False)
    white = "e6e2d8"
    for x in (20.8, 25.6):
        for y in (2.7, 6.9):
            m.box(x, y, ROOF, .22, .22, 3.3, white, bottom=False)
    for y in (2.7, 6.9):
        m.box(23.2, y, ROOF+3.1, 5.3, .22, .25, white)
    for j in range(7 if m.detail else 3):
        m.box(20.8+4.8*j/(6 if m.detail else 2), 4.8, ROOF+3.36, .16, 4.7, .16, white)
    for x, y in ((12.4, -1.5), (15.8, -2.8), (18.6, -1.0), (21.3, -4.0), (24.0, -1.6)):
        m.box(x, y, ROOF, 1.9, 1.9, .7, "84664e", bottom=False)
        m.column(x, y, ROOF+.7, .95, 2.4, "687f50", 7 if m.detail else 5, .35)
    if m.detail:
        for j in range(7):
            m.box(12+1.7*j, -7.8, ROOF+.05, .65, 1.9, .35, "765a48")
        for j in range(6):
            m.box(29.6, -2.8+1.9*j, ROOF+.05, 1.9, .65, .35, "765a48")


def build(m):
    base(m)
    tower(m)
    roof(m)
