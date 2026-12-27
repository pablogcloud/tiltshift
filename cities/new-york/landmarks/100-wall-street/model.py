"""100 Wall Street. Local +X faces Front Street, -Y faces Wall Street."""
from math import cos, sin, tau
from art import (glass, window, room_window, metal, pavers)

PLACE = dict(name="100 Wall Street", at=[-74.0068009, 40.7052286], angle=-47.13,
             group="building", replace=[[0, 0, 14, 14]],
             view=[0, 0, 60, 18.0, 42, -15])

W, H = 16.28, 20.9             # Half sizes of the surveyed rectangle
DECK, SILL, HEAD, TOP = 111.8, 114.2, 117.3, 120.6
BASE, FLOORS = 7.1, 28         # Curtain wall starts above the arcade
STEP = (DECK-BASE)/FLOORS
CORNER, PIER, DEEP, INSET = 1.7, 1.2, 1.6, .55

travertine = "e6dfd0"
stone = "e0d9ca"
granite, red = "6b6865", "9a7c6e"
bronze = metal("4b4642")
pane, spandrel, blind = glass("687078"), glass("333437"), glass("8b867a")
steel = "cbc5b9"
gravel = "a99a86"


def rect(inset):
    x, y = W-inset, H-inset
    return [(-x, -y), (x, -y), (x, y), (-x, y)]


def band(m, a, b, z, top, paint, under=False):
    """A mitred hollow rectangle, open in the middle."""
    p, q = rect(a), rect(b)
    m.sides(p, z, p, top, paint)
    m.sides(q[::-1], z, q[::-1], top, paint)
    for i in range(4):
        j = (i+1) % 4
        m.quad((*p[i], top), (*p[j], top), (*q[j], top), (*q[i], top), paint)
        if under:
            m.quad((*q[i], z), (*q[j], z), (*p[j], z), (*p[i], z), paint)


def shaft(m, x, y, w, d):
    for z, top, paint in ((0, 1.35, granite), (1.35, 2.4, red), (2.4, TOP, travertine)):
        m.box(x, y, z, w, d, top-z, paint, top=stone if top == TOP else False, bottom=False)


def facade(m, side, wall, bays):
    pitch = (wall.length-CORNER)/bays
    for bay in range(bays):
        s = CORNER/2+(bay+.5)*pitch
        clear = pitch-PIER
        wide = clear+.5         # Tucked behind the piers
        glazing = -INSET
        wall.panel(s, BASE, wide, SILL-BASE, pane, glazing)
        for floor in range(FLOORS):
            z = BASE+floor*STEP
            # Pale opaque panels mark one storey about eight below the roof.
            wall.panel(s, z, wide, 1.18, glass("aaa697") if floor == 19 else spandrel,
                       glazing+.05)
            for half in (-1, 1):
                t = s+half*clear/4
                x, y, _ = wall.pt(t, z)
                if room_window("6c6b66", x, y, z).kind == 67:
                    wall.panel(t, z+1.22, clear/2-.12, STEP-1.3, window("6c6b66"), glazing+.05)
                elif (floor*37+bay*23+side*41+half*11) % 9 == 0:
                    wall.panel(t, z+1.22, clear/2-.12, STEP-1.3, blind, glazing+.05)
        # The Front Street service bay has a stack of narrow dark vents.
        if side == 1 and bay == 2:
            for floor in range(FLOORS):
                wall.panel(s-clear*.375, BASE+floor*STEP+1.3, clear/4-.12, STEP-1.45,
                           "202225", glazing+.09)
        # Capping under the open attic, then the ventilation grille at the base.
        wall.box(s, SILL-1.95, wide, .34, 1.95, bronze, glazing+.02, top=stone)
        wall.box(s, 6.15, clear+.02, .75, .95, bronze, -.36)
        if m.detail:
            for k in range(1, 4):
                t = s-clear/2+k*clear/4
                x, y = wall.xy(t, glazing+.12)
                m.box(x, y, BASE, .1, .24, SILL-1.95-BASE, metal("77716a"),
                      wall.angle, top=False, bottom=False)
            for k in range(14):
                wall.panel(s-clear/2+(k+.5)*clear/14, 6.32, .13, .62, "26272a", .045)
    for i in range(1, bays):
        s = CORNER/2+i*pitch
        across = side % 2
        x, y = wall.xy(s, -DEEP/2)
        shaft(m, x, y, *((DEEP, PIER) if across else (PIER, DEEP)))


def lobby(m):
    """One bay of open arcade on Wall Street, shops close to the other piers."""
    x, y = W-1.35, H-1.35
    front = -H+CORNER/2+(2*H-CORNER)/6
    ring = [(-x, front), (x, front), (x, y), (-x, y)]
    m.sides(ring, .1, ring, 6.6, glass("48525a"))
    r = rect(.5)
    m.quad(*[(*p, 6.6) for p in r[::-1]], "e8e2d5")
    m.prism(r, -.4, .1, pavers("b9b3a8"))
    for side, wall in enumerate(m.walls(ring)):
        n = 5
        gap = wall.length/n
        for i in range(n):
            s = (i+.5)*gap
            wall.panel(s, 4.75, gap-.35, .85, "4b4d4e", .06)   # Blank fascia
            if side == 0 and i in (1, 2, 3) or side and (i+side) % 3 == 0:
                wall.panel(s, .4, gap*.62, 4.1, window("a99a80"), .06)
        if m.detail:
            for i in range(2*n+1):
                wall.box(min(max(i*gap/2, .06), wall.length-.06), .1, .13, .2, 6.5, bronze, .08)
    # Inner row of lobby columns, on the same grid as the street piers.
    pitch = (2*W-CORNER)/5
    for i in range(1, 5):
        cx = -W+CORNER/2+i*pitch
        m.box(cx, front-.55, .1, 1.1, .9, 6.5, stone, top=False, bottom=False)
    if m.detail:
        m.column(0, front-.95, .1, 1.35, 2.7, glass("65717a"), 12, cap=bronze)
    for px in (-9, 0, 9):
        m.light(px, -17.8, 5.9, 6, "ffd29a")


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .34, metal("8c9092"), 12 if m.detail else 8, cap="3a3e41")
    if m.detail:
        for k in range(5):
            a = tau*k/5
            m.box(x+cos(a)*r*.48, y+sin(a)*r*.48, z+.36, r*.84, .28, .05,
                  "d4d3cd", a, bottom=False)


def roof(m):
    m.cap(rect(.7), DECK, gravel)
    q = rect(.85)
    m.sides(q[::-1], DECK, q[::-1], SILL, "a39b8f")
    # Travertine beam over the open attic. It is slightly behind the pier faces.
    band(m, .14, .85, HEAD, TOP-.12, stone, True)

    # White steel gallery behind the screen.
    inner = rect(3.25)
    for z in (HEAD+.1, TOP-.35):
        m.rail([(*p, z) for p in inner], .11, steel, 4 if m.detail else 3, True)
    for (a, b), (c, d), bays in zip(zip(inner, inner[1:]+inner[:1]),
                                    zip(rect(.85), rect(.85)[1:]+rect(.85)[:1]), (5, 6, 5, 6)):
        def at(p, q, t): return tuple(u+(v-u)*t for u, v in zip(p, q))
        for i in range(bays):
            p = at(a, b, i/bays)
            m.beam((*p, DECK), (*p, TOP-.35), .1, steel, 4 if m.detail else 3)
            if m.detail:
                mid, end = at(c, d, (i+.5)/bays), at(a, b, (i+1)/bays)
                for z in (TOP-.35,):
                    m.beam((*p, z), (*mid, z), .07, steel, 3)
                    m.beam((*mid, z), (*end, z), .07, steel, 3)
                m.beam((*p, HEAD+.1), (*at(c, d, i/bays), HEAD+.1), .07, steel, 3)
                m.beam((*p, HEAD+.1), (*end, TOP-.35), .06, steel, 3)

    # Survey masses: elevator house, stair enclosure and low plant rooms.
    m.box(8.55, .05, DECK, 11.5, 14.9, 7.9, "b7ad9c", top="cbc2b1", bottom=False)
    m.box(8.4, 8.5, DECK, 11.2, 2, 5.2, "a79d8e", top="b8ae9f", bottom=False)
    m.box(-5.4, -3, DECK, 3.85, 5.3, 5.3, "b99b75", top=metal("c2a57e"), bottom=False)
    m.box(-10.1, -3, DECK, 5.55, 5.3, 3, "9d9484", top="b7ab98", bottom=False)
    if m.detail:
        for x, y, w, d in ((8.55, -7.25, 11.5, .3), (8.55, 7.35, 11.5, .3),
                           (2.95, .05, .3, 14.3)):
            m.box(x, y, 119.7, w, d, .25, "ded7c9", bottom=False)
        for k in range(6):
            m.box(-5.4, -5.2+k*.88, 117.1, 3.7, .1, .1, "a78a65", bottom=False)
        for x, y in ((11.2, -3.2), (12.4, 3.6)):
            m.column(x, y, 119.7, .05, 2, steel, 5)

    # Two three-fan cooling units on a raised steel platform.
    m.box(-6.7, 7.25, 117.65, 13.4, 12.1, .35, "77797a", bottom=True)
    for x in (-12.6, -6.7, -.8):
        for y in (1.8, 12.7):
            m.box(x, y, DECK, .3, .3, 5.85, "77797a", top=False, bottom=False)
    for y, top in ((3.75, 121.6), (10.95, 121.4)):
        m.box(-6.7, y, 118, 11.1, 3.1, top-118-.36, metal("9ba5aa"), bottom=False)
        for i in range(3):
            fan(m, -10.3+i*3.6, y, top-.36, 1.25)
        if m.detail:
            for side in (-1, 1):
                m.box(-6.7, y+side*1.57, 118.4, 10.6, .06, 1.8, "687176", bottom=False)
    if m.detail:
        for i in range(5):
            m.beam((-11.5+i*2.4, 5.3, 119), (-11.5+i*2.4, 9.4, 119), .13, "b8bbb8", 5)

    # Round tank on legs, with a separate small cooler beside it.
    m.column(-6.3, -11.3, 115, 2, 5.6, "ad8761", 16 if m.detail else 10, cap=False)
    m.column(-6.3, -11.3, 120.6, 2.1, 1.5, "c09a70", 16 if m.detail else 10, upper=0)
    m.box(-6.3, -11.3, 114.6, 4.3, 4.3, .4, "77797a")
    for x in (-8, -4.6):
        for y in (-13, -9.6):
            m.box(x, y, DECK, .25, .25, 2.8, "77797a", top=False, bottom=False)
    m.box(-10.9, -11.2, DECK, 2.6, 3, 7.4, metal("9ba5aa"), bottom=False)
    fan(m, -10.9, -11.2, 119.2, 1.05)

    # Compact facade-maintenance rig on the Front Street rail.
    m.box(14.9, 1, TOP-.12, 1.7, 2.7, 1.5, metal("8fa09b"))
    m.beam((14.9, 1, 121.9), (14.9, 1, 123.6), .16, steel, 4)
    m.beam((14.2, 1, 123.6), (16.6, 1, 123.6), .16, steel, 4)


def build(m):
    corners = rect(0)
    for side, (wall, bays) in enumerate(zip(m.walls(corners), (5, 6, 5, 6))):
        facade(m, side, wall, bays)
    c = CORNER/2
    for x in (-W+c, W-c):
        for y in (-H+c, H-c):
            shaft(m, x, y, CORNER, CORNER)
    lobby(m)
    roof(m)
