"""International Telephone Building. A brick ziggurat on a crooked colonial block."""
from math import cos, sin, pi
from art import (along, brick, ceramic, edges, glass, metal, rectangle,
                 room_window, warm)

PLACE = dict(name="International Telephone Building", at=[-74.0112339, 40.7046946], angle=0,
             group="tower", detail=85, replace=[[0, 0, 7, 7]], anchor=[4, 1, 139.3],
             view=[2, -2, 74, 17.75, 55, 293])

BRICK = brick("c6b196")
TRIM = "d3c2a6"
STONE = "ddd5c6"
JOINT = "bdb3a1"
SPANDREL = brick("98836b")
PANE = "475867"
DARK = glass("2f3a43")
BRONZE = metal("4b4034")
DECK = "b5a896"
MEMBRANE = "d8d5cc"

# Survey outline, counterclockwise from the Broad / South William corner.
SITE = [(-18.1, -31.5), (-11.05, -36.95), (24.5, -20.7), (12.4, 7), (19.2, 7.8),
        (16.0, 34.7), (15.2, 34.7), (-10.8, 32.6), (-17.6, 24.7)]
BASE = 13.6
# Surveyed roof tiers fix the storey groups. Rows: count and upper elevation.
LEVELS = [BASE]
for count, top in ((10, 49.4), (3, 60.4), (3, 71.2), (3, 81.7), (9, 113.8), (2, 121)):
    start = LEVELS[-1]
    LEVELS += [start+(top-start)*(i+1)/count for i in range(count)]

SOUTH = [(-17.9, -23.5), (-18.1, -31.5), (-11.05, -36.95), (-1.7, -32.68), (-1.7, -30.6),
         (23.8, -19.8), (12.5, 6.1), (-15.2, 6.1), (-15.4, -21.1)]
CORNER = [(-17.6, 16.8), (-15.1, 14.5), (-2.1, 29.3), (-2.2, 30.8), (-5.3, 33.04),
          (-10.8, 32.6), (-17.6, 24.7)]
BODY = [(-15.4, -21.1), (-15.3, -25), (14.8, -21.3), (12.6, 6.1), (19.3, 6.9),
        (16.4, 31.6), (-11.1, 28.3), (-15.1, 24.2)]
SHOULDER = [(-13.6, -23.2), (14.7, -20.3), (12.6, 6.1), (19.3, 6.9), (16.7, 29.3), (-13.1, 25.8)]
TOWER = [(-7.1, -18.3), (14.4, -16.5), (12.6, 6.1), (17.2, 6.7), (15.4, 22.9), (-7.1, 20.3)]
UPPER = [(-5.6, -16.8), (14.3, -15), (12.6, 6.1), (15.6, 6.5), (13.9, 21.2), (-5.3, 18.6)]
CROWN = [(-2.6, -11.4), (-.9, -13.1), (9.2, -12.1), (10.9, -10.3), (9.6, 7.2),
         (11.3, 9.3), (10.4, 15.8), (8.4, 16.8), (-.6, 16.6), (-2.2, 14.2)]
SCREEN = [(-.9, -10.4), (.4, -11.5), (8.2, -11.1), (9.4, -9.5), (7.7, 8.3), (9.1, 8.3),
          (10, 9.7), (9.5, 14.7), (8.2, 15.7), (.4, 14.8), (-.6, 13.6)]
COURT = [(0, -10), (.8, -10.7), (7.7, -10.2), (8.5, -9.2), (6.7, 9.2), (8.5, 9.2),
         (9, 10), (8.6, 14.2), (7.9, 14.7), (.9, 13.9), (.3, 13.3)]

# Wall ends, first and last storey, bays, and bays joined by dark spandrels.
ALL = range(99)
FACES = [
    ((-18.1, -31.5), (-11.05, -36.95), 0, 13, 3, ALL),
    ((-11.05, -36.95), (-1.7, -32.68), 0, 13, 3, ALL),
    ((-1.7, -32.68), (24.5, -20.7), 0, 10, 9, (7, 8)),
    ((-1.7, -30.6), (23.8, -19.8), 10, 13, 9, ()),
    ((24.5, -20.7), (12.4, 7), 2, 10, 6, ()),
    ((23.8, -19.8), (12.5, 6.1), 10, 13, 6, ()),
    ((12.4, 7), (19.2, 7.8), 2, 10, 1, ()),
    ((19.3, 6.9), (16.7, 29.3), 12, 19, 7, (0, 6)),
    ((15.2, 34.7), (-5.3, 33.04), 0, 10, 7, (0,)),
    ((-5.3, 33.04), (-10.8, 32.6), 0, 15, 2, ALL),
    ((16.4, 31.6), (-2.1, 29.4), 10, 16, 6, ()),
    ((-2.1, 29.4), (-11.1, 28.3), 15, 16, 3, ()),
    ((-11.1, 28.3), (-15.1, 24.2), 15, 16, 2, ()),
    ((-10.8, 32.6), (-17.6, 24.7), 0, 15, 3, ALL),
    ((-17.6, 24.7), (-17.67, 16.8), 0, 15, 2, ALL),
    ((-17.67, 16.8), (-18.03, -23.5), 0, 10, 13, ()),
    ((-18.03, -23.5), (-18.1, -31.5), 0, 13, 2, ALL),
    ((-15.1, 24.2), (-15.13, 14.5), 15, 16, 3, ()),
    ((-15.13, 14.5), (-15.4, -21.1), 10, 16, 12, ()),
    ((-15.3, -25), (14.8, -21.3), 13, 16, 10, (0, 9)),
    ((14.8, -21.3), (14.4, -16.5), 13, 16, 1, ()),
    ((14.25, -14.6), (12.6, 6.1), 13, 30, 7, (2, 3, 4)),
    ((-13.6, -23.2), (14.7, -20.3), 16, 19, 10, (0, 9)),
    ((16.7, 29.3), (-13.1, 25.8), 16, 19, 10, (0, 9)),
    ((-13.1, 25.8), (-13.6, -23.2), 16, 19, 16, (0, 15)),
    ((-7.1, -18.3), (14.4, -16.5), 19, 28, 7, (2, 3, 4)),
    ((12.6, 6.1), (17.2, 6.7), 13, 28, 1, ()),
    ((17.2, 6.7), (15.4, 22.9), 19, 28, 5, (1, 2, 3)),
    ((15.4, 22.9), (-7.1, 20.3), 19, 28, 7, (2, 3, 4)),
    ((-7.1, 20.3), (-7.1, -18.3), 19, 28, 12, (1, 2, 3, 8, 9, 10)),
    ((-5.6, -16.8), (14.3, -15), 28, 30, 7, (2, 3, 4)),
    ((15.6, 6.5), (13.9, 21.2), 28, 30, 5, (1, 2, 3)),
    ((13.9, 21.2), (-5.3, 18.6), 28, 30, 7, (2, 3, 4)),
    ((-5.3, 18.6), (-5.6, -16.8), 28, 30, 11, (1, 2, 3, 7, 8, 9)),
]


def windows(m, a, b, first, last, bays, strips):
    w = m.wall(a, b)
    step = (w.length-.9)/bays
    size = min(1.55, step*.55)
    z, top = LEVELS[first], LEVELS[last]
    for i in range(bays):
        s = .45+step*(i+.5)
        joined = i in strips
        if joined:
            w.panel(s, z+.5, size+.12, top-z-1.1, SPANDREL, .05)
            if m.detail:
                w.box(s+step/2, z, .42, .24, top-z-.3, TRIM if last > 19 else BRICK, .06)
                if i-1 not in strips:
                    w.box(s-step/2, z, .42, .24, top-z-.3, TRIM if last > 19 else BRICK, .06)
        for row in range(first, last):
            sill = LEVELS[row]+.95
            w.panel(s, sill, size, 1.95, room_window(PANE, *w.pt(s, sill)), .1)
            if m.detail:
                w.panel(s, sill+.95, size, .1, BRONZE, .14)
                if not joined:
                    w.panel(s, sill-.17, size+.24, .17, TRIM, .12)


def niche(m, a, b, vault):
    """Open corner porch with a plain half dome. The mosaic scene is omitted."""
    w = m.wall(a, b)
    s, r, spring = w.length/2, 2.55, 7
    n = 12 if m.detail else 6
    def quad(p, q, tint):
        m.quad(w.pt(p[0], p[1]), w.pt(q[0], q[1]), w.pt(q[0], q[2]), w.pt(p[0], p[2]), tint)
    quad((0, -3, BASE), (s-r, -3, BASE), STONE)
    quad((s+r, -3, BASE), (w.length, -3, BASE), STONE)
    m.quad(w.pt(s-r, -3), w.pt(s+r, -3), w.pt(s+r, .35), w.pt(s-r, .35), JOINT)
    def arch(t, k=r):
        return s+k*cos(t), spring+k*sin(t)
    for i in range(n):
        t, u = pi-pi*i/n, pi-pi*(i+1)/n
        (x, h), (y, g) = arch(t), arch(u)
        quad((x, h, BASE), (y, g, BASE), STONE)
        p, q = w.xy(s+r*cos(t), -r*sin(t)), w.xy(s+r*cos(u), -r*sin(u))
        middle = n*.36 < i+.5 < n*.64
        m.quad((*p, .35), (*q, .35), (*q, spring), (*p, spring), STONE if middle else BRONZE)
        m.tri(w.pt(s, .35), (*q, .35), (*p, .35), JOINT)
        rings = 5 if m.detail else 2
        def shell(t, j):
            v = pi/2*j/rings
            return w.pt(s+r*cos(t)*cos(v), spring+r*sin(v), -r*sin(t)*cos(v))
        for j in range(rings):
            if j == rings-1:
                m.tri(shell(t, j), shell(u, j), shell(t, rings), vault)
            else:
                m.quad(shell(t, j), shell(u, j), shell(u, j+1), shell(t, j+1), vault)
        if m.detail:
            (x2, h2), (y2, g2) = arch(t, r+.42), arch(u, r+.42)
            m.quad(w.pt(x, h, .09), w.pt(y, g, .09), w.pt(y2, g2, .09), w.pt(x2, h2, .09), TRIM)
    if m.detail:
        for side in (-1, 1):
            w.panel(s+side*(r+.21), .35, .42, spring-.35, TRIM, .09)
        w.box(s, spring+r-.25, .8, .55, .98, TRIM, .2)
        for i in range(2):
            w.box(s, -3, 2*r+1-.5*i, .8-.4*i, 3.12+.12*i, STONE, .4-.2*i)
    for i in (-1, 0, 1):
        w.panel(s+i*1.7, 10.35, 1.15, 2.05, DARK, .07)
    m.light(*w.xy(s, .6), 5.4, 5.5, "ffc183")


def street(m, a, b, bays, entry=None):
    w = m.wall(a, b)
    m.quad(w.pt(0, -3), w.pt(w.length, -3), w.pt(w.length, BASE), w.pt(0, BASE), STONE)
    step = w.length/bays
    for i in range(bays):
        s = step*(i+.5)
        if i == entry:
            w.arch(s, .3, 3.7, 8.7, warm("a88c64"), .1, 10 if m.detail else 5)
            m.light(*w.xy(s, 2), 4.2, 6, "ffc183")
            if m.detail:
                for x in (-1.1, 0, 1.1):
                    w.panel(s+x, .3, .1, 7.6, BRONZE, .16)
                w.panel(s, 3.1, 3.7, .24, BRONZE, .17)
                w.box(s, 9, .75, .5, 1.2, TRIM, .2)
                for x in (-2.35, 2.35):
                    w.box(s+x, 3.1, .3, .4, .95, metal("826337"), .2)
                    m.light(*w.xy(s+x, .5), 3.5, 1.8, "ffc183", True)
        else:
            beside = entry is not None and abs(i-entry) == 1
            w.panel(s, .5, step*.64, 5.4 if beside else 7.2, warm("8e7a5b") if beside else DARK, .08)
            if beside:
                w.panel(s, 6.45, step*.68, 1.5, TRIM, .12)
            if m.detail:
                w.panel(s, 3.5, step*.64, .22, BRONZE, .15)
                for x in (-.16, .16):
                    w.panel(s+x*step*.66, .5, .1, 5.4 if beside else 7.2, BRONZE, .14)
        for x in ((-1, 0, 1) if m.detail else (0,)):
            w.panel(s+x*step*.27, 10.35, step*(.21 if m.detail else .7), 2.05, DARK, .07)
    if m.detail:
        for z in (1.6, 3, 4.4, 5.8, 7.2):
            for i in range(bays+1):
                x = min(max(step*i, step*.15), w.length-step*.15)
                w.panel(x, z, step*.29, .07, JOINT, .04)


def rim(w, z, top, depth, out):
    """Long trim box without its buried ends or underside."""
    n = w.length
    front, back = out+depth/2, out-depth/2
    w.panel(n/2, z, n, top-z, TRIM, front)
    w.model.quad(w.pt(0, top, front), w.pt(n, top, front), w.pt(n, top, back), w.pt(0, top, back), TRIM)
    if w.model.detail:
        w.model.quad(w.pt(n, z, back), w.pt(0, z, back), w.pt(0, top, back), w.pt(n, top, back), TRIM)


def coping(m, ring, z, height=.75, skip=()):
    for i, w in enumerate(m.walls(ring)):
        if i in skip:
            continue
        rim(w, z-.35, z+height, .5, -.12)
        if m.detail and w.length > 8:
            n = round(w.length/3)
            for j in range(1, n):
                w.box(w.length*j/n, z-1.3, .62, .5, 1.5+height, TRIM, .02)


def crown(m):
    m.prism(CROWN, 121, 132.6, BRICK, DECK)
    for i, w in enumerate(m.walls(CROWN)):
        c = w.length/2
        w.panel(c, 131.1, w.length, 1.5, TRIM, .08)
        if m.detail:
            n = max(2, round(w.length/.9))
            for j in range(n):
                w.panel(w.length*(j+.5)/n, 130.65, .4, .45, TRIM, .08)
            n = max(1, round(w.length/1.5))
            for j in range(n):
                w.box(w.length*(j+.5)/n, 132.6, .32, .32, 1, TRIM, -.25)
        rim(w, 133.55, 133.85, .42, -.25)
        # Paired belfry openings at the two ends, blind walls along the sides.
        spots = {1: (-1.1, 1.1), 7: (-1.1, 1.1), 5: (-1, 1),
                 3: (-6.6, -4.6, 4.6, 6.6), 9: (-10.4, -8.4, 8.4, 10.4)}.get(i, ())
        for x in spots:
            w.arch(c+x, 123, 1.25, 5.7, DARK, .1, 6 if m.detail else 3)
            if m.detail:
                w.panel(c+x, 126.6, 1.7, .22, TRIM, .15)
        if i == 9:
            w.box(c, 121, 6, .7, 6.4, BRICK, .35, TRIM)
            for x in (-1.7, 0, 1.7):
                w.panel(c+x, 122, 1, 4.6, SPANDREL, .76)
    for p in CROWN:
        m.column(*p, 121, .72, 13.6, TRIM, 6 if m.detail else 3, .6)

    # Pierced parapet around the open plant court, not a solid penthouse.
    m.sides(SCREEN, 132.6, SCREEN, 138.6, BRICK)
    m.sides(COURT[::-1], 132.6, COURT[::-1], 138.6, SPANDREL)
    m.cap(SCREEN, 138.6, TRIM, [COURT])
    for w in m.walls(SCREEN):
        n = max(1, round(w.length/(1.75 if m.detail else 3.5)))
        for j in range(n):
            s = w.length*(j+.5)/n
            if w.length > 3:
                if m.detail:
                    w.arch(s, 133, .85, 2.2, DARK, .06, 4)
                w.panel(s, 136.6, .55 if m.detail else 1.1, 1.1, DARK, .06)
            if m.detail and j:
                w.box(w.length*j/n, 133, .34, .36, 6.1, TRIM, 0)
    for p in SCREEN:
        q = along(p, (4.3, 2), .05)
        m.column(*q, 132.6, .58, 6.7, TRIM, 6 if m.detail else 3, .5)

    # Cooling frame, pale plant roofs and three southern fans.
    m.box(3.8, 8.2, 132.6, 5.2, 7.6, 3.2, metal("555b5e"), .06, bottom=False)
    for y in (4.7, 7, 9.3, 11.6):
        m.box(3.8, y, 136.2, 5.6, .24, .24, MEMBRANE, .06)
    for x in (1.1, 3.8, 6.5):
        m.box(x, 8.2, 136.44, .24, 7.4, .24, MEMBRANE, .06)
    if m.detail:
        for x, y in ((1.1, 4.7), (6.5, 4.7), (1.1, 11.6), (6.5, 11.6)):
            m.box(x, y, 132.6, .24, .24, 3.6, MEMBRANE)
        for i in range(6):
            m.box(3.8, 5.2+i*1.15, 135.82, 4.9, .42, .18, "343b3f", .06, bottom=False)
    m.box(3.9, 2, 132.6, 5.6, 3, 1.5, "8b7768", bottom=False)
    m.box(4, -2.3, 132.6, 6.6, 4.4, 3, "a7a79f", top=MEMBRANE, bottom=False)
    m.box(4.1, -7.3, 132.6, 6, 4.4, 2.2, metal("55645f"), bottom=False)
    for x in (2.3, 4.1, 5.9):
        m.column(x, -8.6, 134.8, .62, .35, metal("a9c3b4"), 10 if m.detail else 5)


def build(m):
    streets = {1: (9, None), 6: (7, None), 8: (12, 6)}
    for i, (a, b) in enumerate(edges(SITE)):
        if i in (0, 7):
            niche(m, a, b, ceramic("3f5b96") if i == 0 else STONE)
        elif i in streets:
            street(m, a, b, *streets[i])
        else:
            m.quad((*a, -3), (*b, -3), (*b, BASE), (*a, BASE), BRICK)
        if i in (0, 1, 6, 7, 8):
            w = m.wall(a, b)
            w.box(w.length/2, 13.05, w.length+.3, .75, .6, STONE, .2)
            if m.detail:
                w.box(w.length/2, 9.55, w.length, .35, .3, STONE, .1)
                n = round(w.length/.8)
                for j in range(n):
                    w.panel(w.length*(j+.5)/n, 12.75, .36, .3, JOINT, .1)

    m.prism(SITE, BASE, 49.4, BRICK, DECK)
    # Narrow street ledges, 1.3 and 1.8 m above the Broad Street terrace.
    m.prism([(-1.7, -32.68), (24.5, -20.7), (23.8, -19.8), (-1.7, -30.6)], 49.4, 50.7, BRICK, TRIM)
    m.prism([(16.4, 31.6), (16, 34.7), (15.2, 34.7), (-5.3, 33.04), (-2.1, 29.4)], 49.4, 51.2, BRICK, TRIM)
    m.prism(SOUTH, 49.4, 60.4, BRICK, DECK)
    m.prism(CORNER, 49.4, 67.7, BRICK, MEMBRANE)
    m.prism(BODY, 49.4, 71.2, BRICK, DECK)
    m.prism(SHOULDER, 71.2, 81.7, BRICK, DECK)
    m.prism(TOWER, 81.7, 113.8, BRICK, DECK)
    m.prism(UPPER, 113.8, 121, BRICK, MEMBRANE)
    for face in FACES:
        # Lot-line windows in the narrow gap above the neighbor are close-up detail.
        if m.detail or face[2] != 2:
            windows(m, *face)

    coping(m, [(-17.67, 16.8), (-18.03, -23.5), (-15.4, -21.1), (-15.1, 14.5)], 49.4, skip=(1, 2, 3))
    coping(m, SOUTH, 60.4, skip=(6, 7, 8))
    coping(m, CORNER, 67.7, skip=(1, 2))
    coping(m, BODY, 71.2, skip=(2, 3, 4))
    coping(m, SHOULDER, 81.7, skip=(1,))
    coping(m, TOWER, 113.8, skip=(1,))
    coping(m, UPPER, 121)
    crown(m)

    # Small terrace units seen in the municipal aerial.
    m.box(-9.6, -11.8, 81.7, 1.9, 1.9, 1.7, metal("535a5c"), bottom=False)
    m.box(-11.4, 22.4, 81.7, 1, 2.2, 1.2, metal("747a7a"), bottom=False)
    m.box(14, 12.2, 121, 1.5, 2.4, 1.3, metal("a9aaa5"), bottom=False)
    if m.detail:
        m.box(-9.9, 22.2, 81.7, .8, 2, 1.1, metal("747a7a"), bottom=False)
        for x, y in ((-3.9, -7), (-3.8, 5.2), (6, -14.2)):
            m.box(x, y, 121, 1.1, 2, 1, MEMBRANE, bottom=False)
