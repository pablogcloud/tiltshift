"""Federal Reserve Bank of New York, 33 Liberty Street.

A rusticated palazzo on a wedge block. Local +X is east and +Y is north.
Wall positions run counterclockwise, from Nassau Street along Liberty first.
"""
from math import hypot, radians

from art import (ashlar, circle, edges, glass, metal, rectangle,
                 room_window, shingle, warm)

PLACE = dict(name="Federal Reserve Bank of New York", at=[-74.0086823, 40.7083962],
             angle=0, group="building", detail=92, replace=[[0, 0, 8, 8]],
             anchor=[0, 0, 82], view=[6, -6, 44, 18.0, 47, -62])

STONE = ashlar("cdbfa6")
BASE = ashlar("c2b295")
TRIM = "d9ccb4"
SHADE = "8f8069"
JOINT = "a3947b"
OCHRE = ashlar("cbb083")
IRON = metal("33363a")
PANE = "485862"
TILE = shingle("93492f")
DECK = "744a3f"
LEAD = "6f7b78"

# City footprint corners. The three long street walls are straight to 0.1 m.
SITE = [(-49.58, 27.07), (34.14, -64.66), (36.09, -64.41), (48.54, -46.72),
        (48.16, -44.23), (-14.14, 57.09), (-15.46, 59.24), (-19.97, 59.57)]
# City roof survey: upper block, tile eave and flat deck, in matching order.
UPPER = [(-44.6, 26.5), (33.6, -59.2), (35.7, -59.1), (45.07, -45.73),
         (33.6, -27.13), (-15.8, 53.0), (-19.3, 53.7)]
EAVE = [(-40.9, 26.4), (29.2, -50.3), (29.2, -50.3), (39.6, -42.0),
        (29.9, -24.5), (-16.8, 49.5), (-19.5, 49.4)]
RIDGE = [(-30.9, 26.4), (30.0, -40.45), (30.1, -40.4), (30.2, -40.3),
         (23.5, -28.3), (-18.95, 39.15), (-19.05, 39.2)]
PAVILION = [(29.3, -54.4), (29.7, -59.3), (32.5, -62.6), (37.4, -62.2),
            (39.9, -58.6), (39.5, -53.7)]
TOWER = (44.45, -45.95)

LEDGE, BALCONY, ARCADE, TERRACE = 2.6, 14.5, 47.2, 53.3
STOREY = (ARCADE - 15.6) / 7
PITCH = 5.95


def offset(ring, d):
    """Move every edge outward by d and intersect the neighbours."""
    out = []
    for i, (x, y) in enumerate(ring):
        n = []
        for (a, b), (u, v) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            k = hypot(u-a, v-b)
            n.append(((v-b)/k, (a-u)/k))
        (a, b), (u, v) = n
        k = d / (1 + a*u + b*v)
        out.append((x + k*(a+u), y + k*(b+v)))
    return out


def rim(m, outer, inner, floor, top, tint, coping):
    """The inside and coping of a parapet."""
    m.cap(outer, top, coping, holes=[inner])
    m.sides(inner[::-1], floor, inner[::-1], top, tint)


def fronts():
    """Wall corners, bay centres, and the bays that have a single window."""
    return [
        (0, 1, [6.8 + PITCH*i for i in range(20)], {0, 18, 19}),
        (2, 3, [3.2, 8.4, 13.4, 18.5], {0, 3}),
        (4, 5, [6 + PITCH*i for i in range(19)], {1, 18}),
        (7, 0, [4.2 + 5.93*i for i in range(7)], {0, 6}),
    ]


def ground(m, w, face, bays):
    """Iron-grilled arches and the small square storey under the balcony."""
    for i, s in enumerate(bays):
        x, y = w.xy(s)
        if face == 0 and i == 6:
            continue
        square = (face == 1 and i in (0, 3)) or (face == 0 and i in (17, 19)) or (face == 2 and i == 0)
        pane = room_window("3b444a", x, y, 3)
        if square:
            w.panel(s, LEDGE+.5, 1.7, 5.1, pane, .12)
        else:
            if m.detail:
                w.arch(s, LEDGE+.3, 4.5, 7.6, TRIM, .07, 8)
                w.arch(s, LEDGE+.3, 3.2, 6.9, SHADE, .11, 8)
            w.arch(s, LEDGE+.3, 2.8, 6.65, pane, .15, 8 if m.detail else 4)
            if m.detail:
                for u in (-.7, 0, .7):
                    w.panel(s+u, LEDGE+.3, .09, 6.1, IRON, .2)
                for h in (1.6, 3.2, 4.9):
                    w.panel(s, LEDGE+.3+h, 2.8, .1, IRON, .2)
        w.panel(s, 11.3, 1.55, 1.95, room_window("3b444a", x, y, 11.3), .12)
        # The street falls to the east and exposes a raised basement.
        if (face == 0 and i > 13) or face == 1 or (face == 2 and i < 11):
            w.panel(s, -.3, 1.05, 1.7, glass("30383d"), .36)


def shaft(m, w, bays, single):
    """Seven office storeys. The lowest has pairs of round-headed windows."""
    for i, s in enumerate(bays):
        for u in ((0,) if i in single else (-.98, .98)):
            for j in range(7):
                z = 15.6 + STOREY*j + (.25 if not j else 1.15)
                pane = room_window(PANE, *w.pt(s+u, z))
                if j == 0 and i not in single:
                    w.arch(s+u, z, 1.32, 3.1, pane, .09, 5 if m.detail else 2)
                    continue
                w.panel(s+u, z, 1.3, 2.3, pane, .09)
                if m.detail:
                    w.panel(s+u, z+2.3, 1.3, .2, SHADE, .1)
                    w.panel(s+u, z+1.1, 1.3, .09, IRON, .13)


def arcade(m, w, bays, single):
    """Tenth storey: a corbelled arcade, five small arches to the bay."""
    step = 1.19
    # Extend the regular rhythm of the bays past both ends of the wall.
    first = bays[0] - step*int((bays[0]-.5)/step)
    lights = {}
    for i, s in enumerate(bays):
        for k in ((0,) if i in single else (-1, 0, 1)):
            lights[round((s + k*step - first)/step)] = True
    if not m.detail:
        w.panel(w.length/2, ARCADE+.3, w.length-.3, 3.0, JOINT, .05)
    for k in range(int((w.length - .3 - first)/step) + 1):
        s = first + k*step
        if k in lights:
            pane = room_window(PANE, *w.pt(s, ARCADE))
            if m.detail:
                w.arch(s, ARCADE+.3, .86, 3.35, pane, .08, 4)
            else:
                w.panel(s, ARCADE+.3, .86, 3.0, pane, .09)
        elif m.detail:
            w.arch(s, ARCADE+.3, .86, 3.35, SHADE, .06, 4)
        if m.detail and s+step/2 < w.length:
            q = s+step/2
            a, b = (w.pt(q+v, ARCADE+.9, .06) for v in (-.15, .15))
            c, d = (w.pt(q+v, ARCADE+2.9, .5) for v in (.15, -.15))
            m.quad(a, b, c, d, TRIM)
            m.quad(d, c, w.pt(q+.15, ARCADE+3.9, .5), w.pt(q-.15, ARCADE+3.9, .5), TRIM)


def corbels(m, w, z, out=.04):
    if not m.detail:
        w.panel(w.length/2, z, w.length, .75, SHADE, out)
        return
    n = max(1, round(w.length/1.19))
    for i in range(n):
        w.arch((i+.5)*w.length/n, z, .8, .95, SHADE, out, 3)


def upper(m):
    ring = UPPER
    m.sides(ring, TERRACE, ring, 69.1, STONE)
    crown = offset(ring, .36)
    m.prism(crown, 69.1, 72, STONE, cap=False, bottom=True)
    rim(m, crown, offset(ring, -.45), 71.5, 72, STONE, TRIM)
    liberty, east, north, nassau = (m.wall(ring[a], ring[b]) for a, b in
                                    ((0, 1), (2, 3), (3, 5), (6, 0)))
    for w in (liberty, east, north, nassau):
        corbels(m, w, 68.1)
        w.panel(w.length/2, 58.1, w.length, .3, TRIM, .14)

    # Upper bays share the lower bay centres. Setbacks shift their origin.
    for i in range(1, 17):
        s = 6.8 + PITCH*i - 3.75
        if m.detail:
            liberty.arch(s, 59, 4.1, 7.1, TRIM, .05, 8)
        liberty.arch(s, 59, 3.6, 6.85, "5a4d42", .09, 8 if m.detail else 4)
        # Inner wall of the open loggia, catching light on one side.
        liberty.panel(s+1.25, 59, .95, 4.9, "8b7963", .12)
        liberty.panel(s, 59, 3.6, .95, IRON, .16)
        liberty.panel(s, 55.9, 1.9, .95, glass(PANE), .08)
    for s in (107.5, 112):
        for z in (55.3, 60.2, 64):
            liberty.panel(s, z, 1.1, 1.9, room_window(PANE, *liberty.pt(s, z)), .08)

    def great(w, s):
        x = room_window("4d626e", *w.pt(s, 59))
        if m.detail:
            w.arch(s, 59, 4.1, 7.1, TRIM, .05, 8)
        w.arch(s, 59, 3.6, 6.85, x, .09, 8 if m.detail else 4)
        if m.detail:
            for u in (-.75, .75):
                w.panel(s+u, 59, .13, 6.4, IRON, .13)
            w.panel(s, 64, 3.6, .15, IRON, .13)
            w.panel(s, 61.4, 3.6, .1, IRON, .13)

    for i in range(1, 6):
        s = 4.2 + 5.93*i - 3.35
        great(nassau, s)
        nassau.panel(s, 55.9, 1.9, .95, glass(PANE), .08)
    for i in range(2, 19):
        s = 6 + PITCH*i - 1.6
        if s < north.length - 3:
            great(north, s)
            for u in (-1, 1):
                north.panel(s+u, 55, 1.25, 1.95, room_window(PANE, *north.pt(s+u, 55)), .08)
    north.panel(8.7, 55, 1.25, 1.95, glass(PANE), .08)
    for s in (3.4, 6.6, 9.8):
        for z in (59.2, 63.7):
            east.panel(s, z, 1.15, 1.9, room_window(PANE, *east.pt(s, z)), .08)
    for s in (8.1, 9.9):
        east.panel(s, 54.7, 1.3, 2.3, IRON, .08)


def turret(m):
    x, y = TOWER
    n = 24 if m.detail else 14
    m.column(x, y, TERRACE, 3.95, 15.8, STONE, n, cap=False)
    m.column(x, y, 58.1, 4.08, .3, TRIM, n)
    m.cap(circle(x, y, 4.3, n)[::-1], 69.1, SHADE)
    m.column(x, y, 69.1, 4.3, 3.3, STONE, n, cap=TRIM)
    for i, (a, b) in enumerate(edges(circle(x, y, 3.97, n))):
        w = m.wall(a, b)
        if m.detail:
            w.arch(w.length/2, 68.1, .74, .95, SHADE, .05, 3)
        else:
            w.panel(w.length/2, 68.1, w.length, .75, SHADE, .05)
    # Slit windows follow the stair inside the outward half.
    for a, zs in ((-62, (55.2, 60, 64.7)), (-12, (56.8, 61.7, 66)), (38, (55.2, 60, 64.7))):
        p = circle(x, y, 4.0, 1, radians(a-6))[0]
        q = circle(x, y, 4.0, 1, radians(a+6))[0]
        w = m.wall(p, q)
        for z in zs:
            w.panel(w.length/2, z, .72, 1.5, glass(PANE), .09)
    rail = circle(x, y, 4.05, 14 if m.detail else 8)
    m.edge(rail, 73.5, .05, IRON, 3)
    if m.detail:
        m.edge(rail, 72.95, .035, IRON, 3)
        for p in rail:
            m.beam((*p, 72.4), (*p, 73.5), .04, IRON, 3)
    m.beam((x-4.4, y-3.4, 72), (x-4.4, y-3.4, 75.2), .07, IRON, 3)


def roof(m):
    gutter = offset(UPPER, -.45)
    m.sides(gutter, 71.5, EAVE, 75.2, TILE)
    m.sides(EAVE, 75.2, RIDGE, 80.7, TILE)
    m.cap(RIDGE, 80.7, DECK)
    if m.detail:
        m.edge(RIDGE, 80.72, .16, "b9a28f", 4)
    along = radians(-46.5)
    # The cooling cells follow the city survey. Their dark screen is estimated.
    screen = rectangle(-12.6, 2.2, 31, 8.4, along)
    inner = rectangle(-12.6, 2.2, 30.4, 7.8, along)
    m.sides(screen, 72.6, screen, 81.9, metal("3d4346"))
    rim(m, screen, inner, 80.9, 81.9, metal("3d4346"), "596165")
    m.cap(inner, 80.9, "545c5f")
    w = m.wall((-19.3, 9.4), (.4, -11.5))
    ux, uy = w.cs, w.sn
    for i in range(5):
        t = (i-2)*4.2
        px, py = -9.5 + ux*t, -1.15 + uy*t
        m.box(px, py, 80.95, 3.8, 5.9, .45, "8b9496", along, bottom=False)
        m.column(px, py, 81.4, 1.6, .35, "697275", 12 if m.detail else 7, cap="30373a")
    m.box(-21.4, 24.2, 80.3, 9.2, 6.2, 2.1, "aeb3b1", along, bottom=False)
    for x, y, a, b, h, tint in ((-9.8, 20.2, 4.2, 2.6, .35, "4b5559"), (12, -15.4, 3.4, 2.6, .4, "4b5559"),
                                (18, -26.2, 2.6, 2.6, 1.0, "7f9a8b"), (1.5, 3.8, 1.6, 1.6, .7, "b0aea6")):
        m.box(x, y, 80.6, a, b, h, tint, along, bottom=False)


def pavilion(m):
    """Low clerestory room on the southeast corner of the terrace."""
    m.prism(PAVILION, TERRACE, 57.1, STONE, cap=False)
    lip = offset(PAVILION, .25)
    m.prism(lip, 57.1, 57.45, LEAD, cap=False, bottom=True)
    x, y = 34.7, -58.4
    m.prism(lip, 57.45, 57.85, LEAD, roof=[(x+(a-x)*.55, y+(b-y)*.55) for a, b in lip])
    for i in (1, 3, 5):
        w = m.wall(PAVILION[i], PAVILION[(i+1) % 6])
        w.panel(w.length/2, 54.6, w.length*.66, 1.9, glass(PANE), .07)


def entrance(m, w):
    s = 6.8 + 6*PITCH
    w.box(s, -2, 7.2, .5, 13.4, BASE, .25)
    w.arch(s, .4, 5.2, 10.3, TRIM, .54, 10 if m.detail else 5)
    w.arch(s, .4, 3.9, 9.4, "50483f", .58, 10 if m.detail else 5)
    w.panel(s, .4, 2.3, 3.9, warm("9a7850"), .62)
    if m.detail:
        w.panel(s, 4.3, 3.9, .3, IRON, .65)
        for u in (-.65, .65):
            w.panel(s+u, 4.6, .12, 4.4, IRON, .65)
        w.panel(s, .4, .1, 3.9, IRON, .66)
    for u in (-3.15, 3.15):
        w.box(s+u*1.02, BALCONY-1.9, .8, .9, 1.9, TRIM, .45)
        w.box(s+u, 4.4, .75, .75, 1.7, warm("d6a765"), 1.1)
        if m.detail:
            w.box(s+u, 6.1, 1.0, 1.0, .3, IRON, 1.1)
            w.box(s+u, 4.1, .9, .9, .3, IRON, 1.1)
            m.light(*w.pt(s+u, 5, 1.7), 5, "ffc27c")
    for u in (-5.6, 0, 5.6):
        m.beam(w.pt(s+u, 15.6, .8), w.pt(s+u, 20.4, 5.9), .09, "c5c0b1", 4 if m.detail else 3)

    # A plain striped flag hangs from the middle staff.
    def cloth(t0, t1, d0, d1, tint, lift=0):
        p = [w.pt(s+lift, 15.6+4.8*t-d, .8+5.1*t) for t, d in
             ((t0, d0), (t0, d1), (t1, d1), (t1, d0))]
        m.quad(*p, tint)
        q = [w.pt(s-lift, 15.6+4.8*t-d, .8+5.1*t) for t, d in
             ((t0, d0), (t0, d1), (t1, d1), (t1, d0))]
        m.quad(*q[::-1], tint)
    n = 7 if m.detail else 3
    for i in range(n):
        a, b = .42+.56*i/n, .42+.56*(i+1)/n
        cloth(a, b, .1, 3.4, "b33a3f" if i % 2 == 0 else "ece7dd", .01)
    cloth(.68, .98, .1, 1.5, "2f4470", .05)


def build(m):
    shell = offset(SITE, -.12)
    # Below-grade skirt handles the full street fall without floating corners.
    m.sides(offset(SITE, .22), -6, offset(SITE, .22), LEDGE-.35, BASE)
    m.prism(offset(SITE, .34), LEDGE-.35, LEDGE, TRIM)
    m.sides(SITE, LEDGE, SITE, BALCONY, BASE)
    deck = offset(SITE, .95)
    if m.detail:
        m.prism(offset(SITE, .45), BALCONY-.45, BALCONY, TRIM, cap=False, bottom=True)
    m.prism(deck, BALCONY, 16.55, TRIM, cap=False, bottom=True)
    rim(m, deck, offset(SITE, .6), 15.5, 16.55, TRIM, TRIM)
    m.cap(offset(SITE, .6), 15.5, JOINT, holes=[shell])
    m.sides(shell, 15.5, shell, 51.1, STONE)
    crown = offset(SITE, .42)
    m.prism(crown, 51.1, 54.2, STONE, cap=False, bottom=True)
    court = offset(SITE, -.35)
    rim(m, crown, court, TERRACE, 54.2, STONE, TRIM)
    m.cap(court, TERRACE, "93867a", holes=[UPPER])

    for face, (a, b, bays, single) in enumerate(fronts()):
        low = m.wall(SITE[a], SITE[b])
        high = m.wall(shell[a], shell[b])
        ground(m, low, face, bays)
        shaft(m, high, bays, single)
        arcade(m, high, bays, single)
        high.panel(high.length/2, ARCADE, high.length, .24, TRIM, .16)
        if m.detail:
            # Deep horizontal joints in the base, between the openings' tops.
            for z in (.9, 10.2, 10.9, 13.6):
                low.panel(low.length/2, z, low.length, .1, JOINT, .035 if z > LEDGE else .25)
            edge = m.wall(deck[a], deck[b])
            n = round(edge.length/.66)
            for k in range(n):
                if k % 9:
                    edge.panel((k+.5)*edge.length/n, 15.45, .3, .72, SHADE, .03)
            # Sandstone blocks scattered among the paler limestone.
            for k in range(round(high.length*.75)):
                s = 1.2 + (k*37.31 + face*11.7) % (high.length-2.4)
                j = (k*5 + face) % 7
                high.panel(s, 15.6+STOREY*(j+1)-.02+(k % 2)*.5, 1.5, .48, OCHRE, .03)
        if face == 0:
            entrance(m, low)
    upper(m)
    turret(m)
    roof(m)
    pavilion(m)
