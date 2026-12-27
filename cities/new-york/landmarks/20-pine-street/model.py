"""20 Pine Street, once the Chase National Bank Building. Metres east and north.

Rings start at the south end of the plaza front (S), then its Cedar Street end,
Cedar, Nassau and Pine. Every tier shares the plaza wall, so tiers simply stack.
"""
from math import hypot
from art import ashlar, brick, glass, metal, room_window, warm, water

PLACE = dict(name="20 Pine Street", at=[-74.0097261, 40.7077347], angle=0,
             group="building", detail=84, replace=[[0, 0, 6, 6]],
             anchor=[10, -5, 151.7], view=[8, -10, 84, 18.02, 54, -50])

STONE = ashlar("d8ccb7")
WALL = brick("d6c9b2")
SHADE = "bbae98"
PALE = "eee4d0"
BEAD = "b3a68f"
GRANITE = ashlar("77736e")
FRAME = metal("35383b")
PANE = "3b4a57"
ROOF = "77756f"
DECK = "b3aa9a"
STEEL = metal("dcddd8")
FLOOR = 3.57
OX, OY = -.15, .9       # Survey roof planes moved onto the city footprint.


def at(*points):
    return [(x+OX, y+OY) for x, y in points]


S, E, N, W = (6.12, -32.72), (31.18, 2.1), (-5.73, 33.29), (-31.22, -3.19)
SLAB = [(18.6, -16.5), (2.6, -5.4)]
TIERS = [
    (0, 65.0, [S, E, N, W]),
    (65.0, 86.4, at((8.6, -30.4), (28.2, -3.1), (24.1, -.1), (24.8, .9),
                    (-4.6, 26.4), (-25.4, -3.5))),
    (86.4, 104.4, at(SLAB[0], (26.1, -6), (19.4, .2), (20.1, 1.1), (-4.3, 20.8),
                     (-20.5, -3.1), (-4.7, -15.6), SLAB[1])),
    (104.4, 118.6, at(SLAB[0], (24.5, -8.3), (14.6, -.1), (15.3, .8), (-3.7, 16.4),
                      (-17, -2.2), (-3, -13.3), SLAB[1])),
    (118.6, 129.2, at(SLAB[0], (23.1, -10.3), (11.3, -.8), (12.3, .6), (-3.5, 13.4),
                      (-14.2, -2.2), (-3.8, -10.5), (-.4, -6.3), (.8, -7), (2.1, -5.1))),
    (129.2, 133.3, at(SLAB[0], (23.1, -10.3), (5.7, 3.7), (6.3, 4.6), (-3.2, 12.4),
                      (-12.9, -1.6), (-3.7, -9.3), (-1.2, -5.7), (-.4, -6.3), (.8, -7),
                      (2.1, -5.1))),
    (133.3, 137.1, at(SLAB[0], (23.1, -10.3), (5.7, 3.7), (2.3, 6.6), (-1.5, 1.3),
                      (-3.4, -1.3))),
]
TOP = at((17.5, -15.8), (22, -9.4), (5.7, 3.7), (2.1, -1.3), (-1.5, 1.3), (-3.4, -1.3))

# Window columns on the plaza front, in metres from the Pine Street corner.
FRONT = [2.6, 6.4, 10.2, 14, 16.9, 19.2, 22.7, 24.9, 27.1, 30.9, 33.5, 37, 40.4]
SLAB_FROM, SLAB_TO = 21.1, 28.7


def windows(m, w, columns, base, top):
    rows = round((top-base)/FLOOR)
    for s in columns:
        if m.detail:
            w.panel(s, base+.1, 1.86, top-base-1, SHADE, .03)
        for k in range(rows):
            window(m, w, s, top-(k+1)*FLOOR+.75)


def window(m, w, s, z):
    if m.detail:
        w.panel(s, z-.1, 1.62, 2.02, FRAME, .06)
        w.panel(s, z-.24, 1.86, .15, PALE, .09)
        tint = room_window(PANE, *w.pt(s, z))
        w.panel(s, z, 1.4, .87, tint, .09)
        w.panel(s, z+.95, 1.4, .87, tint, .09)
    else:
        w.panel(s, z, 1.5, 1.84, room_window(PANE, *w.pt(s, z)), .09)


def spread(length):
    n = max(1, round((length-1.6)/3.4))
    return [.8+(length-1.6)*(i+.5)/n for i in range(n)]


def bands(m, w, top, start=0, end=None):
    """Carved courses above and below the crown storey of each setback."""
    end = w.length if end is None else end
    for z in (top-.82, top-FLOOR-.34):
        w.panel((start+end)/2, z, end-start, .72, PALE, .12)
        if m.detail:
            n = max(1, round((end-start)/1.7))
            for i in range(n):
                w.panel(start+(end-start)*(i+.5)/n, z+.16, .82, .4, BEAD, .15)


def parapet(m, path, z, height=.9, depth=.45, paint=STONE):
    for a, b in zip(path, path[1:]):
        if a == b:
            continue
        w = m.wall(a, b)
        L = w.length
        w.panel(L/2, z, L, height, paint, 0)
        m.quad(w.pt(0, z+height), w.pt(L, z+height), w.pt(L, z+height, -depth),
               w.pt(0, z+height, -depth), paint)
        m.quad(w.pt(L, z, -depth), w.pt(0, z, -depth), w.pt(0, z+height, -depth),
               w.pt(L, z+height, -depth), paint)


def distance(p):
    return hypot(p[0]-S[0], p[1]-S[1])


def tower(m):
    for i, (base, top, ring) in enumerate(TIERS):
        floor = 14.9 if i == 0 else base
        m.prism(ring, floor, top, WALL, DECK if i == 1 else ROOF)
        start, end = distance(ring[0]) if i else 0, distance(ring[1])
        walls = m.walls(ring)
        front = walls[0]
        if i < 2:
            cols = [s for s in FRONT if start+1 < s < end-1]
        else:
            cols = [23.2, 26.6] + [s for s in FRONT[9:] if s < end-1]
            if i == 3:
                cols = [22.7, 24.9, 27.1]
        windows(m, front, [s-start for s in cols], floor, top)
        if i in (0, 6):
            bands(m, front, top)
        elif i == 1:
            bands(m, front, top, 0, SLAB_FROM-start)
        if i in (1, 2, 3):
            bands(m, front, top, SLAB_TO-start)
        for w in walls[1:]:
            blank = i > 1 and w is walls[-1]
            if blank:
                slab_side(m, w, floor, top)
                continue
            if w.length < 2.4:
                continue
            windows(m, w, spread(w.length), floor, top)
            bands(m, w, top)
        # The parapet follows only the edges left open by the next tier.
        after = TIERS[i+1][2] if i < 6 else TOP
        path = [after[1], *ring[1:]] if i < 6 else [ring[-1], *ring[:2], TOP[2]]
        if i < 2:
            path += [ring[0], after[0]]
        if i < 6:
            parapet(m, path, top)
        else:
            parapet(m, [ring[0], ring[1]], top, .5, .3)


def slab_side(m, w, base, top):
    """The nearly blank Pine Street side of the slab. Lift shafts are behind it."""
    L = w.length
    windows(m, w, [L-1.8], base, top)
    for s in (L-5.2, L-8.9):
        w.panel(s, base, .34, top-base, SHADE, .04)
    if L > 15:
        for k in range(round((top-base)/FLOOR)):
            window(m, w, 1.9, top-(k+1)*FLOOR+.75)


def base(m):
    ring = [S, E, N, W]
    m.prism(ring, -4, 14.9, STONE, False)
    for i, w in enumerate(m.walls(ring)):
        w.box(w.length/2, -4, w.length+.24, .3, 5.3, GRANITE)
        w.box(w.length/2, 14.55, w.length+.3, .4, .5, PALE)
        n = 6
        pitch = (w.length-8)/n
        for j in range(n):
            s = 4+(j+.5)*pitch
            door = i in (1, 3) and j == 3
            low, high, wide = (.15, 10.3, 4) if door else (1.7, 9.4, 3.2)
            w.panel(s, low, wide, high-low, FRAME, .19)
            lobby = door or (i*5+j*3) % 7 == 0
            if not m.detail:
                w.panel(s, low+3.6, wide*.91, high-low-3.85, glass("4b5f6c"), .23)
                if lobby:
                    w.panel(s, low+.2, wide*.91, 3.1, warm("86694a"), .23)
            for side in (-1, 1) if m.detail else ():
                x = s+side*wide*.24
                w.panel(x, low+.2, wide*.43, 3.1, warm("86694a") if lobby else glass(PANE), .23)
                w.panel(x, low+3.6, wide*.43, high-low-3.85, glass("4b5f6c"), .23)
            w.panel(s, 10.9, 4, 2.7, FRAME, .06)
            for x in (-1.28, 0, 1.28):
                if m.detail:
                    w.panel(s+x, 11.05, 1.16, 2.4,
                            room_window(PANE, *w.pt(s, 11)), .1)
            if not m.detail:
                w.panel(s, 11.05, 3.7, 2.4, room_window(PANE, *w.pt(s, 11)), .1)
            if m.detail and door:
                w.box(s, 4, wide+.5, 1.3, .3, FRAME, .5)
                for side in (-1, 1):
                    w.box(s+side*(wide/2+.3), .1, .5, .5, 10.3, GRANITE, .1)


def crown(m):
    m.prism(TOP, 137.1, 149.4, WALL, ROOF)
    walls = m.walls(TOP)
    for w in walls:
        for z in (137.5, 145.6, 148.4):
            w.panel(w.length/2, z, w.length, .7, PALE, .1)
        n = max(1, round(w.length/3.6))
        for i in range(n):
            s = w.length*(i+.5)/n
            w.panel(s, 139, 1.5, 6, SHADE, .06)
            if m.detail:
                w.panel(s, 146.5, 1.5, 1.6, SHADE, .06)
                w.panel(s, 139.2, 1.1, 5.6, "81786a", .1)
        w.box(w.length/2, 149.4, w.length, .16, 2.3, metal("5d6062"), -.2)
        if m.detail:
            for i in range(n*2+1):
                w.box(.2+(w.length-.4)*i/(n*2), 149.4, .14, .12, 2.25, metal("8d9090"), -.05)
    # Lift and stair blocks on the inner side of the slab.
    m.prism(at((2.1, -5.1), (-3.4, -1.3), (-4.9, -3.4), (-1.2, -5.7), (-.4, -6.3), (.8, -7)),
            133.3, 138, WALL, ROOF)
    m.prism(at((-1.2, -5.7), (-4.9, -3.4), (-6, -4.9), (-4.7, -5.9), (-5.8, -7.5), (-3.7, -9.3)),
            133.3, 135.4, WALL, ROOF)


def equipment(m):
    side = m.wall(TOP[5], TOP[0])       # Along the slab, towards the plaza.
    def spot(s, inward):
        return side.xy(s, -inward)
    x, y = spot(13.6, 3.9)
    m.box(x, y, 149.4, 7.4, 4.9, 1.7, metal("c6c5bd"), side.angle, bottom=False)
    for s in (11.8, 15.4):
        x, y = spot(s, 3.9)
        m.column(x, y, 151.1, 1.6, .35, STEEL, 14 if m.detail else 8, cap=metal("4c4f50"))
        if m.detail:
            m.column(x, y, 151.45, .35, .12, STEEL, 6)
            for k in range(3):
                m.box(x, y, 151.47, 2.9, .13, .05, STEEL, side.angle+k*1.047, bottom=False)
    # Open white steel frame over the plant at the plaza end.
    for d in (.7, 7.1):
        a, b = side.pt(18.3, 151.5, -d), side.pt(24.9, 151.5, -d)
        m.beam(a, b, .13, STEEL, 4)
    for s in (18.3, 20.5, 22.7, 24.9):
        m.beam(side.pt(s, 151.5, -.7), side.pt(s, 151.5, -7.1), .13, STEEL, 4)
    if m.detail:
        m.beam(side.pt(18.3, 151.5, -.7), side.pt(24.9, 151.5, -7.1), .08, STEEL, 4)
        m.beam(side.pt(24.9, 151.5, -.7), side.pt(18.3, 151.5, -7.1), .08, STEEL, 4)
        for s, d in ((20, 3), (22.5, 5)):
            m.box(*spot(s, d), 149.4, 2, 1.6, 1.3, metal("8b8a83"), side.angle, bottom=False)


def terrace(m):
    """Residents' deck above Pine Street, with a long shallow pool."""
    pine = m.wall(TIERS[1][2][5], TIERS[1][2][0])
    a = pine.angle
    m.box(*pine.xy(35.2, -7.2), 86.4, 11, 2.7, .3, PALE, a, bottom=False)
    m.box(*pine.xy(35.2, -7.2), 86.7, 10.3, 2, .06, water("5f8f97"), a, bottom=False)
    if m.detail:
        for s, d, wide in ((35, -2, 12), (36, -13.2, 9)):
            m.box(*pine.xy(s, d), 86.4, wide, 1.2, .7, metal("5c5a50"), a,
                  top="6d7c4d", bottom=False)
        for s in (6, 12, 19, 25):      # Condensers on the lower Pine Street ledge.
            m.box(*pine.xy(s, 2), 65, 2.2, 1.3, 1.2, metal("a9aaa5"), a, bottom=False)
        cedar = m.wall(E, N)
        for s in (8, 14, 21, 28, 36):
            m.box(*cedar.xy(s, -2.4), 65, 2.4, 1.3, 1.2, metal("8f918d"), cedar.angle, bottom=False)


def build(m):
    base(m)
    tower(m)
    crown(m)
    equipment(m)
    terrace(m)
