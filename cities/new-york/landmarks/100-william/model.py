"""100 William Street: cleft slate, ribbon windows and a lit diagonal arcade."""
from math import atan2, cos, hypot, pi, sin

from art import along, edges, glass, lit, metal, pavers, room_window, window

PLACE = dict(name="100 William Street", at=[-74.0071883, 40.7083529], angle=0,
             group="building", replace=[[0, 0, 5, 5]],
             view=[0, 0, 60, 18.65, 44, 72], anchor=[0, 0, 98.3], detail=70)

SLATE = "95968f"
DARKER = "777873"
SEAM = "72736e"
ROOF = "b3a48c"
BLACK = metal("25282b")
LOUVER = "191d22"
FRAME = metal("33383c")
STEEL = metal("a5abad")
CONCRETE = "aca79d"
GLOW = lit("f3e9d2")
PANES = [glass(c) for c in ("42525e", "4b5c68", "394853")]
SHOP = glass("3d4b54")

# Counterclockwise from the Platt Street end of the party wall.
A, B, C, D, E = PLAN = [(8.7, -30.2), (25.9, 1.8), (-7.1, 28.8), (-22.5, 9.6), (-22.6, -4.5)]
SOFFIT, BASE, TOP = 10.0, 14.3, 91.1
RISE = (TOP-1.1-BASE)/19
LOUVERS = (9, 10)
# Street wall index, bays, panes per bay. The party wall stays blank.
STREETS = ((1, 5, 6), (2, 2, 8), (3, 1, 9), (4, 5, 6))
PIER = 1.5


def inset(ring, distance):
    """Shrink a convex outline. A distance per edge keeps the party wall in place."""
    lines = []
    for (a, b), d in zip(edges(ring), distance):
        length = hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = (a[1]-b[1])/length, (b[0]-a[0])/length
        lines.append((nx, ny, nx*a[0]+ny*a[1]+d))
    out = []
    for i, (p, q, r) in enumerate(lines):
        u, v, w = lines[i-1]
        k = u*q-v*p
        out.append(((w*q-v*r)/k, (u*r-w*p)/k))
    return out


def openings(w, bays):
    step = (w.length-PIER)/bays
    for j in range(bays):
        yield j, PIER+j*step, (j+1)*step


def ceiling(m, ring, z, tint):
    x, y = ring[0]
    for b, c in zip(ring[1:], ring[2:]):
        m.tri((x, y, z), (*c, z), (*b, z), tint)


def base(m, walls):
    """Deep slate frame, two glazed shop levels and a third floor behind it."""
    back = inset(PLAN, (.02, 1, 1, 1, 1))
    john = m.wall(back[1], back[2])
    # The arcade meets the middle John Street bay.
    j0, j1 = john.xy(john.length*.415), john.xy(john.length*.595)
    p, q = along(back[3], back[4], .07), along(back[3], back[4], .93)
    north = [p, j1, back[2], back[3]]
    south = [q, back[4], back[0], back[1], j0, (1.5, 1.0)]
    for ring in (north, south):
        m.prism(ring, -3, SOFFIT, BLACK, cap=False)
    m.prism(back, SOFFIT, BASE, BLACK, cap=False)
    ceiling(m, PLAN, SOFFIT-.02, "2b2c2d")
    ceiling(m, PLAN, BASE-.02, "2b2c2d")
    with m.drape():
        # The paved corner of the lot continues out to the sidewalk line.
        m.cap([(-23.0, -4.95), PLAN[4], q, p, PLAN[3], (-29.7, .6)], .07, pavers("a89d8f"))
        m.cap([q, (1.5, 1.0), j0, john.xy(john.length*.415, .95),
               john.xy(john.length*.595, .95), j1, p], .07, pavers("a89d8f"))

    # Shop and office glazing facing the arcade.
    for a, b in ((p, j1), ((1.5, 1.0), q), (j0, (1.5, 1.0))):
        w = m.wall(a, b)
        n = round(w.length/4.2)
        for j in range(n):
            s = w.length*(j+.5)/n
            wide = w.length/n-.35
            w.panel(s, .8, wide, 3.8, window("75695a") if j % 3 == 1 else SHOP, .05)
            w.panel(s, 6.7, wide, 2.6, window("8a7c67") if j % 3 != 1 else SHOP, .05)
            if m.detail:
                for k in (-1, 0, 1):
                    w.panel(s+k*wide/3, .8, .09, 3.8, FRAME, .09)
                    w.panel(s+k*wide/3, 6.7, .09, 2.6, FRAME, .09)

    for index, bays, panes in STREETS:
        w, inner = walls[index], m.wall(back[index], back[(index+1) % 5])
        shift = (w.length-inner.length)/2
        step = (w.length-PIER)/bays
        for j in range(bays+1):
            w.box(PIER/2+j*step, -3, PIER, 1.2, BASE+3, SLATE, -.6, top=False)
        for j, a, b in openings(w, bays):
            s, wide = (a+b)/2, b-a
            w.box(s, SOFFIT-1.15, wide, 1.2, 2.35, SLATE, -.6)
            passage = index == 3 or (index == 1 and j == 2)
            for k, (z, h) in enumerate(((.55, 4.0), (5.8, 2.9), (11.3, 2.7))):
                if passage and k < 2:
                    continue
                pick = (j*5+index*3+k*7) % 6
                tint = window("776f62") if pick == 0 else SHOP
                inner.panel(s-shift, z, wide-.1, h, tint, .05)
                if m.detail:
                    lites = panes-2
                    for i in range(1, lites):
                        inner.panel(s-shift+wide*(i/lites-.5), z, .13, h, FRAME, .1)
        if m.detail:
            w.panel(w.length/2, SOFFIT+1.2, w.length, .06, SEAM, .02)

    # Frosted light boxes around the arcade columns, with blank faces.
    m.box(-20.4, -.2, -2, 1.5, 1.5, 3.7, DARKER, .1, bottom=False)
    m.box(-20.4, -.2, 1.7, 1.5, 1.5, 7.0, GLOW, .1)
    for x, y in ((-13.5, 8.8), (-11, 1.0), (-2.5, 11.8), (0, 4.4), (7.6, 13.4)):
        m.box(x, y, -2, 1.15, 1.15, 3.1, CONCRETE, .4, top=False, bottom=False)
        m.box(x, y, 1.1, 1.15, 1.15, 7.5, GLOW, .4)
        m.box(x, y, 8.6, .8, .8, 1.4, BLACK, .4, top=False, bottom=False)
    for x, y in ((-17, 3), (-6, 6), (5, 10.5)):
        m.light(x, y, 6, 6.5, "ffd9a0")
    if m.detail:
        # Two short rows of round downlights in the black slate ceiling.
        for r in range(2):
            for j in range(9):
                x, y = along((-20.6+r*1.5, 7-r*.4), (-20.6+r*1.5, -2.6+r*.4), j/8)
                m.quad((x-.13, y-.13, SOFFIT-.06), (x-.13, y+.13, SOFFIT-.06),
                       (x+.13, y+.13, SOFFIT-.06), (x+.13, y-.13, SOFFIT-.06), GLOW)


def flags(m, w):
    """National flags on angled staffs beside the corner entrance."""
    for s in (.75, w.length-.75):
        a, b = w.pt(s, 4.0, .05), w.pt(s, 7.0, 1.5)
        m.beam(a, b, .055, STEEL, 4)
        foot, head = w.pt(s, 5.2, .63), w.pt(s, 6.9, 1.45)
        drop = 1.45
        for k in range(5 if m.detail else 1):
            n = 5 if m.detail else 1
            u, v = along(foot, head, k/n), along(foot, head, (k+1)/n)
            tint = "b5484b" if k % 2 == 0 else "e8e4dc"
            for side in (1, -1):
                q = [u, v, (*v[:2], v[2]-drop), (*u[:2], u[2]-drop)]
                m.quad(*q[::side], tint)


def shaft(m, walls):
    for a, b in edges(PLAN):
        w = m.wall(a, b)
        w.panel(w.length/2, BASE-.02, w.length, TOP-BASE+.02, SLATE, 0)
    for index, bays, panes in STREETS:
        w = walls[index]
        if m.detail:
            for floor in range(1, 19):
                w.panel(w.length/2, BASE+floor*RISE, w.length, .055, SEAM, .02)
        for j, a, b in openings(w, bays):
            size = (b-a)/panes
            if m.detail:
                for i in range(panes+1):
                    w.panel(a+i*size, BASE, .05, TOP-BASE, SEAM, .03)
            for floor in range(19):
                z = BASE+floor*RISE+1.55
                if floor in LOUVERS:
                    w.panel((a+b)/2, z-.1, b-a, 1.75, LOUVER, .055)
                    continue
                w.panel((a+b)/2, z, b-a, 1.8, PANES[(floor*5+j*3+index) % 3], .055)
                # A room spans two or three panes. Keep the same rooms at both scales.
                rooms = panes//3 if panes % 3 == 0 else panes//2
                for r in range(rooms):
                    s = a+(r+.5)*(b-a)/rooms
                    if room_window("6b6a62", *w.pt(s, z)).kind == 67:
                        w.panel(s, z, (b-a)/rooms, 1.8, window("6b6a62"), .075)
                if m.detail:
                    for i in range(1, panes):
                        w.panel(a+i*size, z, .11, 1.8, FRAME, .1)
                    # Occasional darker replacement slabs.
                    i = (floor*29+j*13+index*7+floor*j*5) % 31
                    if i < panes:
                        w.panel(a+(i+.5)*size, z+1.8, size-.06, RISE-1.8, DARKER, .04)


def roof(m):
    deck = inset(PLAN, (.4,)*5)
    z = TOP-.65
    m.cap(deck, z, ROOF)
    m.cap(PLAN, TOP, SLATE, holes=[deck[::-1]])
    for a, b in edges(deck):
        m.quad((*b, z), (*a, z), (*a, TOP), (*b, TOP), SLATE)

    # Surveyed screen, equipment well and L-shaped bulkhead.
    screen = [(20.5, 3.2), (13.1, 9.3), (-1.0, -7.9), (10.0, -17.0), (10.4, -16.5),
              (-.2, -7.8), (12.8, 8.0), (19.8, 2.3)]
    m.prism(screen, z, 98.3, DARKER, cap=STEEL)
    m.prism([(25.2, -.7), (20.5, 3.2), (14.0, -4.8), (17.6, -7.8), (10.2, -16.8),
             (14.6, -20.4)], z, 97.9, SLATE, cap=CONCRETE)
    m.cap([(19.8, 2.3), (12.8, 8.0), (-.2, -7.8), (10.4, -16.5), (17.6, -7.8), (14, -4.8)],
          z+.05, "4a4d50")
    turn = atan2(.77, .637)
    ux, uy = cos(turn), sin(turn)
    x, y = 8.9, -2.9
    m.box(x, y, z, 11.4, 3.6, 5.4, metal("7d8689"), turn, bottom=False)
    for j in range(4):
        d = (j-1.5)*2.75
        a, b = x+d*ux, y+d*uy
        n = 12 if m.detail else 6
        m.column(a, b, z+5.4, 1.2, .35, STEEL, n, cap="2c3135")
        if m.detail:
            for k in range(2):
                m.box(a, b, z+5.78, 2.1, .28, .05, STEEL, turn+k*pi/2, bottom=False)
    for a, b in ((9.6, -12.7), (13.2, -8.4)):
        n = 16 if m.detail else 8
        m.column(a, b, z, 2.1, 5.0, "94765a", n, cap=False)
        m.column(a, b, z+5.0, 2.25, 1.1, "c39a70", n, upper=0)

    # Low mesh-covered enclosure next to the screen, with a flat bulkhead.
    a, b = (-1.1, -7.8), (14.3, 10.65)
    c, d = (1.6, 21.2), (-13.8, 3.0)
    m.prism([a, b, c, d], z, 92.2, "4b4f53", cap="484b4e")
    long = m.wall(d, c)
    long.box(6.2, 92.2, 10.5, 2.7, .55, "8a7a6e", -1.75)
    if m.detail:
        for j in range(1, 8):
            m.beam((*along(a, b, j/8), 92.23), (*along(d, c, j/8), 92.23), .05, "6b6f72", 3)
        for j in range(1, 6):
            m.beam((*along(a, d, j/6), 92.23), (*along(b, c, j/6), 92.23), .05, "6b6f72", 3)
        # Window-washing track and its davit arms.
        track = inset(PLAN, (.6, 2.1, 2.1, 2.1, 2.1))
        path = [along(track[1], track[2], .62), track[2], track[3], track[4],
                along(track[4], track[0], .93)]
        m.rail([(*p, z+.6) for p in path], .09, metal("6f7476"), 4)
        for p, q in zip(path, path[1:]):
            w = m.wall(p, q)
            n = max(2, round(w.length/3.2))
            for j in range(n):
                s = w.length*(j+.5)/n
                m.beam(w.pt(s, z+.6), w.pt(s, z+.6, 1.6), .06, metal("6f7476"), 3)


def build(m):
    walls = m.walls(PLAN)
    base(m, walls)
    # Blank party wall down to the ground.
    walls[0].panel(walls[0].length/2, -3, walls[0].length, BASE+3, SLATE, 0)
    shaft(m, walls)
    flags(m, walls[3])
    roof(m)
