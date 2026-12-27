"""25 Water Street, the painted brick 4 New York Plaza under its 2025 residential crown."""
from math import hypot

from art import (brick, curtain, glass, leaf, metal, pavers,
                 rectangle, room_window, warm, water)

PLACE = dict(name="25 Water Street", at=[-74.01071705, 40.70272573], angle=12.6,
             group="tower", detail=88, replace=[[0, 0, 9, 9]],
             view=[0, 4, 60, 17.7, 56, 130], anchor=[0, 9, 121])

BRICK = brick("dbdad5")
SPANDREL = "a3a6a7"
PANEL = metal("d5d8d9")
DARK = metal("333b41")
FRAME = metal("26323a")
PANE = "45687c"
DECK = pavers("bdb8ae")
ROOF = "a9aaa6"

# Survey footprint, with vertices closer than 0.8 m to a straight wall merged.
SITE = [(-41.64, -22.54), (-23.6, -23.12), (38.76, -23.1), (41.81, -22.78), (40.74, -12.08),
        (38.58, -12.5), (38.58, -9.15), (41.8, -9.15), (41.79, 22.5),
        (-41.89, 22.46), (-41.87, -9.3), (-37.82, -9.3), (-37.82, -12.0), (-40.64, -12.14)]
EAST, NORTH, WEST = 7, 8, 9
FLOOR = 3.8          # floors 2 to 22 fill 6.2 to 86 m
SECOND = 6.2
SLITS = 59.4         # floor 16, where the narrow original windows survive
BAND = 82.2          # floor 22
MAIN = 86.0          # surveyed main roof
TERRACE = 90.2
SOFFIT = 95.4
CROWN = 119.2
TOP = 121.0
MODULE = 1.524
WELLS = [(-15.75, -8.5, 13.5, 10), (22, -8.5, 14, 10)]
CROWN_PLAN = [(-21, -3), (-8.5, -3), (-8.5, -13.6), (14.5, -13.6), (14.5, -3), (24.5, -3),
              (26.2, 4), (25.6, 13.5), (22, 21.2), (-19, 21.2), (-24.2, 16.5),
              (-25.5, 9), (-24.2, 2)]


def level(n):
    return SECOND + (n-2)*FLOOR


def room(w, s, z):
    return room_window(PANE, *w.pt(s, z))


def pane(w, s, z, width, h, out):
    """All panes close up. Far away the dark ones merge into the strip behind."""
    paint = room(w, s, z)
    if w.model.detail or paint.kind == 67:
        w.panel(s, z, width, h, paint, out)


def pier(w, s, z, width, h, tint, back=-.36):
    """Front and both returns of a pier standing proud of the window plane."""
    a, b, p, q = s-width/2, s+width/2, w.pt, w.model.quad
    q(p(a, z), p(b, z), p(b, z+h), p(a, z+h), tint)
    q(p(a, z, back), p(a, z), p(a, z+h), p(a, z+h, back), tint)
    q(p(b, z), p(b, z, back), p(b, z+h, back), p(b, z+h), tint)


def original(m, w, groups, top, split=None):
    """Banded apartment windows below, the 1969 slits above, and brick corners."""
    count = sum(groups)
    start = (w.length-count*MODULE)/2
    end, mid = w.length-start, w.length/2
    joints = [start]
    for g in groups:
        joints.append(joints[-1]+g*MODULE)
    high = split or [(start, end, top)]

    if m.detail:
        w.panel(mid, SECOND, w.length, top-SECOND, SPANDREL, -.36)
        for s, near in ((start/2, start), (w.length-start/2, end)):
            edge_top = max([t for a, b, t in high if abs(a-near) < .1 or abs(b-near) < .1])
            pier(w, s, SECOND, start, edge_top-SECOND, BRICK)
        for s in joints[1:-1]:
            pier(w, s, SECOND, .72, SLITS-SECOND, BRICK)
        for n in range(2, 17):
            z = level(n)
            low, h = (z, .95) if n == 2 else (z-.68, 1.36)
            w.panel(mid, low, end-start, h, BRICK, -.05)
            m.quad(w.pt(start, low+h, -.05), w.pt(end, low+h, -.05),
                   w.pt(end, low+h, -.36), w.pt(start, low+h, -.36), BRICK)
            if n < 16:
                w.panel(mid, z+1.12, end-start, .08, FRAME, -.24)
        # Lines run behind the brick, so one strip serves every storey.
        for a, b in zip(joints, joints[1:]):
            for t in (.27, .5, .73):
                w.panel(a+(b-a)*t, SECOND, .1, SLITS-SECOND, FRAME, -.23)
    else:
        w.panel(mid, SECOND, w.length, top-SECOND, BRICK, 0)
        for n in range(2, 16):
            w.panel(mid, level(n)+.7, end-start, 2.4, glass(PANE), .08)
        for s in joints[1:-1]:
            w.panel(s, SECOND, .72, SLITS-SECOND, BRICK, .2)

    back = -.3 if m.detail else .14
    for n in range(2, 16):
        for a, b in zip(joints, joints[1:]):
            for u, v in ((0, .27), (.27, .73), (.73, 1)):
                s, width = a+(b-a)*(u+v)/2, (b-a)*(v-u)-.12
                pane(w, s, level(n)+.68, width, 2.44, back)

    for a, b, roof in high:
        n = round((b-a)/MODULE)
        if m.detail:
            w.panel((a+b)/2, roof-.95, b-a, .95, BRICK, 0)
            for i in range(n+1):
                pier(w, a+i*MODULE, SLITS, .74, roof-.95-SLITS, BRICK)
        for i in range(n):
            s = a+(i+.5)*MODULE
            if not m.detail:
                w.panel(s, SLITS+.7, .78, roof-1.65-SLITS, SPANDREL, .08)
            for k in range(16, 16+round((roof-SLITS)/FLOOR)):
                z = level(k)+.75
                pane(w, s, z, .78, 2.1, back)
    for s in (1.85, w.length-1.85):
        for k in range(2, 22 if top < MAIN else 23):
            if m.detail or room(w, s, level(k)+.9).kind == 67:
                w.panel(s, level(k)+.9, .95, 1.95, room(w, s, level(k)+.9), .1)


def grid(m, w, z, floors, height, *, pitch=2.95, first=0, sill=.42):
    """White slab edges with light and dark piers trading places on each floor."""
    n = max(1, round(w.length/pitch))
    step = w.length/n
    mid = w.length/2
    for f in range(floors):
        base = z+f*height
        if not m.detail:
            w.panel(mid, base+sill, w.length-.2, height-.84, glass(PANE), .06)
        for i in range(n):
            pane(w, (i+.5)*step, base+sill, step-.62, height-.84, .07 if m.detail else .14)
            if i and (i+f+first) % 2:
                w.panel(i*step, base+sill, .62, height-.84, PANEL, .13 if m.detail else .18)
        if m.detail:
            w.panel(mid, base+height-.42, w.length+.24, .84, PANEL, .14)
            w.panel(mid, base+sill+.72, w.length-.2, .08, FRAME, .1)
    if m.detail:
        w.panel(mid, z, w.length+.24, .42, PANEL, .14)
        for i in range(n):
            w.panel((i+.5)*step+.35, z+.42, .08, floors*height-.84, FRAME, .1)


def inset(ring, d):
    """Parallel offset towards the inside of a counterclockwise outline."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        l1, l2 = hypot(x-a, y-b), hypot(c-x, e-y)
        n1, n2 = (-(y-b)/l1, (x-a)/l1), (-(e-y)/l2, (c-x)/l2)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+(n1[0]+n2[0])*k, y+(n1[1]+n2[1])*k))
    return out


def rim(m, ring, floor, top, tint, deck, holes=(), width=.45):
    """A parapet with a real inner face above the roof it encloses."""
    inner = inset(ring, width)
    m.cap(ring, top, tint, [inner])
    back = inner[::-1]
    m.sides(back, floor, back, top, tint)
    m.cap(inner, floor, deck, holes)


def street(m):
    """Ground floor. The restored storefronts are an estimate."""
    m.prism(SITE, -1.5, SECOND, "bdbcb7", cap=False)
    walls = m.walls(SITE)
    for index, bay in ((NORTH, 7.62), (WEST, 6.1), (EAST, 6.1)):
        w = walls[index]
        n = round((w.length-6)/bay)
        step = (w.length-6)/n
        for i in range(n):
            s = 3+(i+.5)*step
            lobby = index == NORTH and i in (4, 5)
            w.panel(s, .35, step-1.1, 4.5, warm("8b8474") if lobby else glass("40545d"), .1)
            if not lobby and i % 3 == 1:
                w.panel(s-step*.16, .35, step*.34, 4.5, warm("7b7b70"), .15)
            if m.detail:
                for t in (-.25, 0, .25):
                    w.panel(s+t*step, .35, .1, 4.5, FRAME, .2)
                w.panel(s, 3.6, step-1.1, .12, FRAME, .2)
        if index == NORTH:
            w.box(w.length/2, 5.05, 17, 2.6, .5, PANEL, 1.3)
            if m.detail:
                for t in (-5, 0, 5):
                    m.light(*w.pt(w.length/2+t, 4.9, 1.5), 6, "ffdcae", True)
        w.panel(w.length/2, SECOND-.45, w.length, .45, BRICK, .12)


def shell(m):
    holes = [rectangle(*a)[::-1] for a in WELLS]
    walls = m.walls(SITE)
    for i, w in enumerate(walls):
        if i not in (EAST, NORTH, WEST):
            w.panel(w.length/2, SECOND, w.length, MAIN-SECOND, BRICK, 0)
    start = (walls[NORTH].length-50*MODULE)/2
    turn = start+42*MODULE
    # Brick climbs one storey higher over the last eight slits beside Broad Street.
    original(m, walls[NORTH], [5]*10, BAND,
             [(start, turn, BAND), (turn, walls[NORTH].length-start, MAIN)])
    original(m, walls[WEST], [2, 4, 4, 4, 2], MAIN)
    original(m, walls[EAST], [2, 4, 4, 4, 2], BAND)
    if m.detail:
        w = walls[NORTH]
        w.panel((turn+w.length-start)/2, BAND, w.length-start-turn, FLOOR, SPANDREL, -.36)
    m.cap(SITE, MAIN, "c8c8c3", holes)

    # The two replacement storeys share the north and east faces.
    corner = 41.79-turn
    lower = m.wall((41.79, 22.5), (corner, 22.48))
    side = m.wall((41.8, -9.15), (41.79, 22.5))
    for w in (lower, side):
        w.panel(w.length/2, BAND, w.length, FLOOR, DARK if m.detail else PANEL, 0)
    end = m.wall((corner, 22.47), (corner, 21.9))
    end.panel(end.length/2, BAND, end.length, FLOOR, PANEL, 0)
    grid(m, lower, BAND, 1, FLOOR, pitch=3.5)
    grid(m, side, BAND, 1, FLOOR, pitch=3.5)
    upper = [(-29.8, -23.1), (36.3, -23.1), (36.3, -12.5), (38.58, -12.5), (38.58, -9.15),
             (41.8, -9.15), (41.79, 22.5), (-38.6, 22.46), (-38.6, -12.3), (-29.8, -12.3)]
    m.prism(upper, MAIN, TERRACE+.9, DARK if m.detail else PANEL, cap=False)
    if m.detail:
        for w in m.walls(upper):
            w.panel(w.length/2, MAIN+3.7, w.length+.2, TERRACE+.9-MAIN-3.7, PANEL, .14)
    for i in (5, 6, 7):
        grid(m, m.walls(upper)[i], MAIN, 1, FLOOR, pitch=3.5, first=1)
    rim(m, upper, TERRACE, TERRACE+.9, PANEL, DECK, holes)

    # Two light courts cut through the old deep floors.
    for ring in holes:
        m.sides(ring, 10, ring, TERRACE+.55, "c9cac6")
        m.cap(ring[::-1], 10, "77807f")
        for w in m.walls(ring):
            n = round(w.length/3.3)
            for k in range(15, 24):
                z = level(k)+.8 if k < 23 else MAIN+.8
                if not m.detail:
                    w.panel(w.length/2, z, w.length-.8, 2.1, glass(PANE), .06)
                for j in range(n):
                    pane(w, (j+.5)*w.length/n, z, 2.1, 2.1, .1)

    # Broad Street service wings rise beyond the terrace.
    for ring, base, top, paint in (
            ([(-41.64, -22.54), (-29.8, -22.92), (-29.8, -12.2), (-40.64, -12.14)],
             MAIN, 94.2, metal("b9bcbd")),
            ([(36.3, -23.1), (38.76, -23.1), (41.81, -22.78), (40.74, -12.5), (36.3, -12.5)],
             MAIN, 92.3, BRICK)):
        m.prism(ring, base, top, paint, ROOF)
    # Three punched columns and the wide windows in the narrow recess.
    w = m.wall((-40.64, -12.14), (-41.64, -22.54))
    for k in range(2, 25):
        for s, width in ((1.9, 1.75), (5.0, 1.15), (8.2, 1.15)):
            z = level(k)+.85
            paint = room(w, s, z)
            if m.detail or paint.kind == 67:
                w.panel(s, z, width, 1.9, paint, .1)
    if not m.detail:
        for s, width in ((1.9, 1.75), (5.0, 1.15), (8.2, 1.15)):
            w.panel(s, SECOND+.8, width, 85, SPANDREL, .06)
    for index in (6, 11):
        w = walls[index]
        w.panel(w.length/2, SECOND, w.length, MAIN-SECOND, SPANDREL, .06)
        for k in range(2, 23):
            pane(w, w.length/2, level(k)+.8, w.length-.5, 2.2, .12)


def crown(m):
    bar = [CROWN_PLAN[i] for i in (0, 1, 4, 5, 6, 7, 8, 9, 10, 11, 12)]
    m.cap(bar[::-1], SOFFIT, "aeb2b3")
    wing = [(-8.5, -3), (-8.5, -13.6), (14.5, -13.6), (14.5, -3)]
    for a, b in zip(wing, wing[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, TERRACE, w.length, SOFFIT-TERRACE, DARK, 0)
        n = round(w.length/2.95)
        for i in range(n):
            pane(w, (i+.5)*w.length/n, TERRACE+.6, w.length/n-.5, 3.9, .07)
    # Set back amenity floor behind an open row of columns.
    lounge = [(-15, -3), (18.5, -3), (18.5, 14.5), (-15, 14.5)]
    m.prism(lounge, TERRACE, SOFFIT, curtain("5d7378"), cap=False)
    for x in (-18, -10, -2, 6, 14, 21):
        m.box(x, 19.9, TERRACE, .75, .75, SOFFIT-TERRACE, SPANDREL, top=False, bottom=False)
    for x, y in ((-23, 9), (-22, 1), (24, 11), (24, 3), (22.5, -2)):
        m.box(x, y, TERRACE, .75, .75, SOFFIT-TERRACE, SPANDREL, top=False, bottom=False)
    if m.detail:
        for a, b in (((-19.5, 13), (-23, 17)), ((-19, 5), (-23.5, 9)), ((20.5, 7), (24.5, 11))):
            m.beam((*a, TERRACE), (*b, SOFFIT), .36, SPANDREL, 4)

    m.sides(CROWN_PLAN, SOFFIT, CROWN_PLAN, TOP, DARK if m.detail else PANEL)
    for j, w in enumerate(m.walls(CROWN_PLAN)):
        grid(m, w, SOFFIT, 7, 3.4, first=j)
        if m.detail:
            w.panel(w.length/2, CROWN-.42, w.length+.24, TOP-CROWN+.42, PANEL, .14)
    rim(m, CROWN_PLAN, CROWN, TOP, PANEL, ROOF, width=.5)


def roof(m):
    screen = metal("c4c8c8")
    m.box(-11, 11.5, CROWN, 17, 13, 5.4, screen, top="999e9d", bottom=False)
    m.box(-.5, 0, CROWN, 10, 9, 8.8, screen, top="a5a9a8", bottom=False)
    m.box(-5.2, -9.6, CROWN, 5.2, 6.2, 5.6, glass("7fa0b1"), top="b8bdbd", bottom=False)
    m.box(6, -8.6, CROWN, 13, 6.4, 3.6, metal("aab0b1"), top="7d8587", bottom=False)
    for x in (1.8, 6, 10.2):
        m.column(x, -8.6, CROWN+3.6, 1.75, .3, "535f65", 12 if m.detail else 6)
    # Timber tanks behind the long north parapet.
    for x in (3.5, 10.5, 17.5):
        n = 14 if m.detail else 7
        m.column(x, 15.6, CROWN+.7, 2.1, 3.2, "a18a74", n, cap=False)
        m.column(x, 15.6, CROWN+3.9, 2.2, .75, "8d8983", n, upper=.12)
    # The exposed white frame beside the tanks.
    white = metal("e0e3e2")
    path = [(1, 20.4), (8, 20.4), (15, 20.4), (21.4, 20.4), (24.7, 13.3)]
    m.rail([(*p, TOP+2.3) for p in path], .16, white, 4)
    for x, y in path:
        m.beam((x, y, CROWN), (x, y, TOP+2.3), .13, white, 4)
        if m.detail:
            m.beam((x, y-2.2, CROWN), (x, y, TOP+2.2), .1, white, 4)


def terrace(m):
    z = TERRACE
    # The outdoor pool runs along the west terrace.
    m.box(-32.6, 5.5, z, 6.2, 18.4, .45, "dedbd2", bottom=False)
    m.quad(*[(*p, z+.52) for p in rectangle(-32.6, 5.5, 4.8, 17)], water("55b5c8"))
    beds = [(-32.5, 19.9, 9, 1.4), (33.5, 20.3, 13, 1.5), (39.8, 8, 1.4, 18)]
    for x, y, w, d in beds:
        m.box(x, y, z, w, d, .75, "a7a197", top="66864f", bottom=False)
    for x, y, h in ((-35.5, 19.9, 3.2), (-29.5, 19.9, 2.9), (29, 20.3, 3.3), (33.5, 20.3, 3),
                    (38, 20.3, 3.4), (39.8, 13, 3.1), (39.8, 7, 3.4), (39.8, 1, 3)):
        n = 7 if m.detail else 4
        m.lathe(x, y, [(.5, z+.7), (h*.42, z+.7+h*.4), (h*.3, z+.7+h*.8), (0, z+.7+h)],
                leaf("5f8f50"), n)
    if m.detail:
        for i in range(6):
            y = -1.5+i*2.9
            m.box(-37, y, z+.25, 1.9, .7, .18, "d98246")
            if i % 2 == 0:
                m.column(-37.2, y+1.4, z, .05, 2.3, "e5e0d6", 5, cap=False)
                m.column(-37.2, y+1.4, z+2.1, 1.35, .55, "e3b79a", 8, upper=.06, cap=False)
        for x, y in ((31, 14), (34.5, 9), (31, 4)):
            m.box(x, y, z, 2.6, .9, .5, "8e8172", bottom=False)


def build(m):
    street(m)
    shell(m)
    crown(m)
    roof(m)
    terrace(m)
