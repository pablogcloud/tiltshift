"""Pier 83. Local X runs along the pier towards Manhattan."""
from math import atan2, cos, pi, sin, tau

from art import glass, metal, room_window, window

PLACE = dict(name="Pier 83", at=[-74.00151, 40.76278], angle=-29,
             group="attraction", view=[-24, -2, 6, 18.75, 60, 332],
             anchor=[0, -1, 18], detail=115,
             replace=[[0, -1, 17.6, 25]],
             area=[(-211, -15.2), (8.6, -14.5), (8.6, 11.4), (-211, 11.4)])

GREEN = metal("1f5a4b")
RIM = "2a6b59"
CREAM = "ddd6c6"
CONCRETE = "a9a294"
RIB = "8f887a"
ASPHALT = "77756f"
ROOF = "4a5054"
SCREEN = "eceeea"
INK = "2d3436"
PANE = glass("33474f")
TIMBER = "75695a"
POLE = metal("b6bcbd")

# Survey limits. The upper deck stops at the headhouse.
WEST, REAR, FRONT = -208.7, -8.7, 8.6
SOUTH, NORTH, MID = -13.3, 10.7, -1.3
PIER, DECK, TOP = .55, 6.05, 9.56
RAMP = (-46, -22)
RAMPS = ((-10.7, -7.1), (4.5, 8.1))


def slab(m, x0, x1, y0, y1, z0, z1, paint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=bottom)


def pier(m):
    # Low concrete platform with a wider service apron on the south side.
    slab(m, -211, REAR, -15.2, 11.2, -1.0, PIER, "8b857a", "9c978c")
    slab(m, REAR, 5.5, -14.5, 11.2, -1.0, .3, "8b857a", "aaa69c")
    step = 6 if m.detail else 18
    for i in range(int(204/step)):
        x = -208+i*step
        for y in (-15.35, 11.35):
            m.column(x, y, -3, .32, 4.8 if i % 3 else 5.6, TIMBER, 6 if m.detail else 4)


def upper_deck(m):
    cuts = [[(RAMP[0], a), (RAMP[1], a), (RAMP[1], b), (RAMP[0], b)] for a, b in RAMPS]
    ring = [(WEST, SOUTH), (REAR, SOUTH), (REAR, NORTH), (WEST, NORTH)]
    m.cap(ring, DECK, ASPHALT, cuts)
    # Underside, wound downwards.
    under = len(m.faces)
    m.cap(ring, DECK-.6, "69665f", cuts)
    m.faces[under:] = [(a, c, b, paint) for a, b, c, paint in m.faces[under:]]
    # Ribbed precast parapet on the three open sides.
    slab(m, WEST, REAR, SOUTH-.25, SOUTH+.15, DECK-.9, DECK+1, CONCRETE, bottom=True)
    slab(m, WEST, REAR, NORTH-.15, NORTH+.25, DECK-.9, DECK+1, CONCRETE, bottom=True)
    slab(m, WEST-.25, WEST+.15, SOUTH+.15, NORTH-.15, DECK-.9, DECK+1, CONCRETE, bottom=True)
    if m.detail:
        for i in range(133):
            x = WEST+.75+i*1.5
            for y, s in ((SOUTH-.25, -1), (NORTH+.25, 1)):
                a, b, d = (x-.22, x+.22, y+s*.07)
                p = [(a, d, DECK-.7), (b, d, DECK-.7), (b, d, DECK+.85), (a, d, DECK+.85)]
                m.quad(*(p if s < 0 else p[::-1]), RIB)
        for i in range(33):
            x = WEST+3+i*6
            spans = [(SOUTH+.2, NORTH-.2)]
            if RAMP[0]-.5 < x < RAMP[1]+.5:
                spans = [(SOUTH+.2, RAMPS[0][0]-.2), (RAMPS[0][1]+.2, RAMPS[1][0]-.2),
                         (RAMPS[1][1]+.2, NORTH-.2)]
            for y0, y1 in spans:
                slab(m, x, x+.5, y0, y1, DECK-1.1, DECK-.6, "7d786d", top=False, bottom=True)
    # Two ramps drop towards the city between solid concrete walls.
    for a, b in RAMPS:
        m.quad((RAMP[0], a, DECK), (RAMP[1], a, PIER+.9), (RAMP[1], b, PIER+.9),
               (RAMP[0], b, DECK), "9b9587")
        for y in (a, b):
            slab(m, *RAMP, y-.14, y+.14, PIER, DECK+.95, CONCRETE)
        slab(m, RAMP[1], RAMP[1]+.28, a-.14, b+.14, DECK-.6, DECK+.95, CONCRETE, bottom=True)
    # Open columns below, with service rooms close to the terminal.
    for i in range(17 if not m.detail else 34):
        x = WEST+2.5+i*(12 if not m.detail else 6)
        for y in (-12.7, -4.7, 2.1, 10.1):
            if m.detail or y in (-12.7, 10.1):
                slab(m, x-.3, x+.3, y-.3, y+.3, PIER, DECK-.6, "96907f", top=False)
    for x0, x1 in ((-31, REAR), (-62, -38)):
        for y0, y1 in ((-12.3, -11.3), (8.8, 9.8)):
            slab(m, x0, x1, y0, y1, PIER, DECK-.7, "e6e3da", top=False)
        if m.detail:
            n = int((x1-x0)/4)
            for i in range(n):
                x = x0+2+i*4
                for y, s in ((-12.3, 1), (9.8, -1)):
                    w = m.wall((x-.6*s, y), (x+.6*s, y))
                    if i % 3:
                        w.panel(w.length/2, 2.1, 1.7, 1.3, room_window("405158", x, y, 2.1))
                    else:
                        w.panel(w.length/2, PIER, 1.3, 2.3, GREEN)


def parking(m):
    if m.detail:
        for i in range(56):
            x = -206+i*2.75
            for y0, y1 in ((SOUTH+.5, SOUTH+5.3), (NORTH-5.3, NORTH-.5)):
                m.quad((x-.07, y0, DECK+.05), (x+.07, y0, DECK+.05),
                       (x+.07, y1, DECK+.05), (x-.07, y1, DECK+.05), "cdbb75")
    paints = ["dfe0dc", "2f363b", "8d9498", "34506e", "4a4e50", "8e3730"]
    # Occupied stalls are illustrative.
    for i in range(55):
        for side in (0, 1):
            k = (i*37+side*19+i*i*5) % 23
            if k > 6:
                continue
            x, y = -204.6+i*2.75, (SOUTH+3, NORTH-3)[side]
            paint = paints[(i*5+side+k) % 6]
            m.box(x, y, DECK+.25, 1.75, 4.3, .65, paint, bottom=False)
            m.box(x, y-.15, DECK+.9, 1.5, 2.3, .5, PANE, top=paint, bottom=False)
    for i in range(7):
        x = -198+i*27
        for y, s in ((SOUTH+.3, 1), (NORTH-.3, -1)):
            if (i+(s > 0)) % 2:
                continue
            m.column(x, y, DECK, .13, 8, POLE, 5)
            m.beam((x, y, DECK+7.9), (x, y+s*2.2, DECK+8.4), .09, POLE, 4)
            m.box(x, y+s*2.5, DECK+8.3, .35, .9, .16, POLE)
            m.light(x, y+s*2.5, DECK+8.2, 13, "ffd49a", True)


def rail(m, a, b, z, posts):
    for h in (.55, 1.05):
        m.beam((*a, z+h), (*b, z+h), .04, RIM, 3)
    for i in range(posts+1):
        t = i/posts
        m.column(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z, .05, 1.05, RIM, 3, cap=False)


def headhouse(m):
    # Ground floor in two halves around the drive into the pier.
    for y0, y1 in ((-11.2, -3.2), (3.0, 9.2)):
        slab(m, -8.4, 5.8, y0, y1, .3, 4.0, CREAM, top=False)
        face = m.wall((5.8, y0), (5.8, y1))
        n = 4 if y0 < 0 else 3
        for i in range(n):
            s = face.length*(i+.5)/n
            wide = face.length/n-.7
            face.panel(s, .75, wide, 2.4, window("4b565a") if (i+(y0 > 0)) % 3 == 1 else PANE)
            if m.detail:
                face.box(s, .55, wide+.2, .35, .2, GREEN, .15)
                face.box(s, 1.85, .08, .1, 1.3, CREAM, .08)
        for y, out in ((y0, -1), (y1, 1)):
            if -10 < y < 9:
                continue
            w = m.wall((-8.4, y), (5.8, y)) if out < 0 else m.wall((5.8, y), (-8.4, y))
            for s in (3, 7, 11):
                w.panel(s, 1.4, 1.6, 1.5, room_window("3d5059", s, y, 1.4))
    if m.detail:
        # Attendant's booth, canopy posts and queue rails.
        m.box(7.0, -.1, .3, 1.5, 1.3, 2.5, PANE, top=CREAM)
        m.box(7.0, -.1, .3, 1.6, 1.4, .9, CREAM)
        for y in (-12.6, -8.6, -4.2, 4.0, 7.2, 10.6):
            m.column(7.9, y, .1, .13, 3.5, GREEN, 6)
        rail(m, (-8, -14.3), (5.3, -14.3), .3, 7)
    # Lower green canopy wraps the front and both sides.
    slab(m, -8.4, 8.35, SOUTH+.1, 11.2, 3.65, 4.95, GREEN, "59605e", True)
    # Three blank projecting sign panels.
    front = m.wall((8.35, SOUTH+.1), (8.35, 11.2))
    for s, w in ((6, 5.6), (13.3, 5.2), (20.4, 5.2)):
        front.box(s, 3.55, w, .3, 1.55, RIM, .15)
    # Upper floor, a recessed band of dark offices.
    x0, x1, y0, y1 = -8.4, 6.3, -11.2, 9.3
    slab(m, x0, x1, y0, y1, 4.95, 8.3, CREAM, top=False)
    for a, b, n in (((x1, y0), (x1, y1), 16), ((x0+3, y0), (x1, y0), 9),
                    ((x1, y1), (x0+3, y1), 9)):
        w = m.wall(a, b)
        bay = w.length/n
        if not m.detail:
            w.panel(w.length/2, 5.95, w.length, 2.3, PANE)
        for i in range(n):
            s = (i+.5)*bay
            paint = room_window("35474f", *w.pt(s, 5.95))
            if m.detail:
                w.panel(s, 5.95, bay, 2.3, paint, .04)
                w.box(i*bay, 5.95, .11, .14, 2.3, INK, .07)
            elif paint.kind != PANE.kind:
                w.panel(s, 5.95, bay, 2.3, paint, .08)
        if m.detail:
            w.box(w.length/2, 6.62, w.length, .1, .08, INK, .06)
    back = m.wall((x0, y1), (x0, y0))
    for s in (3, 6.2, 14, 17.4):
        back.panel(s, 6.6, 1.3, 1.2, room_window("3d5059", s, 0, 6.6))
    back.panel(10.2, DECK, 1.1, 2.1, GREEN)
    # Broad flat roof with a deep fascia, slightly tucked under at its edge.
    outer = [(REAR, SOUTH), (FRONT, SOUTH), (FRONT, 11.4), (REAR, 11.4)]
    inner = [(REAR+.3, SOUTH+.8), (FRONT-.8, SOUTH+.8), (FRONT-.8, 10.6), (REAR+.3, 10.6)]
    m.prism(inner, 8.15, 8.5, GREEN, cap=False, roof=outer, bottom=True)
    m.prism(outer, 8.5, TOP, GREEN, cap=ROOF)
    if m.detail:
        m.edge([(REAR+.1, SOUTH+.1), (FRONT-.1, SOUTH+.1), (FRONT-.1, 11.3), (REAR+.1, 11.3)],
               TOP+.04, .09, RIM, 4)


CX, CY, RX, RY = -.3, -1.0, 5.7, 8.7


def oval(a, k=0):
    return CX+(RX+k)*cos(a), CY+(RY+k)*sin(a)


def flag(m, x, y, z, w, h, stripes):
    """Cloth streams along the pier front. Both faces are visible."""
    dx, dy = .25*w, .97*w
    n = len(stripes)
    for i, paint in enumerate(stripes):
        a, b = z+h*i/n, z+h*(i+1)/n
        p = [(x, y, a), (x+dx, y+dy, a), (x+dx, y+dy, b), (x, y, b)]
        m.quad(*p, paint)
        m.quad(*p[::-1], paint)


def crown(m):
    """The oval rooftop screen, left blank, on its open steel frame."""
    n = 36 if m.detail else 20
    low, high = TOP+.55, TOP+4.6
    outer = [oval(tau*i/n) for i in range(n)]
    inner = [oval(tau*i/n, -.22) for i in range(n)]

    def band(z0, z1, paint, k=0):
        ring = [oval(tau*i/n, k) for i in range(n)]
        m.sides(ring, z0, ring, z1, paint)

    band(low, high, SCREEN)
    m.sides(inner[::-1], low, inner[::-1], high, "c9cdca")
    for i in range(n):
        j = (i+1) % n
        m.quad((*outer[i], high), (*outer[j], high), (*inner[j], high), (*inner[i], high), SCREEN)
    band(high-.72, high-.52, RIM, .05)
    if m.detail:
        for k in range(4):
            band(low+.6+k*.7, low+.67+k*.7, "cfd4d1", .04)
        for i in range(0, n, 3):
            x, y = oval(tau*i/n, -.3)
            m.column(x, y, TOP, .09, 4.4, POLE, 4)
        for i in range(8):
            a = -1.2+i*.34
            x, y = oval(a, 1.5)
            m.box(x, y, TOP+.05, .4, .4, .35, INK, a)
    # Cross frame seen from above, with a small plant unit at the middle.
    for a in (.35, 1.95):
        p, q = oval(a, -.2), oval(a+pi, -.2)
        m.beam((*p, high-.5), (*q, high-.5), .14, POLE, 4)
    m.box(CX+.4, CY, TOP, 2.2, 3, 1.5, "a4aaaa")
    # Plain disc standing proud of the screen, facing the avenue.
    a = .42
    x, y = oval(a, .45)
    turn = atan2(sin(a)/RY, cos(a)/RX)
    c, s = cos(turn), sin(turn)
    z = high+.25
    m.beam((x-.25*c, y-.25*s, z), (x+.12*c, y+.12*s, z), 1.75, RIM, 24 if m.detail else 14)
    for out, r, paint in ((.13, 1.75, RIM), (.2, 1.5, "f3f3ee"), (-.27, 1.75, "c9cdca")):
        k = 24 if m.detail else 14
        pts = [(x+out*c-r*cos(tau*i/k)*s, y+out*s+r*cos(tau*i/k)*c, z+r*sin(tau*i/k))
               for i in range(k)]
        if out < 0:
            pts.reverse()
        for i in range(1, k-1):
            m.tri(pts[0], pts[i], pts[i+1], paint)
    # Small plain pennants around the rim and two tall flagstaffs.
    colors = ["b8453d", "3f6794", "d9b04c", "eceae2", "4e8762"]
    for i in range(12):
        a = -1.9+i*.33
        if .15 < a < .75:
            continue
        px, py = oval(a, -.1)
        m.column(px, py, high, .045, 2, POLE, 3)
        flag(m, px, py, high+1.35, .9, .6, [colors[i*2 % 5]])
    for px, py in ((-3.2, -10.0), (-3.2, 8.2)):
        m.column(px, py, TOP, .13, 12.4, "e4e6e4", 6, .06)
        stripes = ["b5403c", "f1eee6"]*3+["b5403c"]
        flag(m, px, py, TOP+10.5, 2.7, 1.6, stripes)
        for s in (-1, 1):
            p = [(px+s*.03+.25*u, py+.97*u, TOP+h) for u, h in
                 ((0, 11.3), (1.1, 11.3), (1.1, 12.12), (0, 12.12))]
            m.quad(*(p if s > 0 else p[::-1]), "34496f")
    if m.detail:
        for a in (2.4, 3.1, 3.9, 4.6):
            px, py = oval(a, .25)
            m.box(px, py, high-1.6, .3, .45, 2.2, "d5d8d6", a)
        m.column(-5, -7.5, TOP, .05, 8, POLE, 4)
    # Brown masonry flue directly behind the terminal.
    m.column(-9.9, 6.2, DECK, .95, 8.7, "85715c", 14 if m.detail else 8, cap=INK)
    m.column(-9.9, 6.2, DECK+8.7, .75, .45, INK, 10 if m.detail else 6)
    m.box(-10.3, 9.1, DECK, 1.8, 2.2, 1.6, "d9dbd8")


def build(m):
    pier(m)
    upper_deck(m)
    parking(m)
    headhouse(m)
    crown(m)
    if m.detail:
        rail(m, (-208, -14.9), (-10, -14.9), PIER, 66)
    for y in (-9, -5, 5, 8.6):
        m.light(7.2, y, 3.4, 7, "ffd9a0")
    m.light(1, 0, 4.3, 9, "ffe0b0")
    for a in (-.9, -.2, .5, 1.1):
        x, y = oval(a, 1.8)
        m.light(x, y, TOP+1.2, 7, "f4f0df")
    for x in range(-190, -20, 34):
        m.light(x, -11, 4.6, 9, "ffd09a")
