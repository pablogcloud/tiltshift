"""Estadio Universitario · San Nicolás de los Garza, Nuevo León."""
from math import atan2, cos, sin, tau

from art import along, circle, display, edges, glass, lit, metal, rectangle, seats, turf


PLACE = dict(
    name='Estadio Universitario',
    at=[-100.311984, 25.722547],
    angle=-7.44,
    group='stadium',
    view=[6, 5, 5.5, 17.54, 56, -109],
    detail=150,
    replace=[[[-100, -47], [-92, -54], [-86, -72], [-76, -94], [-61, -101], [-33, -107], [-22, -107],
      [-22, -122], [-5, -122], [-5, -116], [14, -116], [14, -107], [42, -105], [64, -96],
      [78, -83], [87, -60], [96, -35], [101, -31], [103, -13], [104, 7], [100, 29], [94, 34],
      [88, 61], [76, 85], [59, 100], [30, 105], [28, 114], [-25, 114], [-27, 106],
      [-56, 100], [-74, 94], [-82, 79], [-96, 48], [-102, 45], [-102, 33], [-100, 27],
      [-106, 22], [-106, 3], [-116, -4], [-124, -19], [-121, -23], [-107, -14], [-107, -34],
      [-118, -37], [-118, -47]]],
    lot={'ground': [[-100.49, -48.3], [-93.12, -54.75], [-87.21, -72.48], [-76.98, -94.98],
                [-61.42, -102.24], [-33.14, -108.3], [-23.3, -108.3], [-23.3, -123.3],
                [-3.7, -123.3], [-3.7, -117.3], [15.3, -117.3], [15.3, -108.21],
                [42.3, -106.28], [64.71, -97.11], [79.1, -83.75], [88.22, -60.46],
                [97.1, -35.79], [102.23, -31.68], [104.3, -13.1], [105.31, 7.08],
                [101.19, 29.7], [95.17, 34.71], [89.23, 61.44], [77.05, 85.81],
                [59.58, 101.22], [31.08, 106.13], [29.04, 115.3], [-26.02, 115.3],
                [-28.06, 107.11], [-56.34, 101.26], [-74.9, 95.07], [-83.17, 79.57],
                [-96.99, 48.96], [-103.3, 45.8], [-103.3, 32.79], [-101.51, 27.43],
                [-107.3, 22.61], [-107.3, 3.68], [-117.0, -3.11], [-125.54, -19.12],
                [-121.31, -24.75], [-108.3, -16.38], [-108.3, -33.01], [-119.3, -36.01],
                [-119.3, -48.3]],
     'surface': 'plaza'},
)


GOLD = "e9a331"
BLUE = "285381"
STEEL = metal("62707c")
SLAB = "bebdb3"


def oval(t, w, d, p=2.6):
    x, y = cos(t), sin(t)
    k = (abs(x)**p + abs(y)**p)**(-1/p)
    return w*x*k, d*y*k


def stands(m):
    # Rake, aisles and the recessed private boxes separating the two main tiers.
    n = 64 if m.detail else 48
    levels = [
        (44, 64, 4.5, .1), (44, 64, 4.5, 1.2), (52, 72, 4, 3.55),
        (53, 73, 4, 3.6), (66, 84, 3.4, 10.6), (69, 87, 3.2, 10.75),
        (69, 87, 3.2, 11.2), (69, 87, 3.2, 13.7), (70, 88, 3.2, 14),
        (90.5, 106.5, 2.6, 20.65), (90.5, 106.5, 2.6, 21.35),
        (90, 106, 2.6, 21.55), (90, 106, 2.6, 19.1),
        (78, 94, 2.7, 13.5), (78, 94, 2.7, 8.3),
        (79, 95, 2.7, 8.3), (79, 95, 2.7, 7.65),
        (76, 92, 2.7, 7.65), (76, 92, 2.7, 0),
    ]
    rows = [[(*oval(tau*i/n, x, y, p), z) for x, y, p, z in levels] for i in range(n)]
    for i, (a, b) in enumerate(edges(rows)):
        axis = abs(sin(tau*(i+.5)/n))
        side = axis < .36 or axis > .95
        gold, blue = seats("f6bb4c"), seats("659cc6")
        lower = gold if side else blue
        upper = blue if (.16 < axis < .68 or axis > .96) else gold
        paints = [BLUE, lower, "cabfa4", lower, SLAB, "cfb872", glass("263749"),
                  "e6ddc5", upper, GOLD, "ffc452", GOLD, "8c8880", "474541",
                  GOLD, "d99832", "83837d", "343842"]
        for j, tint in enumerate(paints):
            p, q, r, s = a[j], b[j], b[j+1], a[j+1]
            if j not in (1, 3, 8) or not m.detail:
                m.quad(p, q, r, s, tint)
                continue
            v = along(q, p, .14) if i % 2 else q
            w = along(r, s, .14) if i % 2 else r
            if i % 2:
                m.quad(v, q, r, w, "e6b95c")
            # Shorter strips maintain a consistent seat pattern on the sloping faces.
            steps = 4 if j != 1 else 2
            for k in range(steps):
                m.quad(along(p, s, k/steps), along(v, w, k/steps),
                       along(v, w, (k+1)/steps), along(p, s, (k+1)/steps), tint)
            if j == 3 and i % 4 == 1:
                u = along(p, s, .49)
                v = along(q, r, .49)
                m.quad((*s[:2], s[2]+.11), (*along(s, r, .34)[:2], r[2]+.11),
                       (*along(u, v, .34)[:2], u[2]+.11), (*u[:2], u[2]+.11), "2d3744")
        if m.detail or i % 2 == 0:
            x, y, _ = a[13]
            m.box(x, y, 0, 1.2, 1.4, 14.3, "da9331", atan2(y, x))
            m.beam((x, y, 12.8), a[12], .96, "e3a33d", 4)
            if m.detail:
                m.beam(a[12], a[10], .48, GOLD, 4)


def floodlights(m):
    for side in (-1, 1):
        for t in (-.59, -.18, .18, .59):
            x, y = oval(t, 89.8, 105.9)
            x *= side
            h = 33.8 if side > 0 else 30.4
            # Crossbars parallel to the local tangent. The head faces the pitch.
            dx, dy = oval(t+.01, 89.8, 105.9)
            theta = atan2(dy-y, (dx-side*x)*side)
            u, v = cos(theta), sin(theta)
            def point(offset, depth=0):
                return x+offset*u-side*depth*v, y+offset*v+side*depth*u
            for off in (-2.4, 2.4):
                m.box(*point(off), 18.8, .41, .65, h-18.8, STEEL, theta)
            m.box(x, y, 22, 4.6, .58, h-23, BLUE, theta)
            m.box(x, y, h, 11.4, 1.18, 2.1, STEEL, theta)
            for j in range(-5, 6) if m.detail else [0]:
                m.box(*point(j, .6), h+.16, .75 if m.detail else 10.6, .27,
                      1.75, lit("eaf4ff"), theta)
            if m.detail:
                for z in (h-1, h-3, h-5):
                    m.box(x, y, z, 5.1, .85, .14, STEEL, theta)
                for off in (-5, 5):
                    m.beam((*point(off*.52), h-1.75), (*point(off), h+.2), .14, STEEL, 4)
            m.light(*point(0, 2.5), h+1, 34, "daeaff")


def press(m):
    # West press canopy, its ribbed roof and enclosed stair.
    m.box(-85, 0, 19.2, 12, 48, 2.4, "8e8983")
    m.box(-85, 0, 21.6, 11.5, 46, 3.25, glass("38516a"))
    m.box(-84, 0, 24.8, 14, 49, .63, "8e5b4e", top="9f7061")
    if m.detail:
        for y in range(-22, 23, 4):
            m.box(-84, y, 25.43, 14, .18, .2, "c8bbb1")
            m.box(-79, y, 21.55, .6, .36, 3.3, SLAB)
    # South display. The face remains free of sponsor graphics and text.
    m.box(0, -105, 20.7, 31, 2, 14, "313c49")
    m.box(0, -103.8, 21.9, 29.5, .38, 11.9, display("426482"))
    for side in (-1, 1):
        m.box(side*14.8, -103.82, 21.3, .9, .8, 12.7, BLUE)
    if m.detail:
        for z in (24, 29, 33):
            m.box(0, -106.24, z, 30.6, .34, .24, STEEL)
        m.box(0, -103.64, 21.5, 30, .6, .41, GOLD)
    for x in (-13.4, -4.4, 4.4, 13.4):
        m.box(x, -106.3, 4, .78, .9, 30.5, STEEL)
        if m.detail:
            m.beam((x, -107, 28), (x, -113, 6), .28, STEEL, 4)


def gates(m):
    # Low service wings and ticket counters under the open stadium.
    for x, y, width, depth, high in (
        (-91, -7, 28, 43, 10.3), (-90, 17, 22, 11, 8.5),
        (-88, 36, 25, 15, 6.9), (-91, -40, 28, 11, 6.1),
        (90, 13, 20, 10, 12),
        (0, 102, 49, 23, 6.2), (-13, -106, 15, 30, 10), (4, -103, 19, 24, 6.4),
    ):
        m.box(x, y, 0, width, depth, high, "d3b869", top="b8b3ac", bottom=False)
        if m.detail:
            m.box(x, y, high-.22, width+.72, depth+.72, .32, "f0dfb9", top="b8b3ac")
            wall = m.walls(rectangle(x, y, width, depth))[1 if x>80 else 3 if x<-80 else 2 if y>0 else 0]
            n = int(wall.length/2.85)
            for j in range(n):
                wall.panel((j+.5)*wall.length/n, 1.2, 1.4, 1.6, glass("36485b"))
        if width > 14:
            m.light(x, y, high+1, 8, "ffd58b")

    for ring in [
        [(-123, -19), (-121, -22), (-100, -10), (-100, 7), (-113, -3)],
        [(-117, -46), (-96, -46), (-96, -31), (-117, -38)],
    ]:
        m.prism(ring, 0, 6, "b89a52", "a79b89")
    # Long east counter turns with the rim. Keep individual kiosks under its eave.
    outer = [(99.5-y*y*.00445-2*min(1, max(0, (abs(y)-24)/8)), y) for y in range(-56, 57, 8)]
    inner = [(x-19, y) for x, y in outer]
    arc = outer + inner[::-1]
    m.prism(arc, 0, 5.4, "d3b869", "b7b4ac")
    for j, (a, b) in enumerate(zip(outer, outer[1:])):
        wall = m.wall(a, b)
        mid = wall.length/2
        wall.box(mid, 5.25, wall.length+.14, .48, .4, GOLD)
        if m.detail:
            wall.panel(mid, .3, 6.9, 2.9, glass("233747"))
            for k in range(-3, 4):
                wall.box(mid+k, 0, .09, .16, 3.2, "c7a15e", .15)
            if j in (2, 5, 8, 11):
                wall.box(mid, 3.2, 7.5, 1.9, .27, BLUE, .85)
                m.light(*wall.xy(mid, 1), 3, 6, "ffe2a3")
    for sign in (-1, 1):
        # Two gold stairs from the side courts to the entry gallery.
        x, y = 73, sign*71
        m.box(x-4, y, 0, 10, 10, 7.8, "c49344", top="bbb19a")
        if m.detail:
            for j in range(14):
                m.box(x+.65*j, y, 0, .66, 6, .53*(14-j), "d7b672", top="bba787")
        else:
            m.quad((x, y-3, 7.6), (x+9.1, y-3, .15),
                   (x+9.1, y+3, .15), (x, y+3, 7.6), "bba787")
        for d in (-3, 3):
            m.beam((x, y+d, 7.8), (x+9, y+d, .78), .86, GOLD, 4)
            if m.detail:
                m.beam((x, y+d, 8.95), (x+9, y+d, 1.93), .12, GOLD, 4)
                for j in range(6):
                    m.box(x+1.8*j, y+d, 7.8-1.44*j, .16, .16, 1.15, GOLD)
        m.box(-84, sign*48, 0, 12, 15, 5.1, "d9bc72",
              angle=-sign*.22, top="c1b293")


def pitch(m):
    """Mark out the field and both goal areas on the upper surface of the turf."""
    grass, chalk = turf("65994f"), turf("f2f1ce")
    m.box(0, 0, .04, 81, 122, .16, grass, bottom=False)
    if m.detail:
        for i in range(-4, 5):
            m.cap(rectangle(0, i*12, 74, 6), .23, turf("70a458"))

    def stripe(x, y, w, d):
        m.cap(rectangle(x, y, w, d), .29, chalk)

    stripe(0, 0, 68, .2)
    for side in (-1, 1):
        stripe(34*side, 0, .21, 105)
        stripe(0, 52.5*side, 68, .21)
        for half, depth in [(20.16, 16.5), (9.16, 5.5)]:
            stripe(0, side * (52.5-depth), half*2, .21)
            for x in (-half, half):
                stripe(x, side * (52.5-depth/2), .21, depth)
        if m.detail:
            for x in (-3.66, 3.66):
                m.box(x, side*52.5, .22, .15, .15, 2.44, chalk)
            m.box(0, side*52.5, 2.6, 7.45, .16, .16, chalk)
            stripe(0, side*41.5, .36, .36)
    n = 32 if m.detail else 16
    m.cap(circle(0, 0, 9.26, n), .29, chalk, [circle(0, 0, 9.04, n)])


def build(m):
    stands(m)
    gates(m)
    press(m)
    floodlights(m)
    pitch(m)
