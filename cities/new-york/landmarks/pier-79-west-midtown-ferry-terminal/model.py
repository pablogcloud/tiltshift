"""Pier 79, the West Midtown Ferry Terminal and the vent towers it wraps.

Local x runs from the Hudson toward Twelfth Avenue and y runs uptown, with the
origin near the middle of the pier. The survey gives heights above NAVD 88.
The map's shore is lower and flatter than the real one, so h() moves survey
heights down to meet the street. The floats ride a little high to clear the
map's river.
"""
from math import cos, pi, sin, sqrt, tau
from art import (brick, clear_glass, glass, leaf, lit, metal, pavers,
                 rectangle, standing_seam, window)
from details import shrub

DECK = .38              # plaza, level with the sidewalk
PLINTH = .76            # raised middle of the plaza
FLOAT = .28             # floating landing
RIVER = -1.5            # hidden foot of piles, floats and pier edge


def h(navd):
    return navd-2.5+DECK


ROOF = h(12.9)
REAR = h(11)
WALK = h(6.6)
CROWN = h(46.2)

TERMINAL = [1.6, 1.75, 32.4, 90]
CANOPY = [-44.4, -.4, 9.4, 96]

PLACE = dict(name="West Midtown Ferry Terminal", at=[-74.0033944, 40.7604047], angle=-29,
             group="attraction", order=40, detail=130,
             view=[-22, -2, 10, 18.1, 58, 84], anchor=[-9, 2, 15],
             area=[(-17.8, -61), (17.5, -61), (17.5, 76), (-17.8, 76), (-17.8, 47),
                   (-72, 47), (-72, 40.7), (-51.2, 38), (-51.2, -42), (-72, -45),
                   (-72, -49.5), (-17.8, -49.5)],
             replace=[TERMINAL, CANOPY],
             pierCut=[[-44.6, -1.2, 54, 97], [0, 7.5, 35.4, 137]],
             # The survey draws the Lincoln Tunnel as a road on the river here.
             roadCut=[[(-620, -62), (17.6, -66), (17.6, -40), (-620, -40)], [0, 7.5, 35.4, 137]],
             clear=[[0, 7.5, 35, 136.6], [-44, -1, 56, 98]])

CONCRETE = pavers("c9c4b9")
PALE = pavers("d8d3c8")
EDGE = "a39f97"
PILE = "4b4742"
HULL = "35373a"
FLOOR = "8b8f90"
WHITE = "e9ebe8"
PANEL = "dfe1de"
SEAM = "b4b9b9"
STEEL = metal("a9b2b5")
SLAT = metal("b4bdbf")
DARK = metal("555d61")
PANE = glass("6fa59d")
DEEP = glass("4d827d")
VAULT = glass("7fb8ac")
MULL = "3f625e"
RED = brick("b67a55")
RIB = "98603f"
CROWNED = brick("aa6d49")
GREEN = metal("6d9a86")
FINS = "44705f"
GRASS = leaf("7f9f58")
LAMP = lit("ffe9c4")


def occupied(i, j, share=17):
    """A fixed, irregular choice of lit panes, the same at both scales."""
    k = (i*73856093 ^ j*19349663 ^ 0x5bd1e995)*0x45d9f3b
    return (k ^ k >> 16) % 100 < share


def slope(m, x0, x1, y0, y1, z0, z1, thick, paint, under):
    """A slab that rises from z0 at x0 to z1 at x1."""
    top = [(x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0)]
    low = [(x, y, z-thick) for x, y, z in top]
    m.quad(*top, paint)
    m.quad(*low[::-1], under)
    for i in range(4):
        j = (i+1) % 4
        m.quad(low[i], low[j], top[j], top[i], under)


def fence(m, a, b, z, zb=None, rails=(1.05, .55), post=2.6, paint=STEEL):
    """A flat, open railing. Far away only the top rail remains."""
    zb = z if zb is None else zb
    n = max(1, round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/post))
    for up in rails if m.detail else rails[:1]:
        m.beam((*a, z+up), (*b, zb+up), .045 if m.detail else .07, paint, 3)
    if m.detail:
        for i in range(n+1):
            t = i/n
            x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
            q = z+(zb-z)*t
            m.beam((x, y, q), (x, y, q+rails[0]), .04, paint, 3)


def deck(m):
    m.prism(rectangle(-.15, 7.5, 35.3, 137), DECK-.75, DECK, EDGE, cap=CONCRETE)
    m.prism(rectangle(0, 9, 29, 120), DECK, PLINTH, EDGE, cap=PALE)
    # The edge stands on piles over the river.
    step = 5.6 if m.detail else 11.2
    for i in range(int(136/step)+1):
        m.column(-17.1, -60.2+i*step, RIVER, .32, DECK-.7-RIVER, PILE, 6 if m.detail else 4, cap=False)
    for y in (-60.4, 75.4):
        for i in range(6 if m.detail else 3):
            m.column(-11+i*(5 if m.detail else 10), y, RIVER, .32, DECK-.7-RIVER, PILE,
                     6 if m.detail else 4, cap=False)
    fence(m, (-17.5, 75.7), (17, 75.7), DECK)
    fence(m, (-17.5, 47.6), (-17.5, 75.7), DECK)
    fence(m, (-14, -60.8), (17, -60.8), DECK)
    # Two grassed mounds.
    for x, y, a, b in ((8, 56.5, 7.5, 5.5), (10, -46.8, 6.5, 5)):
        n = 28 if m.detail else 14
        rings = [([(x+a*k*cos(tau*i/n), y+b*k*sin(tau*i/n)) for i in range(n)], z)
                 for k, z in ((1.04, DECK), (1.04, PLINTH+.14), (1, PLINTH+.14), (.72, PLINTH+.55), (.36, PLINTH+.78))]
        m.sides(*rings[0], *rings[1], EDGE)
        m.sides(*rings[1], *rings[2], EDGE)
        m.sides(*rings[2], *rings[3], GRASS)
        m.sides(*rings[3], *rings[4], GRASS)
        m.cap(*rings[4], GRASS)
    # Planting bed beside the north vault.
    m.box(6.2, 40.6, PLINTH, 10, 5.6, .12, "8a7259", bottom=False)
    if m.detail:
        for i in range(9):
            shrub(m, 2.4+i*.97, 38.8+(i*37 % 41)/11, PLINTH+.1, .42+(i % 3)*.12,
                  ("8d8f55", "a07f4e", "6f8a4c")[i % 3], 6)
        # Long planter with seats, cycle stands and light poles.
        m.box(-8, 70, DECK, 9, 2.7, .95, "9b9a94", top="77706a")
        m.box(-8, 70, DECK+.95, 8.2, 1.8, .18, "6f8250", bottom=False)
        for i in range(15):
            m.box(.4+i*1.15, 71, DECK, .07, 1.7, .8, DARK, bottom=False)
        for y in (-40.5, -38.7):
            m.box(-6.5, y-6, PLINTH, 2.6, .5, .46, "8c8579", bottom=False)
    for y in (52, 58, 64):
        m.column(-13.3, y, DECK, .1, h(8)-DECK, STEEL, 5)
        m.light(-13.3, y, h(8), 7, "ffd9a0", True)
    # Tall sidewalk masts with a ribbed metal sleeve at the top.
    for y in (-61, -53, -45, -37, 34.3, 42.2, 50.3, 58, 66, 73.9):
        m.column(21.1, y, .1, .1, 3.5, STEEL, 5, cap=False)
        m.column(21.1, y, 3.6, .17, h(7.5)-3.6, SLAT, 6)
        if m.detail:
            for k in range(5):
                m.column(21.1, y, 3.75+k*.33, .23, .1, DARK, 6)
    for y in (-53, -37, 42.2, 58):
        m.light(21.1, y, 3.4, 8, "ffdca8")


def glazing(m, a, b, z, top, bays, rows, seed, paint=PANE):
    """A flush glass wall with thin joints and a scatter of lit panes."""
    w = m.wall(a, b)
    m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, top), w.pt(0, top), paint)
    dx, dz = w.length/bays, (top-z)/rows
    for i in range(bays):
        for j in range(rows):
            if occupied(i+seed, j*3+seed):
                w.panel(dx*(i+.5), z+j*dz+.06, dx-.12, dz-.12, window("8fbdb2"), .025)
    if m.detail:
        for i in range(bays*2+1):
            w.panel(min(w.length-.04, max(.04, i*dx/2)), z, .07, top-z, MULL, .045)
        for j in range(1, rows*2):
            w.panel(w.length/2, z+j*dz/2-.03, w.length, .06, MULL, .05)


def hall(m):
    """The long glass waiting room, its roof plant and the white rear wing."""
    x0, x1, y0, y1 = -14, -2.8, -42.4, 46.2
    top = ROOF-.5
    glazing(m, (x0, y1), (x0, y0), PLINTH, top, 24, 4, 3)
    glazing(m, (x0, y0), (x1, y0), PLINTH, top, 4, 4, 11)
    glazing(m, (x1, y1), (x0, y1), PLINTH, top, 4, 4, 23)
    glazing(m, (x1, y0), (x1, -37.6), PLINTH, top, 2, 4, 31)
    glazing(m, (x1, 35), (x1, y1), PLINTH, top, 4, 4, 41)
    m.quad((x1, -37.6, REAR-.2), (x1, 35, REAR-.2), (x1, 35, top), (x1, -37.6, top), PANEL)
    m.box(-8.25, 1.85, top, 12.5, 90.5, .5, WHITE, top="8f8a83")
    # White floor edge behind the promenade.
    m.box(-14.12, 1.9, WALK-.35, .2, 88.4, .5, WHITE)
    fence(m, (-14.3, 46.9), (-14.3, -43.2), ROOF, rails=(.45, .25), post=6)
    # Framed doors at both ends.
    for y, s in ((-42.4, -1), (46.2, 1)):
        m.box(-11.4, y+s*.45, PLINTH, 3, .9, 2.9, "a6aaa8")
        m.box(-11.4, y+s*.93, PLINTH+.05, 2.2, .06, 2.3, DEEP)
    # Service wing, panelled in white, between the hall and the towers.
    m.box(-.05, -1.25, PLINTH, 5.3, 72.5, REAR-PLINTH, PANEL, top="a7a49d", bottom=False)
    for y0, y1 in ((-30.4, -23.2), (20.3, 28)):
        m.box(10.1, (y0+y1)/2, DECK, 15.1, y1-y0, REAR-DECK, PANEL, top="a7a49d", bottom=False)
        if m.detail:
            for k in range(1, 6):
                m.box(10.1, (y0+y1)/2, DECK+k*1.42, 15.16, y1-y0+.06, .05, SEAM, top=False, bottom=False)
            w = m.wall((17.65, y0), (17.65, y1))
            for s in (1.5, 3.7, 5.7):
                w.panel(s, h(8), 1.5, 1.2, DEEP, .05)
    if m.detail:
        for y in (-37.5, 35):
            for k in range(1, 6):
                m.box(-.05, y, PLINTH+k*1.38, 5.3, .06, .05, SEAM, top=False, bottom=False)
    # Rooftop frame with five long air handlers, two fans and a rear unit.
    m.box(-5.2, 1.25, h(14.1), 5.4, 59.5, .16, DARK)
    for i in range(10 if m.detail else 5):
        y = -28+i*(6.5 if m.detail else 14.6)
        for x in (-7.7, -2.8):
            m.box(x, y, ROOF, .16, .16, h(14.1)-ROOF, STEEL, top=False, bottom=False)
    for x in (-7.8, -2.6):
        fence(m, (x, -28.4), (x, 30.9), h(14.26), rails=(.9, .45), post=5)
    for y0, y1 in ((-27.6, -16.5), (-15.4, -7.2), (-2.6, 5.3), (7.8, 16.4), (19.6, 30.3)):
        m.box(-5.1, (y0+y1)/2, h(14.4), 2.9, y1-y0, h(16.4)-h(14.4), "c4c7c3", top="b3b6b2")
        if m.detail:
            n = round((y1-y0)/2.1)
            for i in range(n):
                y = y0+(y1-y0)*(i+.5)/n
                m.column(-5.1, y, h(16.4), .72, .14, DARK, 8)
                for x, s in ((-6.58, -1), (-3.62, 1)):
                    m.box(x, y, h(14.8), .05, 1.3, 1.1, "7e8583", top=False, bottom=False)
    m.box(-.2, 11, REAR, 1.4, 11.5, h(16.7)-REAR, "b7bab6", top="a9aca8")
    for y in (-22, 24.7):
        m.column(-10.3, y, ROOF, .95, 1, STEEL, 10 if m.detail else 6)
        m.column(-10.3, y, ROOF+1, 1.25, .4, "c8cccb", 10 if m.detail else 6)


def vault(m, base, crest, seed):
    """Curved glass entrance hall. The laser returns follow a quarter ellipse."""
    x0, x1 = 3.4, 14.6
    top = h(16.2)
    n = 10 if m.detail else 5
    north = base > crest

    def rib(t):
        # Even steps around the curve, from the plaza up to the crest.
        a = pi/2*t
        return crest+(base-crest)*cos(a), PLINTH+(top-PLINTH)*sin(a)

    pts = [rib(i/n) for i in range(n+1)]
    for (ya, za), (yb, zb) in zip(pts, pts[1:]):
        a, b, c, d = (x0, ya, za), (x1, ya, za), (x1, yb, zb), (x0, yb, zb)
        m.quad(*((b, a, d, c) if north else (a, b, c, d)), VAULT)
    for x, flip in ((x0, True), (x1, False)):
        fan = [(x, y, z) for y, z in pts]
        foot = (x, crest, PLINTH)
        for a, b in zip(fan, fan[1:]):
            m.tri(*((foot, b, a) if flip != north else (foot, a, b)), DEEP)
    rear = [(x0, crest, REAR), (x1, crest, REAR), (x1, crest, top), (x0, crest, top)]
    m.quad(*(rear if north else rear[::-1]), PANEL)
    out = .05 if north else -.05
    # Lit panes sit in the curved grid, one step below the crest and lower.
    grid = [rib(i/10) for i in range(11)]
    for i in range(8):
        for j in range(0, 8, 2):
            if occupied(i+seed, j+seed, 20):
                (ya, za), (yb, zb) = grid[j], grid[j+2]
                xa, xb = x0+(x1-x0)*i/8+.08, x0+(x1-x0)*(i+1)/8-.08
                q = [(xa, ya+out, za+.1), (xb, ya+out, za+.1), (xb, yb+out, zb), (xa, yb+out, zb)]
                m.quad(*((q[1], q[0], q[3], q[2]) if north else q), window("a5d0c3"))
    if m.detail:
        for i in range(9):
            x = x0+(x1-x0)*i/8
            for (ya, za), (yb, zb) in zip(pts, pts[1:]):
                m.beam((x, ya+out, za+.03), (x, yb+out, zb+.03), .05, MULL, 3)
        for y, z in pts[1:]:
            m.beam((x0, y+out, z+.03), (x1, y+out, z+.03), .05, MULL, 3)
    else:
        for x in (x0, x1):
            for (ya, za), (yb, zb) in zip(pts, pts[1:]):
                m.beam((x, ya, za), (x, yb, zb), .1, MULL, 3)
    # Entrance block on the street side, with a blank fascia.
    y0, y1 = (28.2, 33) if north else (-36.6, -31.4)
    m.box(13.9+.9, (y0+y1)/2, DECK, 1.8, y1-y0, h(6.65)-DECK, PANEL, bottom=False)
    m.box(17.5, (y0+y1)/2, DECK, 4, y1-y0-.2, h(5.75)-DECK, WHITE, bottom=False)
    s = 1 if north else -1
    m.box(17.4, (y1 if north else y0)-s*.06, DECK+.05, 2.6, .16, 2.4, DEEP)
    m.box(19.52, (y0+y1)/2, DECK+.05, .1, 3, 2.4, DEEP)
    m.light(17.4, (y1 if north else y0)+s*1.2, DECK+2.6, 6, "ffe0b0")


def tower(m, y0, y1, north):
    x0, x1 = .7, 17.5
    xc, yc = (x0+x1)/2, (y0+y1)/2
    w, d = x1-x0, y1-y0
    band, drop = h(41.5), h(36)
    roof = h(42)
    m.box(xc, yc, DECK, w, d, band-DECK, RED, top=False, bottom=False)
    # The ribbed crown steps down at each corner like a folded cloth.
    k = .22
    outer, inner = rectangle(xc, yc, w+2*k, d+2*k), rectangle(xc, yc, w-1.1, d-1.1)
    m.prism(outer, band, CROWN, CROWNED, cap=False)
    m.cap(outer, CROWN, "6e4936", holes=(inner[::-1],))
    m.cap(outer[::-1], band, RIB)
    m.sides(inner[::-1], roof, inner[::-1], CROWN, "7c5341")
    m.cap(inner, roof, "8f7a63")
    for x in (x0, x1):
        for y in (y0, y1):
            sx, sy = (1 if x == x0 else -1), (1 if y == y0 else -1)
            m.box(x+sx*.72, y+sy*.72, drop, 1.88, 1.88, band-drop, CROWNED, top=False)
    west, east = m.wall((x0, y1), (x0, y0)), m.wall((x1, y0), (x1, y1))
    south, nside = m.wall((x0, y0), (x1, y0)), m.wall((x1, y1), (x0, y1))
    strips = [(west, west.length*t, 1.25) for t in (.29, .42, .55, .68)]
    strips += [(east, east.length*t, 1.35) for t in (.2, .35, .5, .65, .8)]
    # The faces in the slot between the towers have no louvers.
    strips.append((nside if north else south, w*.5, 2.1))
    lo, hi = h(13.2), h(38.4)
    for wall, s, wide in strips:
        foot = lo if wall is not east else h(9.5)
        wall.panel(s, foot, wide, hi-foot, GREEN, .05)
        if m.detail:
            for z in range(12):
                wall.panel(s, foot+(hi-foot)*(z+.3)/12, wide-.1, (hi-foot)/12*.42, FINS, .08)
            for side in (-1, 1):
                wall.box(s+side*(wide/2+.09), foot, .18, .24, hi-foot, RIB, .1)
    if m.detail:
        for wall in (west, east, south, nside):
            n = round(wall.length/.95)
            for i in range(n):
                wall.panel(wall.length*(i+.5)/n, band+.1, .34, CROWN-band-.4, RIB, k+.05)
            for s in (.25, .95, wall.length-.95, wall.length-.25):
                wall.panel(s, drop+.1, .3, band-drop, RIB, k+.05)
        # Stringcourse beneath the crown.
        m.box(xc, yc, band-.35, w+.16, d+.16, .22, "c08a68", top=False, bottom=False)
    # Roof houses and the open fan shafts.
    if north:
        m.box(4.8, 6, roof, 7, 4.6, 3.1, "9c8468")
        shafts = (2.6, 10.6)
    else:
        m.box(6.2, -8.6, roof, 4.4, 4.8, 3.1, "9c8468")
        m.box(4.2, -17.4, roof, 6, 7.2, CROWN-roof-.15, "9c8468")
        shafts = (-16.8, -5.6)
    a, b = shafts
    m.box(14.2, (a+b)/2, roof+.03, 4.6, b-a, .12, "2d2926", bottom=False)
    for i in range(5 if m.detail else 3):
        y = a+(b-a)*i/(4 if m.detail else 2)
        m.box(14.2, y, roof, 4.8, .35, CROWN-roof-.1, "81533d", bottom=False)
    m.box(11.7, (a+b)/2, roof, .35, b-a, CROWN-roof-.1, "81533d", bottom=False)


def towers(m):
    tower(m, .6, 20.3, True)
    tower(m, -23.2, -3.7, False)
    # Bridge and low infill in the slot between them.
    m.box(9, -1.55, h(31), 5, 4.3, h(39)-h(31), GREEN)
    m.box(9, -1.55, DECK, 16.4, 4.3, h(7)-DECK, "7c5341", bottom=False)
    if m.detail:
        for z in range(5):
            m.box(6.46, -1.55, h(31.5)+z*1.5, .08, 3.9, .7, FINS)
    # Low canopy along the sidewalk.
    m.box(19.5, -1.4, h(6.3), 4, 56.8, .32, WHITE, top="b9bab5")
    for i in range(8 if m.detail else 4):
        y = -28+i*(7.6 if m.detail else 17.7)
        m.column(21, y, .1, .13, h(6.3)-.1, STEEL, 6 if m.detail else 4, cap=False)
        m.light(20, y, h(6.2), 5, "ffdca8")


def louvers(m, a, b, z, top):
    """Open horizontal slats in a slim frame."""
    n = max(3, round((top-z)/.42)) if m.detail else max(2, round((top-z)/1.1))
    w = m.wall(a, b)
    tall = (top-z)/n*(.5 if m.detail else .56)
    for i in range(n):
        q = z+(top-z)*(i+.25)/n
        w.panel(w.length/2, q, w.length, tall, SLAT, .03)
        v = m.wall(b, a)
        v.panel(v.length/2, q, v.length, tall, SLAT, .03)


def promenade(m):
    """Upper walkway along the river front, with its sun screens and stairs."""
    slab = WALK-.38
    m.box(-15.9, 0, slab, 3.8, 68, .38, WHITE, top="b5b3ac")
    m.box(-16.75, -48, slab, 5.5, 28, .38, WHITE, top="b5b3ac")
    step = 4.1 if m.detail else 8.2
    for i in range(int(96/step)+1):
        y = -61.6+i*step
        x = -17.4
        m.column(x, y, DECK, .17, slab-DECK, WHITE, 6 if m.detail else 4, cap=False)
        if y < 21:
            m.box(-17.95, y, slab, .16, .16, h(11.4)-slab, WHITE, bottom=False)
    fence(m, (-18.1, 34), (-18.1, -34), WALK)
    fence(m, (-19.4, -34), (-19.4, -61.8), WALK)
    fence(m, (-19.4, -61.8), (-14, -61.8), WALK)
    m.beam((-17.95, 20.6, h(11.4)), (-17.95, -61.6, h(11.4)), .1, WHITE, 4)
    top, foot = h(11.3), h(7.8)
    for a, b, z in ((20.5, 13.6, foot), (12.4, -11, h(9.9)), (-19.8, -30.6, foot),
                    (-37.4, -45, h(9.4)), (-46, -53, h(9.4)), (-54, -61.4, foot)):
        louvers(m, (-17.95, a), (-17.95, b), z, top)
    # Louvered lift enclosure and return wall at the south corner.
    x0, x1, y0, y1 = -13, -9.1, -61, -57
    m.box((x0+x1)/2, (y0+y1)/2, DECK, 2.7, 2.7, h(10.6)-DECK, DARK)
    for p in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
        m.box(*p, DECK, .18, .18, h(11.45)-DECK, WHITE, bottom=False)
    for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        louvers(m, a, b, DECK+1, h(11.4))
    louvers(m, (-17.9, -61.4), (-13.2, -61.4), h(7.8), h(11.3))
    # Stairs down to each plaza.
    stairs(m, (-14, -55.4), (-4.6, -55.4), 2.4, WALK, DECK)
    stairs(m, (-15.9, 34), (-15.9, 42), 2.6, WALK, DECK)
    # White viewing balcony at the northwest corner.
    ring = [(-14, 40.4), (-14, 42.8), (-19.4, 47), (-21, 46.6), (-21, 45.2)]
    m.prism(ring, h(7.45), h(7.85), WHITE, cap="c9cbc6", bottom=True)
    fence(m, ring[2], ring[1], h(7.85))
    fence(m, ring[3], ring[2], h(7.85))
    fence(m, ring[0], ring[4], h(7.85))
    fence(m, ring[4], ring[3], h(7.85))


def stairs(m, a, b, width, z0, z1):
    dx, dy = b[0]-a[0], b[1]-a[1]
    run = sqrt(dx*dx+dy*dy)
    ux, uy = dx/run, dy/run
    nx, ny = -uy*width/2, ux*width/2
    if m.detail:
        n = 14
        rise = (z0-z1)/n
        for i in range(n):
            t = (i+.5)/n
            m.box(a[0]+dx*t, a[1]+dy*t, z0-(i+1)*rise-.12, run/n if ux else width,
                  width if ux else run/n, .16, "c2c1bb")
    else:
        p, q = (a[0]+nx, a[1]+ny, z0), (a[0]-nx, a[1]-ny, z0)
        m.quad(q, (b[0]-nx, b[1]-ny, z1), (b[0]+nx, b[1]+ny, z1), p, "c2c1bb")
        low = [(x, y, z-.2) for x, y, z in (p, (b[0]+nx, b[1]+ny, z1), (b[0]-nx, b[1]-ny, z1), q)]
        m.quad(*low, "a9a8a2")
    for s in (-1, 1):
        fence(m, (a[0]+s*nx, a[1]+s*ny), (b[0]+s*nx, b[1]+s*ny), z0, z1, post=2)


def gangways(m):
    """Covered ramps from the floats, with a low folded roof."""
    for y, w in ((30, 6.8), (-32.8, 6.5)):
        x0, x1 = -40, -17.9
        z0, z1 = h(4.8), h(6.1)
        slope(m, x0, x1, y-w/2+.3, y+w/2-.3, FLOAT+.06, DECK, .4, FLOOR, "6d7173")
        for s in (-1, 1):
            e = y+s*w/2
            q = [(x0, e, z0), (x1, e, z1), (x1, y, z1+.24), (x0, y, z0+.24)]
            m.quad(*(q if s < 0 else q[::-1]), "d3d1c8" if s < 0 else "c3c2bb")
            low = [(a, b, c-.12) for a, b, c in q]
            m.quad(*(low[::-1] if s < 0 else low), "8f9392")
            m.beam((x0, e, z0-.08), (x1, e, z1-.08), .13, STEEL, 4)
            fence(m, (x0, e-s*.35), (x1, e-s*.35), FLOAT, DECK, rails=(1.1, .6))
            n = 6 if m.detail else 3
            for i in range(n):
                t = (i+.5)/n
                x = x0+(x1-x0)*t
                m.box(x, e-s*.35, FLOAT-.2, .15, .15, z0+(z1-z0)*t-FLOAT+.2, STEEL, top=False, bottom=False)
        for x in (-34, -24):
            m.box(x, y, h(4.6), .5, .5, .1, LAMP)
            m.light(x, y, h(4.6), 7, "ffe2b4")


def floats(m):
    """Three long barges under one canopy, and a finger float at each end."""
    ends = (-47.8, -16.2, 15.4, 47)
    for a, b in zip(ends, ends[1:]):
        m.box(-45.6, (a+b)/2, RIVER, 11.1, b-a-.35, FLOAT-RIVER, HULL, top=FLOOR, bottom=False)
        # The roof falls toward the terminal, with a gap over each hinge.
        slope(m, -48.7, -40.2, a+.14, b-.14, h(6), h(5), .3, standing_seam("cfcdc4"), "8f9599")
        m.box(-48.8, (a+b)/2, h(5.45), .2, b-a-.2, .62, DARK)
        n = 4 if m.detail else 2
        for i in range(n):
            y = a+(b-a)*(i+.5)/n
            for x, z in ((-47.4, 5.7), (-41.6, 4.9)):
                m.box(x, y, FLOAT, .22, .22, h(z)-FLOAT, DARK, top=False, bottom=False)
            m.box(-44.5, y, h(5.05), .4, 1.5, .1, LAMP)
            m.light(-44.5, y, h(5), 8, "ffe2b4")
        if m.detail:
            for i in range(3):
                m.box(-43.2, a+(b-a)*(i+.5)/3+2, FLOAT, .5, 2.6, .46, "7d8284", bottom=False)
    fingers = ([(-72, 42.8), (-68.5, 40.8), (-56, 40.6), (-51.2, 38), (-51.2, 46.8), (-72, 46.8)],
               [(-72, -49.4), (-51.2, -49.4), (-51.2, -41.6), (-57, -43), (-68.5, -43), (-72, -45.4)])
    for ring in fingers:
        m.prism(ring, RIVER, FLOAT, HULL, cap=FLOOR)
        for a, b in zip(ring[:3], ring[1:4]) if ring is fingers[0] else zip(ring[2:5], ring[3:6]):
            fence(m, a, b, FLOAT)
        y = ring[0][1]
        m.light(-62, 44 if y > 0 else -46, FLOAT+2.4, 8, "ffe2b4")
    # Lifting bow ramps between fender piles at the five river slips.
    slips = (-39.5, -21.5, -2, 17.5, 35)
    for y in slips:
        for s in (-1, 1):
            m.box(-51.4, y+s*1.35, FLOAT-.4, .3, .3, h(4.9)-FLOAT, STEEL)
        m.box(-51.4, y, h(4.35), .34, 3, .3, STEEL)
        m.quad((-53.2, y-1.05, FLOAT+.55), (-50.6, y-1.05, FLOAT+.06),
               (-50.6, y+1.05, FLOAT+.06), (-53.2, y+1.05, FLOAT+.55), "777c7e")
        m.quad((-53.2, y+1.05, FLOAT+.43), (-50.6, y+1.05, FLOAT-.06),
               (-50.6, y-1.05, FLOAT-.06), (-53.2, y-1.05, FLOAT+.43), "55595b")
        for s in (-1, 1):
            if m.detail:
                for k in range(4):
                    m.column(-51.75, y+s*(2.5+k*.62), RIVER, .27, h(3.9)-RIVER, "2c2b2b", 6)
            else:
                m.box(-51.75, y+s*3.4, RIVER, .5, 2.4, h(3.9)-RIVER, "2c2b2b", bottom=False)
    for a, b in zip((-47.8,)+slips, slips+(47,)):
        lo = a+(5 if a in slips else 7)
        hi = b-(5 if b in slips else 9)
        if hi-lo > 1:
            fence(m, (-50.9, lo), (-50.9, hi), FLOAT)
    fence(m, (-40.25, -29), (-40.25, 26), FLOAT)
    # Square pile guides that hold the floats against the tide.
    for y in (-44.6, 41.6):
        for x in (-38.6, -34.2):
            for s in (-1, 1):
                m.column(x, y+s*2.6, RIVER, .32, h(5.6)-RIVER, PILE, 7 if m.detail else 4)
        for z in (h(3.9), h(5.2)):
            for s in (-1, 1):
                m.box(-36.4, y+s*2.6, z, 4.7, .36, .34, DARK)
                m.box(-36.4+s*2.2, y, z, .36, 5.2, .34, DARK)
    # Four mooring monopiles out in the river, each with a pale cap and a collar.
    for x, y in ((-85.1, 25.4), (-78.1, -28.9), (-64, 26), (-64, -29)):
        n = 12 if m.detail else 7
        m.column(x, y, RIVER, .62, h(6.1)-RIVER, "6f6c67", n, cap=False)
        m.column(x, y, h(6.1), .68, .45, "eceae2", n, .3)
        m.column(x, y, RIVER, 1, 2.6, "2f2e2e", n, cap="46443f")


def build(m):
    deck(m)
    hall(m)
    vault(m, -38.3, -29.2, 5)
    vault(m, 35.2, 26.2, 17)
    towers(m)
    promenade(m)
    gangways(m)
    floats(m)
