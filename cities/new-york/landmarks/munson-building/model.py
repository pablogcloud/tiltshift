"""Munson Building, 67 Wall Street. A wedge between Wall, Pearl and Beaver Streets.

East is +X and north is +Y. Rings start at the west end of the Beaver front.
"""
from math import cos, hypot, pi, sin
from art import ashlar, brick, glass, lit, metal, rectangle, room_window

PLACE = dict(name="Munson Building", at=[-74.0084056, 40.7055572], angle=0,
             group="building", replace=[[0, 0, 12, 12]], detail=80,
             view=[4, 0, 60, 18.45, 47, -112], anchor=[0, 0, 102.2])

clay = brick("b0805f")
rib = "996c50"
stone = ashlar("cfc3ae")
trim = "ded3bf"
shade = "a89c89"
granite = "8d8880"
bronze = metal("37423e")
tile = "bd674a"
ridge = "d08a6c"
deck = "a7a196"
steel = metal("b3b8b8")
PANES = ("3f5360", "4b606c", "364954", "566b74")

SITE = [(-22.92, -16.45), (25.28, -9.15), (29.8, -3.18), (-6.06, 23.98),
        (-14.9, 8.26), (-12.52, 6.46), (-17.75, -.46), (-17.03, -1.62), (-25.17, -1.58)]


def survey(*points):
    """City roof corners, in sixteenths of a metre from the tile centre."""
    return [((x+880.65)/16, (y-2197.1)/16) for x, y in points]


PARTY = [(-1117, 2315), (-1079, 2286), (-1163, 2175), (-1151, 2156), (-1281, 2157)]
UPPER = survey((-1251, 1955), (-502, 2069), (-453, 2129), (-996, 2531), (-1030, 2469), *PARTY)
ATTIC = survey((-1203, 1987), (-544, 2087), (-503, 2146), (-945, 2479), (-980, 2432),
               (-1030, 2469), *PARTY, (-1258, 2006), (-1207, 2013))
HOUSE = survey((-986, 2111), (-874, 2258), (-970, 2331), (-1082, 2184))
LOUVRE = survey((-890, 2270), (-846, 2328), (-926, 2389), (-970, 2331))
LIFT = survey((-1028, 2075), (-995, 2118), (-1105, 2199), (-1136, 2157))
SLOPE = 53*pi/180

CORNICE, SETBACK, ROOF, TOP = 73.7, 85.3, 90.8, 102.2
FLOOR = (66.2-17.9)/14


def meet(p, a, q, b):
    """Intersection of two lines, each a point and a direction."""
    k = ((q[0]-p[0])*b[1]-(q[1]-p[1])*b[0])/(a[0]*b[1]-a[1]*b[0])
    return p[0]+k*a[0], p[1]+k*a[1]


def inset(ring, amounts):
    """Move each side of a counterclockwise ring inward by its own amount."""
    lines = []
    for i, d in enumerate(amounts):
        (x, y), (u, v) = ring[i], ring[(i+1) % len(ring)]
        n = hypot(u-x, v-y)
        dx, dy = (u-x)/n, (v-y)/n
        lines.append(((x-dy*d, y+dx*d), (dx, dy)))
    return [meet(*lines[i-1], *lines[i]) for i in range(len(ring))]


def bays(face, length):
    """Window centres in pairs, and the piers between them."""
    if face == 1:
        return [length/2-1.02, length/2+1.02], [.72, length-.72], [(length/2, 4.0)]
    # Beaver Street has one single bay beside the Pearl Street corner.
    n, start, end = (10, 1.3, length-5.2) if face == 0 else (9, 1.5, length-1.5)
    step = (end-start)/n
    xs, groups = [], []
    for i in range(n):
        c = start+(i+.5)*step
        xs += [c-.98, c+.98]
        groups.append((c, step-1.35))
    piers = [start+i*step for i in range(n+1)]
    if face == 0:
        xs.append(length-3.9)
        groups.append((length-3.9, 1.7))
        piers.append(length-2.2)
    return xs, piers, groups


def pane(m, w, s, z, width, height, out=.06, sill=trim):
    w.panel(s, z, width, height, room_window(PANES[int(s*7+z*3) % 4], *w.pt(s, z)), out)
    if m.detail:
        w.panel(s, z+height*.49, width, .11, bronze, out+.04)
        w.panel(s, z-.2, width+.24, .2, sill, out+.05)


def belt(w, z, height, out, color=trim, extra=0):
    """A projecting course. Its ends run on to meet the next side."""
    w.box(w.length/2, z, w.length+2*extra, 2*out, height, color)


def base(m, w, face):
    xs, piers, groups = bays(face, w.length)
    belt(w, 0, 1.25, .16, granite, .16)
    door = 4 if face == 2 else None
    for i, (c, width) in enumerate(groups):
        w.panel(c, 1.25, width, 11.55, bronze, .05)
        n = 1 if width < 2 else 3
        pitch = (width-.2)/n
        shop = i == door or (i*5+face*3) % 7 == 1
        for k in range(n):
            x = c+(k-(n-1)/2)*pitch
            w.panel(x, .1 if i == door else 1.5, pitch-.16, 3.9 if i == door else 2.9,
                    lit("ecbd7f") if shop else glass(PANES[(i+k) % 4]), .19 if i == door else .1)
            for z, h in ((6.35, 2.65), (10.15, 2.4)):
                w.panel(x, z, pitch-.16, h, room_window(PANES[(i+k) % 4], *w.pt(x, z)), .1)
            if m.detail:
                w.panel(x, 4.75, pitch-.16, .95, glass("40554b"), .1)
                w.panel(x, 7.75, pitch-.16, .1, bronze, .14)
                w.panel(x, 11.3, pitch-.16, .1, bronze, .14)
                w.panel(x, 9.22, pitch-.34, .66, metal("6c6249"), .1)
                w.panel(x, 9.33, pitch-.56, .44, bronze, .13)
        if i == door:
            w.box(c, 4.2, width+1.1, 1.7, .38, bronze, .7)
    if m.detail:
        # Plain caps on the broad piers, with street lanterns below.
        edges = [(0, groups[0][0]-groups[0][1]/2)]
        for (a, wa), (b, wb) in zip(groups, groups[1:]):
            edges.append((a+wa/2, b-wb/2))
        edges.append((groups[-1][0]+groups[-1][1]/2, w.length))
        for i, (a, b) in enumerate(edges):
            w.box((a+b)/2, 12.35, b-a, .5, .5, trim)
            w.box((a+b)/2, 1.25, b-a, .3, .5, stone)
            if b-a > 1 and i % 2 == 0:
                w.box((a+b)/2, 5.0, .16, .7, .12, bronze, .35)
                w.box((a+b)/2, 5.12, .36, .36, .7, lit("ffd49a"), .6)
                m.light(*w.pt((a+b)/2, 5.3, .9), 5, "ffbf84")
    belt(w, 12.85, .75, .42, trim, .42)
    for x in xs:
        pane(m, w, x, 14.35, 1.42, 2.15)
    if m.detail:
        for p in piers:
            w.panel(p, 14.3, .74, 2.3, shade, .05)
            w.panel(p, 14.45, .5, 2, trim, .08)
        n = int(w.length/.62)
        for i in range(n):
            w.panel((i+.5)*w.length/n, 16.98, .3, .26, trim, .24)
        belt(w, 16.8, .16, .16, shade)
    belt(w, 17.25, .65, .46, trim, .46)


def shaft(m, w, face):
    xs, piers, groups = bays(face, w.length)
    for k in range(14):
        z = 17.9+k*FLOOR
        for x in xs:
            pane(m, w, x, z+.85, 1.34, 1.95, sill=rib)
    for p in piers:
        # Raised brick strips run between each pair of windows.
        w.panel(p, 17.9, .34, 48, rib, .1)
        if m.detail:
            for e in (-.26, .26):
                w.panel(p+e, 17.9, .1, 48, "c59a78", .07)
    belt(w, 66, .6, .38, trim, .38)
    for k, z in enumerate((67.05, 69.95)):
        for x in xs:
            pane(m, w, x, z, 1.34, 1.95, .08)
    if m.detail:
        for p in piers:
            w.panel(p, 66.9, 1.0, 5.3, trim, .05)
            w.panel(p, 67.2, .72, 4.7, "c4b7a1", .08)
        for c, width in groups:
            w.panel(c, 69.2, width, .55, "a29682", .05)
        for s in (1.1, w.length-1.1):
            ring = [w.pt(s+.78*cos(i*pi/6), 65.55+1.02*sin(i*pi/6), .4) for i in range(12)]
            for a, b in zip(ring, ring[1:]+ring[:1]):
                m.tri(w.pt(s, 65.55, .44), a, b, trim)
        n = int(w.length/1.25)
        for i in range(n):
            w.box((i+.5)*w.length/n, 72.35, .34, 1.1, .4, shade, .3)


def fronts(m, ring, z, top, tint):
    """Stone on the three streets and plain brick on every party wall."""
    for i, w in enumerate(m.walls(ring)):
        w.panel(w.length/2, z, w.length, top-z, tint if i < 3 else clay, 0)


def tower(m):
    fronts(m, SITE, 0, 17.9, stone)
    m.prism(SITE, 17.9, 66.2, clay, cap=False)
    fronts(m, SITE, 66.2, CORNICE, stone)
    m.cap(SITE, CORNICE, deck)
    walls = m.walls(SITE)
    for face in range(3):
        base(m, walls[face], face)
        shaft(m, walls[face], face)
    # One mitred cornice follows the street fronts and stops at the party walls.
    out = inset(SITE, [-.95]*3+[0]*6)
    for z, top, grow in ((72.0, 72.35, .5), (72.75, 73.45, 1)):
        ring = [tuple(p+(q-p)*grow for p, q in zip(a, b)) for a, b in zip(SITE, out)]
        m.prism(ring[:4]+SITE[4:], z, top, trim, bottom=True)
    lip = inset(SITE, [.45]*3+[0]*6)
    for i in range(3):
        a, b, c, d = SITE[i], SITE[i+1], lip[i+1], lip[i]
        m.prism([a, b, c, d], CORNICE, CORNICE+.55, trim)


def setback(m):
    fronts(m, UPPER, CORNICE, SETBACK, stone)
    m.cap(UPPER, SETBACK, deck)
    walls = m.walls(UPPER)
    for face in range(3):
        w = walls[face]
        count = (18, 2, 16)[face]
        step = (w.length-1.6)/count
        for k in range(3):
            for i in range(count):
                pane(m, w, .8+(i+.5)*step, 74.75+k*3.5, 1.3, 1.95)
        if m.detail:
            for i in range(0, count+1, 2):
                w.panel(.8+i*step, 74.2, .42, 10.2, trim, .09)
        belt(w, 84.55, .5, .34, trim, .34)
    lip = inset(UPPER, [.35]*3+[0]*(len(UPPER)-3))
    for i in range(3):
        m.prism([UPPER[i], UPPER[i+1], lip[i+1], lip[i]], SETBACK, SETBACK+.5, trim)


def roof(m):
    # Clay tile slopes rise from the streets to a service deck in the middle.
    n = len(ATTIC)
    inner = inset(ATTIC, [2.75]*3+[0]*(n-3))
    m.prism(ATTIC, SETBACK, 86.1, stone, cap=False)
    for i in range(n):
        j = (i+1) % n
        a, b, c, d = ATTIC[i], ATTIC[j], inner[j], inner[i]
        m.quad((*a, 86.1), (*b, 86.1), (*c, ROOF), (*d, ROOF), tile if i < 3 else clay)
    m.cap(inner, ROOF, deck)
    for i in range(3):
        w = m.wall(inner[i], inner[i+1])
        w.box(w.length/2, ROOF, w.length, .35, .22, ridge)
        if m.detail:
            low = m.wall(ATTIC[i], ATTIC[i+1])
            count = int(low.length/1.3)
            for k in range(1, count):
                t = k/count
                p = [(q[0]+(r[0]-q[0])*t, q[1]+(r[1]-q[1])*t)
                     for q, r in ((ATTIC[i], ATTIC[i+1]), (inner[i], inner[i+1]))]
                m.beam((*p[0], 86.14), (*p[1], ROOF+.04), .055, ridge, 3)
    # Lift house, louvred enclosure and the hipped water tank house.
    m.prism(LIFT, ROOF, 95, clay, "8b9190")
    m.prism(LOUVRE, ROOF, 101.6, "b9ad98", "87827a")
    m.prism(HOUSE, ROOF, 99.3, clay, cap=False)
    eave = inset(HOUSE, [-.4]*4)
    top = inset(HOUSE, [2.15]*4)
    m.cap(eave[::-1], 99.3, trim)
    m.prism(eave, 99.3, 99.6, trim, cap=False)
    m.prism(eave, 99.6, TOP, tile, cap="8e8a80", roof=top)
    for w in m.walls(HOUSE):
        for i in range(3):
            s = w.length*(i+.5)/3
            w.panel(s, 95.4, 1.5, 2.6, glass(PANES[i]), .06)
            if m.detail:
                w.panel(s, 95.15, 1.8, .25, trim, .1)
                w.panel(s, 96.6, 1.5, .1, bronze, .1)
    if m.detail:
        for a, b in zip(eave, top):
            m.beam((*a, 99.62), (*b, TOP), .1, ridge, 4)
        for w in m.walls(LOUVRE):
            for i in range(7):
                w.panel(w.length/2, 92.2+i*1.3, w.length-.5, .35, shade, .06)
    fans(m)
    # Open steel frame over the west end of the Beaver Street wing.
    for x in (-24, -21.2):
        for y in (-9.6, -3.4):
            m.box(x, y, ROOF, .2, .2, 2.6, steel, bottom=False)
        m.box(x, -6.5, ROOF+2.6, .22, 6.6, .22, steel)
    for y in (-9.6, -6.5, -3.4):
        m.box(-22.6, y, ROOF+2.62, 3.2, .2, .18, steel)


def fans(m):
    """Three twin-fan cooling units stand between the tank house and the point."""
    for x, y in ((5.6, 4.05), (10.95, 0), (3.95, .25)):
        m.box(x, y, ROOF+.5, 6.1, 3.2, 2.3, steel, SLOPE-pi/2, bottom=False)
        for side in (-1.5, 1.5):
            u, v = x+side*sin(SLOPE), y-side*cos(SLOPE)
            m.column(u, v, ROOF+2.8, 1.25, .22, "7b8283", 14 if m.detail else 8, cap="39403f")
            if m.detail:
                for k in range(6):
                    a, b = k*pi/3, k*pi/3+.42
                    m.tri((u, v, ROOF+3.06), (u+1.1*cos(a), v+1.1*sin(a), ROOF+3.06),
                          (u+1.1*cos(b), v+1.1*sin(b), ROOF+3.06), "c5caca")


def flagpole(m):
    w = m.wall(SITE[0], SITE[1])
    a, b = w.pt(w.length-12.2, 6.2, .2), w.pt(w.length-12.2, 11.4, 4.2)
    m.beam(a, b, .09, bronze, 5 if m.detail else 3)
    if m.detail:
        m.ellipsoid(*b, .17, .17, .34, metal("c9a55b"), 6, 4)


def build(m):
    tower(m)
    setback(m)
    roof(m)
    flagpole(m)
