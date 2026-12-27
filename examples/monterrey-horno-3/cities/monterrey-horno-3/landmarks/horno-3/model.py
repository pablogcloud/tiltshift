"""Museo del Acero horno³ · Monterrey, Nuevo León."""
from math import cos, sin, tau

from art import along, circle, edges, glass, metal, rectangle, standing_seam, window


PLACE = dict(
    name='Museo del Acero horno³',
    at=[-100.28279543, 25.6764127],
    angle=-58,
    group='building',
    view=[-1.65, -15.5, 22.9, 18.47, 66, 39],
    detail=140,
    replace=[[[-33, -20], [-38, -27], [-38, -47], [-33, -52], [-23, -59], [-13, -59], [-3, -53],
      [1, -52], [4, -62], [16, -62], [19, -53], [24, -44], [30, -34], [34, -29], [34, -23],
      [40, -23], [40, -14], [37, -11], [34, 6], [25, 9], [19, 5], [-33, 5]],
     [[-18, 13], [20, 13], [20, 25], [-18, 25]],
     [[24, 10], [35, 7], [37, 3], [47, 6], [48, 24], [36, 27], [24, 21]]],
    lot={'ground': [[-43, -18], [-46, -32], [-46, -56], [-33, -66], [-18, -69], [2, -64],
                [17, -64], [23, -53], [30, -39], [40, -29], [45, -19], [45, -6], [53, 6],
                [53, 26], [43, 30], [24, 30], [19, 28], [-20, 28], [-24, 9], [-36, 9],
                [-43, 1]],
     'surface': 'plaza'},
)


# Local X follows the cast house towards the old skip incline. Local Y points
# towards the hot-blast stoves. Positions of the exposed ironwork are estimates.
IRON = "393638"
OXIDE = "784739"
TRUSS = metal("83523c")
GAS = metal("4f5557")
GREY = metal("747271")
ZINC = metal("a5aca7")
RUST = "9a6144"
SAFETY = "c79248"
PALE = "d8d8c8"
GLASS = glass("41575a")
GRASS = "849451"
SEAM = standing_seam("7d898b")


def post(m, x, y, z, z1, size, tint=IRON):
    m.box(x, y, z, size, size, z1-z, tint, top=False, bottom=False)


def deck(m, x, y, z, w, d, rail=True):
    m.box(x, y, z-.48, w, d, .48, OXIDE, top="867663")
    if rail and m.detail:
        p = rectangle(x, y, w-.1, d-.1)
        for a, b in p:
            post(m, a, b, z, z+1.21, .13)
        for a, b in edges(p):
            m.beam((*a, z+1.19), (*b, z+1.19), .079, SAFETY, 4)


def catwalk(m, x, y, z, r, n):
    m.column(x, y, z-.48, r, .48, IRON, n, cap="756450")
    if m.detail:
        posts = circle(x, y, r-.15, n)
        for u, v in posts:
            post(m, u, v, z, z+1.26, .112)
        m.edge(posts, z+1.2, .089, SAFETY, 4)


def cast_house(m):
    # Restored house with an open clerestory band underneath the ridge.
    a, b = -33, 10
    c, d, e = -20, -7.5, 5
    walls = rectangle((a+b)/2, d, b-a, e-c)
    m.prism(walls, 0, 15.2, "727d7d", cap=False)
    for w in m.walls(walls):
        w.panel(w.length/2, 1, w.length, 4.4, GLASS)
        w.box(w.length/2, 5.48, w.length, .4, .57, IRON)
        # Horizontal screens stand proud of each elevation.
        if m.detail:
            for i in range(10):
                z = 6.14+i*.91
                m.quad(w.pt(0, z, .43), w.pt(w.length, z, .43),
                       w.pt(w.length, z+.76, .11), w.pt(0, z+.76, .11), ZINC)
            for i in range(round(w.length/3.6)+1):
                s = i*w.length/round(w.length/3.6)
                w.box(s, 0, .16, .36, 15.28, IRON, .14)
        else:
            w.panel(w.length/2, 6.12, w.length, 8.99, ZINC)
    section = [(c, 15.2), (d-3.3, 20.6), (d-3.3, 22.54), (d, 24.77),
               (d+3.3, 22.54), (d+3.3, 20.6), (e, 15.2)]
    for (y, z), (v, h) in zip(section, section[1:]):
        tint = GLASS if y == v else SEAM
        m.quad((a, y, z), (b, y, z), (b, v, h), (a, v, h), tint)
        if m.detail and y == v:
            for i in range(24):
                post(m, a+.4+1.82*i, y, 20.6, 22.55, .113, PALE)
        if m.detail and abs(y-v) > 8:
            for i in range(1, 7):
                yy, zz = along((y, z), (v, h), i/7)
                m.box(-11.5, yy, zz, 43, .097, .158, "626e6e")
    for x in (a, b):
        m.quad((x, c, 15.2), (x, e, 15.2), (x, d+3.3, 20.6), (x, d-3.3, 20.6), ZINC)
        m.quad((x, d-3.3, 20.6), (x, d+3.3, 20.6), (x, d+3.3, 22.54),
               (x, d-3.3, 22.54), GLASS)
        m.tri((x, d-3.3, 22.54), (x, d+3.3, 22.54), (x, d, 24.77), SEAM)
    # Cross wing beside the tracks. Its roof rises towards the service loft.
    m.box(15.9, -4, 0, 12.3, 17.7, 17.6, "787c77", top=SEAM)
    m.box(15.9, -12.86, 4.6, 11.9, .24, 2.15, GLASS)
    m.box(15.9, -12.86, 12.91, 11.9, .24, 2.39, GLASS)
    if m.detail:
        for i in range(4):
            post(m, 10.35+i*3.61, -12.96, 0, 17.6, .24)
    p = [(18, -14), (32, -17), (36.3, 3.8), (22.3, 6.8)]
    m.prism(p, 0, 18.3, "9b9f96", cap=False)
    for i, w in enumerate(m.walls(p)):
        for z in (4.6, 10.3, 15.74):
            w.panel(w.length/2, z, w.length, 1.97, GLASS, .1)
        if m.detail:
            for j in range(5):
                w.box(w.length*j/5, 0, .46, .39, 18.28, IRON)
            if i == 0:
                w.panel(w.length*.45, 15.76, 4.47, 1.94, window("836a48"), .16)
    u, v = (25, -15.5, 23.6), (29.3, 5.3, 23.6)
    q = [(*t, 18.3) for t in p]
    m.tri(q[0], q[1], u, "a6a69a")
    m.tri(q[2], q[3], v, "a6a69a")
    m.quad(q[0], u, v, q[3], SEAM)
    m.quad(q[1], q[2], v, u, SEAM)


def roof_garden(m):
    # Planted roof and offset terrace on the round gallery. The upper walk
    # follows a narrow path back towards the mill.
    x, y = -16.3, -36
    n = 28 if m.detail else 14
    m.column(x, y, 0, 15, 8.08, GLASS, n, cap=GRASS)
    m.column(x, y, 7.35, 15.33, .78, PALE, n, cap="788d50")
    m.column(x+2.35, y+.9, 8.12, 6.61, .39, "c9bfa9", n, cap="d4caba")
    m.box(x+2.35, -24.1, 8.1, 2.65, 11.3, .58, "d4caba")
    if m.detail:
        m.column(x, y, 8.13, 15.23, .32, PALE, n, cap=False)
        for j in range(n):
            a = tau*j/n
            m.tri((x+14.84*cos(a), y+14.84*sin(a), 8.16),
                  (x+14.84*cos(a+.2), y+14.84*sin(a+.2), 8.16),
                  (x+2.35+6.38*cos(a+.09), y+.9+6.38*sin(a+.09), 8.16),
                  "556e3d" if j%2 else "647948")
        for j in range(12):
            a = tau*j/12
            u, v = x+15.04*cos(a), y+15.04*sin(a)
            for s in (-1, 1):
                t = a+.201*s
                m.beam((u, v, 0), (x+15.16*cos(t), y+15.16*sin(t), 7.53), .17, PALE, 5)
    # The lawn slopes down towards the perimeter. The roof behind the curved
    # parapet bridges over part of the low museum floor.
    outline = [(-42, -27, .16), (-40, -53, .26), (-29, -61, .29), (-15, -64, .26),
               (-3, -55, .14), (.2, -47, 5.88), (4, -20, 6.47), (-33, -20, 6.34)]
    def bank(p):
        u, v, _ = p
        radius = 14.98/((u-x)**2+(v-y)**2)**.5
        return x+(u-x)*radius, y+(v-y)*radius, 7.67

    for a, b in edges(outline):
        m.quad(a, b, bank(b), bank(a), "859750")
        m.quad((*a[:2], 0), (*b[:2], 0), b, a, "86877c")
    if m.detail:
        m.edge(circle(x+2.35, y+.9, 6.57, 24), 9.31, .072, IRON, 4)
        for u, v in circle(x+2.35, y+.9, 6.57, 24):
            post(m, u, v, 8.48, 9.36, .075)
        for dx in (-1.24, 1.24):
            m.box(x+2.35+dx, -24.1, 9.35, .09, 11.2, .089, IRON)
            for v in range(-29, -17, 2):
                post(m, x+2.35+dx, v, 8.4, 9.38, .088)
        for dx in (-1.3, 1.3):
            m.box(x+2.35+dx, -24.1, 8.47, .18, 11.2, .35, "99988b")
    m.light(-18, -49, 7.9, 8.6, "ffe3ac")
    m.light(-8.4, -16.57, 19.4, 15.3, "ffbb6d")


def entrance(m):
    # Low glass front, steel screens, collar and approach canopy.
    p = [(-2.1, -46), (19, -46), (23, -39), (20, -19), (-.3, -19)]
    m.prism(p, 0, 6.65, GLASS, "686e67")
    for j, w in enumerate(m.walls(p)):
        if j > 2:
            continue
        w.box(w.length/2, 6.46, w.length, .55, .55, IRON)
        w.box(w.length/2, 3.54, w.length, .33, .32, IRON)
        if j == 0:
            w.panel(10.5, .12, 5.63, 3.24, window("987c56"), .11)
        for i in range(7):
            w.box(w.length*i/7, 0, .24, .25, 6.8, IRON, .16)
    m.column(6, -27, 6.64, 4.53, 5.04, GLASS, 14)
    m.column(6, -27, 11.68, 4.95, .42, IRON, 14, cap="abae9e")
    m.box(9.45, -52.5, 5.6, 12.12, 18.1, .35, IRON, top="384448")
    m.box(9.45, -46.18, 0, 7.07, .17, .62, "d9d7c9")
    for i in range(3):
        m.box(9.45, -46.65-i*.47, 0, 7.47, .54, .53-i*.175, "aaa698")
    for v in (-46.1, -61.3):
        m.box(9.45, v, 5.47, 12.23, .29, .63, IRON)
    for u in (3.62, 15.32):
        for v in (-60.66, -53.45, -46.19):
            post(m, u, v, 0, 5.66, .41)
    if m.detail:
        for i in range(8):
            m.box(9.45, -60+i*2, 5.43, 12, .16, .62, GAS)
        for i in range(16):
            m.box(-.04+i*1.13, -46.32, 3.75, .26, .25, 2.8, "67655f")
        for j in range(14):
            a = tau*j/14
            post(m, 6+4.56*cos(a), -27+4.56*sin(a), 6.64, 11.68, .14)
        for x in (3.62, 15.32):
            for y in (-60.62, -53.45):
                m.beam((x, y, 1.15), (x, y+7.2, 5.51), .083, GAS, 4)
                m.beam((x, y+7.2, 1.15), (x, y, 5.51), .083, GAS, 4)
        # Parapet edges and a roof path beside the rounded gallery.
        for a, b in edges(p):
            m.beam((*a, 6.85), (*b, 6.85), .2, IRON, 4)
        m.box(7.63, -37.81, 6.64, 2.82, 14.3, .14, "8a8a7c")
        for x in (4.25, 11.3):
            m.box(x, -46.48, 1.2, .22, .34, 2.62, GAS)
    m.light(8.4, -47, 3.2, 12.1, "ffca85")
    m.light(9.51, -60.32, 4.94, 8.3, "ffdc98")


def furnace(m):
    x, y = 1, -4.8
    n = 16 if m.detail else 9
    # Iron shell emerging from the cast house. The upper vessel flares out
    # to a wide working platform just below the charging tower.
    m.column(x, y, 0, 6.17, 28.8, "534945", n, 5.78)
    m.column(x, y, 28.8, 5.64, 7.43, GAS, n, 4.34)
    m.column(x, y, 36.23, 4.34, 4.38, "544840", n, 6.72)
    catwalk(m, x, y, 28.64, 6.53, n)
    catwalk(m, x, y, 39.8, 9.32, n)
    if m.detail:
        for a, b in circle(x, y, 8.89, n):
            m.beam((x+(a-x)*.53, y+(b-y)*.53, 35.5), (a, b, 39.43), .21, TRUSS, 4)
        for z, r in ((23.2, 6.41), (26.86, 6.36), (30.89, 5.59), (34.96, 5.15)):
            m.column(x, y, z, r, .43, IRON, n, cap=False)
        for i in range(8):
            a = tau*i/8
            m.beam((x+5.77*cos(a), y+5.77*sin(a), 28),
                   (x+4.69*cos(a), y+4.69*sin(a), 37.5), .22, IRON, 4)
    # Narrow open upper frame and twin bifurcated gas risers.
    upper = rectangle(x, y, 10.1, 9.6)
    for a, b in upper:
        post(m, a, b, 39.7, 65.9, .65, TRUSS)
    for z, w, d in ((44.4, 11.67, 11.2), (52.8, 11.58, 11.3), (65.9, 12.75, 10.48)):
        deck(m, x, y, z, w, d)
    deck(m, x-2.1, y, 66.7, 8.48, 9.6, False)
    m.column(-.72, -5.26, 66.7, .109, 3.3, IRON, 6)
    for side in (-1, 1):
        v = y+5.34*side
        for dir_x in (-1, 1):
            a = x+4.15*dir_x
            m.rail([(a, y+5.82*side, 39.58), (a, y+5.82*side, 47.89),
                    (a-.38*dir_x, y+5.71*side, 49.56), (x, v, 53.13)], 1.31, GAS, n)
        m.column(x, v, 52.08, 1.77, 13.69, GAS, n)
        m.box(x, v, 65.34, 4.3, 4.3, .67, "72614e")
    # Raised bracket on the west, a visible triangle under the crown.
    deck(m, -8.59, y, 53.16, 9.62, 9.17, False)
    for v in (-8.71, -.9):
        m.beam((-12.48, v, 52.9), (-3.48, v, 46.9), .43, OXIDE, 4)
        m.beam((-13, v, 52.7), (-3.48, v, 52.7), .43, IRON, 4)
    if m.detail:
        for level, z1 in ((40, 44.42), (44.42, 52.76), (52.76, 59.27), (59.27, 65.69)):
            for a, b in edges(upper):
                m.beam((*a, level), (*b, z1), .21, OXIDE, 4)
                m.beam((*a, z1), (*b, level), .17, TRUSS, 4)
                m.beam((*a, z1), (*b, z1), .26, RUST, 4)
        for j in range(4):
            z = 40+j*3.25
            deck(m, 6.96, -7.82+4.42*(j%2), z, 3.09, 2.33)
            v = -7.82+4.42*(j%2)
            m.beam((6.96, v, z), (6.96, -11.22-v, z+3.25), .58, RUST, 4)
        for side in (-1, 1):
            for z in (54.87, 59.04, 63.85):
                m.column(x, y+5.34*side, z, 1.89, .23, "766451", n, cap=False)
    m.light(-2, -13.1, 41.32, 21.8, "ffa34a", True)
    m.light(6.58, -11.48, 36.64, 17, "456df3")
    m.light(1.42, -11.73, 29.42, 17.7, "ff6420")
    m.light(-7.6, -9.43, 51, 12.7, "d77643")
    m.light(6.53, -7.24, 60.7, 20, "ff9843")
    m.light(-2.32, .33, 56.27, 14.7, "4f86f7")
    m.light(1.2, -4.83, 66.9, 10.6, "ff6737")


def incline(m):
    # The old skip now carries two cabins up to the visitor walk. X follows
    # the longitudinal rails. Interpolate each transverse bridge on this slope.
    a, b = (36.42, -21.96, 1.35), (6.37, -9.26, 41.98)
    ux, uy = .3892, .9212

    def pt(t, offset=0, raise_by=0):
        x, y, z = along(a, b, t)
        return x+offset*ux, y+offset*uy, z+raise_by

    m.box(36.42, -21.6, 0, 7, 7.1, 1.46, "777365")
    for j in range(5):
        m.box(36.2, -25.34-j*.31, 0, 6.12, .36, 1.25-.24*j, "928982")
    if m.detail:
        for dx in (-3.41, 3.41):
            post(m, 36.42+dx, -25.16, 1.19, 5.95, .42)
        m.box(36.42, -25.1, 5.73, 7.68, 2.37, .38, TRUSS)
    for side in (-1, 1):
        for z in (0, 3.8):
            m.beam(pt(0, side*3.04, z), pt(1, side*3.04, z), .32, TRUSS, 4)
        for dx in (.29, 2.37):
            m.beam(pt(0, side*dx, .22), pt(1, side*dx, .22), .159, ZINC, 4)
        if m.detail:
            for i in range(11):
                s, t = i/11, (i+1)/11
                v = side*3.04
                m.beam(pt(s, v, 0), pt(t, v, 3.8), .174, OXIDE, 4)
                m.beam(pt(s, v, 3.8), pt(t, v, 0), .158, TRUSS, 4)
            for i in range(32):
                t = i/32
                m.beam(pt(t, .1*side), pt(t, 2.86*side), .079, "68544b", 4)
    for i in range(9 if m.detail else 5):
        t = i/(8 if m.detail else 4)
        for z in (0, 3.8):
            m.beam(pt(t, -3.04, z), pt(t, 3.04, z), .269, RUST, 4)
        if m.detail:
            for side in (-1, 1):
                m.beam(pt(t, 3.04*side), pt(t, 3.04*side, 3.8), .314, TRUSS, 4)
    deck(m, 6, -9, 42.17, 10.3, 8.6)
    for side, t in ((-1, .43), (1, .73)):
        x, y, z = pt(t, side*1.38)
        m.box(x, y, z-.26, 2.54, 2.44, 3.34, GLASS, -.4, top=ZINC)
        for h in (-.23, 2.74):
            m.box(x, y, z+h, 2.8, 2.68, .38, OXIDE, -.4)
    if m.detail:
        for i in range(4):
            p, q, z = pt(.2+i*.2, -3.74, 2.48)
            deck(m, p, q, z, 2.45, 2.24)
    for t in (.15, .4, .64, .87):
        m.light(*pt(t, -3.52, 1), 8.56, "ff8c42")
    m.light(*pt(.34, 1, 1), 13.41, "76c2e5")


def stoves(m):
    # A row of three hot-blast stoves with dark lower housings. Pipework is
    # schematic, especially the smaller pipes around the service decks.
    n = 16 if m.detail else 9
    m.box(.42, 18.83, 0, 35, 11.57, 2.18, "655447")
    for i, x in enumerate((-11.28, .45, 12.18)):
        y = 18.83
        m.column(x, y, 2, 4.96, 27.7, "655f5a" if i == 1 else "575554", n)
        m.column(x, y, 29.7, 4.96, 2.45, GAS, n, 3.78)
        m.column(x, y, 32.15, 3.78, 1.3, GREY, n, 1.35)
        m.column(x, y, 33.45, 1.35, 1.05, IRON, n)
        catwalk(m, x, y, 30.7, 5.28, n)
        if m.detail:
            for z in (4.3, 9.33, 15.65, 23.38, 27.62):
                m.column(x, y, z, 5.02, .23, "463c39", n, cap=False)
            post(m, x+2.35, y+4.39, 3, 29.73, .28)
            m.beam((x, y, 33.91), (x, 12.55, 33.91), .81, IRON, 8)
        m.light(x, 23.84, 6.74, 14.5, "5784ce")
    # Lateral manifold and transfer duct from the crown.
    m.beam((-11.5, 12.55, 33.91), (27.83, 12.55, 33.91), .89, GAS, 8)
    m.rail([(-.34, .06, 60.2), (-4, 3, 57.21), (-11.28, 12.55, 35.07),
            (-11.28, 18.83, 33.87)], 2.06, GAS, 10)
    # Dust collector and its elevated service platform.
    m.column(27.83, 14.7, 0, 1.94, 8.81, IRON, n)
    m.column(27.83, 14.7, 8.81, 1.94, 7.86, "64524a", n, 4.82)
    m.column(27.83, 14.7, 16.67, 4.82, 11.59, "6b605a", n)
    m.column(27.83, 14.7, 28.26, 4.82, 2.32, IRON, n, 1.72)
    m.column(27.83, 14.7, 30.58, 1.72, 4, GAS, n)
    deck(m, 27.83, 14.7, 28.12, 10.68, 10.75)
    for x, y in rectangle(27.83, 14.7, 8.23, 8.29):
        post(m, x, y, 0, 28, .49, TRUSS)
    deck(m, 10.31, 11.5, 34.28, 37, 2.36)
    if m.detail:
        for i in range(11):
            x = -8.19+i*3.37
            for dy in (10.46, 12.54):
                m.beam((x, dy, 33.99), (x+1.67, dy, 32.37), .132, IRON, 4)
                m.beam((x+1.67, dy, 32.37), (x+3.34, dy, 33.99), .132, IRON, 4)
        m.box(.41, 23.89, 19.28, 34, .51, .51, TRUSS)
        for x in (-16.69, -5.45, 6.34, 17.34):
            post(m, x, 23.87, 1.81, 23.69, .33, TRUSS)
        # Cable stays from the vent head to the raised decks.
        for dx in (-11, 11):
            m.wire((1.1, 13, 54.71), (dx, 18.83, 33.76), .032, IRON)
    m.column(1.1, 13, 0, .83, 54.8, GAS, 8)
    m.column(1.1, 13, 54.8, 1.17, .69, IRON, 8)
    if m.detail:
        # Bracing on the rear pipe supports.
        for i in range(3):
            for z in (2.23, 10.68):
                a = -16.69+i*11.27
                m.beam((a, 23.85, z), (a+11.24, 23.85, z+8.48), .169, TRUSS, 4)
                m.beam((a, 23.85, z+8.48), (a+11.24, 23.85, z), .131, IRON, 4)
    m.light(1.1, 13, 55.6, 7, "ff2935", True)


def chimneys(m):
    m.box(40.6, 13.52, 0, 11.96, 16.2, 14.2, "686866", top="81817b")
    m.box(40.4, 12.16, 14.2, 7.4, 7.55, 3.73, GAS)
    for x, y, r, h in ((38, 21.07, 1.91, 59.4), (34.6, 17.72, .97, 55.55)):
        m.column(x, y, 0, r+.56, 12.54, IRON, 10, r)
        m.column(x, y, 12.54, r, h-12.54, GAS, 10)
        m.column(x, y, h-.48, r+.29, .48, IRON, 10, cap="292b2a")
        if m.detail:
            for z in (17.2, 27.84, 38.4, 48.83):
                m.column(x, y, z, r+.18, .25, IRON, 10, cap=False)
            for i in range(2):
                post(m, x-r-.09, y-.39+i*.78, 16, h-.52, .13)
            for j in range(31):
                m.box(x-r-.09, y, 17+j*1.19, .114, .84, .105, IRON)
    deck(m, 36, 19.44, 54.67, 6.14, 6.12)
    m.beam((34.6, 17.72, 42.75), (38, 21.07, 42.75), .36, IRON, 6)
    if m.detail:
        m.box(40.6, 5.39, 11.46, 11.95, .25, 2.08, GLASS)
        for i in range(5):
            post(m, 35.34+i*2.67, 5.39, .34, 14.2, .28)
            post(m, 46.63, 6.22+i*3.73, .34, 14.21, .28)
        for z in (6.33, 10.47, 13.62):
            m.box(46.61, 13.55, z, .27, 16.31, .24, IRON)
        for i in range(6):
            z = 18.96+i*6
            deck(m, 34.65, 17.67, z, 3.71, 3.58, False)
            m.beam((34.55, 16, z), (36.05, 19.35, z+6), .27, IRON, 4)
    m.light(38.44, 23.45, 56.85, 13, "5261ce")
    m.light(43, 12.74, 15.1, 13, "ffa865")


def build(m):
    cast_house(m)
    roof_garden(m)
    entrance(m)
    furnace(m)
    incline(m)
    stoves(m)
    chimneys(m)
