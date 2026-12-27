"""NewYork-Presbyterian Lower Manhattan Hospital, 170 William Street.

A 1960s concrete pavilion on Gold Street joined to an older white brick
hospital around a low court. +X faces Spruce Street, -Y faces Gold Street,
-X faces Beekman Street and +Y faces William Street and the plaza.
"""
from math import hypot
from art import brick, edges, glass, metal, room_window, warm

PLACE = dict(name="NewYork-Presbyterian Lower Manhattan Hospital",
             at=[-74.0049525, 40.7103015], angle=38.42, group="building",
             view=[-1, -9, 14, 18.45, 56, -14], anchor=[0, -20, 27], detail=70,
             replace=[[0, 0, 8, 8]])

CONCRETE = "cbc0ad"
REVEAL = "b9ae9b"
PIER = "d3c9b7"
SHAFT = "b8aa97"
JOINT = "a79c8b"
WHITE = brick("e2ddd2")
COPING = "bdb7ab"
TAN = "a58f79"
DARK_ROOF = "5f6163"
PALE_ROOF = "d5d1c7"
FASCIA = metal("8d9396")
FRAME = metal("3a3f43")
STEEL = metal("a9b0b3")
UNIT = metal("8fa0a3")
CREAM = "ddd8c6"
RED = "ab4a49"
GROUND = -2.5


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def inset(ring, d):
    """Offset a counterclockwise outline toward its inside."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        u, v = hypot(bx-ax, by-ay), hypot(cx-bx, cy-by)
        p, q = (-(by-ay)/u, (bx-ax)/u), (-(cy-by)/v, (cx-bx)/v)
        k = d/(1+p[0]*q[0]+p[1]*q[1])
        out.append((bx+(p[0]+q[0])*k, by+(p[1]+q[1])*k))
    return out


def block(m, ring, z, deck, paint, roof, lip=.6, rim=COPING):
    """Walls, a parapet of real thickness and the roof deck inside it."""
    top = deck+lip
    m.prism(ring, z, top, paint, cap=False)
    inner = inset(ring, .32)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), rim)
        m.quad((*d, deck), (*c, deck), (*c, top), (*d, top), rim)
    m.cap(inner, deck, roof)


def crate(m, x0, y0, x1, y1, z, h, paint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, paint, top=top, bottom=False)


def ribbon(m, wall, s0, s1, z, h=1.75, bay=1.75, out=.05, tint="4d5960"):
    """One dark strip. Occupied rooms are small panels in front of it."""
    if s1-s0 < 1:
        return
    wall.panel((s0+s1)/2, z, s1-s0, h, glass(tint), out)
    n = max(1, round((s1-s0)/bay))
    w = (s1-s0)/n
    for i in range(n):
        s = s0+w*(i+.5)
        paint = room_window("65737a", *wall.pt(s, z))
        if paint.kind == 67:
            wall.panel(s, z+.08, w-.16, h-.16, paint, out+.04)
        if m.detail:
            if i:
                # Metal panels alternate with the paired sashes.
                wall.panel(s0+w*i, z, .42 if i % 3 == 0 else .09, h, FRAME, out+.07)
    if m.detail:
        wall.panel((s0+s1)/2, z+h*.5, s1-s0, .06, FRAME, out+.065)
        wall.box((s0+s1)/2, z-.13, s1-s0+.1, .16, .13, COPING, .07)


def floors(m, a, b, levels, pad=(1.1, 1.1), pitch=3.75, first=1.35):
    wall = m.wall(a, b)
    for i in levels:
        ribbon(m, wall, pad[0], wall.length-pad[1], first+i*pitch)


def pavilion(m):
    x0, x1, y0, y1 = -20.6, 22.2, -33.5, -7.8
    top, back = 25.0, .75
    # The window plane sits behind the concrete grid on Gold Street.
    block(m, rect(x0, y0+back, x1, y1), GROUND, 24.3, CONCRETE, DARK_ROOF, .7, PIER)
    front = m.wall((x0, y0), (x1, y0))
    corner, bays = .75, 12
    pitch = (front.length-2*corner)/bays
    first, storey, tall = 9.35, 3.6, 1.95

    front.box(front.length/2, 4.7, front.length, back+.02, first-.55-4.7, CONCRETE, -back/2)
    for k in range(4):
        z = first+k*storey
        low = z+tall
        high = top if k == 3 else z+storey-.55
        front.box(front.length/2, low, front.length, back-.16, high-low, CONCRETE, -.16-(back-.16)/2)
        # Sloping sills catch the light below every row.
        m.quad(front.pt(0, z-.55, -.16), front.pt(front.length, z-.55, -.16),
               front.pt(front.length, z, -back+.03), front.pt(0, z, -back+.03), PIER)
        for i in range(bays):
            s = corner+pitch*(i+.5)
            front.panel(s, z, pitch-.4, tall, room_window("4f5a60", *front.pt(s, z, .4)), -back+.05)
            if m.detail:
                front.panel(s, z+tall-.16, pitch-.5, .16, FRAME, -back+.09)
                front.panel(s, z, pitch-.5, .1, FRAME, -back+.09)
    for i in range(bays+1):
        w = .5 if 0 < i < bays else corner+.22
        s = corner+pitch*i if 0 < i < bays else (w/2 if i == 0 else front.length-w/2)
        front.box(s, 4.7, w, back+.12, top-4.7, PIER, -back/2+.06)
    front.box(front.length/2, top-.75, front.length, .3, .75, PIER, -.05)
    # Blank banner across the solid second storey.
    front.panel(front.length/2, 5.35, front.length-1.2, 3.1, RED, .16)

    # Both ends have a solid corner on Gold Street and long recessed strips.
    for a, b, spans, sign in (((x0, y1), (x0, y0), (7.4, 16.6), 20.9),
                              ((x1, y0), (x1, y1), (8.6, 18.0), 4.4)):
        wall = m.wall(a, b)
        for k in range(4):
            z = first+k*storey
            ribbon(m, wall, *spans, z-.1, 2.0, 2.3, .05, "454f55")
            if m.detail:
                wall.box(sum(spans)/2, z+1.95, spans[1]-spans[0]+.5, .34, .2, PIER, .17)
                wall.box(sum(spans)/2, z-.42, spans[1]-spans[0]+.5, .26, .28, PIER, .13)
                wall.panel(sign, z+tall+.75, 8.0, .05, JOINT, .03)
                wall.panel(sign, z+.6, 8.0, .05, JOINT, .03)
        if m.detail:
            for d in (-2.0, 2.0):
                wall.panel(sign+d, 5, .05, 19.4, JOINT, .03)
    m.wall((x0, y1), (x0, y0)).panel(21.7, 17.8, 5.4, 6.0, RED, .07)
    m.wall((x1, y0), (x1, y1)).panel(3.6, 9.2, 3.8, 14.2, RED, .07)
    # Court side, mostly hidden by the hospital behind it.
    floors(m, (12, y1), (-13, y1), range(4), (1, 1), storey, first)

    # Beekman Street stair and the tall windowless Spruce Street core.
    block(m, rect(-23, -14.6, -18.2, -8.4), GROUND, 26, SHAFT, DARK_ROOF, .35, SHAFT)
    core = [(12, -15), (20.4, -15), (20.4, 1.8), (12, .9)]
    block(m, core, 4, 36.5, SHAFT, DARK_ROOF, .5, PIER)
    for wall in m.walls(core):
        if m.detail:
            for i in range(1, 8):
                wall.panel(wall.length/2, 8+i*3.6, wall.length, .055, JOINT, .025)
            n = round(wall.length/2.8)
            for i in range(1, n):
                wall.panel(wall.length*i/n, 6, .055, 30.6, JOINT, .025)
    crate(m, 15.4, -1.8, 17, .2, 36.5, .9, CREAM)
    crate(m, 15.4, -14.4, 17, -12.6, 36.5, .7, CREAM)


def pavilion_roof(m):
    z = 24.3
    # Surveyed penthouses, then air handling plant placed by eye.
    crate(m, -15.8, -23.8, -8.6, -17.6, z, 2.8, "777a7b", DARK_ROOF)
    crate(m, -14.8, -14.9, -5, -11.7, z, 5.3, "8b877f", DARK_ROOF)
    crate(m, .6, -31, 4.2, -21.6, z, 2.7, UNIT)
    crate(m, 8, -31.8, 17.4, -28.2, z, 2.3, UNIT)
    crate(m, 10.8, -24, 15.4, -18, z, 2.0, UNIT)
    crate(m, -4.4, -14.2, 6.2, -9.2, z, 1.9, CREAM)
    for x in (-17.4, -14.6):
        m.box(x, -31, z, 1, 1, 2.6, STEEL, bottom=False)
        m.box(x, -31, z+2.6, 1.3, 1.3, .9, metal("7f878b"))
    runs = ((-11, -26.4, 0, -25.4), (5, -26.6, 20, -25.5), (6.2, -25.5, 7.3, -16.4),
            (6.2, -16.6, 20, -15.6), (-3, -25.4, -1.9, -15.4), (17.8, -25.5, 18.9, -16.6))
    for x0, y0, x1, y1 in runs if m.detail else runs[:3]:
        crate(m, x0, y0, x1, y1, z, 1.15, STEEL)
    if m.detail:
        for x in (1.6, 3.2):
            for y in (-29.5, -27, -24.5):
                m.column(x, y, z+2.7, .55, .22, FRAME, 8)
        for x in (9.4, 11, 13.6, 15.2):
            m.column(x, -30, z+2.3, .55, .22, FRAME, 8)
        for i in range(4):
            for y in (-13, -10.5):
                m.column(7.4+i*1.15, y, z+.2, .42, 1.3, "c6c8c4", 8)


def emergency(m):
    # A thin, wedge-shaped canopy fronts Gold Street.
    ring = [(-28.3, -49.2), (14.9, -41.1), (15, -33.3), (-28.3, -33.3)]
    m.prism(ring, 3.65, 4.8, FASCIA, cap="b3a18d", bottom=True)
    # Lower blocks along Beekman and Spruce streets close the corners.
    m.prism(rect(-28.2, -33.3, -20.5, -4.6), GROUND, 4.8, CONCRETE, cap=TAN)
    m.prism([(15, -37), (27.7, -37), (27.7, 2.6), (20.4, 1.8), (20.4, -10), (15, -10)],
            GROUND, 4.8, CONCRETE, cap=TAN)
    m.prism(rect(25.9, 2.4, 27.7, 23.1), GROUND, 4.8, CONCRETE, cap=TAN)
    # Glazed lobby at one end and an open ambulance bay at the other.
    lobby = [(1.5, -41), (14.2, -38.6), (14.2, -33), (1.5, -33)]
    m.prism(lobby, GROUND, 3.65, glass("55656b"), cap=False)
    wall = m.wall(lobby[0], lobby[1])
    for i in (1, 4):
        wall.panel(.4+i*2.02+1, .2, 1.85, 2.9, warm("8f8a78"), .04)
    if m.detail:
        for i in range(7):
            wall.box(.4+i*2.02, GROUND, .1, .12, 6.1, FRAME, .05)
        wall.box(wall.length/2, 2.9, wall.length, .1, .1, FRAME, .06)
    bay = m.wall((-28.2, -33.3), (1.5, -33.3))
    bay.panel(bay.length/2, .1, bay.length, 3.5, "8b867b", .05)
    for s in (9, 13.5, 21):
        bay.panel(s, .1, 3.2, 2.7, FRAME, .09)
    bay.panel(16, 3.05, 13, .16, warm("d8c193"), .1)
    for x, y, w in ((-27.4, -47.6, .95), (-.4, -42.7, 1.3), (-15.4, -45.1, .7), (13.9, -40.4, .7)):
        m.box(x, y, GROUND, w, w, 3.66-GROUND, "9b9a95", top=False, bottom=False)
    # Skylights in the canopy.
    m.cap([(-10, -43.6), (3, -41.2), (3, -38.2), (-10, -38.2)], 4.9, glass("86aab0"))
    for i in range(5):
        m.cap(rect(-25+i*2.7, -41.8, -24.2+i*2.7, -38.6), 4.9, glass("8fa9ab"))
    if m.detail:
        for i in range(1, 11):
            x = -10+i*13/11
            m.box(x, (-43.6+(x+10)*.185-38.2)/2, 4.88, .09, 5.3-(x+10)*.18, .08, "c4beb1", bottom=False)
        front = m.wall(ring[0], ring[1])
        for i in range(1, 20):
            front.panel(front.length*i/20, 3.7, .04, 1.05, FRAME, .02)
        for x in (-22, -15, -8, -2):
            m.light(x, -39.5, 3.3, 5, "ffd9a0")
        # Louvres and doors at street level.
        for a, b, spots in (((27.7, -37), (27.7, 23.1), (5, 12, 19, 33, 45, 54)),
                            ((-28.2, -4.6), (-28.2, -33.3), (6, 13, 22))):
            side = m.wall(a, b)
            for s in spots:
                side.panel(s, .2, 2.6, 2.6, FRAME, .04)
        for x, y in ((-26, -29), (-25.4, -22), (-26.3, -12), (24.6, -31), (25, -19), (24.4, -7)):
            m.box(x, y, 4.8, 1.3, 1.6, .9, STEEL, bottom=False)


def hospital(m):
    """The older white brick wings, with eight storeys on William Street."""
    # Low treatment block filling the court.
    m.prism(rect(-13.5, -7.9, 12.2, 26), GROUND, 8.3, WHITE, cap=TAN)
    crate(m, -5.3, 21.7, 3.6, 25.7, 8.3, 3.6, metal("59686d"), glass("596c72"))
    crate(m, 3, -3.6, 8.6, 2.5, 8.3, 3.6, CREAM)

    # Four-storey Beekman Street wing with a crowded pale roof.
    west = rect(-28.2, -4.6, -13.4, 25.8)
    block(m, west, GROUND, 15.4, WHITE, PALE_ROOF)
    crate(m, -21.6, 15.5, -13.8, 20.6, 15.4, 4.8, CREAM, PALE_ROOF)
    crate(m, -25.6, 2.2, -21.4, 7, 15.4, 2.5, CREAM)
    crate(m, -18.6, 4.2, -15.2, 8, 15.4, 2.3, CREAM)
    crate(m, -27.4, 14, -23.6, 21.4, 15.4, 2.1, "e2dfd7")
    crate(m, -25.4, 8.8, -20, 12.8, 15.4, 1.5, UNIT)
    crate(m, -18.4, 9, -15, 12.6, 15.4, 1.4, UNIT)

    # Long William Street wing with a step along the court.
    block(m, rect(-28.1, 25.8, -1.7, 30.9), GROUND, 27.8, WHITE, TAN, .5)
    main = [(-28.1, 30.9), (-1.7, 30.9), (-1.7, 25.8), (12, 25.8), (12, 27), (25.5, 27),
            (25.5, 49.9), (12, 49.9), (12, 42.9), (5.2, 41), (5.2, 39.1), (-28.1, 39.1)]
    block(m, main, GROUND, 30.6, WHITE, TAN, .5)
    crate(m, -27.9, 31.2, -23.8, 38.9, 30.6, 4.1, WHITE, DARK_ROOF)

    # Spruce Street plant wing, with the higher stair at the street.
    block(m, [(12, .9), (20.4, 1.8), (26, 2.4), (26, 23.1), (12, 23.1)],
          GROUND, 26.6, WHITE, DARK_ROOF, .7)
    upper = [(12, 15.1), (21.5, 15.1), (21.5, 23.1), (27.8, 23.1), (27.8, 27), (12, 27)]
    block(m, upper, GROUND, 33.5, WHITE, DARK_ROOF, .5)

    # An open brick screen hides the water tank. Its top is the high point.
    screen = rect(11.7, 25.3, 17.9, 39.4)
    block(m, screen, 30, 38.2, WHITE, DARK_ROOF, 5.5)
    m.column(14.8, 28.4, 38.2, 2.35, 4, "8e745c", 14, cap=False)
    m.column(14.8, 28.4, 42.2, 2.5, 1.2, "b39b7c", 14, upper=.1)
    for y in (32.4, 35.6):
        m.box(14.8, y, 42.7, 5.6, .28, .3, STEEL)

    # Three fans share the cooling tower enclosure.
    crate(m, 13.4, 5.2, 24.8, 12.4, 26.6, 3.2, "c8cbc7")
    for i in range(3):
        x = 15.4+i*3.7
        m.column(x, 8.8, 29.8, 1.6, .4, STEEL, 14, cap=metal("555d60"))
        if m.detail:
            for a in (0, 1.047, 2.094):
                m.box(x, 8.8, 30.2, 2.9, .24, .05, "b9bfbd", a, bottom=False)


def hospital_faces(m):
    y = 39.1
    # William Street and the plaza entrance.
    floors(m, (5.2, y), (-28.1, y), range(1, 8), (1, 1.2))
    floors(m, (-4, y), (-28.1, y), range(1), (1, 1.2))
    floors(m, (-28.1, y), (-28.1, 25.8), range(8), (1.2, 1.4))
    floors(m, (-28.2, 25.8), (-28.2, -4.6), range(4), (1.3, 1.3))
    # The wing backs onto the lower roofs.
    floors(m, (-28.1, 25.8), (-13.4, 25.8), range(4, 7), (1.2, .8))
    floors(m, (-13.4, 25.8), (-1.7, 25.8), range(3, 7), (.8, .8))
    floors(m, (-1.7, 25.8), (11.7, 25.8), range(3, 7), (.8, .8))
    floors(m, (-13.4, -4.6), (-13.4, 25.8), range(2, 4), (1.4, 1.2))
    # Spruce Street wing around the entrance corner.
    floors(m, (25.5, 27), (25.5, 49.9), range(8), (1, 1.3))
    floors(m, (25.5, 49.9), (12, 49.9), range(8), (1.5, 1.5))
    floors(m, (12, 49.9), (12, 42.9), range(1, 8), (1.2, .5))
    floors(m, (26, 4), (26, 23.1), range(1, 7), (1.4, 1.2))

    # Dark metal panels and glass link the two wings above the door.
    link = m.wall((12, 42.9), (5.2, 41))
    link.panel(link.length/2, 0, link.length-.2, 30.4, metal("474c55"), .04)
    for i in range(1, 8):
        ribbon(m, link, .3, link.length-.3, 1.35+i*3.75, 1.75, 1.6, .08)
    m.prism([(-3.6, 39), (11.9, 39), (11.9, 45.6), (3, 45.6)], 4.5, 5.05,
            metal("4a4140"), cap="8b8379", bottom=True)
    lobby = [(-1.4, 39), (11.8, 39), (11.8, 43.7), (3.6, 43.7)]
    m.prism(lobby, GROUND, 4.5, glass("59676b"), cap=False)
    door = m.wall(lobby[2], lobby[3])
    door.panel(4.2, 1.4, 3.4, 2.6, warm("b59d76"), .04)
    if m.detail:
        for i in range(6):
            door.box(.1+i*1.6, GROUND, .1, .12, 7, FRAME, .05)
        m.light(6, 45, 4.2, 5, "ffcf94")
    # Flag beside the entrance.
    m.beam((12, 47.2, 7), (9.6, 47.2, 9.6), .06, STEEL, 4)
    def cloth(a, b, low, high, tint, out):
        # Fractions along the pole and down the hanging edge.
        for side in (1, -1):
            y = 47.2+side*out
            p = [(11.6-1.8*t, y, 7.43+1.95*t-1.25*d) for t, d in ((a, high), (b, high), (b, low), (a, low))]
            m.quad(*(p if side < 0 else p[::-1]), tint)
    for k in range(5):
        cloth(0, 1, k/5, (k+1)/5, "ad3b3f" if k % 2 == 0 else "e6e2da", .02)
    cloth(.6, 1, 0, .6, "35466f", .035)


def hospital_roof(m):
    z = 30.6
    for x, y in ((-19, 36.8), (0, 36.8), (8.6, 37.5)):
        crate(m, x-1.2, y-1, x+1.2, y+1, z, 1.3, "c9c4ba")
    for x in (-22, -14, -2.9):
        crate(m, x-.8, 27.4, x+.8, 29, 27.8, 1.2, "c9c4ba")
    crate(m, 6.6, 28.6, 10.6, 31.2, z, 1.7, CREAM)
    # Long exhaust units on the Spruce Street wing.
    crate(m, 18.6, 36.5, 20.4, 49, z, 1.7, "aeb9bd")
    crate(m, 22, 45, 24, 47, z, 1.1, CREAM)
    crate(m, 21.4, 36.2, 22.8, 38, z, 1.1, CREAM)
    # Pale pipe loops on the court roof.
    runs = ((-13, 18.8, 9.6, 20.2), (8.6, 9.8, 9.9, 18.8), (-9.5, 6.2, 12, 7.2),
            (-9.5, 2.2, -8.4, 6.2), (-9.5, 1.2, -4, 2.2))
    for x0, y0, x1, y1 in runs if m.detail else runs[:3]:
        crate(m, x0, y0, x1, y1, 8.3, 1, "d9d8d2")
    if m.detail:
        for x, y in ((-4.2, 14.6), (-.8, 14), (3.4, 13.4), (6.6, 12.6), (-4.4, 11.2), (.8, 10.8)):
            m.column(x, y, 8.3, .4, 1.1, STEEL, 8, cap=FRAME)
        for i in range(8):
            m.box(-26.6+i*1.5, 24.4, 15.4, .4, 2, 1.4, STEEL, bottom=False)
        for x in (13.6, 15.4, 17.2, 19):
            m.column(x, 17, 33.5, .3, 1.2, STEEL, 8)
        crate(m, 13, 21, 15, 23, 33.5, 1.3, CREAM)
        for y in (32.4, 35.6):
            for x in (12.3, 17.3):
                m.box(x, y, 38.2, .22, .22, 4.5, STEEL, bottom=False)


def build(m):
    pavilion(m)
    pavilion_roof(m)
    emergency(m)
    hospital(m)
    hospital_faces(m)
    hospital_roof(m)
