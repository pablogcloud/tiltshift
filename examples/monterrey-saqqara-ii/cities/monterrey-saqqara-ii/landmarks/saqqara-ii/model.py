"""Saqqara Residences 2 · San Pedro Garza García, Nuevo León."""
from math import cos, pi, sin
from art import glass, metal, silvered, warm, water


PLACE = dict(
    name='Saqqara Residences 2',
    at=[-100.35005806, 25.65197624],
    angle=156,
    group='building',
    view=[2.81, 3.9, 76.35, 18, 57, -127],
    detail=87,
    replace=[[[30.05, 1.73], [19.97, 6.14], [19.31, 11.72], [6.53, 12.03], [5.53, 18.17],
      [-5.44, 18.17], [-6.67, 11.78], [-19.32, 11.54], [-19.89, 6.38], [-29.81, 1.47],
      [-23.64, -17.12], [-18.24, -19.68], [-11.71, -16.66], [-11.88, -6.82], [-5.66, -6.82],
      [-5.66, -15.88], [0, -17.66], [5.57, -15.96], [5.57, -6.78], [11.74, -6.78],
      [11.81, -16.91], [21.9, -20.04]]],
    lot={'ground': [[31.68, 2.5], [21.3, 7.2], [20.57, 13.12], [7.61, 13.39], [6.69, 19.66],
                [-6.59, 19.66], [-7.62, 13.11], [-20.66, 12.91], [-21.2, 7.5],
                [-31.41, 2.14], [-24.81, -18.51], [-18.74, -21.31], [-10.21, -17.72],
                [-10.64, -7.45], [-7.17, -7.45], [-7.12, -17.22], [0, -19.37],
                [7.08, -17.13], [7.08, -7.46], [10.72, -7.46], [10.32, -18.41],
                [23.45, -21.42]],
     'surface': 'plaza'},
)


WHITE = "f0eee9"
LIMESTONE = "dddcd6"
GLAZING = glass("3e727c")
GLASS_EDGE = silvered("789da3")
SILL = "c2d4cf"
POST = metal("cad4d0")
DARK = glass("425b69")


def screens(m, ring, low, high):
    for j, side in enumerate(m.walls(ring)):
        width = side.length
        if m.detail:
            side.row(max(1, round(width/1.72)), low, high-low, .115, POST, out=.075)
        for i in range(36):
            z = 10.1 + i*3.75
            if low <= z < high:
                side.panel(width/2, z, width, .42, SILL, .096)
                if width > 6 and (i*11+j*9+round(side.a[0]))%23 < 6:
                    s = width*(.3 if (i+j)%2 else .66)
                    side.panel(s, z+.93, 2.21, 1.92, warm("48676b"), .12)


def outer_suite(m, direction):
    # The two outboard flats flare toward the northeast drop-off.
    u, v = 17.7*direction, -14.18
    base = m.wall((u-4.7, v+1.76*direction), (u+4.7, v-1.76*direction))
    at = base.length/2

    def point(x, depth):
        return base.xy(at+x, -depth)

    def block(l, d, r, back, z, top, paint, roof=None):
        ring = [point(l, d), point(r, d), point(r, back), point(l, back)]
        m.prism(ring, z, top, paint, roof, bottom=True)
        return ring

    # Load-bearing blade walls continue past the highest terrace. At ground level
    # daylight passes between the fins beneath the first apartment slab.
    back = 17.86 if direction < 0 else 16.82
    for side in (-1, 1):
        a = side*5.31
        blade = block(a-.58, .12, a+.58, back, 0, 150, WHITE, "e0e1da")
        m.column(*point(a, .12), 0, .578, 150, WHITE, 10 if m.detail else 6)
        if side == direction:
            wall = m.walls(blade)[1 if side == 1 else 3]
            for k in range(4):
                s = wall.length*(.16+.225*k)
                wall.panel(s, 19.1, 1.08, 127.6, DARK, .089)
                if m.detail:
                    for j in range(34):
                        wall.panel(s, 19.22+3.75*j, 1.09, .38, "bbbfb9", .157)
    for d in ((.52, 2.97, 5.42, 7.87, 10.32, 12.77, 15.22) if m.detail else (.52, 5.42, 10.32, 15.22)):
        block(-4.81, d, 4.81, d+.7, 148.94, 149.71, LIMESTONE)
    block(-4.88, -.06, 4.88, back, 17.1, 17.79, LIMESTONE)
    flat = block(-4.8, 1.28, 4.8, back-.3, 17.77, 141.42, GLAZING, "b1baba")
    for k in (0, 2):
        side = m.walls(flat)[k]
        if m.detail:
            side.row(6, 17.8, 123.5, .13, POST)
        for j in range(33):
            if (j*13+direction*3+k*5)%19 < 4:
                side.panel(side.length*(.2 if j%2 else .73),18.9+j*3.75,1.83,1.92,
                           warm("526c74"),.14)
        if k == 2:
            for j in range(33):
                side.panel(side.length/2, 17.8+j*3.75, side.length, .6, SILL, .088)
    # The projecting semicircular parapets stop well below the crossbeams.
    n = 12 if m.detail else 4
    arc = [point(-4.74*cos(pi*i/n), .52-3.55*sin(pi*i/n)) for i in range(n+1)]
    slab = arc + [point(4.74, 1.38), point(-4.74, 1.38)]
    for j in range(34):
        z = 17.62+3.75*j
        if m.detail:
            m.prism(slab, z-.32, z+.13, LIMESTONE, "d8d1c1", bottom=True)
            for a, b in zip(arc, arc[1:]):
                wall = m.wall(a, b)
                wall.panel(wall.length/2, z+.12, wall.length, .95, GLASS_EDGE, -.055)
                wall.panel(wall.length/2, z+1.07, wall.length, .089, POST, -.015)
        else:
            m.sides(slab, z-.33, slab, z+.28, WHITE)
    if m.detail:
        block(-3.47, 7.57, 3.47, back-1.46, 141.4, 143.06, "9eaaa8", "c2caca")


def gallery(m, sign):
    # Inner flat bay and the recessed, round entrance below it.
    shape = [(4.92, -5.7), (15.53, -5.25), (20.08, 3.8),
             (17.44, 10.95), (6.76, 11.32), (4.94, 9.9)]
    ring = shape if sign > 0 else [(-x, y) for x, y in reversed(shape)]
    m.prism(ring, 9.63, 140.97, GLAZING, "b3bfbe", bottom=True)
    screens(m, ring, 9.7, 140.8)
    m.prism(ring, 9.42, 10.1, WHITE, bottom=True)
    for x in (6.57, 17.56):
        m.box(sign*x, 6.48, 0, 1.26, 6.98, 149.72, WHITE)
    m.box(sign*12.07, 5.68, 141, 9.88, 5.54, 3.12, "a3b0ad", top="b9c2be")
    # The high oblique shows open cross-ties on the two recessed bays.
    for y in ((3.33, 5.41, 7.49, 9.57) if m.detail else (3.33, 9.57)):
        m.box(sign*12.07, y, 148.81, 10.1, .62, .85, WHITE)
    m.box(sign*12.07, 8.85, 144.1, 8.4, 1.27, .31, "87938e")
    if m.detail:
        for x in (9.26, 12.07, 14.88):
            m.column(x*sign, 5.18, 144.08, 1.21, .43, "c5c6c0", 10, cap="68787d")
    m.box(sign*9.87, -.13, .06, 8.4, 10.7, .18, water("47747c"))
    m.box(sign*9.87, -4, 0, 3.6, 5.14, .32, LIMESTONE)
    x = sign*9.87
    m.column(x, -.7, .2, 3.04, 9.3, glass("3f626d"), 20 if m.detail else 8)
    if m.detail:
        for level in (3.2, 6.2):
            m.column(x, -.7, level, 3.15, .17, "49575b", 20, cap=False)
        for i in range(12):
            a = pi*i/6
            m.column(x+3.02*cos(a), -.7+3.02*sin(a), .19, .085, 9.28, "596569", 5)
        m.box(x, -3.72, .34, 2.43, .22, 2.86, glass("617b7c"))
    m.light(x, -4.12, 3.1, 6.6, "ffd59e")
    m.light(sign*18, -11.7, 11.8, 6.8, "ffe1b7")


def build(m):
    # The solid spine continues beyond the garden windows. Its crown opens
    # above the service platform where the two exterior fins are tied.
    core = [(-5.1, -16.1), (5.1, -16.1), (5.18, 17.63), (-5.18, 17.63)]
    m.prism(core, 0, 146.44, WHITE, "bbc6c6")
    for x in (-4.73,4.73):
        m.box(x,.76,146.39,.86,33.67,3.61,WHITE)
    for y in (-15.66,17.21):
        m.box(0,y,146.39,9.06,.82,3.61,WHITE)
    if m.detail:
        for y in (-12.61,-9.62,-6.63,-3.64,-.65,2.34,5.33,8.32,11.31,14.3):
            m.box(0,y,149.28,9.18,.52,.68,WHITE)
    for k in (0, 2):
        wall = m.walls(core)[k]
        centre = wall.length/2
        wall.panel(centre, .32, 2.58, 143.18, DARK, .093)
        for i in range(38):
            wall.panel(centre, 1.2+i*3.75, 2.59, .22, "9bb4b6", .19)
        if m.detail:
            for dx in (-1.45, 1.45):
                wall.box(centre+dx, .06, .28, .44, 143.44, LIMESTONE, out=.17)
            for i in range(1, 40):
                wall.panel(centre, 3.75*i, wall.length, .05, "cccfc9", .044)
    for sign in (-1, 1):
        gallery(m, sign)
        outer_suite(m, sign)
    if m.detail:
        m.box(0, .8, 146.4, 8.2, 20.22, .16, "a0adad")
        for x in (-2, 2):
            for y in (-6.8, -2.8, 1.2, 5.2):
                m.column(x, y, 146.53, 1.56, .45, "bcc7c3", 10, cap="68787d")
