"""Pier 90, Manhattan Cruise Terminal.

Local x runs along the pier toward Manhattan, y toward Pier 92. Heights are
NAVD 88 metres, which is also the map's river level, so the working apron
stands 2 m over the water. The approach viaduct belongs to the map.
"""
from math import cos, pi, sin
from art import circle, glass, metal, room_window

WEST, EAST = -154.4, 153.7      # shed ends
ROOF = -145.4                   # river end of the parking deck
SOUTH, NORTH = -17.5, 17.8
APRON, FLOOR, TERRACE = 2.0, 8.5, 9.0
DECK, SHELF, TOP = 15.5, 15.72, 16.7
CUT_X, CUT_Y = -133.0, -11.4    # southwest roof bays removed since 2017
BAY = 6.1

PLACE = dict(name="Pier 90", at=[-73.9988729, 40.7676621], angle=-29.013,
             group="attraction", view=[-84, 0, 8, 17.75, 58, 76],
             anchor=[0, 0, 20], detail=150,
             replace=[[0, 0, 318, 41]],
             pierCut=[[(-163.5, -20.6), (153.8, -20.6), (153.8, 20.4), (-163.5, 20.4)]],
             clear=[[-4, 0, 316, 40]])

WHITE = "e9e8e1"
WALL = "dcdcd5"
SHUTTER = "cfd1cc"
LOUVER = "6b7275"
CONCRETE = "c4c0b4"
SLAB = "b5b0a3"
TIMBER = "50483f"
PARKING = "c8ced0"
WALK = "d9d8d0"
ASPHALT = "938c83"
TERRACE_FLOOR = "cdbf9f"
INNER = "aeb4b3"
MEMBRANE = "4b5359"
PALE = "c3d2d8"
PANE = "2d414c"
PLANT = metal("a59d90")
UNIT = metal("d2d4cf")
STEEL = metal("9aa3a6")
FAN = "3a4043"
YELLOW = "d8b440"

COLUMNS = [-10.8+BAY*k for k in range(-23, 27)]
LAMPS = [-132.6, -108, -83.8, -59.2, -34.8, -10.8, 13.8, 38.1, 62.2, 86.6, 111, 135.5]


def apron(m):
    ring = [(-162.4, -15.5), (-160.2, -19.5), (153.8, -19.5), (153.8, 18.5),
            (-158.6, 19.2), (-162.3, 15.6)]
    m.prism(ring, -.9, 1.45, TIMBER, cap=False)
    m.prism(ring, 1.45, APRON, SLAB, cap=CONCRETE)
    if not m.detail:
        return
    for x in range(-156, 153, 6):
        for y in (-19.62, 19.14 if x < -60 else 18.86 if x < 60 else 18.6):
            m.box(x, y, -.9, .45, .42, 2.6, "3f3933", bottom=False)
    for y in range(-14, 15, 4):
        m.box(-162.45, y, -.9, .42, .45, 2.6, "3f3933", bottom=False)
    for x in range(-150, 150, 24):
        for y in (-18.75, 18.3):
            m.column(x, y, APRON, .24, .55, YELLOW, 6)
    for y in (-15, -5, 5, 15):
        m.column(-160.9, y, APRON, .28, .6, YELLOW, 6)


def side(m, y, sign):
    """One berth face. The same bays carry through both detail levels."""
    def wall(inset, a, b):
        q = y-sign*inset
        return m.wall((a, q), (b, q)) if sign < 0 else m.wall((b, q), (a, q))

    def at(w, x, a, b):
        return x-a if sign < 0 else b-x

    # The lower shutters, second floor edge and roof beam run full length.
    low = wall(.6, WEST, EAST)
    n = low.length
    low.panel(n/2, APRON, n, FLOOR-APRON-.9, SHUTTER, 0)
    band = wall(.28, WEST, EAST)
    band.panel(n/2, 7.55, n, 1.1, CONCRETE, 0)
    start = CUT_X if sign < 0 else ROOF
    beam = wall(.28, start, EAST)
    q = beam.length
    beam.panel(q/2, 14.25, q, .95, WHITE, 0)
    for x in COLUMNS + [WEST+.5, EAST-.5]:
        top = 14.25 if x > start-.4 else 7.6
        m.box(x, y-sign*.5, APRON, .92, .7, top-APRON, WHITE, top=False, bottom=False)

    glazed = wall(2.7, start, EAST)
    for x in COLUMNS:
        mid = x+BAY/2
        if mid > EAST-2:
            continue
        s = at(low, mid, WEST, EAST)
        if m.detail:
            low.panel(s, 3.45, 4.7, 1.55, LOUVER, .05)
            for i in range(9):
                low.panel(s-2.08+i*.52, 3.45, .2, 1.55, SHUTTER, .1)
            low.panel(s, 6.55, 5.1, .07, INNER, .05)
        else:
            low.panel(s, 3.45, 4.7, 1.55, "969b9b", .05)
        if mid < start:
            continue
        s = at(glazed, mid, start, EAST)
        glazed.panel(s, 9.15, 5.5, 3.3, room_window(PANE, mid, y, 9.15), .06)
        if m.detail:
            for i in (-1, 0, 1):
                glazed.panel(s+i*1.38, 9.15, .1, 3.3, STEEL, .1)
            glazed.panel(s, 10, 5.5, .08, STEEL, .1)

    # The gallery guard stands just behind the columns.
    guard = wall(.42, start, EAST)
    q = guard.length
    for z in ((8.95, 9.65) if m.detail else (9.6,)):
        guard.panel(q/2, z, q, .09, WHITE, 0)
    if m.detail:
        for x in COLUMNS:
            if x < start-.1 or x+BAY > EAST:
                continue
            for i in range(1, 7):
                guard.panel(at(guard, x+i*BAY/7, start, EAST), 8.65, .07, 1, WHITE, 0)


def shed(m):
    m.prism([(WEST, SOUTH+.62), (EAST, SOUTH+.62), (EAST, NORTH-.62), (WEST, NORTH-.62)],
            APRON, FLOOR, WALL, cap=INNER)
    # Floor edges reach the face, giving the open gallery a real depth.
    for y in (SOUTH+.45, NORTH-.45):
        m.box((WEST+EAST)/2, y, FLOOR-.95, EAST-WEST, .33, 1.1, CONCRETE, bottom=False)
    m.prism([(ROOF+.6, CUT_Y), (CUT_X, CUT_Y), (CUT_X, SOUTH+2.7), (EAST, SOUTH+2.7),
             (EAST, NORTH-2.7), (ROOF+.6, NORTH-2.7)], FLOOR, 15.1, WALL, cap=False)
    # Ground wall below the east end meets the shore road.
    m.box(EAST-.3, 0, -.3, .7, 34, 2.4, CONCRETE, bottom=False)
    side(m, SOUTH, -1)
    side(m, NORTH, 1)
    face = m.wall((EAST, SOUTH), (EAST, NORTH))
    for s in (3, 8.9, 14.8, 20.7, 26.6, 32.5):
        face.panel(s, 2.3, 4.7, 5, SHUTTER, .06)
        face.panel(s, 9.2, 4.7, 3.3, room_window(PANE, 154, s, 9.2), .06)


def roof(m):
    ring = [(ROOF, CUT_Y-.2), (CUT_X-.3, CUT_Y-.2), (CUT_X-.3, SOUTH), (EAST+.2, SOUTH),
            (EAST+.2, NORTH), (ROOF, NORTH)]
    m.prism(ring, 15.1, DECK, CONCRETE, cap=False, bottom=True)
    asphalt = [(99, 1), (EAST+.2, 1), (EAST+.2, 3.8), (141, 3.8), (129.5, 14.2), (99, 14.2)]
    m.cap(ring, DECK, PARKING, [asphalt[::-1]])
    m.cap(asphalt, DECK, ASPHALT)
    # Parapets and the slightly raised walks along both sides.
    for y, x, s in ((SOUTH, CUT_X-.3, -1), (NORTH, ROOF, 1)):
        n = 149-x if s < 0 else 148.8-x
        m.box(x+n/2, y-s*.17, DECK-.35, n, .34, TOP-DECK+.35, CONCRETE, top=WHITE)
        m.box(x+n/2, y-s*1.25, DECK, n-.6, 1.8, SHELF-DECK, WALK, bottom=False)
    m.box(ROOF+.17, (CUT_Y+NORTH)/2, DECK, .34, NORTH-CUT_Y-.5, .95, CONCRETE, top=WHITE)
    m.prism([(130, 15.55), (141.5, 4.6), (EAST+.1, 4.6), (EAST+.1, 15.55)],
            DECK, SHELF, CONCRETE, cap=WALK)
    # Guard around the missing southwest roof bays.
    path = [(ROOF+.5, CUT_Y+.6), (CUT_X+.4, CUT_Y+.6), (CUT_X+.4, SOUTH+.5)]
    for a, b in zip(path, path[1:]):
        for z in ((16, 16.6) if m.detail else (16.6,)):
            m.beam((*a, z), (*b, z), .05, STEEL, 3)
        if m.detail:
            for i in range(6):
                t = i/5
                m.beam((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, DECK),
                       (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, 16.6), .05, STEEL, 3)
    if m.detail:
        def stripe(x, y, dx, dy):
            nx, ny = .07*dy/6, .07*dx/6
            z = DECK+.05
            m.quad((x-nx, y+ny, z), (x+nx, y-ny, z), (x+dx+nx, y+dy-ny, z),
                   (x+dx-nx, y+dy+ny, z), "e6e4d8")
        for i in range(24):
            stripe(-108+i*3.05, 14.6, 2.6, -5)
        for i in range(14):
            stripe(-104+i*3.05, -5.5, 3, 5)
        for i in range(16):
            stripe(100.5+i*3.05, -9.8, 2.4, -4.8)
        for i in range(9):
            stripe(101+i*3.05, 8.8, 2.6, 5)
        for cx in (-126.2, 38.0-9.2):
            curb = [(cx+4*cos(pi*(.5+i/8)), 4*sin(pi*(.5+i/8))) for i in range(9)]
            m.prism(curb, DECK, DECK+.18, WALK)


def river_end(m):
    """Open terrace, enclosed plant and the blank stair tower."""
    m.prism([(WEST, SOUTH+.62), (CUT_X, SOUTH+.62), (CUT_X, CUT_Y), (ROOF+.6, CUT_Y),
             (ROOF+.6, 6), (WEST, 6)], FLOOR, TERRACE, CONCRETE, cap=TERRACE_FLOOR)
    m.box((WEST+CUT_X)/2, SOUTH+.45, FLOOR, CUT_X-WEST, .4, .85, WHITE)
    m.box(WEST+.2, (6+SOUTH)/2+.3, FLOOR, .4, 6-SOUTH-.6, .85, WHITE)
    # Plant room with its sunken dark roof inside a white rim.
    x, y, w, d = (WEST+ROOF+.6)/2, (6+NORTH-.2)/2, ROOF+.6-WEST, NORTH-.2-6
    m.box(x, y, FLOOR, w, d, 5.5, PALE, top=MEMBRANE)
    for a, b, p, q in ((x, 6.12, w, .24), (x, NORTH-.32, w, .24),
                       (WEST+.12, y, .24, d-.5), (ROOF+.48, y, .24, d-.5)):
        m.box(a, b, 14, p, q, .75, WHITE)
    m.box(-149.2, 11, 14.15, 2.7, 6.4, 2.1, UNIT)
    # Stair tower projects past the river wall.
    m.box(-155.7, -9.6, APRON, 3.2, 6.2, 9.4, PALE, top=MEMBRANE)
    for a, b, p, q in ((-155.7, -6.62, 3.2, .24), (-155.7, -12.58, 3.2, .24),
                       (-157.18, -9.6, .24, 5.7), (-154.22, -9.6, .24, 5.7)):
        m.box(a, b, 11.4, p, q, .5, WHITE)
    end = m.wall((WEST, NORTH-.62), (WEST, SOUTH+.62))
    end.panel(16.6, 2.05, 4.4, 4.7, "2f3332", .05)          # goods opening
    end.panel(5.7, 6.9, 11, .12, CONCRETE, .05)
    upper = m.wall((ROOF+.6, 6), (ROOF+.6, CUT_Y))
    upper.panel(5.4, 9.1, 3.8, 3, "a08f79", .05)            # roller door
    if m.detail:
        end.panel(16.6, 6.75, 4.8, .2, STEEL, .09)
        for s, z in ((9.2, 11.9), (10.3, 12.5), (11.2, 11.6), (13.2, 10.8)):
            upper.panel(s, z, .7, .7, LOUVER, .05)
        for y in (9.2, 10.8, 12.4):
            m.cap(circle(-149.2, y, .6, 10), 16.3, FAN)


def headhouse(m):
    """Taxi and elevator lobby at the road, over the northeast corner."""
    base = SHELF
    m.prism([(138, 10.7), (142, 10.7), (142, 7.4), (145.6, 4.6), (148, 4.6), (148, 14.6),
             (138, 14.6)], base, 19.9, WHITE, cap=MEMBRANE)
    m.box(151.1, 13.55, base, 6.2, 7.9, 19.4-base, WALL, top=MEMBRANE)
    m.box(151.3, 7.1, base, 6.6, 5, 21.1-base, WHITE, top=MEMBRANE)
    m.box(151.3, 7.1, 21.1, 2.6, 2, 1.9, UNIT)
    # Stairs outside each berth face reach the apron.
    m.box(151, 18.35, APRON, 5.6, 1.7, 19.4-APRON, WALL, top=MEMBRANE)
    m.box(151.4, -18, APRON, 5, 3, 19.6-APRON, WHITE, top=MEMBRANE)
    m.wall((138, 10.7), (142, 10.7)).panel(2, 16.1, 3.4, 2.6, glass(PANE), .06)
    m.wall((142, 7.4), (145.6, 4.6)).panel(2.28, 16.1, 3.9, 2.6, glass(PANE), .06)
    m.wall((138, 14.6), (138, 10.7)).panel(1.95, 16.1, 3.2, 2.6, glass(PANE), .06)
    m.wall((148, 4.6), (154.6, 4.6)).panel(3.3, 16.1, 4.8, 2.6, room_window(PANE, 151, 4.6, 16), .06)
    if m.detail:
        m.box(151, 12.8, 19.4, 1.5, 2, 1.4, UNIT)
        for x in (139, 140, 141):
            m.wall((x-.05, 10.7), (x+.05, 10.7)).panel(.05, 16.1, .1, 2.6, WHITE, .1)


def equipment(m):
    def fans(x, y, z, a, spots, r=.62):
        if m.detail:
            for u, v in spots:
                m.cap(circle(x+u*cos(a)-v*sin(a), y+u*sin(a)+v*cos(a), r, 10), z+.05, FAN)

    # Low roof stair and vent housings.
    for x, y in ((-119.4, 11), (-118.8, -11.6), (-45.2, -11.6), (27.6, 11)):
        m.box(x, y, DECK, 6.2, 2.4, 2.8, WHITE, bottom=False)
        if m.detail:
            m.wall((x-3.1, y-1.2), (x+3.1, y-1.2)).panel(3.1, 16, 4.6, 1.6, "b59a82", .05)
            m.box(x, y, 18.3, 6.5, 2.7, .14, CONCRETE)
    a = .87
    for x, y in ((-57.8, -1.7), (-57.6, 3.1)):
        if m.detail:
            m.box(x, y, DECK, 4.6, 2, .8, FAN, a, bottom=False)
        m.box(x, y, 16.3, 5.4, 2.7, 2.9, PLANT, a)
        fans(x, y, 19.2, a, ((-1.3, 0), (1.3, 0)), .95)
    a = .7
    m.box(47.8, -.6, DECK, 15.5, 7.4, .9, STEEL, a, bottom=False)
    for v in (-1.9, 1.9):
        x, y = 47.8-v*sin(a), -.6+v*cos(a)
        m.box(x, y, 16.4, 14.2, 2.5, 2.8, PLANT, a)
        end = -1 if v < 0 else 1
        fans(x, y, 19.2, a, [(end*(1.2+1.5*i), w) for i in range(4) for w in (-.6, .6)], .5)
    for x in (37.8, 40.8):
        m.box(x, 5, DECK, 1.7, 1.7, 2.7, PLANT, bottom=False)
    # The packaged chiller stands in an open screen.
    m.box(80.4, .4, DECK+.35, 11, 4, 2.2, UNIT)
    fans(80.4, .4, 18.05, 0, [(2.7+i*1.2, j*1.15) for i in range(3) for j in (-1, 0, 1)], .45)
    ring = [(73, -3), (87.6, -3), (87.6, 3.8), (73, 3.8)]
    for z in ((16.6, 17.7) if m.detail else (17.7,)):
        m.edge(ring, z, .07, STEEL, 3)
    if m.detail:
        for (p, q), (r, s) in zip(ring, ring[1:]+ring[:1]):
            for i in range(4):
                x, y = p+(r-p)*i/4, q+(s-q)*i/4
                m.beam((x, y, DECK), (x, y, 17.7), .07, STEEL, 3)
    m.box(150.7, -12.7, DECK, 4.7, 2.6, 2.1, PLANT, bottom=False)
    fans(150.7, -12.7, 17.6, 0, ((-1.5, 0), (0, 0), (1.5, 0)), .6)


def lamps(m):
    def pole(x, y, z, top, heads):
        m.column(x, y, z, .16, top-z, STEEL, 6 if m.detail else 3, .1)
        for dx, dy in heads:
            m.box(x+dx, y+dy, top-.2, .75, .5, .26, FAN)
        m.light(x, y, top-.3, 17, "ffd9a0", True)

    for x in LAMPS:
        if x > CUT_X:
            pole(x, -16.8, SHELF, 27, [(0, .5)])
        pole(x, 17.05, SHELF, 31.2 if x > 135 else 27, [(0, -.5)])
    pole(-126.2, -.5, DECK, 26.8, [(-.6, 0), (.6, 0)])
    m.column(153.2, -16.6, 19.6, .2, 15.3, STEEL, 6 if m.detail else 4, .1)


def build(m):
    apron(m)
    shed(m)
    roof(m)
    river_end(m)
    headhouse(m)
    equipment(m)
    lamps(m)
