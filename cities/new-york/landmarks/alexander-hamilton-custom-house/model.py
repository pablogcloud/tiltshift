"""A granite trapezoid around a glazed rotunda, below a slate and copper mansard."""
from math import cos, pi, sin, atan2
from art import ashlar, edges, glass, metal, pavers, rectangle, room_window, standing_seam, warm
from details import flag, hip

PLACE = dict(name="Alexander Hamilton U.S. Custom House", at=[-74.0137445, 40.7040551], angle=-.86,
             group="landmark", order=88, detail=62, view=[0, 0, 15, 18.3, 43, 110],
             anchor=[0, 0, 40], replace=[[0, 0, 56, 70]])

STONE = ashlar("ddd5c6")
SHAFT = "ddd5c6"
TRIM = "e7dfcf"
SHADE = "b9b0a0"
LEDGE = "c9c1b1"
COPPER = "94b9a4"
SEAM = standing_seam("90ad9f")
SLATE = "a5655a"
ROOF = "bcb8ae"
PLANT = metal("a9aca7")
PANE = "46576a"
FRAME = "a5735f"

# Cornice edge from the city footprint and lidar, counterclockwise.
EAST = [(17.2, -43.13), (43.1, -43.4), (41.1, -28.3), (39.8, -28.3), (31.9, 30), (33.1, 30),
        (31.1, 44.6), (29.5, 44.6), (29.5, 45.35)]
WEST = [(-29.5, 45.35), (-29.5, 44.6), (-31.1, 44.6), (-33.1, 30), (-31.9, 30), (-39.8, -28.3),
        (-41.1, -28.3), (-43.1, -42.5), (-17.2, -42.75)]
COURT = [(-17.2, -25), (-12.2, 20), (12.2, 20), (17.2, -25)]
PLAN = EAST+WEST+COURT
SOUTH, PAVILION, FLANK, NORTH = (0, 16), (1, 5, 11, 15), (3, 13), 8


def inset(south, pavilion, flank, north, court, jog=0., pier=None, sjog=None):
    """Move each kind of facade inward by its own distance and rejoin the corners."""
    pier = pavilion if pier is None else pier
    sjog = jog if sjog is None else sjog
    d = [south, pavilion, sjog, flank, jog, pavilion, pier, 0, north, 0, pier, pavilion, jog,
         flank, sjog, pavilion, south, court, court, court, court, court]
    lines = []
    for ((x, y), (u, v)), k in zip(edges(PLAN), d):
        n = ((u-x)**2+(v-y)**2)**.5
        a, b = (v-y)/n, -(u-x)/n             # outward normal
        lines.append((a, b, a*x+b*y-k))
    ring = []
    for i, (a, b, c) in enumerate(lines):
        p, q, r = lines[i-1]
        det = p*b-q*a
        ring.append(((r*b-q*c)/det, (p*c-r*a)/det))
    return ring


BASE = inset(.85, .85, .85, .85, .35, .85)
BAND = inset(.65, .65, .65, .65, .3, .65)
WALL = inset(2.5, 1.3, 2.5, 2.6, .5, 1.1)
FRIEZE = inset(1.1, 1.1, 1.1, 1.1, .35, 1.0)
BLOCK = inset(1.5, 1.3, 1.7, 1.7, .4, 1.2)
ATTIC = inset(2.3, 1.75, 2.6, 3.05, .5, 1.6)
CROWN = inset(1.8, 1.25, 2.1, 2.55, .2, 1.1)
RAIL = inset(2.2, 1.65, 2.45, 2.95, .4, 1.5)
GUTTER = inset(2.75, 2.2, 3.05, 3.7, .85, 2.05)
EAVE = inset(2.9, 2.75, 4.0, 5.2, .95, 2.4, sjog=2.75)
BREAK = inset(4.0, 4.2, 5.6, 6.8, 1.25, 3.4, sjog=4.2)
DECK = inset(4.3, 4.5, 5.9, 7.2, 1.45, 3.6, sjog=4.5)
RIM = inset(4.8, 5., 6.4, 7.7, 1.9, 4.1, sjog=5.)


def notch(ring, half, back):
    """Cut the entrance passage out of the middle of the north front."""
    face = ring[NORTH][1]
    return ring[:NORTH+1]+[(half, face), (half, back), (-half, back), (-half, face)]+ring[NORTH+1:]


def frame(m, outer, inner, z, top, tint, low=None, cap=None):
    """A parapet with an outside, a flat top and an inside face."""
    m.sides(outer, z, outer, top, tint)
    m.cap(outer, top, cap or tint, [inner])
    m.sides(inner[::-1], z if low is None else low, inner[::-1], top, tint)


def side(m, ring, i):
    return m.wall(ring[i], ring[(i+1) % len(ring)])


def pane(m, w, s, z, width, h, mull=True, out=.09):
    if m.detail:
        w.panel(s, z-.14, width+.34, h+.28, FRAME, out-.04)
    w.panel(s, z, width, h, room_window(PANE, *w.pt(s, z)), out)
    if m.detail and mull:
        w.panel(s, z, .13, h, FRAME, out+.03)


def bay(m, w, s, wide=1.95):
    """Three office floors, with a bracketed pediment over the tallest window."""
    pane(m, w, s, 8.8, wide+.1, 3.4)
    pane(m, w, s, 15.5, wide, 2.5)
    pane(m, w, s, 19.8, wide, 2.1)
    if not m.detail:
        w.panel(s, 13.1, wide+1.3, .6, SHADE, .1)
        return
    w.panel(s, 11.15, wide+.1, .13, FRAME, .13)
    for k in (-1, 1):
        w.panel(s+k*(wide/2+.42), 8.6, .42, 4.3, TRIM, .16)
    w.box(s, 12.9, wide+1.5, .75, .24, TRIM, .37)
    a, b, c = w.pt(s-wide/2-.75, 13.14, .7), w.pt(s+wide/2+.75, 13.14, .7), w.pt(s, 14.1, .7)
    d, e, f = w.pt(s-wide/2-.75, 13.14), w.pt(s+wide/2+.75, 13.14), w.pt(s, 14.1)
    m.tri(a, b, c, SHADE)
    m.quad(a, c, f, d, TRIM)
    m.quad(c, b, e, f, TRIM)
    w.box(s, 7.65, wide+1.1, .5, .8, TRIM, .25)
    w.box(s, 15.05, wide+.8, .4, .24, TRIM, .2)
    w.box(s, 18.5, wide+.8, .4, .24, TRIM, .2)


def column(m, x, y, a=0):
    if not m.detail:
        m.column(x, y, 7.6, .74, 13.9, SHAFT, 5, .66, cap=False)
        m.box(x, y, 21.5, 1.5, 1.5, 1.5, TRIM, a, top=False, bottom=False)
        return
    m.box(x, y, 7.6, 1.85, 1.85, .28, TRIM, a, bottom=False)
    m.column(x, y, 7.88, .9, .38, TRIM, 8, .76, cap=False)
    m.column(x, y, 8.26, .74, 13.1, SHAFT, 9, .63, cap=False)
    m.lathe(x, y, [(.66, 21.36), (.74, 21.7), (.72, 22.1), (1.0, 22.74)], TRIM, 8)
    m.box(x, y, 22.72, 1.75, 1.75, .28, TRIM, a, top=False)


def base_bay(m, w, s, door=False):
    if door:
        w.panel(s, 0, 2.9, 5.7, TRIM, .07)
        w.panel(s, 0, 1.9, 4.9, glass("37434d"), .12)
        w.box(s, 5.5, 3.3, .6, .35, TRIM, .3)
    else:
        pane(m, w, s, 2.1, 2.1, 3.5)


def attic_bay(m, w, s, wide=1.75):
    pane(m, w, s, 28.95, wide, 2.05)


def balusters(m, w, s, width):
    """Shaded openings between stone balusters, one narrow face at a time."""
    if not m.detail:
        return
    for k in (-1, 1):
        w.panel(s+k*width/4, 33.35, width*.41, .8, SHADE, .04)
        for i in range(3):
            w.panel(s+k*width/4+(i-1)*width*.13, 33.35, .21, .8, TRIM, .09)


def dormer(m, i, x, y, r=1.65):
    """A copper hood with an arched light, facing straight out from the roof."""
    w = side(m, EAVE, i)
    s = (x-w.a[0])*w.cs+(y-w.a[1])*w.sn
    n, out, back = (6, .3, -2.7) if m.detail else (3, .3, -2.7)
    spring = 35.35
    arc = [(s+r*cos(pi*j/n), spring+r*sin(pi*j/n)) for j in range(n+1)]
    face = [(s+r, 33.5)]+arc+[(s-r, 33.5)]
    for (a, h), (b, g) in zip(face, face[1:]):
        m.quad(w.pt(a, h, out), w.pt(a, h, back), w.pt(b, g, back), w.pt(b, g, out), COPPER)
        m.tri(w.pt(s, 33.5, out), w.pt(a, h, out), w.pt(b, g, out), "79a892")
    w.arch(s, 33.6, 1.7, 2.15, room_window(PANE, x, y, 34), out+.06, 5 if m.detail else 2)
    if m.detail:
        rim = [(s+(r+.16)*cos(pi*j/n), spring+(r+.16)*sin(pi*j/n)) for j in range(n+1)]
        for (a, h), (b, g), (c, k), (d, q) in zip(arc, arc[1:], rim[1:], rim):
            m.quad(w.pt(a, h, out+.14), w.pt(d, q, out+.14), w.pt(c, k, out+.14), w.pt(b, g, out+.14), COPPER)
            m.quad(w.pt(d, q, out+.14), w.pt(d, q, -.5), w.pt(c, k, -.5), w.pt(c, k, out+.14), COPPER)
        w.box(s, spring+r-.1, .55, .5, .6, COPPER, out, top=False)


def passage(m):
    """The deep barrel-vaulted entry and the wall around its arch."""
    half, z, back, n = 2.55, 12.75, 37.8, 12 if m.detail else 4
    face = WALL[NORTH][1]
    x = WALL[NORTH][0]
    top = 15.6
    # Everything but the north face, then the face around the opening.
    for i in range(len(WALL)):
        if i != NORTH:
            a, b = WALL[i], WALL[(i+1) % len(WALL)]
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), STONE)
    for a, b in ((x, half), (-half, -x)):
        m.quad((a, face, z), (b, face, z), (b, face, top), (a, face, top), STONE)
    pts = [(half*cos(pi*j/n), z+half*sin(pi*j/n)) for j in range(n+1)]
    for (a, h), (b, g) in zip(pts, pts[1:]):
        m.quad((a, face, h), (b, face, g), (b, face, top), (a, face, top), STONE)
        m.quad((a, face, h), (a, back, h), (b, back, g), (b, face, g), "aaa28f")
        m.tri((0, back, z), (a, back, h), (b, back, g), warm("6a6256"))
        if m.detail:                         # voussoirs and moulded archivolt
            k = 1.2
            m.quad((a, face+.22, h), (a*k, face+.22, z+(h-z)*k), (b*k, face+.22, z+(g-z)*k), (b, face+.22, g), TRIM)
            m.quad((a*k, face+.22, z+(h-z)*k), (a*k, face, z+(h-z)*k), (b*k, face, z+(g-z)*k), (b*k, face+.22, z+(g-z)*k), TRIM)
            m.quad((a, face, h), (a, face+.22, h), (b, face+.22, g), (b, face, g), SHADE)
    w = m.wall((half, back), (-half, back))
    w.panel(half, 4.2, 5.0, 8.5, glass("4a4b4a"), .06)
    w.panel(half, 4.2, 2.6, 4.6, warm("7d6a50"), .12)
    m.quad((half, face+1.8, 4.2), (-half, face+1.8, 4.2), (-half, back, 4.2), (half, back, 4.2), LEDGE)
    if m.detail:
        w = m.wall((4, face), (-4, face))
        w.box(4, 15.75, 7.2, .4, .9, TRIM, .2)          # blank tablet over the arch
        w.box(4, 14.95, .8, .75, 1.1, TRIM, .3)
        for s in (.35, 7.65):
            w.box(s, 7.6, 1.1, .5, 5.0, TRIM, .2)
        m.light(0, 41, 9.5, 7, "ffc684")


def mass(m):
    half, back = 2.55, 37.8
    lower = notch(BASE, half, back)
    m.sides(lower, -1.3, lower, 6.5, STONE)
    band = notch(BAND, half, back)
    m.prism(band, 6.5, 7.6, TRIM, LEDGE)
    lower = notch(WALL, half, back)
    m.sides(lower, 7.6, lower, 12.75, STONE)
    passage(m)
    m.sides(WALL, 15.6, WALL, 23, STONE)
    # A continuous entablature carried by the columns.
    m.prism(FRIEZE, 23, 26.2, STONE, cap=False)
    if m.detail:
        m.cap(FRIEZE[::-1], 23, SHADE)
    m.prism(PLAN, 26.45, 27.3, TRIM, LEDGE)
    m.sides(FRIEZE, 26.2, PLAN, 26.45, SHADE)
    if m.detail:
        m.prism(BLOCK, 27.3, 28.2, STONE, LEDGE)
    m.sides(ATTIC, 28.2 if m.detail else 27.3, ATTIC, 32.2, STONE)
    m.sides(ATTIC, 32.2, CROWN, 32.45, SHADE)
    m.prism(CROWN, 32.45, 32.8, TRIM, LEDGE)
    if m.detail:
        frame(m, RAIL, GUTTER, 32.8, 34.6, STONE, 33.4, TRIM)
        m.cap(GUTTER, 33.4, LEDGE)
    else:
        m.prism(RAIL, 32.8, 34.6, STONE, TRIM)
    # Slate below, copper curb and cresting above.
    m.sides(EAVE, 33.4, BREAK, 36.8, SLATE)
    m.sides(BREAK, 36.8, DECK, 38.9, COPPER)
    if m.detail:
        frame(m, DECK, RIM, 38.9, 39.5, COPPER, 39.05)
        m.cap(RIM, 39.05, ROOF)
    else:
        m.prism(DECK, 38.9, 39.5, COPPER, ROOF)


def dressing(m):
    """Bays, columns, attic windows and dormers in one shared rhythm."""
    for i in range(17):
        if i in (2, 4, 6, 7, 9, 10, 12, 14):
            continue
        low, w, up, rail = (side(m, r, i) for r in (BASE, WALL, ATTIC, RAIL))
        cor = side(m, PLAN, i)
        angle = atan2(cor.sn, cor.cs)
        def at(ww, p):
            return (p[0]-ww.a[0])*ww.cs+(p[1]-ww.a[1])*ww.sn
        if i in FLANK:
            step = (cor.length-2.1)/11
            cols = [1.05+step*k for k in range(12)]
            mids = [1.05+step*(k+.5) for k in range(11)]
        elif i in SOUTH:
            mid = 12.3 if i == 0 else cor.length-12.3
            cols = [mid+6.25*k for k in (-1.5, -.5, .5, 1.5)]
            mids = [mid+6.25*k for k in (-1, 0, 1)]
            # Broad solid piers close both ends of the wing.
            for a, b in ((1.1, cols[0]-1.3), (cols[-1]+1.3, cor.length-1.1)):
                x, y = cor.xy((a+b)/2, -1.95)
                m.box(x, y, 7.6, b-a, 1.3, 15.4, STONE, angle, top=False, bottom=False)
        elif i == NORTH:
            c = cor.length/2
            cols = [c+k*u for u in (5.2, 8.0, 13.75, 19.45, 25.1, 27.9) for k in (-1, 1)]
            mids = [c+k*u for u in (10.87, 16.6, 22.27) for k in (-1, 1)]
        else:
            cols, mids = [], [cor.length/2]
        for s in cols:
            column(m, *cor.xy(s, -1.95), angle)
        for j, s in enumerate(mids):
            p = cor.xy(s)
            wide = 2.15 if i in PAVILION else 1.95
            bay(m, w, at(w, p), wide)
            first = (i == 3 and j == 10) or (i == 13 and j == 0)
            base_bay(m, low, at(low, p), first)
            attic_bay(m, up, at(up, p))
            balusters(m, rail, at(rail, p), 3.5)
            if i != NORTH:
                dormer(m, i, *p)
        if m.detail:
            # Modillions, frieze medallions and rusticated courses.
            n = max(3, round(cor.length/2.15))
            for k in range(n):
                s = (k+.5)*cor.length/n
                cor.box(s, 25.75, .62, .85, .68, TRIM, -.62, top=False)
            fr = side(m, FRIEZE, i)
            fr.panel(fr.length/2, 24.05, fr.length, .18, TRIM, .05)
            for s in cols or (cor.length*.2, cor.length*.8):
                q = at(fr, cor.xy(s))
                fr.panel(q, 24.55, .95, .95, TRIM, .07)
            for s in mids:
                fr.panel(at(fr, cor.xy(s)), 24.6, 2.6, .85, SHADE, .06)
            for k in range(4):
                if i != NORTH:
                    low.panel(low.length/2, 1.6+k*1.15, low.length, .1, SHADE, .02)
                else:
                    for a in (-1, 1):
                        low.panel(low.length/2+a*(low.length/4+1.8), 1.6+k*1.15, low.length/2-3.6, .1, SHADE, .02)
        if i in FLANK and m.detail:
            for s in cols[1:-1]:
                x, y = cor.xy(s, -1.75)
                m.lathe(x, y, [(.45, 28.2), (.4, 28.75), (.72, 29.5), (.55, 30.1), (0, 30.7)], TRIM, 6)
        if i in PAVILION and m.detail:
            for k in (.17, .83):
                w.panel(w.length*k, 8.1, .12, 14.4, SHADE, .02)
                up.box(up.length*k, 28.2, 1.9, .18, 4, STONE, .09)
    # Windows of the end piers stop at the central entrance bay.
    w, up = side(m, WALL, NORTH), side(m, ATTIC, NORTH)
    for s, wide in ((-2.7, .8), (0, 1.9), (2.7, .8)):
        pane(m, w, w.length/2+s, 18.7, wide, 2.4, wide > 1)
        pane(m, up, up.length/2+s*.8, 28.95, wide*.85, 2.05, wide > 1)
    for x in (3.05, 9.5, 15.5, 21.6):
        for k in (-1, 1):
            dormer(m, NORTH, k*x, 45.35)
    # Uncarved uprights keep the rhythm of the twelve attic figures.
    for u in (5.2, 8.0, 13.75, 19.45, 25.1, 27.9):
        for k in (-1, 1):
            if m.detail:
                m.box(k*u, 43.35, 28.2, 1.25, 1.1, .4, TRIM, bottom=False)
                m.lathe(k*u, 43.35, [(.55, 28.6), (.42, 29.9), (.52, 30.9), (.22, 31.3), (0, 31.9)], TRIM, 7)
            else:
                m.box(k*u, 43.35, 28.2, .9, .8, 3.5, TRIM, bottom=False)


def courts(m):
    """The oval hall, its links to the wings and the plain court windows."""
    n = 32 if m.detail else 12
    cy = -2.8
    def oval(a, b):
        return [(a*cos(2*pi*(i+.5)/n), cy+b*sin(2*pi*(i+.5)/n)) for i in range(n)]
    m.cap([(-12.2, 20), (-17.2, -25), (17.2, -25), (12.2, 20)], .35, "8e8b84")
    drum = oval(13.1, 19.4)
    m.prism(drum, .35, 15., STONE, LEDGE)
    hood = standing_seam("7f958c")
    a, b, c = oval(12.6, 18.7), oval(10.3, 15.7), oval(7.9, 12.5)
    m.sides(a, 15., a, 16.5, STONE)
    if m.detail:
        m.sides(a, 16.5, b, 19.2, hood)
        m.sides(b, 19.2, c, 20.6, hood)
    else:
        m.sides(a, 16.5, c, 20.6, hood)
    m.sides(c, 20.6, c, 22.7, COPPER)
    top = oval(1.5, 2.4)
    m.sides(c, 22.7, top, 24., glass("4b626a"))
    if m.detail:
        m.prism(top, 24., 24.35, COPPER)
    else:
        m.cap(top, 24., COPPER)
    if m.detail:
        for i in range(0, n, 2):
            m.wire((*c[i], 22.75), (*top[i], 24.05), .07, "9fb4a9")
    # Low flat links with a raised spine, north and south of the oval.
    for x, y0, y1 in ((5.5, 12, 20.2), (8.5, -26, -17)):
        for z, top, w in ((.35, 15.02, x*2), (15.02, 18.6, 3.2)):
            m.box(0, (y0+y1)/2, z, w, y1-y0, top-z, STONE, top=LEDGE, bottom=False)
    for i, count in ((18, 7), (19, 4), (20, 7), (17, 2), (21, 2)):
        w, up = side(m, WALL, i), side(m, ATTIC, i)
        for j in range(count):
            s = w.length*(j+.5)/count
            for z in (15.5, 19.8):
                if i in (17, 21) and z < 21:
                    continue
                pane(m, w, s, z, 1.8, 2.3, False)
            pane(m, up, up.length*(j+.5)/count, 28.95, 1.7, 2)


def rear(m):
    """The central Bridge Street block, three storeys high."""
    x, back, front = 16.75, -25.6, -41.5
    ring = [(-x, front+.35), (x, front+.0), (x, back), (-x, back)]
    m.prism(ring, -1.3, 19.85, STONE, ROOF)
    w = m.wall(ring[0], ring[1])
    w.box(w.length/2, 6.5, w.length, .5, 1.1, TRIM, .15)
    w.box(w.length/2, 18.9, w.length, 1.1, .7, TRIM, .3, top=LEDGE)
    w.box(w.length/2, 19.6, w.length, .5, 2.25, STONE, -.25, top=TRIM)
    m.box(0, back-.2, 19.85, 2*x, .4, .35, TRIM, bottom=False)
    for i in range(5):
        s = w.length*(i+.5)/5
        w.panel(s, .1, 3, 5.4, glass("3d4852") if i % 2 else SHADE, .06)
        pane(m, w, s, 8.8, 2.3, 3.6)
        pane(m, w, s, 14.6, 2.2, 2.7)
        if m.detail:
            w.box(s, 12.9, 3.5, .6, .35, TRIM, .3)
            w.box(s, 14.1, 2.9, .4, .24, TRIM, .2)
    for i in range(6):
        s = min(max(w.length*i/5, .75), w.length-.75)
        w.box(s, 7.6, 1.3, .4, 11.3, TRIM, .15)


def entrance(m):
    # The grand flight narrows between two plain statue plinths.
    steps = 6 if m.detail else 2
    for j in range(steps):
        y0, half = 53.4-(j*2.4/steps), 7.6-j*.6/steps
        m.box(0, (y0+44.4)/2, -.6, 2*half, y0-44.4, 1.5+1.3*(j+1)/steps, TRIM, bottom=False)
    steps = 8 if m.detail else 2
    for j in range(steps):
        y0 = 48.9-j*4.6/steps
        m.box(0, (y0+42.6)/2, 2., 7.4 if y0 > 44.6 else 5.1, y0-42.6, .2+2.0*(j+1)/steps, TRIM, bottom=False)
    for x in (-25.55, -5.6, 5.6, 25.55):
        if not m.detail:
            m.box(x, 47.1, -.6, 3.3, 4.3, 5.5, STONE, bottom=False)
            continue
        m.box(x, 47.1, -.6, 3.6, 4.6, 2.2, STONE, bottom=False)
        m.box(x, 47.1, 1.6, 3.05, 4.05, 2.9, STONE, top=False, bottom=False)
        m.box(x, 47.1, 4.5, 3.5, 4.5, .4, TRIM)
        if m.detail:
            w = m.wall((x+1.5, 49.125), (x-1.5, 49.125))
            w.panel(1.5, 2.1, 2.2, 1.9, SHADE, .03)
            w.panel(1.5, 2.25, 1.9, 1.6, TRIM, .06)
    for k in (-1, 1):
        m.box(k*10.2, 47.1, -.6, 5.4, 4.4, 2.5, STONE, top=LEDGE, bottom=False)


def shield(m):
    """A blank cartouche and flagpole above the central bay."""
    m.box(0, 42.35, 32.8, 7.6, 1.5, 1.9, TRIM, bottom=False)
    m.ellipsoid(0, 42.5, 36.5, 1.35, .6, 2.2, TRIM, 10 if m.detail else 6, 6 if m.detail else 4)
    m.box(0, 42.3, 38.2, 1.7, .6, 1.4, TRIM, bottom=False)
    for k in (-1, 1):
        if m.detail:
            m.lathe(k*2.35, 42.4, [(1.0, 34.7), (.8, 35.8), (.55, 36.7), (.25, 37.3), (0, 37.8)], TRIM, 7)
        else:
            m.box(k*2.35, 42.4, 34.7, 1.4, .8, 2.6, TRIM, bottom=False)
    flag(m, 0, 40.6, 33.4, 15.8, 1.05)
    if not m.detail:
        for tint, z in (("d14f48", 47.9), ("fff9ea", 47.1)):
            m.box(2.2, 40.6, z, 4.1, .1, .8, tint)


def plant(m):
    z = 39.05
    for x in (-15.05, 15.05):
        m.box(x, 23.4, z, 9.3, 8.1, 2.65, STONE, top=False, bottom=False)
        hip(m, x, 23.4, z+2.65, 9.7, 8.5, 1.4, SEAM, 1.4)
    m.box(.6, 26, z, 9.2, 3.6, 2.8, STONE, top=ROOF, bottom=False)
    # Two stair and lift blocks and the screened cooling units.
    for k in (-1, 1):
        a = k*.134
        m.box(k*22.6, -16.4, z, 5.9, 6.8, 4.95, STONE, a, top=ROOF, bottom=False)
        m.box(k*25.5, -22.5, z, 8.9, 6.7, 5., STONE, a, top=ROOF, bottom=False)
    for x, y, a, fans in ((22.2, 7.9, .134, 2), (23.3, -2.4, .134, 1), (-23.3, -1.5, -.134, 1)):
        outer = rectangle(x, y, 8.7, 8.4, a)
        inner = rectangle(x, y, 7.7, 7.4, a)
        frame(m, outer, inner, z, z+2.75, SEAM)
        m.box(x, y, z+.4, 5.6 if fans == 2 else 4, 4.2, 4, PLANT, a, bottom=False)
        for j in range(fans):
            u = (j-(fans-1)/2)*2.7
            m.column(x+u*cos(a), y+u*sin(a), z+4.4, 1.15, .25, "59626a", 12 if m.detail else 6)
    m.box(18.8, 14.5, z, 4.2, 3.8, 4.75, PLANT, .134, bottom=False)
    if m.detail:
        for x, y in ((-17, 30.5), (16, 30.5), (-17.3, 16.5), (-19.6, 16.7)):
            m.column(x, y, z, .35, .7, "d5d5cf", 8)
            m.dome(x, y, z+.7, .7, .55, "e4e3dc", 8, 3)
        # Copper finials over the dormers and between them.
        for i in (*SOUTH, *PAVILION, *FLANK, NORTH):
            w = side(m, DECK, i)
            n = max(2, round(w.length/3.9))
            for j in range(n):
                x, y = w.xy(w.length*(j+.5)/n, -.25)
                spike = rectangle(x, y, .55, .55, atan2(w.sn, w.cs))
                for a, b in edges(spike):
                    m.tri((*a, 39.45), (*b, 39.45), (x, y, 40.1), COPPER)


def build(m):
    mass(m)
    dressing(m)
    courts(m)
    rear(m)
    entrance(m)
    shield(m)
    plant(m)
