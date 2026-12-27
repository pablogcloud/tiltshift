"""Pier 10, Red Hook Container Terminal. The long container wharf, its southwest
arm, two working ship cranes with raised booms, yard lights and container rows.

Local x runs along the wharf toward Pier 9, y points out over Buttermilk Channel
and y=0 is the ship edge. The map ground rises about a metre from
the water to the yard, so the wharf is level and the yard is draped. The two cranes damaged in
2012 were due for removal in 2025 and are absent from 2026 satellite views.
"""
from math import hypot
from art import glass, glow, lit, metal

PLACE = dict(name="Pier 10, Red Hook Container Terminal", at=[-74.0102427, 40.6852578],
             angle=38.62, group="attraction", view=[0, -45, 14, 16.7, 60, 118],
             anchor=[0, -40, 24], detail=150)

U = 203.0                       # wharf station at the local origin
DECK = .95
WEST, EAST = -U, 405-U
ARM = 104.1-U                   # where the arm leaves the filled yard
WATERLINE = -3.1
RAILS = (-4.5, -32.5)
CRANES = (61-U, 344-U)

CONCRETE, PATCH, JOINT = "aca89e", "918f8a", "7f7d78"
ASPHALT, LANE = "858a8d", "c9c6ba"
BULKHEAD, TIMBER, RUBBER = "8d877c", "6d5c4b", "3a4045"
YELLOW = "e0b23c"
RED, NAVY, WHITE = "d94f35", "36528f", "eceeea"
STEEL = metal("8b949a")
DARK = "454d55"
BOXES = ("3f6fae", "4a7fc0", "315b96", "b4493a", "c4583f", "e6e7e2", "3f6fae", "a8443a")


def bar(m, a, b, w, h, tint):
    """A straight rectangular member. w is its level width, h its depth."""
    dx, dy, dz = (q-p for p, q in zip(a, b))
    n = (dx*dx+dy*dy+dz*dz)**.5
    dx, dy, dz = dx/n, dy/n, dz/n
    k = hypot(dx, dy)
    s = (-dy/k, dx/k, 0) if k > .001 else (1, 0, 0)
    t = (dy*s[2]-dz*s[1], dz*s[0]-dx*s[2], dx*s[1]-dy*s[0])
    c = [tuple(i*w/2*p+j*h/2*q for p, q in zip(s, t))
         for i, j in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
    p, q = ([tuple(e+f for e, f in zip(o, v)) for v in c] for o in (a, b))
    for i in range(4):
        j = (i+1) % 4
        m.quad(p[j], p[i], q[i], q[j], tint)
    m.quad(*p, tint)
    m.quad(*q[::-1], tint)


def truss(m, x, low, high, half, panels, tint):
    """Four chords with side lacing. low and high are (y, z) end pairs."""
    def at(line, t, side):
        (y0, z0), (y1, z1) = line
        return x+side*half, y0+(y1-y0)*t, z0+(z1-z0)*t
    for side in (-1, 1):
        for line in (low, high):
            bar(m, at(line, 0, side), at(line, 1, side), .55, .6, tint)
        for i in range(panels):
            a, b = (low, high) if i % 2 else (high, low)
            bar(m, at(a, i/panels, side), at(b, (i+1)/panels, side), .28, .28, tint)
            if m.detail:
                bar(m, at(low, (i+1)/panels, side), at(high, (i+1)/panels, side), .24, .24, tint)
    for i in range(0, panels+1, 1 if m.detail else panels):
        for line in (low, high):
            bar(m, at(line, i/panels, -1), at(line, i/panels, 1), .3, .3, tint)


def crane(m, x):
    front, back = RAILS
    z = DECK
    def p(u, y, h):
        return x+u, y, z+h
    for side in (-1, 1):
        u = side*9.5
        for y in RAILS:
            m.box(x+side*8.6, y, z+.3, 7.6, 1.15, 1.5, DARK)
            m.box(x+side*8.6, y, z+1.8, 4.2, 1.3, 1.3, RED)
            if m.detail:
                for i in range(4):
                    m.box(x+side*8.6-2.7+1.8*i, y, z+.05, .9, 1.35, .75, STEEL)
        bar(m, p(u, front, 3), p(u, -6.9, 43), 1.5, 1.7, RED)
        bar(m, p(u, back, 3), p(u, -33, 43), 1.5, 1.7, RED)
        bar(m, p(u, front-.6, 16.4), p(u, back, 16.4), 1.2, 1.9, RED)
        bar(m, p(u, -31.6, 17.2), p(u, -7.6, 41), .8, .8, RED)
        bar(m, p(u, -6.9, 43), p(u, -33, 43), 1.1, 1.3, RED)
        # Tapered frame up to the stay head.
        bar(m, p(u, -6.9, 43.5), p(side*2, -8.3, 61.5), .9, 1, RED)
        bar(m, p(u*.93, -8, 42.6), p(side*2.6, -19.5, 42.2), .6, .6, RED)
    for y in RAILS:
        bar(m, p(-11.8, y, 4), p(11.8, y, 4), 1.3, 1.6, RED)
    bar(m, p(-10.3, -6.9, 43), p(10.3, -6.9, 43), 1.5, 1.9, WHITE)
    bar(m, p(-10.3, -33, 43), p(10.3, -33, 43), 1.4, 1.9, RED)
    bar(m, p(-3, -8.3, 61.9), p(3, -8.3, 61.9), 1.2, 1.3, WHITE)
    bar(m, p(0, -8.3, 61.8), p(0, -33, 43.8), .9, .9, WHITE)
    # Fixed girder with back reach, then the boom folded up at its hinge.
    truss(m, x, ((-57, z+36.8), (-4, z+36.8)), ((-57, z+40.4), (-4, z+40.4)),
          2.3, 14 if m.detail else 6, NAVY)
    truss(m, x, ((-3.9, z+38), (9.3, z+84.6)), ((-7.2, z+41.2), (5.5, z+85.2)),
          2.0, 13 if m.detail else 6, NAVY)
    bar(m, p(0, -8.3, 61.8), p(0, 1.2, 70), .35, .35, WHITE)
    m.box(x, 7.4, z+84.8, 4.6, 4.4, .45, NAVY)
    m.box(x, 7.4, z+85.25, .5, .5, .5, glow("ff5b4d"))
    # Machinery house and the operator's cab under the girder.
    m.box(x+1.3, -37.6, z+40.7, 14.4, 7.2, 3.8, WHITE)
    m.box(x+1.3, -37.6, z+40.3, 15.4, 8.2, .4, NAVY)
    m.box(x, -14, z+35.6, 4.2, 5, 1, DARK)
    m.box(x+1.3, -12.6, z+32.9, 2.1, 2.6, 2.7, WHITE)
    m.box(x+1.3, -11.25, z+33.2, 1.8, .12, 1.7, glass("41657c"))
    m.box(x, -57.2, z+36.4, 5.4, .8, 4.4, NAVY)
    for y in (-9, -27):
        m.box(x, y, z+35.9, 3.2, .5, .3, lit("fff0cc"))
        m.light(x, y, z-2, 20, "ffd9a0")
    if not m.detail:
        return
    for i in range(5):
        m.box(x-4.4+i*2.9, -41.24, z+41.7, 1.5, .08, 1.3, "b9c1c4")
        m.box(x-4.4+i*2.9, -37.6, z+44.5, 1.2, 4.6, .16, "cfd4d3")
    # Access stair on the landward leg.
    for i in range(10):
        a, b = (back-1.6, back-5.2) if i % 2 else (back-5.2, back-1.6)
        bar(m, p(-9.5, a, 3+3.7*i), p(-9.5, b, 6.7+3.7*i), .8, .16, STEEL)
        m.box(x-9.5, b, z+6.6+3.7*i, 1.5, 1.2, .14, STEEL)
    for y in (back-.9, back-5.7):
        bar(m, p(-9.5, y, 1), p(-9.5, y, 40), .22, .22, STEEL)
    for side in (-1, 1):
        for h in (40.9, 41.7):
            m.beam(p(side*3.6, -56.6, h), p(side*3.6, -42, h), .05, YELLOW, 3)
        m.box(x+side*3.1, -31, z+36.7, .9, 51, .1, STEEL)
        for y in (-12, -16):
            m.beam(p(side*1.2, y, 35.6), p(side*1.2, y, 22), .05, DARK, 3)
        for y in RAILS:
            m.box(x+side*12.7, y, z+.5, .5, .9, .8, YELLOW)
    m.box(x, -14, z+21.2, 12.2, 2.3, .75, YELLOW)


def mast(m, x, y):
    m.column(x, y, 0, .32, 18.4, STEEL, 6 if m.detail else 4, .17, cap=False)
    m.box(x, y, 18.4, 2.7, .5, .5, STEEL)
    m.box(x, y, 18.25, 2.3, .4, .15, lit("fff0cf"))
    m.light(x, y, -2, 27, "ffd596")   # below the paving, which then catches the full pool
    if m.detail:
        m.column(x, y, 0, .75, .9, CONCRETE, 8)


def stack(m, x, y, count, tiers, seed):
    """One 40 ft bay, several boxes wide. Colours are illustrative."""
    pitch = 2.58
    for i in range(count):
        h = max(1, tiers-((i*5+seed) % 4 == 0))
        v = y+(i-(count-1)/2)*pitch
        if m.detail:
            for k in range(h):
                tint = BOXES[(seed*3+i*5+k*3) % len(BOXES)]
                m.box(x, v, .12+k*2.62, 12.19, 2.44, 2.56, tint, bottom=False)
        else:
            m.box(x, v, .12, 12.19, 2.5, h*2.62, BOXES[(seed*3+i*5+(h-1)*3) % len(BOXES)], bottom=False)


def wharf(m):
    ring = [(WEST-2.8, -46.4), (WEST+.5, -50), (ARM+1, -50.6), (EAST-1.5, -50.1), (EAST, 0), (WEST, 0), (WEST-2, -2.5)]
    m.prism(ring, WATERLINE, DECK, BULKHEAD, CONCRETE)
    # Paved apron easing down from the level deck to the yard.
    m.quad((ARM, -61, .2), (EAST-1.5, -61, .2), (EAST-1.5, -50.1, DECK), (ARM, -50.1, DECK), PATCH)
    # Crane rails, set flush in dark slots.
    for y in RAILS:
        m.box(0, y, DECK, 396, .5, .05, DARK, bottom=False)
    # Timber cap and fender face on the ship side, round the arm.
    m.box((WEST+EAST)/2, -.25, DECK, EAST-WEST, .5, .34, TIMBER, bottom=False)
    m.box((WEST+EAST)/2, .28, -1.5, EAST-WEST, .5, 2.1, TIMBER)
    patches = ((112, -20, 34, 17), (151, -17, 30, 9), (187, -23, 28, 12), (226, -16, 38, 10),
               (262, -24, 24, 9), (297, -18, 30, 13), (383, -16, 17, 12), (128, -41, 38, 10),
               (214, -41, 52, 9), (305, -41, 46, 9))
    for u, y, w, d in patches:
        m.box(u-U, y, DECK, w, d, .035, PATCH, bottom=False)
    if not m.detail:
        return
    for i in range(50):
        m.box(WEST+4+i*8.1, .72, -1.6, .7, .45, 2.45, RUBBER)
    for i in range(20):
        x = WEST+10+i*20.3
        m.column(x, -1.35, DECK, .3, .55, YELLOW, 6)
        m.box(x, -1.35, DECK+.55, .95, .5, .2, YELLOW)
    for i in range(1, 27):
        m.box(WEST+i*15, -18.5, DECK, .12, 27, .025, JOINT, bottom=False)
    for y in (-7.6, -29.4):
        m.box(0, y, DECK, 392, .16, .03, YELLOW, bottom=False)
    # Low kerb on the basin side of the arm.
    bar(m, (WEST+.8, -49.75, DECK+.16), (ARM, -50.3, DECK+.16), .4, .32, TIMBER)
    for i in range(13):
        m.box(WEST+2+i*8.1, -50.25-i*.045, -1.8, .5, .5, 2.6, TIMBER)


def yard(m):
    """Asphalt from the basin wall to the back lanes, clear of the green shore."""
    ring = [(ARM+.6, -196), (470-U, -196), (470-U, -92), (432-U, -80), (EAST-3, -51), (ARM+.6, -51)]
    m.cap(ring, .1, ASPHALT)
    m.box(ARM+.9, -123, -.2, .6, 142, .75, TIMBER, bottom=False)
    if m.detail:
        for y in (-78, -95.5, -112.5, -146.5, -160.5, -180):
            m.box(290-U, y, .1, 330, .22, .04, LANE, bottom=False)


def build(m):
    wharf(m)
    for x in CRANES:
        crane(m, x)
    with m.drape():
        yard(m)
        for u in (151.8, 210.6, 269.6, 327.6, 385.3, 445.9):
            mast(m, u-U, -81.5)
        for u in (151.8, 225.2, 299, 373.5, 456.7):
            mast(m, u-U, -175)
        # Working rows follow the surveyed yard lanes. Individual boxes change daily.
        rows = ((-87, 3, ((166, 1), (193, 2), (240, 3), (253, 2), (283, 1), (342, 2), (355, 2))),
                (-121, 4, ((146, 3), (159, 3), (172, 3), (198, 3), (211, 2), (237, 2), (263, 2), (276, 3), (302, 2))),
                (-137, 5, ((146, 3), (159, 2), (185, 3), (198, 3), (224, 2), (250, 2), (263, 3), (289, 2), (328, 3))),
                (-168, 3, ((166, 2), (179, 2), (205, 2), (251, 2), (264, 1), (290, 2), (316, 2))))
        seed = 0
        for y, count, bays in rows:
            for u, tiers in bays:
                seed += 1
                stack(m, u-U, y, count, tiers, seed)
