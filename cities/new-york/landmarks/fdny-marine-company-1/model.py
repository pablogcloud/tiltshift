"""FDNY Marine Company 1, the zinc fireboat station on Pier 53.

Local x runs east toward the bulkhead and y north. The river is z = 0. Survey
heights are NAVD88 and pass through h(), which sets the pier deck at DECK.
"""
from math import cos, sin, tau
from art import ashlar, glass, lit, metal, pavement, standing_seam, warm, window

DECK = 1.1
SHORE = .85           # apron slopes to the map's low bulkhead
FLOAT = .7


def h(navd):
    return navd-2.1+DECK


ZINC = ashlar("b3b9bb")
SEAM = standing_seam("a9b2b7")
ROOF = standing_seam("8799a8")
BLOCK = ashlar("d9d7cf")
TRIM = metal("87919a")
SOFFIT = "8e9496"
COPPER = metal("b4765a")
WOOD = "8f4a38"
RED = "c3262b"
FRAME = metal("4a5259")
PANE = "5d7785"
CONCRETE = "c6c1b5"
FASCIA = "a29d92"
PILE = "7c7568"
TIMBER = "9a875f"
RAIL = metal("cfd4d5")

# Upper volume. The roof has a steep north plane and a shallow south triangle.
NW, CW, TIP = (-1.9, 6.92), (-2.5, -4.59), (-2.5, -7.5)
SE, CE, NE = (23.5, -3.6), (23.5, -2.94), (23.6, 5.6)
CUT, INNER = (7.2, -6.05), (-2.5, -2.4)     # folded southwest corner
SOFF, FLOOR, HEAD = h(6.4), h(7.2), h(10.6)
CUT_Z, INNER_Z = h(13), h(12.6)
BAY = 17.                                   # east end of the north balcony

PIER = [(-12.3,-3.2), (-3,-3.8), (-1.6,-7.2), (15.4,-5.2), (20.7,-5.9), (30.5,-6.5),
        (30.5,4.88), (23.8,5.3), (-12,7.48)]
FINGER = [(-63.5,6.7), (-22,4), (-12,3.1), (-12,7.48), (-63.2,10.5)]
FLOATS = [(4.6,-9.0), (24.7,-10), (25,-7.2), (4.8,-7.75)]

PLACE = dict(name="FDNY Marine Company 1", at=[-74.0119, 40.74064], angle=0,
             group="attraction", view=[6, -2, 7, 19.35, 62, -42], detail=60,
             anchor=[9, 0, h(18.5)],
             area=[(-12.3,-3.2), (-3,-3.8), (-2.5,-7.5), (23.5,-3.6), (23.7,5.6), (-12.1,7.5)],
             replace=[[(-3.6,-8.2), (24.4,-8.2), (24.4,6.1), (-3.6,7.7)]],
             clear=[[(-64,-10.5), (36,-10.5), (36.7,4.6), (-64,11)]],
             pierCut=[[(-65,-11), (36.2,-11), (36.75,4.6), (36.75,5.2), (-65,12)]])


def north(x):
    return 6.92-.0518*(x+1.9)


def south(x):
    return -7.5+.15*(x+2.5)


def steep(x, y):
    return h(16.696-.0212*x-.5573*y)


def shallow(x, y):
    return h(18.439-.0462*x-.1642*y)


def fan(m, points, tint):
    for a, b in zip(points[1:], points[2:]):
        m.tri(points[0], a, b, tint)


def pane(m, wall, s, z, w, height, on=False, bars=0):
    """A framed opening. `on` marks an occupied room at both detail levels."""
    if m.detail:
        wall.panel(s, z-.09, w+.18, height+.18, FRAME, .03)
    wall.panel(s, z, w, height, window("a89a78") if on else glass(PANE), .07)
    if m.detail:
        for i in range(1, bars):
            wall.panel(s-w/2+w*i/bars, z, .08, height, FRAME, .1)


def fence(m, path, z, posts=2.2):
    """Pipe rail. Sparse at close range and absent in the overview."""
    if not m.detail:
        return
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        for k in (.55, 1.05):
            m.beam((*a, z+k), (*b, z+k), .03, RAIL, 3)
        n = max(1, round(w.length/posts))
        for i in range(n+1):
            x, y = w.xy(w.length*i/n)
            m.beam((x, y, z), (x, y, z+1.05), .035, RAIL, 3)


def shell(m):
    top = lambda p, f: (*p, f(*p))
    nw, cw, ce, ne = (top(p, steep) for p in (NW, CW, CE, NE))
    tip, se = top(TIP, shallow), top(SE, shallow)
    m.quad(cw, ce, ne, nw, ROOF)
    m.tri(cw, tip, se, ROOF)
    m.tri(cw, se, ce, ROOF)

    # South wall, with the diagonal cut rising to the river corner.
    b, a, c = (*SE, SOFF), (*CUT, SOFF), (*CUT, CUT_Z)
    fan(m, [b, se, tip, c, a], ZINC)
    # East gable.
    fan(m, [(*SE, SOFF), (*NE, SOFF), ne, ce, se], ZINC)
    # North wall above the balcony, then its solid east end.
    bay = (BAY, north(BAY))
    ez = steep(*bay)
    m.quad((*NE, HEAD), (*NW, HEAD), nw, ne, SEAM)
    m.quad((*NE, SOFF), (*bay, SOFF), (*bay, HEAD), (*NE, HEAD), SEAM)
    # West wall over the terrace, stopping behind the balcony.
    back = (-2.0, 5.1)
    inner = (*INNER, INNER_Z)
    west = steep(*INNER)
    m.quad((*back, FLOOR), (*INNER, FLOOR), (*INNER, HEAD), (*back, HEAD), ZINC)
    fan(m, [(*INNER, HEAD), inner, (*INNER, west), nw, (*NW, HEAD)], ZINC)
    m.tri(inner, cw, (*INNER, west), ZINC)
    m.tri(inner, tip, cw, ZINC)
    # Folded copper underside of the prow.
    m.tri(inner, c, tip, COPPER)
    # Balcony recess: timber wall, ceiling and east return.
    far = (BAY, north(BAY)-1.8)
    m.quad((*far, FLOOR), (*back, FLOOR), (*back, HEAD), (*far, HEAD), WOOD)
    m.quad((*NW, HEAD), (*bay, HEAD), (*far, HEAD), (*back, HEAD), SOFFIT)
    m.quad((*bay, FLOOR), (*far, FLOOR), (*far, HEAD), (*bay, HEAD), ZINC)
    # Underside of the overhang.
    m.cap([CUT, INNER, back, far, bay, NE, SE][::-1], SOFF, SOFFIT)

    if m.detail:
        for p, q in ((nw, ne), (tip, se), (se, ce), (ce, ne), (nw, cw), (cw, tip)):
            m.beam(p, q, .09, TRIM, 4)


def river_corner(m):
    """Glazed watch room and lounge on the diagonal below the prow."""
    w = m.wall(INNER, CUT)
    m.quad((*INNER, SOFF), (*CUT, SOFF), (*CUT, CUT_Z), (*INNER, INNER_Z), ZINC)
    span = w.length
    n = 7
    for i in range(n):
        s = .5+(span-1)*(i+.5)/n
        pane(m, w, s, h(7.45), (span-1)/n-.12, 2.4, i in (1, 4))
    for i, s in enumerate((1.7, 4.3, 8.6)):
        pane(m, w, s, h(10.9), 2.1, 1.55, i == 2, 2)
    # Thin balcony with a clear rail.
    a, b = w.xy(.2, .85), w.xy(span-.6, .85)
    m.prism([w.xy(.2, .02), a, b, w.xy(span-.6, .02)], SOFF, h(7.15), ZINC, bottom=True)
    fence(m, [w.xy(.2, .8), w.xy(span-.6, .8)], h(7.15), 1.6)
    if m.detail:
        x, y, z = (sum(v)/3 for v in zip((*INNER, INNER_Z), (*CUT, CUT_Z), (*TIP, h(19.8))))
        m.box(x, y-.25, z-.35, .5, .3, .25, lit("ffd9a0"))


def openings(m):
    w = m.wall(TIP, SE)
    k = w.length/(SE[0]-TIP[0])
    at = lambda x: (x-TIP[0])*k
    for x, z, wide, on in ((9.5,16.35,2.1,False), (14.9,14.15,2,True), (20.7,12.1,1.95,False),
                           (13.7,11.5,1.9,False), (14.9,9.35,1.9,True), (16.7,7.75,1.9,False),
                           (22.3,8.95,2,False), (22.5,14.8,1.9,False)):
        pane(m, w, at(x), h(z), wide, .52, on)
    pane(m, w, at(8.35), h(10.75), 2, 2.05, True, 2)
    pane(m, w, at(8.8), h(7.45), 2.9, 2.4, False, 3)

    e = m.wall(SE, NE)
    pane(m, e, 2.75, h(7.15), 4.6, 2.6, False, 4)
    pane(m, e, 6.2, h(11.3), 3.2, .85, False, 3)
    pane(m, e, 1.05, h(14.8), 1.9, .52)

    n = m.wall(NE, NW)
    k = n.length/(NE[0]-NW[0])
    at = lambda x: (NE[0]-x)*k
    for i, x in enumerate((16, 11.5, 9.4, 6.2, 2.3, -.5)):
        pane(m, n, at(x), h(11.25), .75, .85, i == 3)
    pane(m, n, at(21.7), h(8.2), .75, .85)
    b = m.wall((BAY, north(BAY)-1.8), (-2.0, 5.1))
    for x, wide, on in ((14.6,2.4,True), (10.8,1.3,False), (4.4,1.3,False), (2.5,1.3,False)):
        pane(m, b, BAY-x, FLOOR+.7, wide, 1.7, on, 2)

    # Louvre over the plant, flush in the steep roof plane.
    def on(x, y, up): return x, y, steep(x, y)+up
    m.quad(on(-.7,-1.2,.05), on(4.2,-1.2,.05), on(4.2,2.7,.05), on(-.7,2.7,.05), metal("59656f"))
    if m.detail:
        for i in range(9):
            y = -1+.44*i
            m.quad(on(-.6,y,.09), on(4.1,y,.09), on(4.1,y+.14,.09), on(-.6,y+.14,.09), TRIM)
    for x in (13.6, 14.4, 15.2):
        z = steep(x, 4.8)
        m.column(x, 4.8, z-.15, .1, 1.05, TRIM, 6 if m.detail else 4)


def base(m):
    """Block ground floor, set back below the zinc, and the low river wing."""
    wing, mouth = (-12.1, 7.45), (-3, -2.6)
    end = (21.8, north(21.8))
    corner = (21.8, -2.6)
    foot = [mouth, (8, -4.9), corner, end, wing]
    for a, b in ((mouth, foot[1]), (foot[1], corner), (corner, end)):
        m.quad((*a, DECK), (*b, DECK), (*b, SOFF), (*a, SOFF), BLOCK)
    bay = (BAY, north(BAY))
    top = h(8.2)
    m.quad((*end, DECK), (*bay, DECK), (*bay, SOFF), (*end, SOFF), SEAM)
    m.quad((*bay, DECK), (*wing, DECK), (*wing, top), (*bay, top), SEAM)
    m.quad((*wing, DECK), (*mouth, DECK), (*mouth, top), (*wing, top), ZINC)
    # Terrace floor and the inner faces of its parapet.
    ni, wi, mi = (BAY, north(BAY)-.25), (-11.45, 7.17), (-2.75, -2.25)
    m.cap([mi, INNER, (-2.0,5.1), (BAY,north(BAY)-1.8), ni, wi], FLOOR, "bdb9ae")
    for a, b in ((wi, ni), (mi, wi)):
        m.quad((*a, FLOOR), (*b, FLOOR), (*b, top), (*a, top), SOFFIT)
    m.quad((*wing, top), (*wi, top), (*ni, top), (*bay, top), TRIM)
    m.quad((*wing, top), (*mouth, top), (*mi, top), (*wi, top), TRIM)

    # Apparatus door and side door on the street end.
    e = m.wall(corner, end)
    e.panel(3.6, DECK+.02, 3.7, 3.75, RED, .06)
    e.panel(6.6, DECK+.02, 1.1, 3.4, metal("8b9294"), .06)
    if m.detail:
        for i in range(1, 6):
            e.panel(3.6, DECK+.62*i, 3.7, .05, "93191f", .09)
        for s in (1.45, 5.75):
            m.column(*e.xy(s, .6), DECK, .12, 1.1, "e2b531", 6)
    s = m.wall(mouth, foot[1])
    for i in range(3):
        pane(m, s, 1.1+1.5*i, DECK+.3, 1.35, 3.1, i == 1)
    pane(m, s, 8.2, DECK+.15, 1.2, 2.4)
    s = m.wall(foot[1], corner)
    pane(m, s, 5.4, DECK+1.7, 1.6, .6, True)
    # Glazed vehicle bay toward the north.
    n = m.wall(end, wing)
    for i in range(4):
        pane(m, n, 4.2+1.3*i, DECK+.45, 1.2, 3.4, i == 2)
    for x, z in ((7, 3.8), (1, 2)):
        pane(m, n, 21.8-x, DECK+z, .8, .8)

    # Security lights on the street gable.
    for y in (-3.3, 5.3):
        if m.detail:
            m.box(23.85, y, h(9.9), .5, .45, .22, lit("ffe3b8"))
        m.light(24.6, y, h(9.6), 9, "ffd9a6")
    m.light(6, -6.8, h(5.6), 8, "ffd2a0")


def cluster(m, x, y, top):
    """A dolphin of driven timber piles, banded near the head."""
    if m.detail:
        for i in range(6):
            a = tau*i/6
            m.column(x+.62*cos(a), y+.62*sin(a), -.6, .33, top+.6-.1*(i%3), TIMBER, 6, cap="6f654e")
        m.column(x, y, top-1.05, 1.0, .16, "6c7072", 8, cap=False)
    else:
        m.column(x, y, -.6, .92, top+.6, TIMBER, 6)


def screen(m, a, b, top=3.1):
    """Timber wave screen on pipe piles."""
    w = m.wall(a, b)
    w.box(w.length/2, -.6, w.length, .35, top+.6, TIMBER)
    if m.detail:
        w.box(w.length/2, top, w.length+.1, .6, .16, "b5a57c")
    n = round(w.length/4.6)
    for i in range(n):
        x, y = w.xy(w.length*(i+.5)/n, -.75)
        m.column(x, y, -.6, .4, top+.35, "6d6a62", 8 if m.detail else 4, cap="d5d3ca")


def pier(m):
    for ring in (PIER, FINGER):
        m.prism(ring, DECK-.55, DECK, FASCIA, cap=pavement(CONCRETE), bottom=True)
    # Street apron.
    a, b, c, d = (30.5,-6.5), (36.3,-6.85), (36.95,4.5), (30.5,4.88)
    m.quad((*a,DECK), (*b,SHORE), (*c,SHORE), (*d,DECK), pavement(CONCRETE))
    for p, q, zp, zq in ((a, b, DECK, SHORE), (c, d, SHORE, DECK)):
        m.quad((*p,zp-.55), (*q,zq-.55), (*q,zq), (*p,zp), FASCIA)
    for x in range(-61, 30, 6 if m.detail else 12):
        if x < -12:
            y = 6.7-.0651*(x+63.5)
            ys = (y+.6, 9.7-.0588*(x+63.2))
        else:
            ys = (-4.6 if x > 15 else -2.7, 4.6)
        for y in ys:
            m.column(x, y, -.8, .38, DECK+.25, PILE, 6 if m.detail else 4, cap=False)
    screen(m, (-14.7,-8.4), (-16.1,-25.2))
    screen(m, (-16.1,-25.2), (7.6,-26.5))
    screen(m, (-1.2,9.45), (-22,10.5))
    for x, y in ((-66,6.8), (-65.6,11), (-55.4,11.4), (-55.6,4.9), (-43,11), (-43.1,3.9),
                 (-30,10.2), (-31.4,3.2), (-14.8,.9)):
        cluster(m, x, y, h(4.2)+.4)

    # Floating dock and its single truss gangway.
    m.prism(FLOATS, -.1, FLOAT, "8f8b82", cap="b9b4a8")
    a, b = (4.6,-6.6,DECK+.06), (17.6,-8.7,FLOAT+.1)
    w = m.wall(a[:2], b[:2])
    side = lambda t, o, up: (*w.xy(w.length*t, o), a[2]+(b[2]-a[2])*t+up)
    m.quad(side(0,.65,0), side(1,.65,0), side(1,-.65,0), side(0,-.65,0), "c9cccb")
    for o in (-.65, .65):
        m.beam(side(0,o,1.05), side(1,o,1.05), .07, RAIL, 4)
        if m.detail:
            m.beam(side(0,o,0), side(1,o,0), .07, RAIL, 4)
            for i in range(9):
                m.beam(side(i/8,o,0), side(i/8,o,1.05), .035, RAIL, 3)
                if i < 8:
                    m.beam(side(i/8,o,0), side((i+1)/8,o,1.05), .03, RAIL, 3)
    for x, y in ((4.4,-9.6), (13.5,-10.2), (22.8,-10.6)):
        m.column(x, y, -.6, .28, 3.6, "4d4a45", 8 if m.detail else 4)

    fence(m, [(24,5.0), (30.3,4.65)], DECK)
    fence(m, [(17.5,-5.3), (20.7,-5.7), (30.3,-6.3)], DECK)
    fence(m, [(-12,7.35), (-63,10.3), (-63.3,6.9), (-36,5.15)], DECK, 3)
    fence(m, [(-12.1,-.8), (-12.1,-3.0), (-3.2,-3.6)], DECK)
    # Flagpole beside the gate.
    x, y = 29.4, 3.6
    m.beam((x,y,DECK), (x,y,DECK+8.2), .07, RAIL, 6 if m.detail else 3)
    z = DECK+6.7
    rows = 7 if m.detail else 1
    for i in range(rows):
        t = 1.3/rows
        tint = "b63139" if i%2 == 0 else "eeeae1"
        p, q = (x+.08,y,z+t*i), (x+2.1,y+.35,z+t*i)
        p2, q2 = (*p[:2],p[2]+t), (*q[:2],q[2]+t)
        m.quad(p, q, q2, p2, tint)
        m.quad(q, p, p2, q2, tint)
    for o in (-.02, .02):
        c = [(x+.08,y+o,z+.62), (x+.95,y+.15+o,z+.62), (x+.95,y+.15+o,z+1.3), (x+.08,y+o,z+1.3)]
        m.quad(*(c if o < 0 else c[::-1]), "35476e")
    # Lamps along the mooring finger.
    for x in (-50, -36, -20):
        y = 9.8-.0588*(x+63.2)
        if m.detail:
            m.beam((x,y,DECK), (x,y,DECK+4), .06, RAIL, 4)
            m.box(x, y-.3, DECK+4, .25, .8, .1, warm("ffe0b0"))
        m.light(x, y-.5, DECK+3.8, 6, "ffd2a0")


def build(m):
    shell(m)
    river_corner(m)
    openings(m)
    base(m)
    pier(m)
