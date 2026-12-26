"""Cervecería Cuauhtémoc · edificio histórico · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, brick, circle, glass, metal, rectangle, standing_seam, window


PLACE = dict(
    name='Cervecería Cuauhtémoc · edificio histórico',
    at=[-100.317916, 25.69419],
    angle=0.6,
    group='building',
    view=[13, -5, 7.8, 18.2, 63, -23],
    detail=145,
    replace=[[[-86, 5], [-73, 5], [-73, -6], [-35, -6], [-35, -29], [-7, -29], [-4, -32], [5, -32],
      [5, -28], [11, -28], [11, -42], [28, -42], [29, -46], [45, -46], [46, -42], [83, -42],
      [85, -39], [85, 42], [44, 42], [43, 38], [37, 38], [31, 43], [-86, 43]]],
    lot={'ground': [[-87.1, 3.9], [-74.1, 3.9], [-74.1, -7.1], [-36.1, -7.1], [-36.1, -30.1],
                [-7.46, -30.1], [-4.46, -33.1], [6.1, -33.1], [6.1, -29.1], [9.9, -29.1],
                [9.9, -43.1], [27.14, -43.1], [28.14, -47.1], [45.86, -47.1], [46.86, -43.1],
                [83.59, -43.1], [86.1, -39.33], [86.1, 43.1], [43.14, 43.1], [42.14, 39.1],
                [37.4, 39.1], [31.4, 44.1], [-87.1, 44.1]],
     'surface': 'plaza'},
)


WALL = brick("ae5542")
RED = brick("974836")
TRIM = brick("bd694f")
PLINTH = ashlar("989994")
STONE = "eee5cd"
GLASS = glass("304557")
ROOF = "908982"
ZINC = metal("abaeaa")
STEEL = metal("58646a")


def mass(m, bounds, height, tint=WALL, roof=ROOF):
    x, y, u, v = bounds
    w, d = u-x, v-y
    a, b = (x+u)/2, (y+v)/2
    plan = rectangle(a, b, w, d)
    m.prism(plan, 0, height, tint, roof)
    if m.detail:
        m.box(a, b, height-.5, w+.45, d+.45, .37, RED, top=False, bottom=False)
        m.box(a, b, height-.13, w+.58, d+.58, .26, TRIM, top=roof, bottom=False)
    return m.walls(plan)


def opening(w, s, z, width, h, lit=False):
    # Recessed semicircular head with a moulded reveal and thin iron muntins.
    tint = window("856753") if lit else GLASS
    if w.model.detail:
        w.arch(s, z-.12, width+.55, h+.46, RED, .075, 8)
        w.arch(s, z, width+.3, h+.18, "d4b69a", .11, 8)
        w.arch(s, z, width, h, tint, .145, 8)
        w.panel(s, z, .10, h-.03, STONE, .183)
        w.panel(s, z+h-width/2, width, .105, STONE, .184)
        w.box(s, z-.19, width+.64, .47, .2, "c9b49d", .12)
    else:
        w.arch(s, z, width, h, tint, .15, 4)


def pilasters(w, high, n):
    w.box(w.length/2, 0, w.length, .36, 1.52, PLINTH, .04)
    w.panel(w.length/2, 5.96, w.length, .34, STONE, .21)
    for i in range(n+1):
        s = .49+(w.length-.98)*i/n
        w.box(s, 1.52, .83, .57, high-2.46, TRIM, .1)
        if w.model.detail:
            for z in (1.56, high-2.1, high-1.6):
                w.box(s, z, 1.13, .67, .29, RED, .12)
    if w.model.detail:
        w.panel(w.length/2, high-1.33, w.length, .3, RED, .24)


def frontage(w, high, bays, offset):
    # Structural bay rhythm varies across the three additions.
    pilasters(w, high, bays)
    for j in range(bays):
        s = .49+(w.length-.98)*(j+.5)/bays
        w.arch(s, 1.6, 3.12, 4.04, "703b30", .075, 6)
        w.arch(s, 1.6, 2.63, 3.84, GLASS, .12, 6)
        opening(w, s, 7.22, 1.79, 4.18, (j+offset) % 5 == 0)
        opening(w, s, 13.48, 1.8, 5.12, (j+offset) % 7 == 3)
        if high > 26.7:
            for k in (-.82, .82):
                opening(w, s+k, 21.15, 1.11, 2.81)
        else:
            w.panel(s, 20.62, .9, 1.38, GLASS, .13)
    if w.model.detail:
        for level in (12.23, 19.58):
            w.box(w.length/2, level, w.length, .54, .25, "d49471", .11)
    for j in range(1, bays, 2):
        w.model.light(*w.xy(w.length*j/bays, .8), 2.1, 9.4, "ffbc77")


def blind_side(w, height, n):
    pilasters(w, height, n)
    bay = (w.length-.98)/n
    for i in range(n):
        s = .49+bay*(i+.5)
        w.arch(s, 2.1, bay-.9, height-5.7, RED, .07, 8)
        w.arch(s, 2.1, bay-1.42, height-6.1, WALL, .13, 8)
        if w.model.detail:
            w.panel(s, 8.5, bay-1.42, .17, TRIM, .17)
        if i % 2:
            w.model.light(*w.xy(s, .8), 2.8, 12.8, "ffc780")


def lantern(m):
    x, y = 53.2, -38.6
    # A short octagonal drum stands behind the white balustrade on the parapet.
    for z, r, h, tint in ((37, 2.48, .49, STONE), (37.49, 2.06, .68, WALL),
                           (38.17, 2.27, .25, STONE), (38.42, 2.06, 3.55, RED),
                           (41.97, 2.32, .41, STONE)):
        m.column(x, y, z, r, h, tint, n=8, phase=pi/8)
    for i, w in enumerate(m.walls(circle(x, y, 2.06, 8, pi/8))):
        w.arch(w.length/2, 38.68, 1.17, 2.82, STONE, .08, 6)
        tint = window("724531") if i % 3 == 0 else "3e3634"
        w.arch(w.length/2, 38.71, .87, 2.63, tint, .13, 6)
    for z, top, r, end in ((42.38, 43.66, 2.17, 1.92), (43.66, 45, 1.92, 1.26),
                            (45, 46, 1.26, .14)):
        m.column(x, y, z, r, top-z, "ad4431", 8, end, phase=pi/8)
    if m.detail:
        for i in range(8):
            t = pi*(1+2*i)/8
            pts = [(x+r*cos(t), y+r*sin(t), z) for r, z in
                   [(2.2, 42.38), (1.96, 43.66), (1.3, 45), (.16, 46)]]
            m.rail(pts, .042, "74453b", 4)
        m.column(x, y, 46, .088, 4.55, "5e5f58", 6)
    m.light(x, y-2.5, 40, 11.8, "ffbd76")


def tower(m):
    front, east, rear, west = mass(m, (48.3, -42.3, 58.2, -24.6), 37, RED)
    pilasters(front, 37, 1)
    for z, h in ((1.6, 4), (7.1, 4.8), (13.6, 5.1), (21.7, 4.6), (29.3, 4.4)):
        for s in (3.1, 5, 6.9):
            opening(front, s, z, 1.18, h, z == 29.3 and s == 5)
    for w in (east, west, rear):
        center = 4 if w == east else w.length-4
        for dx in (-1.45, 0, 1.45):
            opening(w, center+dx, 29.1, 1.08, 4.2)
        if m.detail and w != rear:
            for sx in (9.3, 13.7):
                for z in (29.55, 33.3):
                    w.panel(sx, z, 1.75, 2.14, GLASS, .08)
                    w.panel(sx, z+1, 1.75, .11, "d7c8ab", .12)
    for w in (front, east, rear, west):
        for z, tint in ((35.48, TRIM), (36.82, STONE), (37.91, STONE)):
            w.box(w.length/2, z, w.length+.12, .55, .25, tint)
        n = round(w.length/2.8)
        for i in range(n):
            w.box(i*w.length/n, 36.95, .46, .46, 1.29, STONE)
        if m.detail:
            for i in range(n*5):
                w.box(i*w.length/(n*5), 37.09, .12, .12, .83, "e1d7bf")
    lantern(m)


def brewhouse(m):
    left = mass(m, (11, -42, 28.5, -16), 24.5)
    middle = mass(m, (28.5, -45.2, 45, -19), 27.5)
    right = mass(m, (45, -42, 83, -20), 26.15)
    mass(m, (11, -19, 46.8, 3.5), 22)
    mass(m, (43, -21, 84.6, 4), 20.3)
    frontage(left[0], 24.5, 3, 1)
    frontage(middle[0], 27.5, 3, 3)
    # Two sections flank the tall central tower on the garden side.
    frontage(m.wall((58.2, -42), (83, -42)), 26.15, 4, 2)
    blind_side(right[1], 26.15, 4)
    blind_side(m.wall((84.6, -20), (84.6, 4)), 20.3, 3)
    blind_side(left[3], 24.5, 4)
    tower(m)

    # Raised machinery enclosure and roof vessels above the eastern wing.
    mass(m, (58.3, -37, 67.4, -11), 31.2, WALL)
    for x in (71.2, 76.6):
        m.column(x, -32.3, 26.1, 1.36, 3.36, ZINC, 10)
        m.column(x, -32.3, 29.46, 1.45, .29, "d7d8c8", 10)
        if m.detail:
            m.column(x, -32.3, 28.1, 1.7, .22, STEEL, 10)
    m.column(76, -23, 26.1, .68, 4.2, ZINC, 8)
    m.column(76, -23, 30.3, 1.18, .26, STEEL, 8)
    if m.detail:
        for i in range(6):
            m.box(62, -36+i*4, 31.19, 8, .15, .13, ZINC)
        for i in range(5):
            m.box(37, -43.5+i*4.7, 27.43, 13.2, .53, .5, "c7beb1")
        for y in (-35, -27, -15):
            m.box(78, y, 26.8 if y < -20 else 21.1, 9.6, .18, .18, ZINC)
            for x in (73.5, 82.5):
                m.box(x, y, 26.1 if y < -20 else 20.3, .15, .15, .89, ZINC)


def plant(m):
    # North process tower and adjacent cylindrical storage bank.
    block = mass(m, (11, 2, 43, 37.5), 31.9, brick("a8654e"))
    mass(m, (21, 12.7, 38.6, 34), 35.1, "b5a38b")
    mass(m, (25, 18.5, 38, 31.5), 39.3, "8d8d83")
    for x in (26.7, 32.4, 36):
        m.box(x, 25, 39.24, .68, 11, .95, ZINC)
    for w in block[1:]:
        for i in range(5):
            s = (i+.5)*w.length/5
            w.panel(s, 22.6, 3.93, 2.8, glass("495554"), .13)
            if m.detail:
                w.panel(s, 27.1, 4.1, 1.72, glass("5f6459"), .13)
                w.box(s, 25.4, .21, .57, 5.2, "887b69")
    m.box(64.2, 22.8, 0, 40.7, 38.1, 2.8, "a95f42", top="777e7e")
    for i in range(3):
        for j in range(4):
            x, y = 51.9+12.1*i, 8.75+9.22*j
            n = 16 if m.detail else 8
            m.column(x, y, 2.77, 4.44, 9.48, "e0e1d8", n, cap=False)
            m.column(x, y, 12.25, 4.44, 1.05, ZINC, n, .76)
            if m.detail:
                m.column(x, y, 13.3, .6, .42, STEEL, 8)
                for z in (4.3, 10.3):
                    m.column(x, y, z, 4.51, .135, "a5b0aa", n, cap=False)
    if m.detail:
        for x in (57.8, 69.9):
            m.box(x, 22.3, 9.8, .74, 37, .6, "737973")
            for y in (7.3, 37.8):
                m.box(x, y, 2.8, .43, .43, 7, STEEL)
        m.box(64, 2.3, 20.29, 33, 1.3, 1.93, ZINC)
    m.light(45, 24, 7, 12, "ffd3a1")
    m.light(25, 3.4, 33, 11, "ffbd73")
    m.light(-41, -6.9, 9, 9, "ffd297")


def halls(m):
    # Long monitor-lit halls meet the older range at a lowered connector.
    mass(m, (-86, 5, 11, 43), 13.4, brick("a15d49"))
    mass(m, (-73, -6, 11, 5), 13.08, "a19689")
    wing = mass(m, (-35, -29, 11, -5.8), 15.25, brick("a7624a"))
    mass(m, (-5, -31.4, 4, -12), 18.85, RED)
    for w in (wing[0], wing[3]):
        for i in range(round(w.length/4)):
            s = (i+.5)*w.length/round(w.length/4)
            w.arch(s, 3, 2.05, 6.74, GLASS, .08, 6)
    for i in range(3):
        y = 5.25+i*12.44
        x, u = -85.5, 10.4
        a, b, c = y, y+6.1, y+12.32
        for p, q, z, top in ((a, b, 15.5, 18.1), (b, c, 18.1, 15.5)):
            m.quad((x, p, z), (u, p, z), (u, q, top), (x, q, top),
                   standing_seam("b6b8ae" if i != 1 else "9ba6a4"))
        for h in (x, u):
            m.quad((h, a, 13.4), (h, c, 13.4), (h, c, 15.5), (h, a, 15.5), TRIM)
            m.tri((h, a, 15.5), (h, c, 15.5), (h, b, 18.1), WALL)
        for v in (a, c):
            m.quad((x, v, 13.4), (u, v, 13.4), (u, v, 15.5), (x, v, 15.5), "948675")
        if m.detail:
            m.box(-37.6, b, 18.08, 95, .35, .28, ZINC)
            for j in range(8):
                m.box(-79+j*11.9, a, 13.72, 10, .21, 1.39, glass("465966"))
    # Pair of flues rising beside the brick front.
    for x in (-20, -15.6):
        m.column(x, -22, 15.25, 1.55, 14.4, "74483c", 10, 1.13)
        m.column(x, -22, 29.65, 1.31, .72, "332d29", 10)
        if m.detail:
            for z in (21.2, 25.8):
                m.column(x, -22, z, 1.47, .21, STEEL, 10)
    if m.detail:
        for x in range(-77, 7, 10):
            m.box(x, 43.12, 0, .57, .34, 13.25, TRIM)
            m.box(x+4, 43.13, 5.6, 5.5, .1, 5.79, glass("40525c"))
        for x in (-53, -29, -6):
            m.box(x, -1, 13.07, 6.5, 5.8, 1.15, ZINC)
            m.box(x, -1, 14.21, 6, 4.8, .3, "515c5e")


def service_detail(m):
    """Girders, service doors and the small fittings on the working roofs."""
    for x in (-61, -46):
        m.box(x, -6.08, 1, 12.2, .15, 9.3, "756461")
        m.box(x, -6.25, 1.24, 11.5, .28, 8.63, glass("495558"))
        m.box(x, -6.42, 10.4, 12.3, 1, .21, ZINC)
        for dx in (-5.9, 0, 5.9):
            m.box(x+dx, -6.43, 1, .24, .24, 9.41, TRIM)
        for z in (4, 7):
            m.box(x, -6.44, z, 11.5, .16, .17, TRIM)
    for x in (-30, -23, -16, -9):
        m.box(x, -29.09, 1.21, .54, .37, 12.6, TRIM)
    for z in (1.22, 11.38, 13.12):
        m.box(-20.7, -29.1, z, 28.2, .25, .27, RED)
    for x in (-2.8, -.4, 2):
        m.box(x, -31.5, 3, 1.5, .22, 11.4, GLASS)
        m.box(x, -31.6, 11, 1.56, .19, .28, TRIM)
    for i in range(6):
        x = 14+i*5
        m.box(x, 1.8, 23.57, 3.8, .55, 5, glass("485b5b"))
        m.box(x, 1.59, 26.3, 3.97, .27, .19, "a08e7d")
        m.box(x, 1.73, 23.85, .2, .79, 4.6, "b89579")
        m.box(x, 1.8, 28.6, 3.6, .56, .42, TRIM)
        m.box(x, 37.42, 1.4, 3.7, .28, 18.57, RED)
        m.box(x, 37.64, 1.4, 3.4, .16, 17.8, brick("bd745a"))
    for x in (16, 23):
        m.box(x, -29, 24.46, 5.85, 11, .35, ZINC)
        for k in range(6):
            m.box(x, -33.5+k*1.8, 24.8, 5.7, .72, .14, glass("4e6063"))
    # Stand-offs keep the horizontal pipes above the roof.
    for y in (-34, -27):
        m.beam((68, y, 27.4), (81, y, 27.4), .24, "888b86", 6)
        for x in (68, 81):
            m.column(x, y, 26.13, .24, 1.28, ZINC, 6)
    for i in range(2):
        x = 15+i*3
        m.column(x, 22, 31.84, .71, 4.8, ZINC, 8)
        m.column(x, 22, 36.64, .93, .33, STEEL, 8)
    for y in (10, 35.4):
        for z in (28.59, 29.07):
            m.beam((44.8, y, z), (44.8, 22.7, z), .12, STEEL, 4)
        m.beam((44.8, y, 28.6), (44.8, y, 12.9), .21, ZINC, 6)
        m.beam((44.8, y, 28.6), (42.5, y, 28.6), .21, ZINC, 6)
        m.beam((44.8, y, 28.6), (44.8, y, 29.16), .1, STEEL, 4)
    for y in range(6, 39, 5):
        m.box(-85.98, y, .81, .36, 3.3, 10.83, RED)
        m.box(-86.12, y, 1.26, .26, 2.87, 9.73, GLASS)
    # Ivy is concentrated at the corner of the avenue elevation.
    growth = [(58.94, .77, 6), (64.65, .75, 5), (70.75, .8, 9),
              (76.82, .89, 15), (81.85, 1.17, 22.5)]
    for i, (x, width, h) in enumerate(growth):
        for j in range(11):
            d = width*(.92+.33*sin(j*2+i))
            zl, zh = 1+h*j/11, 1+h*(j+1)/11
            u = x+.42*cos(i+j)
            m.quad((u-d, -42.5, zl), (u+d, -42.5, zl),
                   (x+d*.86, -42.51, zh), (x-d*.9, -42.51, zh), "455d37")
            m.ellipsoid(u, -42.4, zh, d, .55, 1.24, "506a3c" if (i+j)%2 else "455e37",
                        n=6, rows=3)
    for i in range(7):
        m.ellipsoid(82.93, -40.9+i*.88, 17.3-1.8*i, .91, 1.73, 3.9,
                    "4d6838" if i%2 else "566e3b", n=6, rows=4)


def build(m):
    brewhouse(m)
    plant(m)
    halls(m)
    if m.detail:
        service_detail(m)
