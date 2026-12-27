"""Brooklyn Navy Yard ferry landing, off the outer end of Dock 72.

A spud-moored steel barge with two bow-loading ramps, a trussed gangway from
the Dock 72 promenade and white-sleeved mooring piles. Local x runs along the
barge toward the northeast, y out toward the river. Heights are above the map
water. The only shore piece is a small abutment that eases the gangway down
to the map's flat promenade.
"""
from math import atan2, hypot
from art import glass, lit, metal

L, W = 13.7, 5.3        # half length and half width from the city survey
DECK = .95              # floating deck
QUAY = 1.25             # top of the gangway where it meets the promenade
GX, GW = 2.2, 1.6       # gangway centre line and half width
SHORE = -24.4           # gangway end on the promenade edge

HULL = metal("3b444a")
PLATE = "b9bdbb"        # non-slip deck
CURB = "8e9594"
WHITE = metal("eceeea")
STEEL = metal("a5adac")
TREAD = "d9cfb6"        # pale boarding ramps
SIDE = metal("30383e")
SLEEVE = "eff0ec"
PILE = "3e3b39"
RUBBER = "24292c"

RAMPS = (-6.3, 7.7)
GUIDES = [(-12, -5.95), (-6.4, -5.95), (7, -5.95), (12, -5.95), (.8, 5.95)]
FREE = [(16.2, -11.5), (16.2, -.8), (16.2, 16), (1.2, 16), (1.2, 27), (-13, 16), (-13, 24.5), (-21, -10)]

PLACE = dict(name="Brooklyn Navy Yard Ferry Landing", at=[-73.9735634,40.7017714], angle=40.3,
             group="landmark", order=60, anchor=[0,0,9], view=[0,-2,2,19.25,57,168], detail=90,
             area=[(-L-.5,-W-1.2),(GX-2,-W-1.2),(GX-2,SHORE),(GX+2,SHORE),(GX+2,-W-1.2),
                   (L+.5,-W-1.2),(L+.5,W+1.2),(-L-.5,W+1.2)],
             clear=[[0,0,2*L+1,2*W+1],[GX,-14.5,4,18]],
             pierCut=[[0,0,2*L+1.4,2*W+1.4],[GX,-14.9,4.4,19]])


def railing(m, path, step=2.2):
    for a, b in zip(path, path[1:]):
        length = hypot(b[0]-a[0], b[1]-a[1])
        turn = atan2(b[1]-a[1], b[0]-a[0])
        for h in ((.4, .75, 1.1) if m.detail else (1.05,)):
            m.beam((*a[:2], a[2]+h), (*b[:2], b[2]+h), .035 if m.detail else .07, STEEL, 4 if m.detail else 3)
        n = max(1, round(length/(step if m.detail else step*3)))
        for i in range(n+1):
            t = i/n
            m.box(*(p+(q-p)*t for p, q in zip(a, b)), .07, .07, 1.08, STEEL, turn, bottom=False)


def pile(m, x, y, top=7.9):
    """Dark pipe pile with a white sleeve and a low cone cap."""
    n = 12 if m.detail else 6
    m.column(x, y, -1.2, .46, 3.3, PILE, n, cap=False)
    m.column(x, y, 2.1, .52, top-2.45, SLEEVE, n, cap=False)
    m.column(x, y, top-.35, .52, .35, SLEEVE, n, upper=.1)


def barge(m):
    m.box(0, 0, -.7, 2*L, 2*W, DECK+.7, HULL, top=PLATE, bottom=False)
    # Rubbing strake sits proud of the hull.
    for s in (-1, 1):
        m.box(0, s*(W+.09), DECK-.36, 2*L, .18, .26, RUBBER)
        m.box(s*(L+.09), 0, DECK-.36, .18, 2*W, .26, RUBBER)
    if m.detail:
        # Raised plate seams and mooring bitts.
        for x in (-9.6, -2.9, 0, 4.6, 10.8):
            m.box(x, 0, DECK, .09, 2*W-.5, .025, CURB, bottom=False)
        for x in (-10.4, -2.4, 3.6, 11.7):
            for dx in (-.22, .22):
                m.column(x+dx, W-.45, DECK, .11, .45, SIDE, 7)
            m.box(x, W-.45, DECK, .85, .34, .06, SIDE, bottom=False)
    # Pale fender panels with dark uprights on the berthing face.
    for x in (-9.9, -3, 4.1, 11.3):
        m.box(x, W+.33, -.3, 1.7, .3, 2.35, WHITE)
        for i in range(4 if m.detail else 2):
            u = -.6+.4*i if m.detail else -.35+.7*i
            m.box(x+u, W+.54, -.3, .17, .12, 2.3, RUBBER)
    d = DECK
    y = W-.15
    railing(m, [(GX-GW, -y, d), (-L+.15, -y, d), (-L+.15, y, d), (-7.9, y, d)])
    railing(m, [(GX+GW, -y, d), (L-.15, -y, d), (L-.15, y, d), (9.3, y, d)])
    railing(m, [(-4.7, y, d), (6.1, y, d)])


def ramp(m, x):
    """A boarding ramp climbs toward the river below its lifting frame."""
    y0, y1, w = -1.9, W+.75, 1.05
    lo, hi = DECK+.06, DECK+1.25
    m.quad((x-w, y0, lo), (x+w, y0, lo), (x+w, y1, hi), (x-w, y1, hi), TREAD)
    m.quad((x-w, y1, hi-.14), (x+w, y1, hi-.14), (x+w, y0, lo-.05), (x-w, y0, lo-.05), SIDE)
    m.quad((x+w, y1, hi-.14), (x-w, y1, hi-.14), (x-w, y1, hi), (x+w, y1, hi), WHITE)
    for s in (-1, 1):
        # Solid dark side with a pale handrail, thick enough to read from both sides.
        a = x+s*(w+.05)
        for face, out in ((a+.05, 1), (a-.05, -1)):
            q = ((face, y0, DECK), (face, y1, hi-.14), (face, y1, hi+1), (face, y0, lo+1))
            m.quad(*(q if out > 0 else q[::-1]), SIDE)
        m.beam((a, y0, lo+1.03), (a, y1, hi+1.03), .075, WHITE, 4)
        m.box(a, y0, DECK, .12, .12, 1.12, WHITE, bottom=False)
        # Lifting frame with raking back legs.
        p = x+s*1.45
        m.box(p, W-.6, DECK, .24, .24, 3.7, WHITE, bottom=False)
        m.beam((p, W-3.1, DECK), (p, W-.65, DECK+3.3), .085, WHITE, 4)
        if m.detail:
            m.beam((p, W-1.9, DECK+1.6), (p, W-.65, DECK+1.6), .055, WHITE, 4)
            m.wire((p, W-.6, DECK+3.6), (a, y1-.15, hi+1), .018, SIDE)
    m.box(x, W-.6, DECK+3.7, 3.14, .3, .28, WHITE)
    m.box(x, W-.6, DECK+3.62, 1.1, .16, .07, lit("fff0d2"))
    m.light(x, W-.7, DECK+3.5, 6, "ffe2b4")


def equipment(m):
    """Low equipment housings with dark tops at the southwest end."""
    for y in (-1.35, 1.35):
        m.box(-11.5, y, DECK, 1.9, 2.3, 1.25, "c9cdca", bottom=False)
        m.box(-11.5, y, DECK+1.25, 2.1, 2.5, .1, glass("3c4a57"))
        if m.detail:
            for u in (-.48, .48):
                m.box(-10.53, y+u, DECK+.15, .05, .8, .95, CURB)


def guide(m, x, y):
    """Bracket collar that holds the barge while it rides the tide."""
    s = 1 if y > 0 else -1
    if m.detail:
        for dx in (-.72, .72):
            m.box(x+dx, y, DECK-.05, .22, 1.5, .4, STEEL)
        m.box(x, y+s*.72, DECK-.05, 1.66, .22, .4, STEEL)
    else:
        m.box(x, y, DECK-.05, 1.66, 1.5, .4, STEEL)
    pile(m, x, y, 7.5)


def gangway(m):
    y0, y1 = SHORE, -W+1.2
    z0, z1 = QUAY, DECK+.16
    def z(y):
        return z0+(z1-z0)*(y-y0)/(y1-y0)
    a, b = GX-GW, GX+GW
    m.quad((a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), "aeb2b0")
    m.quad((a, y1, z1-.14), (b, y1, z1-.14), (b, y0, z0-.14), (a, y0, z0-.14), SIDE)
    m.quad((b, y1, DECK), (a, y1, DECK), (a, y1, z1), (b, y1, z1), CURB)
    bays = 12
    for x in (a, b):
        m.beam((x, y0, z0-.08), (x, y1, z1-.08), .12, STEEL, 4)
        m.beam((x, y0, z0+1.25), (x, y1, z1+1.25), .085, STEEL, 4)
        if m.detail:
            m.beam((x, y0, z0+.62), (x, y1, z1+.62), .035, STEEL, 4)
        for i in range(0, bays+1, 1 if m.detail else 3):
            y = y0+(y1-y0)*i/bays
            m.box(x, y, z(y)-.05, .1, .1, 1.28, STEEL, bottom=False)
            if m.detail and i < bays:
                v = y0+(y1-y0)*(i+1)/bays
                p, q = (y, v) if i % 2 else (v, y)
                m.beam((x, p, z(p)), (x, q, z(q)+1.22), .04, STEEL, 4)
    if m.detail:
        for i in range(1, 24):
            y = y0+(y1-y0)*i/24
            m.box(GX, y, z(y), 2*GW-.3, .07, .035, CURB, bottom=False)


def abutment(m):
    """Seat for the gangway and a short slope down to the map's shore."""
    a, b, e = GX-GW-.25, GX+GW+.25, SHORE-5
    top = QUAY-.02
    m.box(GX, SHORE+.45, -.6, b-a, .9, QUAY-.16+.6, "c9c4b8", bottom=False)
    m.quad((a, e, 0), (b, e, 0), (b, SHORE, top), (a, SHORE, top), "d8d3c6")
    m.quad((b, SHORE, -.4), (a, SHORE, -.4), (a, SHORE, top), (b, SHORE, top), "c9c4b8")
    m.tri((b, e, 0), (b, SHORE, -.4), (b, SHORE, top), "c9c4b8")
    m.tri((a, SHORE, -.4), (a, e, 0), (a, SHORE, top), "c9c4b8")
    for x in (a+.1, b-.1):
        railing(m, [(x, SHORE, top), (x, e+1, top*.2)], 1.4)


def build(m):
    barge(m)
    abutment(m)
    for x in RAMPS:
        ramp(m, x)
    equipment(m)
    gangway(m)
    for p in GUIDES:
        guide(m, *p)
    for p in FREE:
        pile(m, *p)
