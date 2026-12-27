"""The Lara: a glass slab with projecting centre bays, corner balconies and a masonry crown.

Local -Y faces Nassau Street and +X runs northeast along it. Survey stations
are metres from the south corner of the lot (U along Nassau, V into the block).
"""
from art import brick, glass, metal, rectangle, room_window, warm

PLACE = dict(name="The Lara", at=[-74.00731489, 40.71087932], angle=44.823,
             group="tower", detail=84, view=[0, 0, 70, 18.45, 50, -14],
             anchor=[2, 0, 119.3],
             replace=[[(-11.1, -13), (11.1, -13), (11.5, 17.3), (-24.6, 18.7),
                       (-24.1, 8.7), (-10.6, 8.4)]])


def at(u, v): return (u-11.4, v-13.3)


# The city footprint, counterclockwise from the south corner on Nassau Street.
SITE = [at(*p) for p in ((0, 0), (22.8, 0), (23.2, 30.9), (-13.6, 32.4),
                         (-13, 21.7), (-2.5, 21.4), (.6, 21.4), (.5, 18.2))]
W, E = .6, 22.4                       # party walls
S, N = 2.25, 24.2                     # projecting centre bays
SR, NR = 3.6, 22.9                    # recessed corners
A, B = 3.9, 19.1                      # limits of the centre bays
PLAN = [at(*p) for p in ((W, SR), (A, SR), (A, S), (B, S), (B, SR), (E, SR),
                         (E, NR), (B, NR), (B, N), (A, N), (A, NR), (W, NR))]
FRONT, REAR, ROOF = 21.7, 17.2, 99.3
# Slab levels follow the repeated facade returns in the survey points.
LEVELS = [21.7, 25.4, 28.3, 31.2, 34.2, 37.1, 40.1, 43.1, 46.5, 49.4, 52.4, 55.4,
          58.4, 61.4, 64.5, 67.6, 70.7, 73.8, 76.8, 79.7, 82.7, 85.7, 88.7, 91.6,
          95.3, ROOF]
BALCONIES = 17

GLASS = "7c929b"
TINTS = ("7c929b", "758b95", "859aa2")
SILVER = metal("c9cecc")
MULLION = metal("aab4b6")
GRILLE = "66737a"
GREY = brick("777a7d")
TAN = brick("b8ad9c")
DECK = "d9d8d0"
STONE = "c9c5bb"


def pane(m, wall, s, z, w, h, seed, out=.06):
    """Keep the same lit rooms at both scales. Dark tints appear close up."""
    x, y = wall.xy(s)
    paint = room_window(TINTS[seed % 3], x, y, z)
    if paint.kind == 67 or m.detail and seed % 3:
        wall.panel(s, z, w, h, paint, out)


def curtain_wall(m, wall, n, start=0):
    step = wall.length/n
    for f, (z, top) in enumerate(zip(LEVELS, LEVELS[1:])):
        wall.panel(wall.length/2, z-.2, wall.length, .62, SILVER, .1)
        for j in range(n):
            pane(m, wall, step*(j+.5), z+.42, step-.12, top-z-.62, start+f*5+j*7)
            # Through-wall units sit under alternating windows.
            if m.detail and (j+f//2) % 3 == 1:
                wall.panel(step*(j+.5), z-.08, step*.62, .36, GRILLE, .13)
    for j in range(n+1):
        if m.detail or j in (0, n):
            s = min(max(step*j, .08), wall.length-.08)
            wall.panel(s, FRONT, .15, ROOF-FRONT, MULLION, .15)


def side_wall(m, wall, openings, low=0):
    """Masonry side with ranked openings between floor bands."""
    length = wall.length
    wall.panel(length/2, FRONT if low == 0 else LEVELS[low], length,
               ROOF-(FRONT if low == 0 else LEVELS[low]), TAN, .04)
    for f in range(low, len(LEVELS)-1):
        z, top = LEVELS[f], LEVELS[f+1]
        for k, (s, w) in enumerate(openings):
            x, y = wall.xy(s)
            wall.panel(s, z+.75, w, top-z-1.05,
                       room_window(TINTS[(f+k) % 3], x, y, z), .08)
            if m.detail:
                wall.panel(s, z+.6, w+.12, .15, STONE, .13)
                if w > 2:
                    wall.panel(s, z+.75, .1, top-z-1.05, MULLION, .12)


def tower(m):
    m.prism(PLAN, REAR, ROOF, glass(GLASS), cap=DECK)
    walls = m.walls(PLAN)
    for i, n in ((0, 2), (2, 9), (4, 2), (6, 2), (8, 9), (10, 2)):
        curtain_wall(m, walls[i], n, i*11)
    for i in (1, 3, 7, 9):
        w = walls[i]
        w.panel(w.length/2, FRONT, w.length, ROOF-FRONT, SILVER, .02)
    side_wall(m, walls[5], ((5.2, 1.5), (9.65, 1.5), (14.1, 1.5)))
    side_wall(m, walls[11], ((2, 2.7), (5.8, 2.7), (9.65, 1.5), (13.5, 2.7), (17.3, 2.7)))
    # The double-height club opens to the rear terrace.
    club = m.wall(at(B, N), at(A, N))
    for j in range(5):
        club.panel(1.52+j*3.04, REAR+.35, 2.8, 3.6,
                   warm("8e9a98") if j in (1, 3) else glass("526b77"), .08)


def corner(u, inner, front):
    """A balcony plate whose outer edge rakes away from the centre bay."""
    if front:
        ring = [(inner, SR), (inner, S+.05), (u, S-.65), (u, SR)]
    else:
        ring = [(inner, NR), (inner, N-.05), (u, N+.75), (u, NR)]
    ring = [at(*p) for p in ring]
    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1]))
    return ring if area > 0 else ring[::-1]


def balconies(m):
    rail = glass("a6bcc2")
    for front in (True, False):
        for u, inner in ((W, A), (E, B)):
            ring = corner(u, inner, front)
            for z in LEVELS[BALCONIES:-1]:
                m.prism(ring, z-.3, z, "d3d5d0", bottom=True)
                a, b = at(inner, S+.05 if front else N-.05), at(u, S-.65 if front else N+.75)
                c = at(u, SR if front else NR)
                pairs = [(a, b), (b, c)]
                if front == (u == W):
                    pairs = [(b, a), (c, b)]
                for p, q in pairs:
                    w = m.wall(p, q)
                    w.panel(w.length/2, z, w.length, 1.05, rail, 0)
                    if m.detail:
                        # The inside face closes the thin guard from above.
                        r = m.wall(q, p)
                        r.panel(r.length/2, z, r.length, 1.05, rail, .03)
                        w.box(w.length/2, z+1.05, w.length, .08, .07, SILVER)
    # The roof plate carries the same raked corners.
    lid = [at(*p) for p in ((W, S-.65), (A, S-.05), (B, S-.05), (E, S-.65),
                            (E, N+.75), (B, N+.05), (A, N+.05), (W, N+.75))]
    m.prism(lid, ROOF-.42, ROOF+.06, SILVER, cap=DECK, bottom=True)
    for w in m.walls(lid):
        w.box(w.length/2, ROOF+.06, w.length, .16, .5, SILVER, -.1)
        if m.detail:
            w.panel(w.length/2, ROOF+.56, w.length, .6, rail, -.1)


def base(m):
    m.prism(SITE, -.6, REAR, GREY, cap="aaa89f")
    # Five storeys on Nassau, four behind the tower.
    front = [at(*p) for p in ((0, 0), (22.8, 0), (22.86, 5), (.14, 5))]
    m.prism(front, REAR, FRONT, GREY, cap="aaa89f")
    w = m.wall(*SITE[:2])
    bays = ((3.95, 5), (11.4, 7.7), (18.85, 5))
    floors = (5.3, 9.4, 13.5, 17.6, FRONT)
    for k, (s, width) in enumerate(bays):
        w.panel(s, .1, width, 4.6, warm("8a7c68") if k != 1 else glass("5c6c70"), .06)
        for f, (z, top) in enumerate(zip(floors, floors[1:])):
            w.panel(s, z-.6, width, .85, SILVER, .1)
            n = 4 if width > 6 else 2
            for j in range(n):
                step = width/n
                q = s-width/2+step*(j+.5)
                x, y = w.xy(q)
                w.panel(q, z+.25, step-.12, top-z-.85,
                        room_window(TINTS[(f+j) % 3], x, y, z), .07)
                if m.detail:
                    w.panel(q, z+2.35, step-.12, .1, MULLION, .11)
        if m.detail:
            n = 6 if width > 6 else 4
            for j in range(1, n):
                w.panel(s-width/2+j*width/n, .1, .09, 4.6, MULLION, .11)
            w.panel(s, 3.45, width, .12, MULLION, .13)
            w.panel(s, .1, width, .35, "5a5d5f", .12)
    for s in (.72, 7, 15.85, 22.08):
        w.box(s, -.5, 1.4 if s in (.72, 22.08) else 1.1, .34, FRONT+.5, GREY, .1, top=STONE)
    for z in (REAR+.15, FRONT):
        w.panel(w.length/2, z-.2, w.length, .2, SILVER, .3)
    # Residential entry canopy, with a plain fascia and no lettering.
    w.box(18.85, 4.25, 6.4, 1.9, .62, metal("aaa497"), 1.05)
    if m.detail:
        w.panel(18.85, .1, 1.9, 2.7, glass("394347"), .15)
        for s in (16, 21.7):
            w.box(s, 2, .22, .14, 1.15, warm("ffe0ad"), .34)
        m.light(*w.pt(18.85, 3.9, 1.2), 4, "ffd29a")
        m.light(*w.pt(4, 3.4, .8), 3.4, "ffd29a")
    # Low parapets around the two terraces.
    loop = m.walls(SITE)
    for i in (2, 3, 4, 5):
        p = loop[i]
        p.box(p.length/2, REAR, p.length, .3, 1.5, GREY, -.15, top=STONE)
    side = m.wall(at(22.96, 24.2), SITE[2])
    side.box(side.length/2, REAR, side.length, .3, 1.5, GREY, -.15, top=STONE)
    w.box(11.4, FRONT, 22.8, .3, 1.02, GREY, -.15, top=STONE)
    # Alley elevation of the lower building.
    for i, n in ((2, 9), (3, 2)):
        p = loop[i]
        for f in range(4):
            for j in range(n):
                s = p.length*(j+.5)/n
                x, y = p.xy(s)
                z = .8+f*4.2
                p.panel(s, z, 2.3, 2.35, room_window("617883", x, y, z), .06)
                if m.detail:
                    p.panel(s, z-.16, 2.5, .16, STONE, .11)
                    p.panel(s, z, .1, 2.35, MULLION, .1)
    # Planting beds and benches on the residents' terrace.
    for u, v, d, width in ((-5.5, 30.9, 1, 13), (12, 30.1, .9, 15), (-12.2, 26.5, 7, 1)):
        x, y = at(u, v)
        m.box(x, y, REAR, width, d, .7, STONE, top="607950", bottom=False)
    if m.detail:
        for u in (-8, -3, 2, 8, 14):
            m.box(*at(u, 27.6), REAR, 2, .7, .45, "8a7762", bottom=False)


def shell(m, u0, u1, v0, v1, z, floor, top, thick=.4):
    """Open masonry enclosure: outer faces, a coping and a sunken floor."""
    outer = [at(*p) for p in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
    t = thick
    inner = [at(*p) for p in ((u0+t, v0+t), (u1-t, v0+t), (u1-t, v1-t), (u0+t, v1-t))]
    m.sides(outer, z, outer, top, TAN)
    m.cap(outer, top, "c2b9a9", holes=[inner])
    m.sides(inner[::-1], floor, inner[::-1], top, "8b8479")
    m.cap(inner, floor, "5e6263")
    return outer, inner


def crown(m):
    v0, v1 = 9.6, 17.2
    west, _ = shell(m, W, 9.2, v0, v1, ROOF, 106.2, 112.2)
    shell(m, 9.2, 17.7, v0, v1, ROOF, 106.4, 116.3)
    east, _ = shell(m, 17.7, E, v0, v1, ROOF, 108, 112.2)
    # Louvred openings on the long sides.
    for a, b in (((W, v0), (E, v0)), ((E, v1), (W, v1))):
        w = m.wall(at(*a), at(*b))
        for s in (4.3, 10.9, 17.5):
            w.panel(s, 107.6, 4.2, 3.2, GRILLE, .06)
            if m.detail:
                for j in range(7):
                    w.panel(s, 107.8+j*.44, 4.2, .1, MULLION, .1)
        for s, width in ((4.3, 1), (17.5, 1)):
            w.panel(s, ROOF+.06, width, 2.2, "555f63", .07)
    # Round house tank, with a shallow conical lid and steel corner braces.
    x, y = at(13.45, 13.35)
    n = 24 if m.detail else 12
    m.column(x, y, 106.4, 2.7, 10.7, brick("b08e6d"), n, cap=False)
    m.column(x, y, 117.1, 2.85, 2.05, "d2ae83", n, upper=.18)
    m.column(x, y, 119.15, .16, .16, "8f7a61", 6)
    steel = metal("bdbbb2")
    for u, v, p, q in ((9.5, 12, 11.4, 9.9), (17.4, 12, 15.5, 9.9),
                       (9.5, 14.8, 11.4, 16.9), (17.4, 14.8, 15.5, 16.9)):
        m.beam((*at(u, v), 116.1), (*at(p, q), 116.1), .13, steel, 4)
    # Cooling tower at its surveyed position, 1.4 m clear of the west wall.
    x, y = at(3.3, 13.15)
    m.box(x, y, 106.2, 2.6, 4, 4.9, "a9b3b4", bottom=False)
    m.column(x, y+.7, 111.1, 1.15, .7, "c5cccb", 16 if m.detail else 8, cap="39444a")
    if m.detail:
        for k in range(4):
            m.box(x, y+.7, 111.81, 2.1, .16, .05, "a9b3b4", k*.7854)
        m.column(x, y+.7, 111.87, .2, .1, "d5d9d8", 8)
        for u, v, w, d, h in ((6.9, 11.6, 1.2, 1.4, 1.9), (7, 14.9, 1.5, 1.1, 1.2)):
            m.box(*at(u, v), 106.2, w, d, h, "99a2a3", bottom=False)
        for v in (11.2, 15.4):
            m.beam((*at(5, v), 109.5), (*at(8.6, v), 109.5), .16, steel, 5)
    m.box(*at(20, 13.4), 108, 2.4, 3.6, 1.9, "747d80", bottom=False)
    # Residents' roof deck along Nassau Street.
    for u, v, w, d in ((3.4, 8.6, 4.6, .8), (19.2, 8.6, 4.6, .8), (21.3, 6.2, .8, 3.4)):
        m.box(*at(u, v), ROOF+.06, w, d, .65, STONE, top="66804f", bottom=False)
    if m.detail:
        for u in (6.5, 10.2, 13.9):
            m.box(*at(u, 5.6), ROOF+.06, 1.7, .8, .42, "8a7762", bottom=False)
            m.box(*at(u, 7.1), ROOF+.06, 1.7, .8, .42, "8a7762", bottom=False)


def build(m):
    base(m)
    tower(m)
    balconies(m)
    crown(m)
