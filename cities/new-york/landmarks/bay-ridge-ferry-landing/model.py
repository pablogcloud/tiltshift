"""Bay Ridge ferry landing. A floating barge with a ribbed fabric canopy,
moored between steel piles and joined to the pier by a hinged truss gangway.

Local x runs along the barge toward the Brooklyn shore, y away from the pier.
Heights are above the river. The pier itself stays with the survey map, which
draws its deck close to the water, so the gangway sits lower than in life.
"""
from math import cos, pi, sin
from art import lit, metal, water

L, W = 27.5, 11.1          # surveyed barge
DECK = .95                 # barge deck above the water
PIER = 1.05                # gangway height at the pier
FLAT = .16                 # just above the pier deck drawn by the map
EDGE = -29.45              # surveyed north edge of the pier
GX, GW = 2.75, 3.3         # gangway centre line and width

HULL = "8d9698"
RUB = "3a3f41"
FLOOR = "9a938b"
TREAD = "c9c1b0"
STEEL = metal("aab2b4")
FRAME = metal("7f898c")
WHITE = "eff1ee"
SHELL = "f4f4ef"
UNDER = "d5d8d4"
PILE = "33383a"
CAP = "e4e6e2"
RIVER = water("2f8fbb")    # covers bare ground left where the survey deck is cut
CABINET = "9da5a6"

# Canopy: eight fabric bays between arched ribs.
X0, X1, BAYS = -12, 11.6, 8
Y0, Y1 = -5.75, 3.55
EAVE, CROWN = DECK+2.75, DECK+4.35

PLACE = dict(name="Bay Ridge Ferry Landing", at=[-74.038116, 40.639855], angle=-21.8,
             group="attraction", order=60, anchor=[0, -1, 6.5],
             view=[1, -5, 2, 19.45, 58, 205], detail=60,
             area=[(-14, -5.8), (.9, -5.8), (.9, -29), (4.6, -29), (4.6, -5.8), (14, -5.8), (14, 5.8), (-14, 5.8)],
             clear=[[0, 0, 30, 13], [GX, -17, 4.2, 24]],
             pierCut=[[0, 0, 29, 12.6], [GX, -17.35, 4.4, 24.1]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def railing(m, a, b, h=1.08):
    """Pipe rail with posts and two taut lines."""
    up = lambda p, z: (p[0], p[1], p[2]+z)
    m.beam(up(a, h), up(b, h), .04 if m.detail else .06, STEEL, 4 if m.detail else 3)
    if m.detail:
        length = sum((q-p)**2 for p, q in zip(a, b))**.5
        n = max(1, round(length/1.9))
        for z in (.36, .7):
            m.wire(up(a, z), up(b, z), .014, STEEL)
        for i in range(n+1):
            x, y, z = mix(a, b, i/n)
            m.box(x, y, z, .07, .07, h, STEEL, bottom=False)


def barge(m):
    m.box(0, 0, -.6, L, W, DECK+.6, HULL, top=FLOOR, bottom=False)
    # Timber and rubber rubbing strip, clear of the hull face.
    for s in (-1, 1):
        m.box(0, s*(W/2+.09), DECK-.42, L+.3, .18, .3, RUB)
        m.box(s*(L/2+.09), 0, DECK-.42, .18, W, .3, RUB)
    # Four fender panels on the boarding side.
    for x in (-12.4, -4, 2.6, 12.2):
        m.box(x, W/2+.42, -.4, 1.25, .46, DECK+1, RUB, top="6b7274", bottom=False)
    z = DECK
    gates = (-8.7, 8.7)
    # Rails leave the two boarding gates and the gangway landing open.
    for y, stops in ((W/2-.25, (-L/2+.25, gates[0]-1.1, gates[0]+1.1, gates[1]-1.1, gates[1]+1.1, L/2-.25)),
                     (-W/2+.25, (-L/2+.25, GX-GW/2, GX+GW/2, L/2-.25))):
        for a, b in zip(stops[::2], stops[1::2]):
            railing(m, (a, y, z), (b, y, z))
    for s in (-1, 1):
        x = s*(L/2-.25)
        railing(m, (x, -W/2+.25, z), (x, W/2-.25, z))
    # Boarding gates: portal frames and short ramps to the edge.
    for x in gates:
        for s in (-1, 1):
            m.box(x+s*1.1, W/2-.3, z, .2, .2, 2.9, WHITE, bottom=False)
            m.box(x+s*1.1, W/2-.98, z+2.7, .2, 1.16, .2, WHITE)
        m.box(x, W/2-.3, z+2.9, 2.4, .2, .2, WHITE)
        m.box(x, W/2-1.5, z, 1.9, 2.4, .22, TREAD, bottom=False)
    if m.detail:
        # Queue rails, benches and equipment cabinets under the canopy.
        for y in (.9, 2.4):
            railing(m, (-6.4, y, z), (6.4, y, z))
        for x in (-9.6, -6.6, -3.6):
            m.box(x, -3.7, z+.42, 2.2, .5, .08, STEEL)
            for s in (-1, 1):
                m.box(x+s*.85, -3.7, z, .08, .42, .42, FRAME, bottom=False)
        for x, w in ((6.1, .9), (7.4, 1.1), (9.4, .8)):
            m.box(x, -4.55, z, w, .7, 1.75, CABINET, bottom=False)
        for x in (-L/2+.8, L/2-.8):
            for y in (-W/2+.9, W/2-.9):
                m.column(x, y, z, .14, .42, RUB, 6)


def canopy(m):
    n = 8 if m.detail else 6            # facets across the arch
    sub = 2 if m.detail else 1          # fabric dips between ribs
    step = (X1-X0)/BAYS/sub
    yc, half = (Y0+Y1)/2, (Y1-Y0)/2

    def section(x, dip):
        return [(x, yc-half*cos(pi*j/n), EAVE+(CROWN-EAVE)*sin(pi*j/n)**.85-dip*(.35+.65*sin(pi*j/n)))
                for j in range(n+1)]
    rows = [section(X0+step*i, .2 if i % sub else 0) for i in range(BAYS*sub+1)]
    for a, b in zip(rows, rows[1:]):
        for j in range(n):
            m.quad(a[j], b[j], b[j+1], a[j+1], SHELL)
            # Same diagonal as the fabric above, set inside it.
            m.quad(*[(x, yc+(y-yc)*.98, z-.1) for x, y, z in (b[j+1], b[j], a[j], a[j+1])], UNDER)
    ribs = range(BAYS+1) if m.detail else (0, BAYS)
    for i in ribs:
        path = [(min(max(x, X0+.08), X1-.08), yc+(y-yc)*.965, z-.17) for x, y, z in rows[i*sub]]
        m.rail(path, .065, FRAME, 4 if m.detail else 3)
    for y in (Y0+.1, Y1-.1):
        m.beam((X0, y, EAVE-.22), (X1, y, EAVE-.22), .08, FRAME, 4)
    # Posts in two lines, each opening into a pair of struts.
    for i in range(0, BAYS+1, 1 if m.detail else 4):
        x = min(max(X0+(X1-X0)*i/BAYS, X0+.15), X1-.15)
        if i % 2 and m.detail:
            continue
        for s, y in ((-1, Y0+1.35), (1, Y1-1.35)):
            m.column(x, y, DECK, .1, 2.35, FRAME, 6 if m.detail else 4, cap=False)
            m.beam((x, y, DECK+2.3), (x, y+s*1.2, EAVE-.2), .06, FRAME, 4 if m.detail else 3)
            m.beam((x, y, DECK+2.3), (x, y-s*1.5, EAVE+.95), .06, FRAME, 4 if m.detail else 3)
    # Small luminaires along the ridge, not a glowing roof.
    for i in range(4):
        x = X0+(X1-X0)*(i+.5)/4
        m.box(x, yc, CROWN-.55, .9, .16, .08, lit("ffe6bd"))
        m.light(x, yc, DECK+2.6, 5.5, "ffd9a0")


def gangway(m):
    far = (GX, -W/2+1.1, DECK+.14)
    near = (GX, EDGE-.15, PIER+.05)
    def at(s, t, h=0):
        x, y, z = mix(near, far, t)
        return x+s, y, z+h
    half = GW/2-.12
    m.quad(at(-half, 0), at(half, 0), at(half, 1), at(-half, 1), TREAD)
    m.quad(at(-half, 1, -.16), at(half, 1, -.16), at(half, 0, -.16), at(-half, 0, -.16), FRAME)
    bays = 14
    for s in (-half, half):
        for h, r in ((-.08, .1), (1.2, .075)):
            m.beam(at(s, 0, h), at(s, 1, h), r, STEEL, 4)
        for i in range(bays+1 if m.detail else 0):
            m.beam(at(s, i/bays, 0), at(s, i/bays, 1.2), .04, STEEL, 4)
        k = bays if m.detail else 7
        for i in range(k):
            m.beam(at(s, i/k, 0 if i % 2 else 1.2), at(s, (i+1)/k, 1.2 if i % 2 else 0),
                   .035 if m.detail else .05, STEEL, 3)
        if m.detail:
            t = s*.93
            m.wire(at(t, 0, .9), at(t, 1, .9), .02, STEEL)
    if m.detail:
        for i in range(1, 28):
            t = i/28
            m.quad(at(-half+.15, t-.0025, .02), at(half-.15, t-.0025, .02),
                   at(half-.15, t+.0025, .02), at(-half+.15, t+.0025, .02), "aaa293")
    # River under the span, and a short entry ramp down to the map's pier deck.
    m.quad((GX-2.3, EDGE+.02, .2), (GX+2.3, EDGE+.02, .2), (GX+2.3, -W/2+.1, .2), (GX-2.3, -W/2+.1, .2), RIVER)
    a, b, top = EDGE-.1, EDGE-4.6, PIER+.03
    l, r = GX-GW/2, GX+GW/2
    m.quad((l, b, FLAT), (r, b, FLAT), (r, a, top), (l, a, top), TREAD)
    m.tri((r, b, FLAT), (r, a, FLAT-.1), (r, a, top), "8b8f8d")
    m.tri((l, a, FLAT-.1), (l, b, FLAT), (l, a, top), "8b8f8d")
    for x in (l+.08, r-.08):
        railing(m, (x, b+.2, FLAT), (x, a, top))
    # Independent support and entry posts beside the pier.
    m.box(GX, EDGE+.75, PIER-.6, GW+.9, .9, .42, "8b8f8d")
    for s in (-1, 1):
        m.column(GX+s*1.5, EDGE+.75, -1.2, .27, PIER+.65, PILE, 8 if m.detail else 5, cap=False)
        m.box(GX+s*(GW/2+.12), EDGE+.3, PIER-.3, .2, .2, 2.7, FRAME)
        m.light(GX+s*(GW/2+.12), EDGE+.3, PIER+2.45, 4.5, "ffd9a0", True)


def moorings(m):
    # Four guide piles hold the barge. Two free piles stand off its north side.
    for x, y in ((-14.75, 3.5), (-14.75, -4), (14.75, 3.5), (14.75, -4)):
        m.column(x, y, -1.2, .46, 8.4, PILE, 12 if m.detail else 7, cap=CAP)
        s = 1 if x > 0 else -1
        for d in (-.62, .62):
            m.box(s*(L/2+.8), y+d, DECK-.2, 1.6, .16, .3, STEEL)
        m.box(s*(L/2+1.62), y, DECK-.2, .16, 1.4, .3, STEEL)
    for x, y in ((1.4, 17.2), (1.2, 22.6)):
        m.column(x, y, -1.2, .46, 7.2, PILE, 12 if m.detail else 7, cap=CAP)


def build(m):
    barge(m)
    canopy(m)
    gangway(m)
    moorings(m)
