"""Saqqara Residences 1 · San Pedro Garza García, Nuevo León."""
from math import cos, pi, sin
from art import curtain, glass, metal, silvered, water


PLACE = dict(
    name='Saqqara Residences 1',
    at=[-100.3491568, 25.6517529],
    angle=-170.1,
    group='building',
    view=[-1.98, 5.31, 75.81, 17.98, 60, 148],
    detail=87,
    replace=[[[30, 2], [20, 6], [19, 12], [7, 13], [5, 19], [-5, 19], [-7, 11], [-19, 11], [-19, 5],
      [-30, 0], [-24, -17], [-20, -20], [-11, -17], [-12, -7], [-6, -7], [-6, -16], [0, -18],
      [7, -16], [7, -7], [12, -7], [12, -16], [23, -20]]],
    lot={'ground': [[20.98, 6.79], [19.94, 13.03], [7.81, 14.04], [5.79, 20.1], [-5.86, 20.1],
                [-7.86, 12.1], [-20.1, 12.1], [-20.1, 5.71], [-31.37, 0.58],
                [-24.93, -17.68], [-20.2, -21.23], [-9.82, -17.77], [-10.78, -8.1],
                [-7.1, -8.1], [-7.1, -16.79], [-0.03, -19.15], [8.1, -16.83], [8.1, -8.1],
                [10.9, -8.1], [10.9, -16.77], [23.7, -21.43], [31.36, 2.64]],
     'surface': 'plaza'},
)


WHITE = "f0eee9"
LIMESTONE = "dddcd6"
GLAZING = curtain("49757d")
GLASS_EDGE = silvered("789da3")
SILL = "c2d4cf"
POST = metal("cad4d0")
DARK = glass("425b69")


def screens(m, ring, low, high):
    for side in m.walls(ring):
        width = side.length
        if m.detail:
            side.row(max(1, round(width/1.72)), low, high-low, .115, POST, out=.075)
        for i in range(36):
            z = 10.1 + i*3.75
            if low <= z < high:
                side.panel(width/2, z, width, .42, SILL, .096)


def outer_suite(m, direction):
    # In plan each suite splays away from the lift core toward the golf course.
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
    back = 16.76 if direction < 0 else 17.91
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
    for d in (.54, 4.66, 8.78):
        block(-4.81, d, 4.81, d+.7, 148.94, 149.71, LIMESTONE)
    block(-4.88, -.06, 4.88, back, 17.1, 17.79, LIMESTONE)
    flat = block(-4.8, 1.28, 4.8, back-.3, 17.77, 141.42, GLAZING, "b1baba")
    for k in (0, 2):
        side = m.walls(flat)[k]
        if m.detail:
            side.row(6, 17.8, 123.5, .13, POST)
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
    m.box(sign*12.07, 8.85, 148.78, 10.1, .88, .87, WHITE)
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
    # Slender glazed slot in a solid centre spine, repeated at the garden side.
    core = [(-5.1, -16.1), (5.1, -16.1), (5.18, 17.63), (-5.18, 17.63)]
    m.prism(core, 0, 150, WHITE, "d4d5ce")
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
        m.box(0, .8, 149.96, 8.2, 20.22, .09, "a0adad")
        for x in (-2, 2):
            for y in (-6.8, -2.8, 1.2):
                m.column(x, y, 150.05, 1.56, .2, "bcc7c3", 10, cap="68787d")
