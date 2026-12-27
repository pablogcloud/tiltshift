"""DUMBO/Fulton Ferry landing, the floating NYC Ferry berth opened in June 2021.

Local x runs from the river end of the barge toward the old Fulton Ferry pier.
Local y points upriver, to the two bow-loading slips and Brooklyn Bridge.
The timber pier itself belongs to the city survey and is not drawn here.
Heights are above the river. The map draws the pier deck almost level with the
water, so the barge and gangway sit lower than their true height to meet it.
"""
from math import hypot, pi, sin
from art import lit, metal

HX, HY = 16.76, 4.88      # half length and width of the surveyed barge
DECK = .85                # barge deck
SHORE = .8                # fixed landing beside the pier
# Edge the surveyed gangway shares with the pier, north and south corners.
EDGE_N, EDGE_S = (33.8, 1.53), (34.78, -1.87)
GW, GE = 14.6, 31.7       # gangway ends
GY, GH = -.17, 1.5        # gangway centre line and half width
SLIPS = (-9.2, 7.6)       # boarding ramp centres

HULL = metal("4b545a")
PLATE = "a3a7a8"
UPPER = "b9bcbb"
GRATE = "d0c3a6"
ALLOY = metal("d3d8da")
GALV = metal("a7afb3")
GATE = metal("8398aa")
MESH = "b4bcc0"
PILE = "34383b"
FENDER = "26292c"
CAP = "d9dcda"
PANEL = "2d4266"
SAFETY = "e2b93f"
FLOAT = "c8663f"
CONCRETE = "cfcabd"

PLACE = dict(name="DUMBO Ferry Landing", at=[-73.99566956, 40.70363796], angle=-36.38,
             group="attraction", order=40, detail=60, anchor=[0, 0, 5],
             view=[7, 9, 2, 19.35, 60, -70],
             area=[(-17, -5.2), (17, -5.2), (17, -2), (34.7, -2), (33.8, 1.6), (17, 1.6), (17, 5.2), (-17, 5.2)],
             clear=[[(-17, -5.2), (17, -5.2), (17, 5.2), (-17, 5.2)]],
             pierCut=[[0, 0, 2*HX+.3, 2*HY+.3],
                      [(16.7, -1.95), EDGE_S, EDGE_N, (16.7, 1.62)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def railing(m, a, b, z, h=1.07):
    """Galvanized posts and pipe rails with a mesh infill drawn as fine lines."""
    length = hypot(b[0]-a[0], b[1]-a[1])
    m.beam((*a, z+h), (*b, z+h), .045 if m.detail else .08, GALV, 4 if m.detail else 3)
    n = max(1, round(length/(1.7 if m.detail else 5)))
    for i in range(n+1):
        x, y = mix(a, b, i/n)
        m.box(x, y, z, .08, .08, h, GALV, bottom=False, top=False)
    if m.detail:
        for t in (.14, .38, .62, .86):
            m.wire((*a, z+h*t), (*b, z+h*t), .012, MESH)


def truss(m, along, lo, hi, z0, z1, side, height, n, arch=0, axis="x"):
    """One side truss of a gangway or ramp, with an optional bowed top chord."""
    def pt(t, top):
        z = z0+(z1-z0)*t+(height*(.62+.38*sin(pi*t)) if arch else height)*top
        s = lo+(hi-lo)*t
        return (s, along+side, z) if axis == "x" else (along+side, s, z)
    m.beam(pt(0, 0), pt(1, 0), .1, ALLOY, 4)
    path = [pt(i/n, 1) for i in range(n+1)]
    for a, b in zip(path, path[1:]):
        m.beam(a, b, .075, ALLOY, 4 if m.detail else 3)
    for i in range(n+1):
        if m.detail or i in (0, n):
            m.beam(pt(i/n, 0), pt(i/n, 1), .045, ALLOY, 4)
    if m.detail:
        for i in range(n):
            j = (i, i+1) if i < n/2 else (i+1, i)
            m.beam(pt(j[0]/n, 1), pt(j[1]/n, 0), .035, ALLOY, 3)


def slab(m, corners, thick, top, side):
    """Sloping deck through four counterclockwise points."""
    low = [(x, y, z-thick) for x, y, z in corners]
    m.quad(*corners, top)
    m.quad(*low[::-1], side)
    for i in range(4):
        j = (i+1) % 4
        m.quad(low[i], low[j], corners[j], corners[i], side)


def pile(m, x, y, top, fender=False):
    n = 14 if m.detail else 7
    m.column(x, y, -1, .46, top+.75, PILE, n, cap=False)
    m.column(x, y, top-.25, .47, .25, CAP, n, .2)
    if fender:
        # Donut fender riding on the monopile, shoulders tapered to the pile.
        m.column(x, y, -.8, .94, 3.1, FENDER, n, cap=False)
        m.column(x, y, 2.3, .94, .38, FENDER, n, .52)


def lamp(m, x, y, z=DECK, h=3.9, turn=1):
    m.column(x, y, z, .07, h, GALV, 6 if m.detail else 4, .05, cap=False)
    m.box(x, y+turn*.3, z+h, .3, .8, .1, GALV)
    m.box(x, y+turn*.38, z+h-.05, .22, .5, .05, lit("ffe6bd"), top=False)
    m.light(x, y+turn*.38, z+h-.15, 9, "ffd09a", True)


def barge(m):
    ring = [(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)]
    m.prism(ring, -.6, DECK, HULL, PLATE)
    # Rubbing strake just proud of the hull.
    for y in (-HY-.06, HY+.06):
        m.box(0, y, DECK-.3, 2*HX, .12, .2, FENDER)
    for x in (-HX-.06, HX+.06):
        m.box(x, 0, DECK-.3, .12, 2*HY, .2, FENDER)
    # Slightly raised waiting deck between the ramps, off the working edges.
    m.box(-.8, .1, DECK, 13.4, 5.2, .14, UPPER, bottom=False)
    if m.detail:
        for x in (-7.5, 5.9):
            m.box(x+(-.12 if x < 0 else .12), .1, DECK, .2, 5.2, .07, SAFETY, bottom=False)
        # Mooring bitts, a deck hatch and orange floats along the slip edge.
        for x in (-15.4, -13.6, 11.2, 15.3):
            for d in (-.22, .22):
                m.column(x+d, HY-.55, DECK, .12, .45, FENDER, 7)
        m.box(-12.9, -1.6, DECK, 1.1, 1.1, .1, GALV, bottom=False)
        for x in (-1.6, -.4):
            m.box(x, 3.9, DECK, .75, .55, .5, FLOAT, bottom=False)
        m.box(2.5, 3.8, DECK, 1.7, .6, .95, GALV, bottom=False)
    # Rails leave gaps for both ramps and the gangway.
    railing(m, (-HX+.15, -HY+.15), (HX-.15, -HY+.15), DECK)
    railing(m, (-HX+.15, -HY+.15), (-HX+.15, HY-.15), DECK)
    railing(m, (HX-.15, -HY+.15), (HX-.15, GY-GH-.2), DECK)
    railing(m, (HX-.15, GY+GH+.2), (HX-.15, HY-.15), DECK)
    stops = [-HX+.15]+[s+d for s in SLIPS for d in (-2.6, 2.6)]+[HX-.15]
    for a, b in zip(stops[::2], stops[1::2]):
        railing(m, (a, HY-.15), (b, HY-.15), DECK)
    for x, y, t in ((-15.7, -4.3, 1), (-1, -4.3, 1), (12.4, -4.3, 1)):
        lamp(m, x, y, turn=t)


def ramp(m, x):
    """Hinged bow-loading ramp between two lifting frames."""
    y0, y1, z0, z1 = -1.3, 6.9, DECK+.2, DECK+1.15
    w = .95
    slab(m, [(x-w, y0, z0), (x+w, y0, z0), (x+w, y1, z1), (x-w, y1, z1)], .16, GRATE, ALLOY)
    slab(m, [(x-w, y0-1, DECK+.03), (x+w, y0-1, DECK+.03), (x+w, y0, z0), (x-w, y0, z0)], .03, GRATE, ALLOY)
    for s in (-1, 1):
        truss(m, x, y0, y1, z0, z1, s*(w+.08), 1.12, 6, axis="y")
        # Galvanized lifting frame, braced back to the deck.
        p = x+s*1.75
        m.box(p, HY-.35, DECK, .2, .2, 2.7, GALV, bottom=False)
        m.box(p, HY-1.75, DECK, .16, .16, 1.5, GALV, bottom=False)
        m.beam((p, HY-1.75, DECK+1.45), (p, HY-.35, DECK+2.6), .08, GALV, 4)
        if m.detail:
            m.box(p+s*.42, HY-.35, DECK, .16, .16, 1.9, GALV, bottom=False)
            m.beam((p+s*.42, HY-.35, DECK+1.85), (p, HY-.35, DECK+2.6), .06, GALV, 4)
            m.beam((p, HY-1.75, DECK+.1), (p, HY-.35, DECK+1.6), .05, GALV, 3)
            m.wire((p, HY-.35, DECK+2.6), (x+s*(w+.08), y1-.5, z1), .02, MESH)
        # Rubber bumpers against the bow.
        m.box(x+s*2.1, HY+.28, -.3, .7, .44, 1.35, FENDER)
    m.box(x, HY-.35, DECK+2.6, 3.7, .2, .2, GALV)


def gangway(m):
    z0, z1 = DECK+.22, SHORE+.14
    lo, hi = GY-GH, GY+GH
    slab(m, [(GW, lo, z0), (GE, lo, z1), (GE, hi, z1), (GW, hi, z0)], .16, GRATE, ALLOY)
    slab(m, [(GW-1.1, lo, DECK+.03), (GW, lo, z0), (GW, hi, z0), (GW-1.1, hi, DECK+.03)], .03, GRATE, ALLOY)
    slab(m, [(GE, lo, z1), (GE+.7, lo, SHORE+.02), (GE+.7, hi, SHORE+.02), (GE, hi, z1)], .02, GRATE, ALLOY)
    for s in (-1, 1):
        truss(m, GY, GW, GE, z0, z1, s*(GH+.08), 1.55, 12 if m.detail else 6, arch=1)
        if m.detail:
            y = GY+s*(GH-.1)
            m.beam((GW, y, z0+.92), (GE, y, z1+.92), .03, GALV, 4)
    # Low handrail lights along the walk.
    for i in range(3):
        t = (i+.5)/3
        x, z = GW+(GE-GW)*t, z0+(z1-z0)*t
        m.box(x, hi-.06, z+.8, .5, .06, .07, lit("ffe6bd"))
        m.light(x, hi-.2, z+.85, 4.5, "ffd09a")


def landing(m):
    """Small pile-supported platform at the pier edge, with the boarding gate."""
    ring = [(GE+.1, -1.95), EDGE_S, EDGE_N, (GE+.1, 1.62)]
    m.prism(ring, SHORE-.4, SHORE, CONCRETE, CONCRETE, bottom=True)
    for y in (-1.3, 1):
        m.column(GE+.75, y, -1, .22, SHORE+.7, PILE, 8 if m.detail else 5, cap=False)
    x0, x1, h = GE+.45, 33.75, 2.9
    for y in (-1.72, 1.38):
        for x in (x0, x1):
            m.box(x, y, SHORE, .16, .16, h, GATE, bottom=False)
        for z in (.12, 1.45, h-.14):
            m.beam((x0, y, SHORE+z), (x1, y, SHORE+z), .05, GATE, 4)
        if m.detail:
            m.beam((x0, y, SHORE+.12), (x1, y, SHORE+1.45), .035, GATE, 3)
            for i in range(1, 7):
                x = x0+(x1-x0)*i/7
                m.wire((x, y, SHORE+.12), (x, y, SHORE+h-.14), .01, MESH)
            for i in range(1, 9):
                z = SHORE+.12+(h-.26)*i/9
                m.wire((x0, y, z), (x1, y, z), .01, MESH)
    for x in (x0, x1):
        m.box(x, -.17, SHORE+h-.16, .16, 3.1, .16, GATE)
    # Blank sign pylon and panel. No lettering.
    m.box(x1+.05, 1.38, SHORE, .3, .3, h+.15, GATE, bottom=False)
    m.box(x1-.6, 1.5, SHORE+1, .85, .06, 1.6, PANEL)
    m.box(x0+.75, -.17, SHORE+h-.22, .5, 1.4, .06, lit("ffe6bd"))
    m.light(x0+.75, -.17, SHORE+h-.3, 7, "ffd09a")


def moorings(m):
    # Six anchor piles in steel collars, then seven fender monopiles.
    for x, y in ((-HX-.75, .4), (-HX-.75, -3.7), (-13.6, HY+.75), (14.2, HY+.75),
                 (-3.9, -HY-.75), (7.1, -HY-.75)):
        pile(m, x, y, 7.4)
        side = abs(y) > HY
        cx, cy = (x, y-(.35 if y > 0 else -.35)) if side else (x+.35, y)
        m.box(cx, cy, DECK-.12, 1.5 if side else .7, .7 if side else 1.5, .22, GALV)
    for x, y in ((-16.4, 17.5), (-16.4, 26.5), (0, 17.5), (0, 26.5), (0, 35.5), (16.4, 17.5), (16.4, 26.5)):
        pile(m, x, y, 8.2, True)


def build(m):
    barge(m)
    for x in SLIPS:
        ramp(m, x)
    gangway(m)
    landing(m)
    moorings(m)
