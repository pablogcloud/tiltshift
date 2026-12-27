"""69th Street Transfer Bridge. The 1911 railroad float bridge in the Hudson.

Local x runs along the girders toward Manhattan, y across the two tracks toward
Pier I. Heights are above the river, half a metre below NAVD88 zero in the lidar.
"""
from math import cos, pi, sin
from art import edges, glass, standing_seam

PLACE = dict(name="69th Street Transfer Bridge", at=[-73.989701, 40.779205], angle=3.9,
             group="attraction", view=[7, 0, 8, 19.35, 60, 47], anchor=[0, 0, 20.5],
             detail=95, replace=[])

STEEL = "684840"      # repainted towers
DARK = "553a34"       # bracing and hoist gear
GIRDER = "7d4d42"
FLANGE = "8d5c4e"
PLATE = "99675a"      # plate girders carrying the machinery house
SHEET = "874a43"             # new corrugated cladding
RIB = "733c37"
ROOF = standing_seam("7b5650")
SASH = "eadfbd"
PANE = glass("4d6670")
TIMBER = "75695c"
WET = "554c43"
CONCRETE = "aaa398"

SOUTH, NORTH = (-9.3, -5.75), (5.65, 8.85)     # tower extents across the tracks
HALF = 2.25                                    # half the tower depth
HEAD = 13.25
TRACKS = ((-5.1, 4.5), (.1, 4.72), (4.92, 4.8))  # girder line, top


def bar(m, a, b, r, paint):
    m.beam(a, b, r, paint, 4)


def window(m, wall, s, z, w, h):
    wall.panel(s, z, w, h, SASH, .05)
    if not m.detail:
        wall.panel(s, z+.1, w-.2, h-.2, PANE, .08)
        return
    for i in (-1, 1):
        for j in range(3):
            wall.panel(s+i*w*.215, z+.1+j*(h-.14)/3, w*.36, (h-.14)/3-.07, PANE, .08)


def tower(m, y0, y1):
    ring = [(-HALF, y0), (HALF, y0), (HALF, y1), (-HALF, y1)]
    m.box(0, (y0+y1)/2, -.6, 5.7, y1-y0+.9, 1.75, CONCRETE, bottom=False)
    for x, y in ring:
        m.box(x, y, 1.15, .44, .44, 11.2, STEEL, top=False, bottom=False)
    m.box(0, (y0+y1)/2, 12.3, 2*HALF+.5, y1-y0+.5, HEAD-12.3, STEEL)
    n = 6 if m.detail else 3
    step = (12.3-1.5)/n
    for a, b in edges(ring):
        for i in range(n):
            z = 1.5+i*step
            bar(m, (*a, z), (*b, z+step), .085, DARK)
            bar(m, (*b, z), (*a, z+step), .085, DARK)
            if i:
                m.beam((*a, z), (*b, z), .15, STEEL, 4)
            if m.detail:
                # Riveted plates where the diagonals cross.
                w = m.wall(a, b)
                w.panel(w.length/2, z+step/2-.17, .34, .34, STEEL, .1)
    if m.detail:
        for x, y in ring:
            m.box(x, y, 1.15, .85, .85, .3, DARK, bottom=False)


def house(m):
    y0, y1, w, eave = -7.7, 8., 2.1, 17.15
    m.box(0, (y0+y1)/2, HEAD+.03, 2*w-.16, y1-y0-.16, 1.95, PLATE, top=False)
    ring = [(-w, y0), (w, y0), (w, y1), (-w, y1)]
    m.prism(ring, 15.2, eave, SHEET, cap=False, bottom=True)
    for y, s in ((y0, 1), (y1, -1)):
        a, b = (-w*s, y, eave), (w*s, y, eave)
        m.tri(a, b, (0, y, 17.9), SHEET)
    # Shallow gable with a thin overhang.
    e, o = 2.42, .22
    for s in (-1, 1):
        a, b = (s*e, y0-o, 17.05), (s*e, y1+o, 17.05)
        c, d = (0, y1+o, 18.), (0, y0-o, 18.)
        under = [(x, y, z-.12) for x, y, z in (a, b, c, d)]
        if s > 0:
            m.quad(a, b, c, d, ROOF)
            m.quad(*under[::-1], RIB)
        else:
            m.quad(b, a, d, c, ROOF)
            m.quad(*under, RIB)
        for p, q, r, t in ((a, b, under[1], under[0]), (d, a, under[0], under[3]),
                           (b, c, under[2], under[1])):
            m.quad(*((t, r, q, p) if s > 0 else (p, q, r, t)), RIB)
    walls = m.walls(ring)
    for i, wall in enumerate(walls):
        places = [wall.length*t for t in (.17, .5, .83)] if i % 2 else [wall.length/2]
        if m.detail:
            n = round(wall.length/.42)
            for k in range(1, n):
                s = k*wall.length/n
                if all(abs(s-p) > .62 for p in places):
                    wall.panel(s, 15.2, .12, eave-15.2, RIB, .03)
        for s in places:
            window(m, wall, s, 15.5, 1., 1.42)
    lower = [(-w+.08, y0+.08), (w-.08, y0+.08), (w-.08, y1-.08), (-w+.08, y1-.08)]
    for wall in m.walls(lower):
        n = max(3, round(wall.length/1.3))
        if m.detail:
            for k in range(n+1):
                wall.box(k*wall.length/n, HEAD+.18, .1, .12, 1.72, FLANGE, .05)
        wall.box(wall.length/2, HEAD+.03, wall.length+.1, .22, .16, FLANGE, .08)
    # Four posts stand through the ridge.
    for y in (-4.1, -.85, .8, 4.45):
        m.column(0, y, 17.75, .17, 2.05, STEEL, 8 if m.detail else 5)
    if m.detail:
        m.wire((0, -4.1, 19.2), (0, 4.45, 19.2), .015, DARK)


def cabin(m):
    """The operator's cab hangs from the river side of the south tower."""
    x0, x1, y0, y1 = -4.6, -2.52, -9.3, -5.2
    base, low, high = 6.5, 9.3, 10.35
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, base, low, SHEET, cap=False, bottom=True)
    m.tri((x0, y0, low), (x1, y0, low), (x1, y0, high), SHEET)
    m.tri((x1, y1, low), (x0, y1, low), (x1, y1, high), SHEET)
    m.quad((x1, y0, low), (x1, y1, low), (x1, y1, high), (x1, y0, high), SHEET)
    a, b, c, d = ((x0-.2, y0-.2, low), (x1, y0-.2, high+.1),
                  (x1, y1+.2, high+.1), (x0-.2, y1+.2, low))
    m.quad(a, b, c, d, ROOF)
    m.quad(*[(x, y, z-.09) for x, y, z in (d, c, b, a)], RIB)
    m.quad(d, (*d[:2], low-.09), (*a[:2], low-.09), a, RIB)
    walls = m.walls(ring)
    for i, ps in ((0, (.5,)), (2, (.5,)), (3, (.26, .74))):
        for p in ps:
            window(m, walls[i], walls[i].length*p, 7.4, .85, 1.35)
    for y in (y0+.25, y1-.25):
        bar(m, (x0+.2, y, base), (-HALF, y, 4.6), .11, STEEL)


def portal(m):
    """Hoist beams, sheaves and hangers between the towers."""
    for y0, y1, z in ((-5.7, -.35, 9.9), (.55, 5.6, 11.)):
        m.box(0, (y0+y1)/2, z, .8, y1-y0, .95, STEEL)
    for y, z in ((-4.85, 9.6), (-.2, 9.6), (.45, 10.7), (4.75, 10.7)):
        n = 14 if m.detail else 8
        rim = [(cos(2*pi*i/n)*.72, sin(2*pi*i/n)*.72) for i in range(n)]
        # The wheel turns in the plane of the gantry.
        for s in (-.13, .13):
            for (a, b), (c, d) in edges(rim):
                p, q, o = (s, y+a, z+b), (s, y+c, z+d), (s, y, z)
                m.tri(*((o, p, q) if s > 0 else (o, q, p)), DARK)
        for (a, b), (c, d) in edges(rim):
            m.quad((-.13, y+a, z+b), (-.13, y+c, z+d), (.13, y+c, z+d), (.13, y+a, z+b), STEEL)
    for y, top in ((-4.85, 9.), (-.2, 9.), (.45, 10.1), (4.75, 10.1)):
        for x in ((-.22, .22) if m.detail else (0,)):
            bar(m, (x, y, 4.3), (x, y, top), .07 if m.detail else .1, DARK)
        m.box(0, y, 6.4, .5, .42, 1.5, DARK)
    for y in (-.35, .55):
        bar(m, (0, y, 9), (0, y, HEAD), .09, DARK)
    # Curved knees below the machinery house.
    n = 5 if m.detail else 3
    for x in (-1.75, 1.75):
        for y, s in ((SOUTH[1], 1), (NORTH[0], -1)):
            path = [(x, y+s*2.4*(1-cos(t)), 10.9+2.35*sin(t))
                    for t in (pi*i/(2*n) for i in range(n+1))]
            m.rail(path, .1, STEEL, 4)


def side(m, y, top, x0, x1, tail):
    """A plate girder: long sloping river tail, rounded shore end."""
    curve = [(x1-1.25+1.25*sin(t), top-1.25+1.25*cos(t))
             for t in (pi*i/10 for i in range(6))] if m.detail else [(x1-1.1, top), (x1, top-1.2)]
    line = [(tail, 1.3), (x1, 1.3)] + curve[::-1] + [(x0, top), (tail, 2.)]
    for a, s in ((y-.09, 1), (y+.09, -1)):
        pts = [(x, a, z) for x, z in line]
        c = ((x0+x1)/2, a, 2.6)
        for p, q in edges(pts):
            m.tri(*((c, p, q) if s > 0 else (c, q, p)), GIRDER)
    # The wide top flange follows the edge, with a second flange at the base.
    crest = [(tail, 2.)] + [(x0, top)] + curve + [(x1, 1.3)]
    for (a, za), (b, zb) in zip(crest, crest[1:]):
        p, q, r, s = (a, y-.28, za), (b, y-.28, zb), (b, y+.28, zb), (a, y+.28, za)
        m.quad(p, q, r, s, FLANGE)
        m.quad(*[(x, t, z-.07) for x, t, z in (s, r, q, p)], GIRDER)
        for u, v in ((p, q), (r, s)):
            m.quad((*u[:2], u[2]-.07), (*v[:2], v[2]-.07), v, u, FLANGE)
    m.box((tail+x1)/2, y, 1.22, x1-tail, .56, .12, FLANGE)
    if m.detail:
        n = 19
        for i in range(n):
            x = x0+.6+i*(x1-x0-2.)/(n-1)
            for s in (-1, 1):
                m.box(x, y+s*.15, 1.34, .1, .12, top-1.42, FLANGE, top=False, bottom=False)


def spans(m):
    for y, top in TRACKS:
        side(m, y, top, -1.5, 26.8, -5.4)
        m.box(26.9, y, -.6, 2.4, 1.5, 1.82, TIMBER, bottom=False)
    for (a, ta), (b, tb), z in ((TRACKS[0], TRACKS[1], 1.55), (TRACKS[1], TRACKS[2], 1.75)):
        mid, w = (a+b)/2, b-a-.6
        # Open floor. Water shows between the ties.
        n = 27 if m.detail else 14
        for i in range(n):
            m.box(-3.6+i*29.4/(n-1), mid, z, .5 if m.detail else .75, w, .2, TIMBER, bottom=False)
        for s in (-.72, .72):
            m.box(11.1, mid+s, z+.2, 30.2, .14, .16, DARK, bottom=False)
        for i in range(6):
            m.box(4.2+i*4.1, mid, 3.6, .24, b-a-.2, .26, FLANGE)


def access(m):
    """Stair and landing on the downtown face of the south tower."""
    y = SOUTH[0]-.75
    m.box(1.5, y, 12.2, 2.3, 1.05, .12, STEEL)
    bar(m, (1.5, y-.35, 12.2), (1.5, SOUTH[0], 10.7), .08, STEEL)
    a, b = (-2.2, 6.6), (.5, 12.2)
    for s in (-.36, .36):
        bar(m, (a[0], y+s, a[1]), (b[0], y+s, b[1]), .07, STEEL)
    m.box(-2.7, y, 6.5, 1.3, 1.05, .12, STEEL)
    if not m.detail:
        return
    for i in range(1, 19):
        t = i/19
        m.box(a[0]+(b[0]-a[0])*t, y, a[1]+(b[1]-a[1])*t, .26, .7, .04, DARK)
    out = y-.48
    for x in (.5, 1.55, 2.6):
        bar(m, (x, out, 12.3), (x, out, 13.35), .03, STEEL)
    for z in (12.85, 13.35):
        bar(m, (.5, out, z), (2.6, out, z), .03, STEEL)
        bar(m, (2.6, out, z), (2.6, SOUTH[0], z), .03, STEEL)
    bar(m, (a[0], y-.36, a[1]+1), (b[0], y-.36, b[1]+1), .03, STEEL)
    # Ladder down to the footing.
    for s in (-.22, .22):
        bar(m, (-2.9+s, y, 1.1), (-2.9+s, y, 6.5), .035, STEEL)
    for i in range(12):
        bar(m, (-3.12, y, 1.5+i*.42), (-2.68, y, 1.5+i*.42), .025, STEEL)


def piles(m):
    """The surviving timber fender on the uptown side."""
    def pile(i, x, y, h):
        h += .28*sin(i*2.4)
        m.column(x, y, -.6, .19, h+.6, WET, 6 if m.detail else 4, .16, TIMBER)

    skip = 1 if m.detail else 2
    for i in range(0, 20, skip):
        pile(i, -4+i*1.27, 10.35, 1.85)
    m.box(8, 10.05, .95, 24.3, .22, .3, TIMBER)
    m.box(4, 10.05, 1.5, 16, .22, .28, TIMBER)
    for i in range(0, 9, skip):
        pile(i, -12.5+i*.85, 7.9, 2.2)
        pile(i+3, -20+i*1.7, 10.4, 1.3)
    m.box(-9.1, 7.65, 1.1, 7.4, .2, .28, TIMBER)
    # Cluster at the river end.
    for i in range(0, 14, skip):
        a = pi*.35+i*pi*1.3/13
        pile(i, -21.4+1.3*cos(a), 10.4+1.6*sin(a), 2.8)
    # Lower remains of the rack beside the south tower.
    for i in range(0, 11, skip):
        pile(i, -23+i*1.6, -8.5, 1.05)


def build(m):
    tower(m, *SOUTH)
    tower(m, *NORTH)
    m.box(4.2, -7.8, -.6, 3.7, 3.5, 1.9, CONCRETE, bottom=False)
    house(m)
    cabin(m)
    portal(m)
    spans(m)
    access(m)
    piles(m)
    # Restrained wash at the feet of the towers.
    for y in ((SOUTH[0]+SOUTH[1])/2, (NORTH[0]+NORTH[1])/2):
        m.light(0, y, 2.2, 6.5, "ffc58c")
