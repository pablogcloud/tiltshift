"""The Renaissance, a 1931 brick tower that climbs through fifteen narrow terraces."""
from math import atan2, cos, floor, hypot, pi, sin
from art import (ashlar, brick, glass, leaf, metal, pavers, room_window, warm)

# City footprint BIN 1001127, counterclockwise from the east corner on John Street.
LOT = [(25.5, 1.7), (-5.6, 27.3), (-22.3, -1.5), (-23.4, -3.3),
       (1, -26.5), (6.7, -19.7), (7.5, -20.3), (16.2, -9.7)]

PLACE = dict(name="90 John Street", at=[-74.0064902, 40.7079196], angle=0, group="tower",
             view=[-1, 0, 57, 17.95, 50, 58], detail=80, anchor=[-1.5, 0, 115], replace=[LOT])

# Terrace height and the plan of the walls that rise to it. The survey roof faces
# are merged into fifteen steps and squared up against the shared lot line.
TIERS = [
    (40.5, [(25.5, 1.7), (-5.6, 27.3), (-22.3, -1.5), (-23.4, -3.3), (1, -26.5),
            (6.7, -19.7), (7.5, -20.3), (16.2, -9.7)]),
    (44.2, [(-18.8, 2.3), (-20.7, -1.2), (-19.5, -5.1), (-15, -9.4), (-15.81, -10.51),
            (-8.69, -17.29), (-7.7, -16.2), (1.73, -25.63), (6.7, -19.7), (7.5, -20.3),
            (23.93, -0.22), (16.7, 5.8), (17.8, 7.3), (2.4, 20), (1.1, 18.4), (-2.6, 21.5),
            (-6.3, 21.3), (-12, 13.7), (-12.7, 14.1), (-19.3, 2.6)]),
    (50.9, [(-19.01, 2.43), (-18.8, 2.3), (-20.7, -1.2), (-19.5, -5.1), (-15, -9.4),
            (-15.81, -10.51), (-8.69, -17.29), (-7.7, -16.2), (1.73, -25.63), (6.7, -19.7),
            (7.5, -20.3), (23.93, -0.22), (16.7, 5.8), (15.4, 6.7), (15.2, 6.4), (12.8, 8.3),
            (14.29, 10.19), (5.63, 17.34), (4.1, 15.5), (1.8, 17.3), (2.1, 17.6),
            (-2.6, 21.5), (-6.3, 21.3), (-12, 13.7), (-12.7, 14.1), (-17.37, 5.96)]),
    (54.0, [(-19.01, 2.43), (-18.8, 2.3), (-20.7, -1.2), (-19.5, -5.1), (-15, -9.4),
            (-14.5, -9), (-8, -15.2), (-8.3, -15.5), (-3.8, -20.1), (-2.4, -18.6),
            (3.06, -24.05), (6.7, -19.7), (7.5, -20.3), (22.62, -1.82), (19.6, 0.7),
            (20.95, 2.26), (15.4, 6.7), (15.2, 6.4), (12.8, 8.3), (1.8, 17.3), (2.1, 17.6),
            (-2.6, 21.5), (-6.3, 21.3), (-9.38, 17.19), (-10.2, 15.4), (-9.5, 14.9),
            (-17.4, 3.6), (-18.25, 4.06)]),
    (57.2, [(-18.25, 4.06), (-19.01, 2.43), (-18.8, 2.3), (-20.7, -1.2), (-19.5, -5.1),
            (-15, -9.4), (-13.5, -7.7), (-6.9, -14), (-8.3, -15.5), (-3.8, -20.1),
            (-2.4, -18.6), (3.06, -24.05), (6.7, -19.7), (7.5, -20.3), (22.62, -1.82),
            (19.6, 0.7), (20.95, 2.26), (15.4, 6.7), (14.1, 5.1), (11.7, 7), (11.5, 6.8),
            (0.8, 16.1), (2.1, 17.6), (-2.6, 21.5), (-6.3, 21.3), (-9.38, 17.19),
            (-10.2, 15.4), (-9.5, 14.9), (-17.4, 3.6)]),
    (60.8, [(-19, -3), (-13.5, -7.7), (-6.9, -14), (-7, -14.11), (3.06, -24.05),
            (6.7, -19.7), (7.5, -20.3), (22.62, -1.82), (11.7, 7), (11.5, 6.8), (-4.6, 20.7),
            (-8.9, 14.5), (-8.1, 13.9), (-14.8, 4.6)]),
    (71.3, [(-14.8, 4.6), (-12.5, 2.9), (-13.3, 1.7), (-14.2, 2), (-16.1, -2.5),
            (-12.7, -5.7), (-12.99, -8.19), (-6.9, -14), (-5.6, -14), (-5.1, -13.5),
            (4.42, -22.42), (6.7, -19.7), (7.5, -20.3), (21.27, -3.47), (11.9, 4.6),
            (11.2, 3.8), (10, 4.9), (11.5, 6.8), (2.81, 14.31), (1.3, 12.5), (0.2, 13.4),
            (0.5, 13.7), (-3.9, 17.2), (-6.9, 12.8), (-6, 12), (-7.3, 10.2), (-9.56, 11.87)]),
    (73.9, [(-14.2, 2), (-16.1, -2.5), (-12.7, -5.7), (-5.1, -12.3), (-5.6, -12.9),
            (-1.74, -16.65), (-0.1, -15), (5.93, -20.62), (6.7, -19.7), (7.5, -20.3),
            (19.87, -5.18), (14.8, -0.8), (16.25, 0.86), (11.9, 4.6), (11.2, 3.8),
            (0.2, 13.4), (0.5, 13.7), (-3.9, 17.2), (-6.9, 12.8), (-6, 12), (-13.3, 1.7)]),
    (77.7, [(-16.1, -2.5), (-12.7, -5.7), (-11.2, -4.4), (-4.1, -11.2), (-5.6, -12.9),
            (-1.74, -16.65), (-0.1, -15), (5.93, -20.62), (6.7, -19.7), (7.5, -20.3),
            (19.87, -5.18), (14.8, -0.8), (16.25, 0.86), (11.9, 4.6), (10.5, 3), (9.1, 4.2),
            (8.7, 3.8), (-0.9, 12.1), (0.5, 13.7), (-3.9, 17.2), (-6.9, 12.8), (-5.1, 11.2),
            (-6.8, 9.2), (-10.9, 3.3), (-10.7, 2), (-11.4, 1), (-14.2, 2)]),
    (81.2, [(-10.9, 3.3), (-10.7, 2), (-11.4, 1), (-11.47, 1.03), (-13.8, -1.9),
            (5.93, -20.62), (6.7, -19.7), (7.5, -20.3), (19.87, -5.18), (9.1, 4.2),
            (8.7, 3.8), (-2.8, 13.8), (-6.8, 9.2)]),
    (87.7, [(-10.9, 3.3), (-10.7, 2), (-9.1, 0.6), (-10.8, -1.3), (-9.6, -2.3),
            (-11.29, -4.29), (-3.38, -11.78), (-2.3, -10.5), (7.91, -19.8), (18.66, -6.66),
            (7.8, 2.7), (8.7, 3.8), (0.57, 10.87), (-1.1, 8.9), (-2.1, 9.7), (-4, 7.6),
            (-5.4, 8.8), (-6.8, 9.2)]),
    (91.2, [(-10.8, -1.3), (-7.5, -4.2), (-8.1, -5), (-4.2, -8.3), (-3.9, -7.9),
            (-1.8, -9.7), (-2.3, -10.5), (7.91, -19.8), (18.66, -6.66), (6.6, 3.7), (6.1, 3),
            (5.2, 3.8), (5.5, 4.2), (1.5, 7.7), (1, 7), (-2.1, 9.7), (-8.8, 2.1),
            (-8.2, 1.6)]),
    (95.1, [(-8.2, 1.6), (-10.8, -1.3), (-7.5, -4.2), (-8.1, -5), (-4.2, -8.3), (-3.9, -7.9),
            (-1, -10.4), (2.9, -5.2), (4, -6.2), (0.7, -10.5), (9.12, -18.32),
            (17.49, -8.09), (7.9, 0.1), (8.6, 0.8), (5.2, 3.8), (5.5, 4.2), (1.5, 7.7),
            (1, 7), (-2.1, 9.7), (-8.8, 2.1)]),
    (101.8, [(-2.6, 7.6), (-8.4, -0.4), (-8.4, -1.6), (-1.5, -8.3), (-0.4, -7.2),
            (0.58, -8.29), (2.9, -5.2), (4, -6.2), (0.7, -10.5), (9.12, -18.32),
            (17.49, -8.09), (7.9, 0.1), (7.95, 0.15), (-0.1, 7.1), (-1.1, 6.2)]),
    (109.3, [(-4.14, 5.47), (-7.08, 1.43), (-6, 0.3), (-7.4, -1.1), (-0.9, -7.7),
            (-0.4, -7.2), (0.58, -8.29), (2.9, -5.2), (5, -7.2), (2.4, -9.8), (6.7, -14.2),
            (8, -12.9), (11.28, -15.68), (16.59, -9.19), (2.7, 2.6), (-1.67, 6.73),
            (-3.1, 4.7)]),
]

BASE = 12.8      # top of the stone storeys
FLOOR = 3.42
stone = ashlar("bdb7ab")
trim = ashlar("d6cebd")
buff = brick("c6b69b")
pier = brick("d3c5ab")
rust = "8f7462"
bronze = metal("5b4a3b")
roof = "9d9890"
pane = "35424c"
# Three street directions, as the bearing of each wall when walked with the street
# on the right. Every bay lines up vertically because all terraces share one grid.
JOHN, GOLD, PLATT, LINE = 2.453, -2.095, -.759, .887


def inset(ring, d):
    """Offset a counterclockwise ring inwards with mitred corners."""
    result = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        u, v, p, q = x-a, y-b, c-x, e-y
        k, n = hypot(u, v), hypot(p, q)
        u, v, p, q = u/k, v/k, p/n, q/n
        t = max(.35, 1+u*p+v*q)
        result.append((x+d*(-v-q)/t, y+d*(u+p)/t))
    return result


def bays(wall):
    """Yield bay centres from the shared grid, or nothing on a splayed corner."""
    if wall.length < 1.9:
        return "", []
    bearing = atan2(wall.sn, wall.cs)
    # Gold Street and the lot line are only nine degrees apart, so take the nearest.
    options = [(abs((bearing-way-turn+pi) % (2*pi)-pi), name, way, step, turn, corner)
               for name, way, step, corner in (("john", JOHN, 2.88, 0), ("gold", GOLD, 2.78, 1),
                                               ("platt", PLATT, 2.8, 3), ("line", LINE, 5.4, 4))
               for turn in (0, pi)]
    gap, name, way, step, turn, corner = min(options)
    if gap < .2:
        if name == "line" and turn:
            name, step = "gold", 2.78
        x, y = LOT[corner]
        start = (wall.a[0]-x)*cos(way)+(wall.a[1]-y)*sin(way)
        sign = -1 if turn else 1
        found = [s for j in range(-16, 32)
                 if .95 <= (s := ((j+.5)*step-start)*sign) <= wall.length-.95]
        if not found and wall.length > 2.1:
            found = [wall.length/2]
        return name, sorted(found)
    return "", [wall.length/2] if wall.length > 2.6 else []


def shaft(m, wall, low, high):
    """Brick piers with red spandrels between single windows."""
    name, places = bays(wall)
    first = round((low-BASE)/FLOOR)
    last = max(first+1, floor((high-BASE)/FLOOR+.24))
    foot, head = BASE+first*FLOOR, BASE+last*FLOOR
    party = name == "line"
    width = 1.35 if party else 1.62
    for s in places:
        if not party:
            wall.panel(s, foot+.35, width+.06, head-foot-1.02, rust, .05)
        for k in range(first, last):
            z = BASE+k*FLOOR+.76
            tint = room_window(pane, *wall.pt(s, z))
            if m.detail:
                wall.panel(s, z, width, 1.92, tint, .1)
                if not party:
                    wall.panel(s, z+1.18, width, .1, "b9b4a8", .14)
            elif tint.kind == 67:
                wall.panel(s, z, width, 1.92, tint, .12)
        if not m.detail and party:
            for k in range(first, last, 2):
                wall.panel(s, BASE+k*FLOOR+.76, width, 1.92, glass(pane), .06)
    if m.detail and not party:
        # Slim pier faces, one quad and two returns each.
        for a, b in zip(places, places[1:]):
            s, w, out = (a+b)/2, .5, .22
            if b-a > 3.2:
                continue
            z, top = foot, high+.2
            m.quad(wall.pt(s-w/2, z, out), wall.pt(s+w/2, z, out),
                   wall.pt(s+w/2, top, out), wall.pt(s-w/2, top, out), pier)
            m.quad(wall.pt(s-w/2, z), wall.pt(s-w/2, z, out),
                   wall.pt(s-w/2, top, out), wall.pt(s-w/2, top), pier)
            m.quad(wall.pt(s+w/2, z, out), wall.pt(s+w/2, z),
                   wall.pt(s+w/2, top), wall.pt(s+w/2, top, out), pier)


def terrace(m, ring, z):
    """Brick parapet and pale coping around a roof."""
    edge = z+.9
    if not m.detail:
        m.cap(ring, edge, roof)
        return
    inner = inset(ring, .28)
    m.cap(ring, edge, trim, holes=[inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], edge, buff)
    m.cap(inner, z, roof)


def street(m):
    """Two shop storeys and an attic row in stone, below a projecting cornice."""
    m.prism(LOT, -1, BASE, stone, cap=False)
    walls = m.walls(LOT)
    for wall, count in ((walls[0], 7), (walls[1], 6), (walls[3], 6)):
        step = wall.length/count
        for j in range(count):
            s = (j+.5)*step
            door = wall is walls[0] and j == 3
            if door:
                continue
            shop = warm("6b6257") if (j*5+count) % 4 == 0 else glass("2c3840")
            wall.panel(s, .7, 3.1, 6.7, bronze, .05)
            wall.panel(s, .95, 2.8, 2.75, shop, .1)
            wall.panel(s, 4.55, 2.8, 2.55, glass(pane), .1)
            if m.detail:
                for shift in (-.47, .47):
                    wall.panel(s+shift, .95, .09, 6.15, bronze, .14)
        pairs = count*2
        for j in range(pairs):
            s = (j+.5)*wall.length/pairs
            tint = room_window(pane, *wall.pt(s, 9))
            wall.panel(s, 9, 1.6, 1.95, tint, .07)
            if m.detail:
                wall.panel(s, 9, .1, 1.95, "b9b4a8", .11)
        if m.detail:
            wall.box(wall.length/2, 8.1, wall.length, .16, .3, trim, .08)
        wall.box(wall.length/2, BASE-.55, wall.length, .5, .5, trim, .25)
    # Recessed two-storey office entrance on John Street.
    wall = walls[0]
    s = wall.length/2
    for shift in (-1.95, 1.95):
        wall.box(s+shift, 0, .7, .4, 7.6, trim, .2)
    wall.box(s, 7.1, 4.6, .4, .9, trim, .2)
    wall.panel(s, 0, 3.2, 7.1, bronze, .05)
    wall.panel(s, .1, 2.2, 2.7, warm("ab8a5c"), .1)
    if m.detail:
        wall.panel(s, 3.3, 2.7, 3.4, glass("2c3840"), .1)
        for shift in (-.7, 0, .7):
            wall.panel(s+shift, .1, .1, 6.6, bronze, .15)
        m.light(*wall.pt(s, 3, 1.4), 5, "ffc084")


def summit(m):
    """Penthouse, conical tank and the residents' roof deck."""
    top = TIERS[-1][0]
    west = [(-5.8, 1.6), (-4.4, .5), (-5.5, -.6), (-.3, -5.5), (3.5, -1.1),
            (2.6, 2.5), (.5, 4.6), (-.7, 3.3), (-1.8, 4.4), (-2.6, 3.2), (-4, 4.5)]
    m.prism(west, top, 112.4, buff, cap=roof)
    m.prism([(2.7, -3.5), (5.4, -5.7), (9, -2.9), (5.7, 0)], top, 112.2, buff, cap=roof)
    m.column(-.7, -.7, 112.4, 1.95, .3, "8d6d4f", 16 if m.detail else 10, cap=False)
    m.column(-.7, -.7, 112.7, 2.05, .6, "c0a27a", 16 if m.detail else 10, 0)
    if not m.detail:
        return
    wall = m.wall((-.3, -5.5), (3.5, -1.1))
    wall.panel(2.9, top+.05, .95, 2.1, bronze, .06)
    # Shoulder deck, with a planted screen, seating and condensers.
    m.cap([(3.6, -10.4), (8.9, -17.2), (11.1, -15.1), (8, -12.4), (6.7, -13.7)],
          101.86, pavers("8b857c"))
    side = m.wall((8.9, -17.6), (11.2, -15.1))
    side.box(1.4, 101.8, 2.6, .35, 1.9, leaf("617744"), -.6)
    for x, y in ((7, -11.6), (9.2, -10.1), (11.4, -10.6), (12.6, -9.3)):
        m.box(x, y, top, 1.5, .9, 1.05, "d5d3cb", .85, metal("a7a9a7"), False)
        m.column(x, y, top+1.05, .32, .08, "4a4d50", 8)
    for x, y in ((11.4, -13.4), (13.1, -11.7), (14.6, -9.9)):
        m.box(x, y, top, 1.6, .7, .42, "6d5b4a", .887, bottom=False)
    for x, y in ((-7.2, 11.2), (-3.4, 18.8), (-15.6, 4), (16.3, 3.8), (-11.7, -10.6), (.8, -21.8)):
        z = max(h for h, ring in TIERS if inside(x, y, ring))
        m.box(x, y, z, .75, .75, .55, "7e5f48", .7, bottom=False)
        m.column(x, y, z+.55, .5, .9, leaf("60753f"), 7, .3)


def inside(x, y, ring):
    odd = False
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        if (b > y) != (d > y) and x < a+(y-b)*(c-a)/(d-b):
            odd = not odd
    return odd


def build(m):
    street(m)
    low = BASE
    for z, ring in TIERS:
        m.sides(ring, low, ring, z+.9, buff)
        for wall in m.walls(ring):
            shaft(m, wall, low, z)
        terrace(m, ring, z)
        low = z
    summit(m)
