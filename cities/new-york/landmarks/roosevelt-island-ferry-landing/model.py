"""Roosevelt Island ferry landing. A floating barge under a ribbed white
canopy, held by six steel piles and joined to the seawall by a truss gangway.

Local x points out into the channel and y runs up the barge to its north end.
Heights are above the river. The map's shore is lower than the real seawall, so
the decks sit a little low to meet it.
"""
from math import cos, pi, sin
from art import clear_glass, glass, lit, metal

# Survey outline of the barge and gangway, squared to the barge.
HALF_X, HALF_Y = 5.23, 13.62
SHORE, SOUTH, NORTH = -23.6, -2.0, 1.12

DECK = 1.15               # barge deck
LAND = 1.35               # shore end of the gangway
EAVE, CROWN = 3.0, 4.75   # canopy, above the deck
COVER = 11.9              # half length of the canopy
BAYS = 8

HULL = metal("aeb6b8")
PLATE = "a9adac"
STRIPE = "e3c04c"
WHITE = metal("eef1f0")
FABRIC = "f8f8f4"
LINING = "dfe3e1"
SEAM = "d3d9d9"
GALV = metal("b4bbbc")
PILE = metal("3b4147")
WALK = "d2c9b8"
TIMBER = "8a6a58"
RUBBER = "34383c"
BLANK = "2c4668"          # sign panels, left plain
CONCRETE = "c9c4ba"
PANE = clear_glass("b9dbe2")

PILES = [(-6.45, 12.7), (-6.45, 9.3), (-6.45, -9.3), (-6.45, -12.7), (4.3, 15.0), (4.3, -15.0)]

PLACE = dict(name="Roosevelt Island Ferry Landing", at=[-73.95246878, 40.75680443], angle=-35.72,
             group="attraction", order=40, anchor=[0, 0, 7], view=[-6, 0, 2, 19.3, 56, 207],
             detail=70,
             area=[(-5.3, -13.7), (5.3, -13.7), (5.3, 13.7), (-5.3, 13.7), (-5.3, 1.2),
                   (-23.6, 1.2), (-23.6, -2.1), (-5.3, -2.1)],
             pierCut=[[(-5.6, -14), (5.6, -14), (5.6, 14), (-5.6, 14)],
                      [(-27.4, -3.1), (-5.5, -3.1), (-5.5, 2.1), (-27.4, 2.1)]])


def rail(m, a, b, z0, z1=None, step=1.7):
    """Pipe rail with posts between two plan points."""
    z1 = z0 if z1 is None else z1
    p, q = (*a, z0+1.07), (*b, z1+1.07)
    m.beam(p, q, .035 if m.detail else .06, GALV, 4 if m.detail else 3)
    if not m.detail:
        return
    m.wire((*a, z0+.36), (*b, z1+.36), .018, GALV)
    m.wire((*a, z0+.72), (*b, z1+.72), .018, GALV)
    n = max(1, round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/step))
    for i in range(n+1):
        t = i/n
        m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z0+(z1-z0)*t, .06, .06, 1.07, GALV,
              top=False, bottom=False)


def barge(m):
    m.box(0, 0, -.6, 2*HALF_X, 2*HALF_Y, DECK+.6, HULL, top=PLATE, bottom=False)
    # Rubbing strips and the brown fender panels on the channel side.
    for y in (-10.1, -3.4, 3.4, 10.1):
        m.box(HALF_X+.17, y, .25, .34, 6.1, DECK+.05, TIMBER, bottom=False)
    for s in (-1, 1):
        m.box(0, s*(HALF_Y+.1), DECK-.55, 2*HALF_X, .2, .4, RUBBER)
    if m.detail:
        for s in (-1, 1):
            m.box(0, s*(HALF_Y-.3), DECK, 3.0, .22, .025, STRIPE, bottom=False)
        for y in (-12.9, -5, 6, 12.9):
            m.box(-HALF_X+.42, y, DECK, .28, .7, .3, RUBBER, bottom=False)


def loading(m, s):
    """Bow-loading position at one end. s is the end of the barge."""
    y0, y1 = s*9.9, s*(HALF_Y+1.1)
    ring = [(-1.15, y0), (1.15, y0), (1.15, y1), (-1.15, y1)]
    if s < 0:
        ring = [(x, y) for x, y in ring[::-1]]
    top = [(x, y, DECK+(.04 if y == y0 else .6)) for x, y in ring]
    m.quad(*top, GALV)
    m.quad(*[(x, y, z-.12) for x, y, z in top[::-1]], RUBBER)
    # Slatted steel guides either side of the gate.
    for side in (-1, 1):
        n = 6 if m.detail else 2
        w = 2.5/n
        for i in range(n):
            x = side*(1.45+w*(i+.5))
            m.box(x, s*(HALF_Y+.42), .35, w*(.6 if m.detail else .9), .36, DECK+.85, GALV if i % 2 else HULL)
        rail(m, (side*1.15, y0), (side*1.15, y1), DECK+.04, DECK+.6)
        if m.detail:
            m.box(side*2.7, s*(HALF_Y+.42), DECK+1.2, 2.6, .42, .1, GALV)
            rail(m, (side*1.5, s*(HALF_Y-.12)), (side*(HALF_X-.12), s*(HALF_Y-.12)), DECK)


def arc(x, sag=0):
    """Canopy height above the deck at offset x."""
    t = x/5.02
    return DECK+EAVE+(CROWN-EAVE)*(1-t*t)-sag*(1-t*t)


def canopy(m):
    n = 10 if m.detail else 6
    xs = [-5.02*cos(pi*i/n) for i in range(n+1)]
    bay = 2*COVER/BAYS
    ys = [(-COVER+bay*i, 0) for i in range(BAYS+1)]
    if m.detail:
        ys = sorted(ys+[(-COVER+bay*(i+.5), .34) for i in range(BAYS)])
    else:
        ys = ys[::4]
    for (y0, s0), (y1, s1) in zip(ys, ys[1:]):
        for a, b in zip(xs, xs[1:]):
            p = [(a, y0, arc(a, s0)), (b, y0, arc(b, s0)), (b, y1, arc(b, s1)), (a, y1, arc(a, s1))]
            m.quad(*p, FABRIC)
            m.quad(*[(x, y, z-.07) for x, y, z in p[::-1]], LINING)
    for s in (-1, 1):
        # Rolled end edges close the fabric.
        for a, b in zip(xs, xs[1:]):
            m.beam((a, s*COVER, arc(a)-.05), (b, s*COVER, arc(b)-.05), .075, WHITE, 4 if m.detail else 3)
        x = s*4.86
        m.box(x, 0, DECK+EAVE-.2, .16, 2*COVER, .16, WHITE)
        for i in range(0, BAYS+1, 1 if m.detail else 2):
            m.box(x, (-COVER+.1)*(1-2*i/BAYS), DECK, .16, .16, EAVE-.1, WHITE, top=False, bottom=False)
    if not m.detail:
        return
    for i in range(1, BAYS):
        y = -COVER+bay*i
        for a, b in zip(xs[::2], xs[2::2]):
            m.beam((a, y, arc(a)-.2), (b, y, arc(b)-.2), .055, WHITE, 4)
        for a, b in zip(xs, xs[1:]):
            m.beam((a, y, arc(a)), (b, y, arc(b)), .06, SEAM, 3)
        m.beam((-4.86, y, DECK+EAVE-.12), (4.86, y, DECK+EAVE-.12), .035, WHITE, 4)


def shelter(m):
    """Wind screens, benches and small fixtures beneath the canopy."""
    bay = 2*COVER/BAYS
    for i in range(BAYS):
        y = -COVER+bay*(i+.5)
        # The channel side is screened. The shore side opens for the gangway.
        for s in (-1, 1):
            if s < 0 and i in (3, 4):
                continue
            x = s*4.86
            if m.detail:
                m.quad(*[(x, y+u*(bay/2-.16), DECK+z) for u, z in ((-s, .3), (s, .3), (s, 2.15), (-s, 2.15))][::-1], PANE)
                m.quad(*[(x-.02*s, y+u*(bay/2-.16), DECK+z) for u, z in ((-s, .3), (s, .3), (s, 2.15), (-s, 2.15))], PANE)
                m.box(x, y, DECK+2.15, .07, bay-.16, .07, GALV)
                m.box(x, y, DECK+.22, .07, bay-.16, .07, GALV)
    for y in (-7.4, -4.4, 4.4, 7.4):
        m.box(3.7, y, DECK+.42, .5, 2.1, .08, WALK)
        if m.detail:
            for u in (-.8, .8):
                m.box(3.7, y+u, DECK, .4, .08, .42, GALV, top=False, bottom=False)
    # Two plain equipment cabinets by the shore side.
    for y in (-5.6, 5.0):
        m.box(-4.1, y, DECK, .7, 1.3, 1.75, GALV, bottom=False)
    # Lamps on alternate posts throw light across the deck, at both scales.
    for i in (0, 2, 4, 6, 8):
        y = (-COVER+.1)*(1-2*i/BAYS)
        for s in (-1, 1):
            m.box(s*5.02, y, DECK+EAVE-.62, .16, .5, .2, lit("ffe0ac"))
            m.light(s*5.1, y, DECK+EAVE-.6, 3.6, "ffcf94", True)
        m.light(0, y*.92, DECK+.5, 6, "ffd29a")


def moorings(m):
    for x, y in PILES:
        m.column(x, y, -1.2, .46, DECK+7.8, PILE, 12 if m.detail else 6, cap="4a5157")
        end = abs(y) > HALF_Y
        # Open steel collars tie each pile back to the barge.
        if end:
            s = 1 if y > 0 else -1
            for u in (-.72, .72):
                m.box(x+u, s*(HALF_Y+.98), DECK-.35, .24, 1.96, .32, GALV)
            m.box(x, s*(HALF_Y+2.05), DECK-.35, 1.68, .24, .32, GALV)
        else:
            for u in (-.72, .72):
                m.box(-HALF_X-.92, y+u, DECK-.35, 1.84, .24, .32, GALV)
            m.box(-HALF_X-1.95, y, DECK-.35, .24, 1.68, .32, GALV)


def gangway(m):
    x0, x1 = SHORE+1.3, -HALF_X+.9
    y0, y1 = SOUTH+.12, NORTH-.12
    mid = (y0+y1)/2
    def z(x):
        return LAND+(DECK+.12-LAND)*(x-x0)/(x1-x0)
    w = y1-y0
    a = [(x0, y0, z(x0)), (x1, y0, z(x1)), (x1, y1, z(x1)), (x0, y1, z(x0))]
    m.quad(*a, WALK)
    m.quad(*[(x, y, h-.22) for x, y, h in a[::-1]], GALV)
    n = 12 if m.detail else 6
    for y in (y0, y1):
        for h, r in ((-.1, .13), (1.3, .085)):
            m.beam((x0, y, z(x0)+h), (x1, y, z(x1)+h), r, WHITE, 4)
        for i in range(n+1):
            x = x0+(x1-x0)*i/n
            m.box(x, y, z(x), .1, .1, 1.3, WHITE, top=False, bottom=False)
            if i < n:
                q = x+(x1-x0)/n
                lo, hi = (x, q) if i < n/2 else (q, x)
                m.beam((lo, y, z(lo)+1.28), (hi, y, z(hi)), .05, WHITE, 4 if m.detail else 3)
        if m.detail:
            for h in (.35, .7):
                m.wire((x0, y, z(x0)+h), (x1, y, z(x1)+h), .018, WHITE)
    # Fixed landing on its own piles at the seawall.
    m.box(SHORE+.45, mid, LAND-.42, 1.9, w+.9, .42, CONCRETE)
    # Sloped approach from the promenade. Its sides run down into the ground.
    e, t, b = SHORE-.5, SHORE-4.2, (y0-.45, y1+.45)
    m.quad((t, b[0], .2), (e, b[0], LAND), (e, b[1], LAND), (t, b[1], .2), CONCRETE)
    m.quad((t, b[0], -.6), (e, b[0], -.6), (e, b[0], LAND), (t, b[0], .2), CONCRETE)
    m.quad((e, b[1], -.6), (t, b[1], -.6), (t, b[1], .2), (e, b[1], LAND), CONCRETE)
    m.quad((e, b[1], -.6), (e, b[1], LAND-.42), (e, b[0], LAND-.42), (e, b[0], -.6), CONCRETE)
    for y in (y0, y1):
        m.column(SHORE+.95, y, -1.2, .2, LAND+.8, PILE, 8 if m.detail else 5, cap=False)
        m.box(SHORE+.5, y-.2 if y < mid else y+.2, LAND, .16, .16, 2.35, GALV)
        side = y-.2 if y < mid else y+.2
        rail(m, (SHORE-.4, side), (x0, side), LAND)
        rail(m, (SHORE-2.3, side), (SHORE-.4, side), LAND-.56, LAND)
    m.box(SHORE+.5, mid, LAND+2.35, .18, w+.56, .16, GALV)
    if m.detail:
        for i in range(1, 6):
            x = x0+(x1-x0)*i/6
            m.box(x, y1-.09, z(x)+1.12, .22, .07, .07, lit("ffe3b4"))
    for i in range(3):
        x = x0+(x1-x0)*(i+.5)/3
        m.light(x, mid, z(x)+.5, 3.4, "ffd29a")
    m.box(SHORE+.4, mid, LAND+2.22, .2, 1.1, .12, lit("ffe0ac"))
    m.light(SHORE+.4, mid, LAND+2.1, 4, "ffcf94", True)


def signs(m):
    # Blank tall panel at the gate, with no lettering.
    m.box(SHORE+.1, NORTH+.85, LAND+.3, .16, .8, 2.7, BLANK)
    m.box(SHORE+.1, NORTH+.85, -.6, .1, .5, LAND+.9, GALV, top=False, bottom=False)


def build(m):
    barge(m)
    loading(m, -1)
    loading(m, 1)
    canopy(m)
    shelter(m)
    moorings(m)
    gangway(m)
    signs(m)
