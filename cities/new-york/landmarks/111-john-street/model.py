"""111 John Street, the former Indemnity Building. John is southwest,
Pearl southeast, Cliff northwest. The lot-line wall faces the parking lot."""
from math import hypot

from art import ashlar, brick, edges, glass, metal, rectangle, room_window, warm

PLACE = dict(name="111 John Street", group="tower",
             at=[-74.0055548, 40.7077748], angle=0,
             replace=[[0, 0, 6, 6]], anchor=[3, 0, 104],
             view=[2, -6, 52, 18.12, 45, -15], detail=100)

TAN = brick("d6c3a6")
SIDE = brick("c2af95")
STONE = ashlar("e2d6bf")
COPING = "e0d2b8"
RIB = "ab9675"
SHADE = "b8a486"
ROOF = "aaa59b"
GLASS = "4b5c66"
FRAME = "45433e"
BRONZE = metal("5b5142")
STEEL = metal("8d979b")

# The lot line is shared by every tier. Each ring starts at Cliff and John.
LOT = [(15.53, -3.45), (12.32, 1.17), (6.88, 7.95), (10.07, 10.5)]
WEST, SOUTH = (-26.93, 14.22), (8.18, -31.64)
RUN = hypot(SOUTH[0]-WEST[0], SOUTH[1]-WEST[1])
DX, DY = (SOUTH[0]-WEST[0])/RUN, (SOUTH[1]-WEST[1])/RUN

BASE = 14.
STEP = (39.8-BASE)/7
JOHN = [(2.4, 1), (5.2, 1), *[(RUN/2+4.3*(k-4.5), 2) for k in range(10)],
        (RUN-5.2, 1), (RUN-2.4, 1)]

# Ring, roof, storeys, bays on Pearl, bays on Cliff.
SHAFT = [WEST, SOUTH, (23.09, -24.71), *LOT, (2.21, 30.83)]
TIERS = [
    (SHAFT, 24.8, [BASE+STEP*k for k in range(3)], 3, 7),
    ([(-23, 9.1), SOUTH, (23.09, -24.71), *LOT, (4.5, 24.9)],
     39.8, [BASE+STEP*k for k in range(3, 7)], 3, 7),
    ([(-21.1, 10.3), (8.8, -28.7), (22.5, -23.05), *LOT, (4.5, 24.9)],
     52.4, [39.9+4.1*k for k in range(3)], 4, 6),
    ([(-17.5, 12.4), (10.1, -23.9), (21.1, -19.1), *LOT, (4.5, 24.9)],
     73.6, [52.4+4.18*k for k in range(5)], -4, 5),
    ([(-13.3, 11.6), (-6.4, 2.45), (1.6, -8.1), (10.8, -20.2), (20.2, -16.6),
      *LOT, (5.6, 22.06)], 87.6, [73.7+4.55*k for k in range(3)], -4, 4),
    ([(-11.5, 11.2), (-5.3, 3.2), (-6.4, 2.45), (1.6, -8.1), (2.9, -7.05),
      (11.5, -18.6), (19.6, -14.9), *LOT, (6, 21)], 94.4, [88.5], -4, 4),
]
# Shoulders in front of the main John Street planes.
PAVILIONS = [
    ([(-14.1, -2.55), (-5.2, -14.15), (-3.4, -12.7), (-12.3, -1.1)], 39.8, 46.9),
    ([(1.1, -12.1), (5.4, -17.8), (7.7, -16.1), (3.4, -10.4)], 73.6, 81.1),
    ([(-14.7, 8.7), (-10.3, 2.9), (-8, 4.6), (-12.4, 10.4)], 73.6, 81.1),
    ([(-9, 3.9), (2.4, -11.1), (3.4, -10.4), (1.6, -8.1), (-6.4, 2.45), (-8, 4.6)],
     73.6, 80.9),
]

# Convex outlines used to leave out windows hidden behind a shoulder.
SHOULDERS = [*PAVILIONS[:3], ([(-9, 3.9), (2.4, -11.1), (3.4, -10.4), (-8, 4.6)], 73.6, 80.9)]


def side(wall):
    nx, ny = wall.sn, -wall.cs
    if nx*DY-ny*DX > .97:
        return "john"
    if ny < -.8:
        return "pearl"
    if ny > .75 and wall.length > 8:
        return "cliff"
    return "lot"


def near(p, ring):
    """Distance from a corner to the closest wall of the tier below."""
    best = 1e9
    for a, b in edges(ring):
        ux, uy = b[0]-a[0], b[1]-a[1]
        t = max(0, min(1, ((p[0]-a[0])*ux+(p[1]-a[1])*uy)/(ux*ux+uy*uy)))
        best = min(best, hypot(p[0]-a[0]-t*ux, p[1]-a[1]-t*uy))
    return best


def bays(wall, face, pearl, cliff):
    """Bay centre and number of sashes, aligned from one tier to the next."""
    length = wall.length
    if face == "john":
        start = (wall.a[0]-WEST[0])*DX+(wall.a[1]-WEST[1])*DY
        return [(s-start, n) for s, n in JOHN
                if s-start > .55+.65*n and s-start < length-.55-.65*n]
    if face == "pearl":
        if pearl == 3:                       # one sash beside John, then pairs
            return [(2.05, 1), (5.9, 2), (9.95, 2), (14, 2)]
        n = abs(pearl)
        return [(.7+(length-1.4)*(k+.5)/n, 1 if pearl < 0 else 2) for k in range(n)]
    if face == "cliff":
        return [(.8+(length-1.6)*(k+.5)/cliff, 2) for k in range(cliff)]
    if length > 9:
        n = int(length/4.6)
        return [(length*(k+.5)/n, 1) for k in range(n)]
    return []


def opening(m, wall, s, z, sashes):
    w, h = (1.32, 1.95) if sashes == 1 else (2.5, 1.95)
    paint = room_window(GLASS, *wall.pt(s, z))
    if not m.detail:
        wall.panel(s, z, w, h, paint, .06)
        return
    wall.panel(s, z-.12, w+.22, h+.24, FRAME, .09)
    pane = 1.1
    for k in range(sashes):
        c = s if sashes == 1 else s+(k-.5)*1.32
        wall.panel(c, z, pane, h, paint, .13)
    wall.panel(s, z+h*.5-.04, w, .08, FRAME, .17)
    wall.panel(s, z-.3, w+.36, .18, COPING, .15)


def covered(p, z, ring):
    """True for a window behind a shoulder that stands in front of its wall."""
    q = p[0]+DY*.4, p[1]-DX*.4
    return any(foot is not ring and low-1 < z < top and all(
        (b[0]-a[0])*(q[1]-a[1])-(b[1]-a[1])*(q[0]-a[0]) > -.2*hypot(b[0]-a[0], b[1]-a[1])
        for a, b in edges(foot)) for foot, low, top in SHOULDERS)


def ribs(wall, s, w, z, high):
    """Projecting brick courses read as shadow lines."""
    for k in range(4):
        wall.panel(s, z+high*(.17+.2*k), w, .17, RIB, .045)


def storeys(m, wall, face, rows, top, spec, plain, ring=None):
    items = bays(wall, face, *spec)
    ends = rows[1:]+[top]
    for i, z in enumerate(rows):
        for s, n in items:
            if face == "john" and covered(wall.xy(s), z+.95, ring):
                continue
            if face != "lot" or (i+round(s)) % 3:
                opening(m, wall, s, z+.95, n)
                if m.detail and face != "lot" and n == 2 and plain and i:
                    # Raised fret between vertical pairs of windows.
                    wall.panel(s, z-.62, 2.1, 1.12, COPING, .06)
                    wall.panel(s, z-.46, 1.76, .8, SHADE, .1)
                    for x in (-.55, 0, .55):
                        wall.panel(s+x, z-.46, .16, .8, COPING, .14)
        if m.detail and face != "lot":
            high = ends[i]-z
            if not plain:
                ribs(wall, wall.length/2, wall.length-.1, z, high)
            elif face == "john":
                start = (wall.a[0]-WEST[0])*DX+(wall.a[1]-WEST[1])*DY
                if start < 2:
                    ribs(wall, 3.6, 7., z, high)
                ribs(wall, wall.length-3.6, 7., z, high)
            else:
                at = 1.95 if face == "pearl" else wall.length-1.
                ribs(wall, at, 3.6 if face == "pearl" else 1.9, z, high)


def tier(m, ring, z, top, below=None, paint=TAN):
    """A solid step. Street parapets stand .9 m above the terrace."""
    deck = top-.9 if m.detail else top
    m.cap(ring, deck, ROOF)
    for wall in m.walls(ring):
        flush = below and near(wall.a, below) < .2 and near(wall.b, below) < .2
        low = z if flush or below is None else z-.9
        tint = SIDE if side(wall) == "lot" and wall.length > 5 and paint == TAN else paint
        s, w = wall.length/2, wall.length
        wall.panel(s, low, w, deck-low, tint, 0)
        if m.detail:
            wall.box(s, deck, w, .36, .9, tint, -.18, COPING)
            if side(wall) != "lot":
                wall.panel(s, top-.3, w, .3, COPING, .05)


def street(m, wall, face):
    """Two-storey stone bays, a banded third floor and two ledges."""
    length = wall.length
    count, width = dict(john=(9, 4.7), pearl=(2, 5.4), cliff=(5, 4.9))[face]
    pitch = (length-1.6)/count
    for k in range(count):
        s = .8+(k+.5)*pitch
        door = face == "john" and k == 4
        shop = warm("8a8064") if (k*3+len(face)) % 5 == 0 else glass("46565d")
        wall.panel(s, .1, width, 10, BRONZE, .05)
        if door:
            # The entrance is a simple bronze and stone frame.
            for side_ in (-1, 1):
                wall.box(s+side_*(width/2+.12), 0, .7, .5, 10.6, STONE, .2)
            wall.box(s, 4.5, width-.4, 1.5, .3, BRONZE, .75)
            wall.panel(s, .2, 3.2, 4., warm("a58d62"), .1)
        else:
            wall.panel(s, .7, width-.5, 3.2, shop, .1)
            wall.panel(s, 4.05, width-.2, .72, "5f6a68", .12)
        wall.panel(s, 5., width-.5, 1.35, glass(GLASS), .1)
        for c, w in ((-.37, .2), (0, .46), (.37, .2)):
            wall.panel(s+c*width, 8., w*width, 1.85,
                       room_window(GLASS, *wall.pt(s+c*width, 8.)), .1)
        if m.detail:
            for j in range(4):                # patterned metal spandrel
                x = s+width*(j-1.5)*.235
                wall.panel(x, 6.75, width*.19, .95, "9a8a69", .1)
                for q in (-.25, .25):
                    wall.panel(x+q, 6.75, .13, .95, "4b4438", .14)
            if not door:
                for x in (-.24, .24):
                    wall.panel(s+x*width, .7, .12, 5.65, FRAME, .16)
    if m.detail:
        for z in (11.15, 11.75, 12.35):
            wall.panel(length/2, z, length-.1, .24, "b3a487", .045)
        wall.panel(length/2, 0, length, .6, "8c8272", .03)
    wall.box(length/2, 10.45, length+.3, .5, .34, STONE, .12)
    wall.box(length/2, 13.55, length+.3, .5, .4, STONE, .12)
    for s, n in bays(wall, face, 3, 7):
        opening(m, wall, s, 11.05, n)


def crest(m, wall, s, z):
    """A small fluted finial over a central pier."""
    for k, h in ((-1, 1.1), (0, 1.6), (1, 1.1)):
        wall.box(s+k*.42, z-.7, .34, .34, h, COPING, .2)


def cooling(m, x, y, w, d):
    """Two surveyed tower positions with steel supports and a fan."""
    a = .69
    m.box(x, y, 97.4, w, d, 3.9, STEEL, a, top="7c8487")
    m.box(x, y, 97., w+.6, d+.5, .4, metal("454c4f"), a)
    for corner in rectangle(x, y, w-.4, d-.4, a):
        m.box(*corner, 93.5, .3, .3, 3.5, STEEL, a, top=False, bottom=False)
    m.column(x, y, 101.3, 1.45, .45, STEEL, 12, cap="2f3638")
    if m.detail:
        for z in (98.1, 98.9, 99.7):
            m.box(x, y, z, w+.1, d+.1, .3, metal("5d676b"), a, top=False, bottom=False)
        m.box(x, y, 101.75, 2.6, .16, .05, STEEL, .3)
        m.box(x, y, 101.75, .16, 2.6, .05, STEEL, .3)


def build(m):
    for i, wall in enumerate(m.walls(SHAFT)):
        face = side(wall)
        wall.panel(wall.length/2, -1.5, wall.length, BASE+1.5,
                   SIDE if face == "lot" else STONE, 0)
        if face != "lot":
            street(m, wall, face)

    low, below = BASE, None
    for i, (ring, top, rows, pearl, cliff) in enumerate(TIERS):
        tier(m, ring, low, top, below)
        for wall in m.walls(ring):
            face = side(wall)
            if wall.length > 4:
                storeys(m, wall, face, rows, top, (pearl, cliff), i < 2)
        low, below = top, ring

    for ring, z, top in PAVILIONS:
        # Walls start below the parapet beside them.
        m.prism(ring, z-.9, top, TAN, cap=ROOF)
        wall = m.wall(ring[0], ring[1])
        n = max(1, round((top-z)/3.8))
        rows = [z+(top-z)*k/n for k in range(n)]
        storeys(m, wall, "john", rows, top, (3, 7), False, ring)
        wall.panel(wall.length/2, top-.35, wall.length, .35, COPING, .07)
        if m.detail:
            for s in (.45, wall.length-.45):
                crest(m, wall, s, top)

    if m.detail:
        wall = m.wall(SHAFT[1], SHAFT[2])
        for s, n in bays(wall, "pearl", 3, 7)[1:]:
            crest(m, wall, s, 39.8)

    # Mechanical core at the surveyed high roofs.
    m.prism([(-1.4, 2.1), (6.3, -7.7), (11.2, -3.8), (6.4, 2.4), (4, .4), (.7, 4.5)],
            93.5, 101.3, TAN, cap=ROOF)
    m.prism([(8.1, .2), (15.5, -9.1), (16.6, -8.1), (14.7, -3.6), (11.4, 1.)],
            93.5, 98.4, SIDE, cap=ROOF)
    m.prism([(.7, 4.5), (4, .4), (6.4, 2.4), (8.1, .2), (11, 1.3), (6.5, 7.3), (5.9, 8.3)],
            93.5, 104., TAN, cap=ROOF)
    cooling(m, 11.25, -9.4, 5.84, 4.)
    cooling(m, -.62, 5.74, 5.65, 3.53)
    if m.detail:
        m.box(3.2, -1.7, 101.3, .8, 6.5, .7, STEEL, .653)
        for x in (12.7, 13.2):
            m.beam((x, -11.3, 95), (x, -11.3, 102.2), .05, STEEL, 4)
