"""99 John Street, limestone piers and dark metal stepping up to a penthouse."""
from math import hypot
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="99 John Street", at=[-74.0060139, 40.7082852], angle=0,
             group="building", view=[0, -2, 52, 17.85, 42, 98],
             detail=150, replace=[[0, 0, 8, 8]])

STONE = ashlar("d0c7b7")
TRIM = "ded6c7"
REAR = brick("cfc4b0")
SPANDREL = metal("45464a")
CHROME = metal("dfe3e4")
GRANITE = "55565a"
DECK = "b3a696"
FRAME = "2f3336"
PANE = "71879a"

# City roof corners, tidied onto shared party and courtyard lines.
CLIFF_N, COURT_E, COURT = (36.3, -12.7), (17.1, 10.0), (-.8, -1.0)
GOLD_N = (-17.9, 17.8)
STREET = [(3.3, -30.9), CLIFF_N, COURT_E, COURT, GOLD_N,
          (-33.9, -.2), (-33.0, -5.7), (-3.2, -30.4)]
MIDDLE = [(.5, -25.7), (32.2, -7.85), COURT_E, COURT, (-13.1, 12.52), (-26.4, -2.8)]
UPPER = [(1.1, -20.5), (29.6, -4.78), COURT_E, COURT, (-10.7, 9.88), (-20.9, -2.4)]
HOUSE = [(1.7, -14.7), (15.3, -7.3), (8.0, 4.41), COURT, (-6.3, 5.05), (-12.7, -2.8)]
CROWN = [(1.8, -12.8), (14.5, -6.02), (8.0, 4.41), COURT, (-6.9, -5.4)]
ANNEX = [GOLD_N, COURT, COURT_E, (12.1, 16.8), (16.1, 20.1), (16.9, 23.0),
         (7.6, 33.0), (1.45, 39.58)]
BACK = [(1.3, 31.2), (13.3, 16.7), (16.1, 20.1), (16.9, 23.0), (7.6, 33.0), (5.4, 34.6)]


def inset(ring, by):
    """Move each edge inward by its own distance and intersect neighbors."""
    n = len(ring)
    by = by if isinstance(by, list) else [by]*n
    lines = []
    for i, d in enumerate(by):
        (x, y), (u, v) = ring[i], ring[(i+1) % n]
        k = hypot(u-x, v-y)
        c, s = (u-x)/k, (v-y)/k
        lines.append((x-s*d, y+c*d, c, s))
    out = []
    for i in range(n):
        x, y, c, s = lines[i-1]
        u, v, e, f = lines[i]
        t = ((u-x)*f-(v-y)*e)/(c*f-s*e)
        out.append((x+c*t, y+s*t))
    return out


def pane(m, w, s, z, width, h, out):
    # The unshifted position keeps the same rooms lit at both scales.
    tint = room_window(PANE, *w.pt(s, z))
    if m.detail or tint[1] == 67:
        w.panel(s, z, width, h, tint, out)
        if m.detail:
            w.panel(s, z+h*.48, width, .09, FRAME, out+.03)


def front(m, w, z0, z1, bays, floors, start):
    """Continuous stone piers with recessed spandrels and polished edges."""
    pitch = w.length/bays
    width = pitch*.56
    step = (z1-1.05-start)/floors
    if m.detail:
        path = [0]
        for i in range(bays):
            s = (i+.5)*pitch
            a, b = s-width/2, s+width/2
            for p, q, back, front_, tint in [(path[-1], a, 0, 0, STONE), (a, a, 0, -.32, STONE),
                                             (a, b, -.32, -.32, SPANDREL), (b, b, -.32, 0, STONE)]:
                m.quad(w.pt(p, z0, back), w.pt(q, z0, front_), w.pt(q, z1, front_), w.pt(p, z1, back), tint)
            path.append(b)
            for x in (a-.07, b+.07):
                w.panel(x, z0, .14, z1-z0-.25, CHROME, .03)
            for x in (-.35, 0, .35):
                w.panel(s+x, z1-.95, .09, .75, CHROME, -.27)
        m.quad(w.pt(path[-1], z0), w.pt(w.length, z0), w.pt(w.length, z1), w.pt(path[-1], z1), STONE)
    else:
        m.quad(w.pt(0, z0), w.pt(w.length, z0), w.pt(w.length, z1), w.pt(0, z1), STONE)
        for i in range(bays):
            w.panel((i+.5)*pitch, z0, width, z1-z0, glass("4e5a65"), .05)
    for i in range(bays):
        for j in range(floors):
            pane(m, w, (i+.5)*pitch, start+j*step+.75, width-.12, step*.6, -.27 if m.detail else .1)


def rear(m, w, z0, z1, floors, start, first=2.0, limit=99):
    m.quad(w.pt(0, z0), w.pt(w.length, z0), w.pt(w.length, z1), w.pt(0, z1), REAR)
    s = first
    step = (z1-1.05-start)/max(1, floors)
    while s < min(w.length-1.2, limit):
        if not m.detail and floors:
            w.panel(s, start+.8, 1.5, floors*step-1, glass("78808a"), .04)
        for j in range(floors):
            pane(m, w, s, start+j*step+.85, 1.6, step*.54, .07)
        s += 3.4


def roof(m, ring, z, deck=DECK):
    """Parapet top at the surveyed height, terrace just below it."""
    if m.detail:
        hole = inset(ring, .7)
        m.cap(ring, z, TRIM, [hole])
        m.sides(hole[::-1], z-.9, hole[::-1], z, TRIM)
        m.cap(hole, z-.9, deck)
    else:
        m.cap(ring, z, deck)


def base(m, w, bays):
    """Tall shop windows between fluted piers, below a plain stone band."""
    pitch = w.length/bays
    w.panel(w.length/2, -1.5, w.length, 2.3, GRANITE, .06)
    for z in (5.55, 7.05):
        w.panel(w.length/2, z, w.length, .14, "8d8578", .05)
    for i in range(bays):
        s = (i+.5)*pitch
        shop = warm("8f8375") if i % 5 == 2 else glass("3d4c57")
        w.panel(s, .95, pitch*.6, 4.35, FRAME, .07)
        w.panel(s, 1.1, pitch*.52, 4.05, shop, .11)
        if m.detail:
            w.panel(s, 4.0, pitch*.52, .12, FRAME, .14)
            for k in (-.13, 0, .13):
                w.panel(i*pitch+k*pitch if i else .3+k, .85, .09, 4.6, "aaa192", .06)


def door(m, w, s, width, h, surround):
    w.box(s, -1.4, width+1.1, .5, h+1.8, surround, .05)
    w.panel(s, -.1, width, h, glass("33424c"), .34)
    w.panel(s, .1, width*.55, 2.5, warm("b79a72"), .38)
    if m.detail:
        for k in (-.5, -.275, 0, .275, .5):
            w.panel(s+k*width, -.1, .1, h, FRAME, .42)
        w.box(s, 2.75, width*.7, .9, .4, metal("b9bcbb"), .6)


def build(m):
    # Ground floor and the nine rows directly above it.
    ground = STREET
    m.prism(ground, -1.5, 7.4, STONE, TRIM)
    walls = m.walls(ground)
    john, cliff, gold = walls[6], walls[0], walls[4]
    for w, n in ((cliff, 13), (john, 13), (gold, 8)):
        base(m, w, n)
    for w in (walls[5], walls[7]):
        door(m, w, w.length/2, 3.2, 5.5, "c4bbab")
    door(m, john, john.length/2, 3.1, 5.2, GRANITE)

    low = inset(ground, [.2, 0, 0, 0, .2, .2, .2, .2])
    ledge = inset(ground, [1.75, 0, 0, 0, 1.75, 1.75, 1.75, 1.75])
    for ring, z0, z1, floors, start in ((low, 7.4, 42.9, 9, 7.5), (ledge, 42.0, 46.5, 1, 42.4)):
        w = m.walls(ring)
        lower = 7.4 if ring is low else 42.9
        for i, bays in ((0, 13), (4, 8), (5, 2), (6, 13), (7, 2)):
            front(m, w[i], z0, z1, bays, floors, start)
        rear(m, w[1], lower, z1, floors, start, limit=10)
        for i in (2, 3):
            if ring is low:
                rear(m, w[i], 17.7, z1, 6, 19.2)
            else:
                rear(m, w[i], lower, z1, 1, start)
        roof(m, ring, z1)

    # The broad office shaft drops a storey at its south corner.
    w = m.walls(MIDDLE)
    for i, bays in ((0, 12), (4, 7), (5, 12)):
        front(m, w[i], 45.6, 74.8, bays, 8, 45.8)
    for i in (1, 2, 3):
        rear(m, w[i], 46.5, 74.8, 8, 45.8, limit=10 if i == 1 else 99)
    roof(m, MIDDLE, 74.8)
    for wall in (w[0], w[5]):
        a, b = wall.length*.25, wall.length*.75
        ring = [wall.xy(a), wall.xy(b), wall.xy(b, -4.3), wall.xy(a, -4.3)]
        faces = m.walls(ring)
        front(m, faces[0], 74.8, 79, 6, 1, 74.9)
        for face in (faces[1], faces[3]):
            m.quad(face.pt(0, 73.9), face.pt(face.length, 73.9),
                   face.pt(face.length, 79), face.pt(0, 79), STONE)
        roof(m, ring, 79)

    w = m.walls(UPPER)
    for i, bays in ((0, 11), (4, 5), (5, 10)):
        front(m, w[i], 73.9, 92.9, bays, 5, 74.6)
    for i in (1, 2, 3):
        rear(m, w[i], 74.8, 92.9, 5, 74.6, limit=10 if i == 1 else 99)
    roof(m, UPPER, 92.9)

    # Two-storey penthouse with the lift and plant housing above.
    w = m.walls(HOUSE)
    for i, bays in ((0, 5), (4, 3), (5, 6)):
        front(m, w[i], 92, 100.6, bays, 2, 92.3)
    for i in (1, 2, 3):
        rear(m, w[i], 92 if i == 1 else 92.9, 100.6, 2, 92.3)
    roof(m, HOUSE, 100.6)
    for i, wall in enumerate(m.walls(CROWN)):
        z = 100.6 if i in (1, 2) else 99.7
        m.quad(wall.pt(0, z), wall.pt(wall.length, z), wall.pt(wall.length, 103.5), wall.pt(0, 103.5), "c9c0b0")
    roof(m, CROWN, 103.5, "9d958a")
    m.box(17.2, -1.8, 92, 6, 5.2, 2.7, "a49b8e", angle=.52, top="857f77", bottom=False)
    if m.detail:
        for x, y, r in ((1.5, -7.5, .8), (6.5, -5, .55), (5.2, -1, .55)):
            m.column(x, y, 102.6, r, .8, metal("90979a"), 10)
        m.box(9, -4.2, 102.6, 2.2, 1.5, .85, metal("a7adae"), angle=.52, bottom=False)

    # Four-storey Gold Street annex and its taller back room.
    m.prism(ANNEX, -1.5, 7.4, STONE, False)
    upper = inset(ANNEX, [0, 0, 0, 0, 0, .2, .2, .2])
    w = m.walls(upper)
    for i, bays in ((7, 10), (6, 3)):
        base(m, m.walls(ANNEX)[i], bays)
        front(m, w[i], 7.4, 18.6, bays, 3, 7.5)
    for i in (2, 3, 4, 5):
        rear(m, w[i], 7.4, 18.6, 0, 7.5, limit=0)
    roof(m, upper, 18.6)
    room = inset(BACK, .25)
    for i, wall in enumerate(m.walls(room)):
        rear(m, wall, 17.7, 23, 1 if i in (0, 5) else 0, 18.4)
    roof(m, room, 23)
    if m.detail:
        gold = w[7]
        for s in (6, 13.5, 21):
            x, y = gold.xy(s, -1.4)
            m.column(x, y, 17.7, .35, 1.6, metal("8d8980"), 8, cap=False)
            m.column(x, y, 19.3, .75, .35, metal("8d8980"), 10, upper=.55)

    # Planting softens the terraces. Positions are illustrative.
    for ring, z, edges_ in ((ledge, 45.6, (0, 4, 6)), (MIDDLE, 73.9, (4,)), (upper, 17.7, (7,))):
        for i in edges_:
            wall = m.walls(ring)[i]
            count = int(wall.length/6)
            for j in range(count):
                s = (j+.5+.2*(j % 2))*wall.length/count
                if m.detail:
                    wall.box(s, z, 2.1, .7, 1.3+.35*(j % 3), "718258", -1.25)

    # Flagpole above John Street and blank parking blades beside both corners.
    pole = john.pt(john.length/2+3, 6.4)
    tip = john.pt(john.length/2+3, 9.2, 3)
    m.beam(pole, tip, .07, CHROME, 4)
    for k in range(3 if m.detail else 1):
        n = 3 if m.detail else 1
        a, b = 1.2+k*1.6/n, 1.2+(k+1)*1.6/n
        q = [john.pt(john.length/2+3, 6.4+t*2.8/3-d, t) for t, d in ((a, 1.6), (b, 1.6), (b, 0), (a, 0))]
        tint = ("a9474a", "eee9df", "3b4d70")[k]
        m.quad(*q, tint)
        m.quad(*q[::-1], tint)
    for wall, s in ((john, john.length-.7), (walls[4], walls[4].length-.7)):
        wall.box(s, 4.7, .2, .75, 3.3, "b43d3a", .5)
