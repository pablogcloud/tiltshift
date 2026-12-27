"""Stepped buff-brick tower whose ribbed shaft rises behind a lower corner wing."""
from math import pi
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="88 Greenwich Street", at=[-74.0140896, 40.7078842], angle=-24,
             group="tower", detail=60, view=[0, 0, 74, 17.6, 54, 28],
             anchor=[0, 0, 143], replace=[[0, 0, 8, 8]])

# The surveyed outline, turned so that +x follows Rector Street eastward.
SITE = [(-24.19, -20.27), (28.39, -21.08), (24.55, 19.49), (24.38, 21.18),
        (22.03, 21.12), (10.11, 20.81), (-28.90, 19.78), (-29.40, 18.96),
        (-29.32, 18.29)]
BASE, FLOOR, TOP = 10.5, 3.6, 138.07

BUFF = brick("d6c5a4")
PALE = "e6d9bd"
PINK = "c0917a"
UMBER = "8c685a"
STONE = ashlar("d6d0c2")
BLACK = metal("2c2f33")
DECK = "b3aa9c"
PANE = "43525e"
STEEL = metal("b9c0c2")


def at(x, y):
    """Follow the skewed lot lines above the exact ground outline."""
    y *= 1+.0012*x
    return x-.114*y, y


def block(m, x0, y0, x1, y1, z, top, tint=BUFF, cap=DECK, band=True):
    ring = [at(x0, y0), at(x1, y0), at(x1, y1), at(x0, y1)]
    m.prism(ring, z, top, tint, cap)
    walls = m.walls(ring)
    if band:
        for w in walls:
            w.panel(w.length/2, top-.75, w.length, .75, PALE, .05)
    return walls


def row_height(j):
    return BASE+.75+FLOOR*j


def windows(m, wall, bays, first, last, width=1.45, h=2.05, sash=True):
    """Fill floors first to last-1. Each bay is a distance along the wall."""
    for s in bays:
        for j in range(first, last):
            z = row_height(j)
            wall.panel(s, z, width, h, room_window(PANE, *wall.pt(s, z)), .13)
            if m.detail and sash:
                wall.panel(s, z+h*.5, width, .11, BLACK, .17)
                wall.panel(s, z-.2, width+.2, .18, PALE, .15)


def strips(m, wall, bays, z, top, tint, width=1.6):
    for s in bays:
        wall.panel(s, z, width, top-z, tint, .07)


def crest(m, wall, top, spots):
    """Raised brick blocks break up each parapet."""
    for s, w, h in spots:
        wall.box(s, top, w, .55, h, BUFF, -.32, PALE)


def zigzag(m, wall, s0, s1, z, h, n, tint=PALE):
    step = (s1-s0)/n
    for i in range(n):
        a = s0+i*step
        m.tri(wall.pt(a, z, .1), wall.pt(a+step, z, .1),
              wall.pt(a+step/2, z+h, .1), tint)


def shops(m):
    walls = m.walls(SITE)
    for index, count in ((0, 0), (1, 7), (5, 7), (8, 6)):
        w = walls[index]
        if not count:
            continue
        step = (w.length-1.6)/count
        for i in range(count):
            s = .8+(i+.5)*step
            door = index == 1 and i == 3
            width = step*(.8 if door else .68)
            w.panel(s, .35, width, 8.0, BLACK, .06)
            if door:
                w.panel(s, .4, width*.7, 3.6, warm("806451"), .1)
                w.box(s, 4.2, width+1, 2.4, .55, BLACK, 1.25)
                continue
            lower = warm("877969") if (i*3+index) % 4 == 0 else glass("4d5c62")
            w.panel(s, .7, width*.9, 3.3, lower, .1)
            w.panel(s, 5.0, width*.9, 3.0, glass("566971"), .1)
            if m.detail:
                for k in (-.17, .17):
                    w.panel(s+width*k, .7, .1, 7.3, BLACK, .14)
    for w in walls:
        w.box(w.length/2, BASE-.35, w.length, .5, .35, BLACK, .05)
    # Two plain cloths beside the residential door. No emblem is reproduced.
    w = walls[1]
    step = (w.length-1.6)/7
    for k in (2, 5):
        s = .8+k*step
        m.beam(w.pt(s, 6.6, .1), w.pt(s, 8.4, 3), .07, BLACK, 4)
        for q in ((0, 1, 2, 3), (3, 2, 1, 0)):
            p = [w.pt(s, 7.2, 1.1), w.pt(s, 8.3, 2.9),
                 w.pt(s, 5.4, 2.7), w.pt(s, 4.9, 1.2)]
            m.quad(*[p[i] for i in q], "99a0a2")


def greenwich(m):
    """Four ribbed bays between paired windows, then two stepped shoulders."""
    w = block(m, 7.5, -20.2, 25.8, 4.6, BASE, 54.6)
    east, south = w[1], w[0]
    n = east.length
    ribs = [n*.31, n*.43, n*.55, n*.67]
    pairs = [n*.07, n*.16, n*.79, n*.87, n*.96]
    strips(m, east, ribs, row_height(1), 53.2, UMBER)
    windows(m, east, ribs+pairs, 0, 12)
    windows(m, south, [3, 5.4, 11, 15.5], 4, 12)
    crest(m, east, 54.6, [(1.3, 2.6, 1.3), (n*.25, 1.4, .8), (n*.73, 1.4, .8),
                         (n-1.3, 2.6, 1.3)])
    if m.detail:
        for s in ribs+pairs:
            z = row_height(1)-.85
            m.quad(east.pt(s, z-.32, .1), east.pt(s+.32, z, .1),
                   east.pt(s, z+.32, .1), east.pt(s-.32, z, .1), "6f9b78")
        for s in ribs:      # Raised brick key pattern under the third floor
            for k in (-.45, 0, .45):
                east.panel(s+k, row_height(2)-1.3, .14, 1.0, "3f302e", .11)
    # Corner pavilions stand higher than the terrace between them.
    mid = block(m, 7.5, -20.2, 22.2, 3.6, 54.6, 61.8)
    windows(m, mid[1], [n*.34, n*.45, n*.56, n*.67], 12, 14)
    windows(m, mid[0], [3, 5.4, 11], 12, 14)
    for y0, y1 in ((-20.05, -12.6), (-3.4, 3.4)):
        p = block(m, 14, y0, 23.6, y1, 54.6, 66.2)
        windows(m, p[1], [2.1, 4.8], 12, 15)
        if m.detail:
            zigzag(m, p[1], .3, p[1].length-.3, 65.6, .9, 7, "a8bda0")
    slab = block(m, 7.5, -20.0, 18.6, 2.6, 61.8, 76.2)
    windows(m, slab[1], [2, 4.4, 8, 11, 14, 17.8, 20.3], 15, 18)
    windows(m, slab[0], [2.6, 5.2, 8.8], 14, 18)
    windows(m, slab[2], [2.2], 13, 18)
    crest(m, slab[1], 76.2, [(1.4, 2.8, 1), (n*.86, 2.8, 1)])


def wing(m):
    """The low corner wing has broad three-part windows and roof machinery."""
    w = block(m, -9, 4.6, 25.2, 20.0, BASE, 41.0)
    for wall, wide, narrow in ((w[1], (5.0, 11.0), (1.4,)),
                               (w[2], (6.4, 12.4, 18.4, 24.4, 30.2), (2.0,))):
        windows(m, wall, narrow, 0, 8)
        windows(m, wall, wide, 0, 8, 3.7)
        if m.detail:
            for s in wide:
                for k in (-.95, .95):
                    wall.panel(s+k, row_height(0), .13, FLOOR*7+2.05, BLACK, .16)
                for j in range(7):  # Brick closes the mullion between floors
                    wall.panel(s, row_height(j)+2.05, 3.8, FLOOR-2.05, BUFF, .19)
        crest(m, wall, 41.0, [(1.3, 2.6, 1.1)]+[(s+3, 1.3, .7) for s in wide[:-1]])
    hut = block(m, -8.5, 5.7, 18.5, 14.4, 41.0, 48.6)
    for s in (4, 9.5, 15):
        hut[2].panel(s, 43.4, 3.6, 2.4, metal("4a4c4c"), .1)
    hut[1].panel(4.3, 43.4, 3.4, 2.4, metal("4a4c4c"), .1)
    # Exhaust drums sit on a steel shelf projecting toward Rector Street.
    x, y = at(6, 16)
    m.box(x, y, 48.7, 6.2, 7.2, .4, BLACK)
    for dx in (-1.3, 1.3):
        m.column(x+dx, y+1, 49.1, .95, 3.4, STEEL, 12 if m.detail else 6)
    if m.detail:
        for z in (49.1, 49.6):
            m.edge([at(-8.4, 5.9), at(18.4, 5.9), at(18.4, 14.3), at(-8.4, 14.3)],
                   z, .035, BLACK, 3)
        for z in (41.5, 42):
            m.rail([(*at(*p), z) for p in ((25, 5), (25, 19.8), (-8, 19.8))], .035, BLACK, 3)


def washington(m):
    """Terraces climb away from the Rector and Washington corner."""
    north = block(m, -26.3, 9.5, -9, 20.0, BASE, 44.6)
    low = block(m, -26.3, -20.1, -9, 9.5, BASE, 51.0)
    windows(m, north[3], [2.0, 5.1, 8.2], 0, 9)
    windows(m, north[2], [2.2, 5.2, 8.2, 11.7, 14.8], 0, 9)
    ribs = [2.4+2.9*i for i in range(6)]
    strips(m, low[3], ribs, row_height(1), 49.8, UMBER)
    windows(m, low[3], ribs+[21, 23.3, 26.3, 28.4], 0, 11)
    windows(m, low[0], [3, 5.6, 10.5, 13.6], 4, 11)
    crest(m, north[3], 44.6, [(1.4, 2.8, 1.3), (6.7, 1.4, .7)])
    crest(m, north[2], 44.6, [(1.4, 2.8, 1.3), (15.8, 2.8, 1.3)])
    crest(m, low[3], 51, [(1.2, 2.2, 1), (19.2, 1.6, .9), (28.4, 2.4, 1)])
    a = block(m, -23.7, 9.5, -9, 17.2, 44.6, 54.6)
    b = block(m, -23.7, -20.0, -9, 9.5, 51.0, 61.8)
    windows(m, a[3], [2.0, 5.2], 10, 12)
    windows(m, a[2], [4.0, 7, 10], 10, 12)
    windows(m, b[3], [2.6, 5.4, 9.2, 12, 14.8, 17.6, 21.8, 25.4], 12, 14)
    windows(m, b[0], [2.5, 5.3, 10.6], 12, 14)
    if m.detail:
        zigzag(m, north[3], .4, 10, 42.7, .8, 9)
        zigzag(m, north[2], .4, 16.8, 42.7, .8, 15)
    c = block(m, -21.0, -19.8, -8.5, 12.4, 61.8, 69.0)
    windows(m, c[3], [2.4+3.4*i for i in range(9)], 15, 16)
    windows(m, c[0], [2.5, 5.4, 9.4], 15, 16)
    for s in (3.2, 5.6, 8.0):   # Slim terracotta panels facing Rector Street
        c[2].panel(s, 63.6, .8, 3.9, UMBER, .1)
    d = block(m, -18.3, -15.4, -8.5, 9.8, 69.0, 76.2)
    windows(m, d[3], [2.4+3.4*i for i in range(7)], 17, 18)
    windows(m, d[0], [2.4, 5.4], 17, 18)


def shaft(m):
    """Ribbed office shaft, with small stair windows in the broad north wall."""
    walls = block(m, -14, -11.2, 14, 6.4, 24, 124.6)
    south, east, north, west = walls
    bays = [2+2.67*i for i in range(10)]
    strips(m, south, bays, 40, 121.4, PINK)
    windows(m, south, bays, 6, 31)
    glazed = [2.0, 4.6, 8.4, 10.9, 13.4]
    strips(m, east, glazed[2:], 76.2, 121.4, PINK)
    windows(m, east, glazed, 18, 31)
    windows(m, east, [16.2], 18, 31, .7, 1.4, False)
    west_bays = [4, 6.6, 9.2, 11.8, 14.4]
    strips(m, west, west_bays[1:4], 76.2, 121.4, PINK)
    windows(m, west, west_bays, 18, 31)
    slots = [4.3, 23.9]
    strips(m, north, slots, 50, 121.4, PINK, 1.3)
    windows(m, north, slots, 11, 31, 1.2, 1.9, False)
    windows(m, north, [18.7, 21.2], 11, 31, 1.0, 1.7, False)
    for i, s in enumerate((7.8, 10.6, 12.2, 13.8, 15.4, 17.0)):
        low = (50, 50, 57, 64, 64, 57)[i]
        north.panel(s, low, .75, 119-low, PINK, .07)
    for s, start in ((7.8, 12), (10.6, 13)):
        for j in range(start, 31, 5):
            north.panel(s, row_height(j), .9, 1.9, glass("30363a"), .12)
    for w in walls:
        w.panel(.35, 78, .35, 44, PINK, .07)
        w.panel(w.length-.35, 78, .35, 44, PINK, .07)
        crest(m, w, 124.6, [(1.3, 2.6, 1.2), (w.length-1.3, 2.6, 1.2)])
        if m.detail:
            zigzag(m, w, .6, w.length-.6, 121.9, 1.1, round(w.length/1.35))
    a = block(m, -11.6, -9.6, 11.6, 6.0, 124.6, 131.6)
    for w in a:
        n = max(4, round(w.length/3))
        windows(m, w, [w.length*(i+.5)/n for i in range(n)], 32, 33, 1.3, 1.9)
        crest(m, w, 131.6, [(1.1, 2.2, 1), (w.length-1.1, 2.2, 1)])
        if m.detail:
            zigzag(m, w, .5, w.length-.5, 129.3, 1.2, round(w.length/1.5))
    # The screen wall holds a recessed machinery deck, seen from overhead.
    b = block(m, -8.8, -8.0, 8.8, 5.6, 131.6, 136.6, cap="77736d")
    for w in b:
        for k in range(5):
            w.panel(w.length/2+(k-2)*1.35, 133.1, .7, 1.7, UMBER, .1)
        w.box(w.length/2, 136.6, w.length, .45, TOP-136.6, BUFF, -.24, PALE)


def machinery(m):
    n = 16 if m.detail else 8
    x, y = at(3.9, -1.2)
    m.box(x, y, 136.6, 6.2, 8.6, 3.3, metal("a9b4b5"))
    for dy in (-2.05, 2.05):
        m.column(x, y+dy, 139.9, 1.65, .55, STEEL, n, cap="343a3d")
        if m.detail:
            for k in range(3):
                a = pi*k/3
                m.box(x, y+dy, 140.48, 2.9, .3, .05, STEEL, a, bottom=False)
    x, y = at(-4, .2)
    m.column(x, y, 136.6, 1.75, 3.7, "76604c", n, cap=False)
    m.column(x, y, 140.3, 1.95, 1.4, "a28867", n, upper=0)
    x, y = at(-4.5, 3.6)
    m.box(x, y, 136.6, 5, 2.4, 2.5, PALE)
    # Residents' terraces remain simple paving and planting.
    x, y = at(12.8, -14.6)
    m.box(x, y, 76.2, 9.2, 8.6, .12, "857a76", bottom=False)
    for x, y, z in ((-14.3, -17.4, 69), (12.8, -2.6, 76.2)):
        x, y = at(x, y)
        m.box(x, y, z, 5.2, 2.6, .7, "71805a", bottom=False)


def build(m):
    m.prism(SITE, -1.2, BASE, STONE, DECK)
    shops(m)
    block(m, -9, -19.9, 7.5, -11.2, BASE, 24, band=False)   # Light court floor
    greenwich(m)
    wing(m)
    washington(m)
    shaft(m)
    machinery(m)
