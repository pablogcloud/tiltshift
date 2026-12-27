"""CETEC del Tecnológico de Monterrey · Monterrey, Nuevo León."""
from math import hypot, sqrt

from art import along, edges, glass, leaf, metal, rectangle, window


PLACE = dict(
    name='CETEC del Tecnológico de Monterrey',
    at=[-100.290965, 25.650442],
    angle=0.4,
    group='building',
    view=[2.45, 1.54, 17.88, 19.16, 69, 171],
    detail=135,
    replace=[[[-29, -27], [9, -27], [9, -4], [29, -4], [29, 26], [-11, 26], [-11, 3], [-29, 3]]],
    lot={'ground': [[-37.3, -28.2], [10.2, -28.2], [10.2, -5.3], [37.3, -5.3], [37.3, 27.2],
                [-12.4, 27.2], [-12.4, 4.2], [-37.3, 4.2]],
     'surface': 'plaza'},
)


# Two opposed inclined wings. The opposite corner of each square section
# extends below the lobby floor and is clipped by the plinth.
ROOT = sqrt(3)
FLOOR = 3.45
RIDGE = 43
HIP = 27
POINT = 43-16*ROOT
WEST = -8-16*ROOT
TOP = (-8, RIDGE)
LEFT = (WEST, HIP)
RIGHT = (8, POINT)
GLASS = glass("377c91")
SHADE = glass("264c62")
STEEL = metal("c1c3bb")
FACET = "e1dace"
GROOVE = "b4b4ad"
MULLION = "334951"
STONE = "abaea7"


def limits(z):
    a = WEST+abs(z-HIP)*(ROOT if z >= HIP else 1/ROOT)
    b = 8-abs(z-POINT)*(1/ROOT if z >= POINT else ROOT)
    return a, b


def point(side, x, z, y):
    # Rotate through 180 degrees about the campus link at x = -1.
    return side*(x+1)-1, side*y, z


def ribbon(m, side, y, z0, z1, tint, pad=0):
    # A horizontal band can turn a corner at either shoulder.
    cuts = [z0]+[z for z in (POINT, HIP) if z0 < z < z1]+[z1]
    for a, b in zip(cuts, cuts[1:]):
        l, r = limits(a)
        u, v = limits(b)
        m.quad(point(side, l+pad, a, y), point(side, r-pad, a, y),
               point(side, v-pad, b, y), point(side, u+pad, b, y), tint)


def curtain_wall(m, side):
    # The lower three ribbons cross broad bands of pale cladding. Above
    # them, uninterrupted blue glass reaches the narrow ridge.
    ribbon(m, side, -3.08, FLOOR, 42.94, GLASS)
    for z in (FLOOR, 7.09, 10.71, 14.35):
        ribbon(m, side, -2.98, z, z+1.89, "c6c6ba")
        ribbon(m, side, -2.95, z+1.88, z+2.07, "717977")
    for i in range(8):
        z = 16.5+i*3.56
        ribbon(m, side, -2.97, z, z+.64, glass("4d7b86"))
        ribbon(m, side, -2.91, z, z+.16, MULLION)
        if m.detail:
            ribbon(m, side, -2.9, z+.66, z+.75, MULLION)
            a, b = limits(z+1.61)
            for j in range(26):
                x = -34.065+j*1.72
                if a+1.8 < x < b-2.94 and (j*7+i*5+side*2+i*j)%19 == 0:
                    m.quad(point(side, x, z+.82, -3), point(side, x+1.53, z+.82, -3),
                           point(side, x+1.53, z+2.28, -3), point(side, x, z+2.28, -3),
                           window("436a72"))
    if m.detail:
        for j in range(26):
            x = -34.13+j*1.72
            if x >= 7.9:
                break
            bottom = max(FLOOR, HIP-ROOT*(x-WEST), POINT-(8-x)/ROOT)+.09
            top = min(RIDGE+(x+8)/ROOT, RIDGE-ROOT*(x+8))-.17
            m.beam(point(side, x, bottom, -3.023), point(side, x, top, -3.023),
                   .047, MULLION, 4)
        for i in range(8):
            z = 16.53+i*3.56
            a, b = limits(z+1.7)
            # Slightly varied reflective panes between the spandrels.
            for j in range(26):
                x = -34.05+j*1.72
                if a+2.59 < x < b-4.28 and (j*11+i*7)%5 == 0:
                    m.quad(point(side, x, z+.76, -3.047), point(side, x+1.55, z+.76, -3.047),
                           point(side, x+1.55, z+3.45, -3.047), point(side, x, z+3.45, -3.047),
                           glass("40788d"))
    a, b = limits(42.94)
    m.tri(point(side, a, 42.94, -3.08), point(side, b, 42.94, -3.08),
          point(side, *TOP, -3.08), STEEL)


def screen(m, side):
    # Recessed banks of narrow grille openings in the inner triangular field.
    ribbon(m, side, -26.28, FLOOR, 42.94, FACET)
    if m.detail:
        for i in range(10):
            z = 5.72+i*3.61
            ribbon(m, side, -26.366, z, z+.052, "bdbbb1", .04)
    for i in range(15):
        z = 7.16+i*1.92
        a, b = limits(z)
        left = max(a+1.25, -4.88+.26*max(0, 11-i))
        right = b-1.89
        count = int((right-left)/1.47)
        if count <= 0:
            continue
        if not m.detail:
            count = 1
        w = (right-left)/count
        for j in range(count):
            x = left+j*w+.09
            v = x+w-.36
            m.quad(point(side, x, z, -26.39), point(side, v, z, -26.39),
                   point(side, v-.64, z+1.31, -26.39), point(side, x-.64, z+1.31, -26.39),
                   "716e69" if (i+j)%3 else "85807a")
            if m.detail:
                for k in range(4):
                    r = x+(v-x)*(k+.5)/4
                    m.quad(point(side, r, z, -26.43), point(side, r+.076, z, -26.43),
                           point(side, r-.56, z+1.31, -26.43), point(side, r-.64, z+1.31, -26.43),
                           "bdb7a8")
    a, b = limits(42.94)
    m.tri(point(side, a, 42.94, -26.28), point(side, b, 42.94, -26.28),
          point(side, *TOP, -26.28), FACET)


def wing(m, side):
    curtain_wall(m, side)
    screen(m, side)
    a, b = limits(FLOOR)
    profile = [(a, FLOOR), LEFT, TOP, RIGHT, (b, FLOOR)]
    for i, (u, v) in enumerate(edges(profile)):
        tint = ("bbb9af", "d6d2c6", "dfd9cc", "c2c3ba", STONE)[i]
        # Broad ribs avoid shimmer across the inclined planes.
        count = 34 if m.detail and i != 4 else 1
        alternate = ("b6b5ab", "d2cec2", "dbd5c8", "bdbeb6", STONE)[i]
        for j in range(count):
            y, y1 = -3.08-23.2*j/count, -3.08-23.2*(j+1)/count
            m.quad(point(side, *u, y), point(side, *v, y),
                   point(side, *v, y1), point(side, *u, y1), tint if j%2 == 0 else alternate)
        for y in (-3.08, -26.28):
            m.beam(point(side, *u, y), point(side, *v, y), .164, STEEL, 4)
        if m.detail and i != 4:
            p, q = v[1]-u[1], u[0]-v[0]
            norm = hypot(p, q)
            dx, dz = -p/norm, -q/norm
            length = round(norm/3.6)
            for j in range(1, length):
                x, z = along(u, v, j/length)
                a, b = x+dx*.05, z+dz*.05
                m.quad(point(side, a, b, -3.11), point(side, a, b, -26.24),
                       point(side, a+.064*dz, b-.064*dx, -26.24),
                       point(side, a+.064*dz, b-.064*dx, -3.11), GROOVE)
    for x, z in (LEFT, TOP, RIGHT):
        m.beam(point(side, x, z, -3.08), point(side, x, z, -26.28), .169, STEEL, 5)
    m.light(*point(side, -9.8, 7.3, -26.97), 10.7, "f2ce8a")
    m.light(*point(side, -31.7, 21, -12.7), 11, "adcdd7")


def podium(m, side):
    # Clipped bank on the outside, sheltered glazed entrance under the turn.
    x, y, _ = point(side, -14.45, 0, -14.6)
    m.box(x, y, 0, 27.4, 23.16, 3.17, SHADE, top="c3c8b9")
    m.box(x, y, 3.17, 28.14, 23.87, .34, STONE)
    for k in range(9):
        a, b, _ = point(side, -26.97+3.08*k, 0, -26.21)
        m.box(a, b, 0, .19, .31, 3.18, "6d7977")
    # A narrow grass slope against the raised lobby forecourt.
    p = [point(side, a, z, b) for a, b, z in
         [(-28.26, -25.72, 3.45), (-23, -25.72, 3.45), (-23, -5.53, 3.45),
          (-28.26, -5.53, 3.45), (-35.51, -25.72, .04), (-35.51, -5.53, .04)]]
    m.quad(p[0], p[1], p[2], p[3], "747f50")
    m.quad(p[0], p[3], p[5], p[4], "87935d")
    for i, j in ((0, 4), (3, 5)):
        m.tri(p[i], p[j], (*p[i][:2], .04), "aba890")
    if m.detail:
        a, b, _ = point(side, -28, 0, -15.61)
        m.box(a, b, 3.44, .64, 20.1, .68, leaf("486130"))
        for v in (-10.5, -17.3):
            u, w, _ = point(side, -6.1, 0, v)
            m.box(u, w, 3.35, 10.5, 4.91, .31, "bfc1b3")
    ux, uy, _ = point(side, -7.46, 0, -26.32)
    m.box(ux, uy, 2.82, 9.68, 1.54, .34, metal("9ba6a3"))
    m.box(ux, uy, .05, 5.66, .22, 2.76, glass("305661"))
    if m.detail:
        for i in range(4):
            m.box(ux-2.7+1.8*i, uy-side*.11, .04, .09, .06, 2.79, "746e63")
        m.box(ux, uy-side*.13, 2.32, 5.67, .08, .11, "9a8c7a")
    for dx in (-3.9, -.2, 3.9):
        m.box(ux+dx, uy, 0, .23, .27, 2.88, "dcd7c8")
    m.light(ux, uy-side*.85, 2.5, 7, "ffcc7e")


def connector(m):
    # Narrow enclosed bridge between the two opposed faces.
    m.box(-1, 0, 0, 12.05, 6.44, 17.48, GLASS, top="adad9f")
    for i in range(5):
        m.box(-1, 0, 3.17+i*3.48, 12.59, 6.75, .34, STONE)
    lower = rectangle(-1, 0, 11.42, 6.37)
    upper = rectangle(-1, 0, 2.66, 6.37)
    m.prism(lower, 17.48, 25.3, "878986", roof=upper)
    if m.detail:
        for j in range(3):
            m.box(-1, 0, 18.92+2.32*j, 9.93-2.58*j, 6.46, .11, "9a9c97")


def build(m):
    for side in (1, -1):
        podium(m, side)
        wing(m, side)
    connector(m)
