"""Museo del Noreste · Monterrey, Nuevo León."""
from art import ashlar, clear_glass, glass, metal, rectangle, warm


PLACE = dict(
    name='Museo del Noreste',
    at=[-100.30668615, 25.67080629],
    angle=-8.25,
    group='building',
    view=[-1.5, -1, 6.1, 19.38, 67, 133],
    detail=105,
    replace=[[[-17.5, -28.3], [-5.3, -28.3], [-5.3, -27.4], [14.1, -27.4], [14.1, -8.75],
      [20.8, -8.75], [20.8, 10.0], [25.7, 10.0], [25.7, 27.8], [2.3, 27.8], [2.3, 27.1],
      [-10.0, 27.1], [-10.0, 29.3], [-15.2, 29.3], [-15.2, 27.1], [-19.35, 27.1],
      [-19.35, 7.2], [-19.6, 7.2], [-19.6, -6.65], [-17.5, -6.65]]],
    lot={'ground': [[-19.77, 7.65], [-23.08, 7.65], [-23.08, 27.03], [-19.77, 27.03],
                [-19.77, 27.52], [-15.62, 27.52], [-15.62, 29.72], [-9.58, 29.72],
                [-9.58, 27.52], [1.88, 27.52], [1.88, 28.51], [26.12, 28.51], [26.12, 9.58],
                [21.22, 9.58], [21.22, -9.17], [14.52, -9.17], [14.52, -27.82],
                [-4.88, -27.82], [-4.88, -28.72], [-17.92, -28.72], [-17.92, -7.65],
                [-20.02, -7.65], [-20.02, 7.62]],
     'surface': 'plaza'},
    anchor=[-10.2, 2, 22.6],
)


# The limestone courses vary in projection. Their deep, paired cuts
# become visible in raking light against two recessed vertical joints.
LIME = ashlar("ebddc4")
BUFF = ashlar("e2d3b8")
EDGE = "f1e5ce"
SHADE = "af9f86"
SEAM = "827563"
ROOF = "b9b6ac"
BASE = "bfb39f"
METAL = metal("38464b")
STEEL = metal("868580")
GOLD = warm("ebd8b6")
PANE = glass("68807f")
DARK = glass("34494e")
SCREEN = clear_glass("b1cdd2")


def block(m, x0, y0, x1, y1, z, top, color, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, color, top=cap)


def cladding(m, a, b, low, high, phase=0):
    face = m.wall(a, b)
    middle = face.length/2
    # Quarry courses that stand proud and the thin shadows below them.
    pattern = [(5.04, .42, .08), (6.73, .46, .14), (8.87, .71, .23),
               (10.18, .37, .11), (10.99, .62, .21), (12.47, .81, .32),
               (13.73, .52, .19), (14.71, .64, .26), (15.72, .46, .22),
               (16.88, .38, .12), (17.69, .37, .22), (18.98, .42, .22)]
    for j, (level, height, depth) in enumerate(pattern):
        bottom = level+phase
        if bottom+height+.1 >= high or bottom < low+.14:
            continue
        if m.detail:
            face.box(middle, bottom, face.length, depth+.035, height,
                     EDGE if j in (4, 6, 10) else LIME, (depth-.035)/2)
            face.panel(middle, bottom-.078, face.length, .08, SHADE, .023)
        elif j in (2, 4, 5, 7, 9):
            face.panel(middle, bottom-.15, face.length, .15, SHADE)
            face.panel(middle, bottom, face.length, height, EDGE)
    face.box(middle, high-.12, face.length, .52, .26, EDGE, -.064)
    if m.detail:
        for i in range(1, 6):
            z = .86*i+phase
            if z > low+.16:
                face.panel(middle, z, face.length, .034, "c3b59e")


def entrance(m):
    # The outer corner is open on two sides at walking level. Approach
    # from the pedestrian path west of the glazed return.
    block(m, -19.35, 8.29, -11, 27.1, 0, .79, BASE, EDGE)
    count = 7 if m.detail else 3
    for i in range(count):
        p = 3.16/count
        x = -22.6+i*p
        block(m, x, 8.38, x+p, 26.55, 0, .78*(i+1)/count, BASE, "e2d4b8")
    block(m, -19.44, 8.35, -19.35, 26.55, 0, .78, BASE, EDGE)
    block(m, -19.35, 8.29, -10.9, 14.71, .79, 4.53, LIME)
    block(m, -16.37, 14.71, -10.9, 24.62, .79, 4.53, DARK)
    west = m.wall((-16.37, 24.62), (-16.37, 14.71))
    north = m.wall((-10.9, 24.62), (-16.37, 24.62))
    for wall, n in [(west, 8), (north, 5)]:
        length = wall.length
        for i in range(n):
            s = (i+.5)*length/n
            pane = GOLD if (i+2)%4 else PANE
            wall.panel(s, .85, length/n-.1, 3.38, pane, .053)
            if m.detail:
                wall.box(i*length/n, .79, .085, .11, 3.7, METAL, .07)
                wall.panel(s, 3.17, length/n, .1, STEEL, .15)
        wall.box(length/2, 4.35, length, .18, .19, METAL, .08)
    if m.detail:
        for s in [3.61, 5.03, 6.45]:
            west.box(s, .82, .08, .14, 2.59, STEEL, .23)
        west.box(5.03, 3.33, 2.96, .24, .1, STEEL, .18)
        for s in [4.85, 5.2]:
            west.box(s, 1.79, .058, .11, .68, EDGE, .33)
    for x, y in [(-18.51, 15.22), (-18.51, 25.91), (-11.94, 25.91)]:
        m.box(x, y, .78, .71, .71, 3.79, LIME)
        if m.detail:
            for z in [1.49, 2.36, 3.65, 4.33]:
                m.box(x, y, z, .79, .79, .16, EDGE)
    for x, y in [(-17.38, 21.52), (-14.65, 25.9)]:
        m.light(x, y, 2.42, 6.18, "ffe2a8")


def joints(m):
    # Leave real reveals and dark inner corners between three galleries.
    for y0, y1, x, z in [(6.23, 8.29, -15.85, 16.74), (-9.24, -7.19, -14.43, 17.73)]:
        block(m, x, y0, 5.06, y1, 0, z, SHADE, ROOF)
        width = y1-y0
        m.box(x-.065, (y0+y1)/2, .44, .14, width-.58, z-1.19, BUFF)
        m.box(x-.28, (y0+y1)/2, .77, .62, width-.41, .19, GOLD)
        for h, rad in [(1.01, 9.28), (6.82, 7.46), (12.57, 5.61)]:
            m.light(x-1.23, (y0+y1)/2, h, rad, "ffae48")



def galleries(m):
    # North gallery over the corner, central gallery and upper auditorium.
    block(m, -19.35, 8.29, -10.90, 27.1, 4.53, 18.25, LIME, ROOF)
    block(m, -10.90, 8.29, 2.3, 27.1, 0, 18.25, LIME, ROOF)
    block(m, -18.29, -7.19, 5.06, 6.23, 0, 17.85, BUFF, ROOF)
    block(m, -17.5, -27.39, 14.1, -9.24, 0, 19.38, LIME, ROOF)
    for x, y0, y1, z, lo in [(-19.35, 8.29, 27.1, 18.25, 4.53),
                             (-18.29, -7.19, 6.23, 17.85, 0),
                             (-17.5, -27.39, -9.24, 19.38, 0)]:
        cladding(m, (x, y1), (x, y0), lo, z)
        for y, start, end in [(y0, x, x+3.3), (y1, x+2.83, x)]:
            if y == 27.1 or y == -27.39:
                continue
            cladding(m, (start, y), (end, y), lo, z)
        if lo == 0:
            m.box(x-.05, (y0+y1)/2, 0, .15, y1-y0, .42, BASE)
    cladding(m, (2.3, 27.1), (-19.35, 27.1), 4.53, 18.25)
    cladding(m, (-17.5, -27.39), (14.1, -27.39), 0, 19.38)
    # Upper west wall above the service approach. No west stair
    # outside this last bay. The lobby is at the canal corner.
    screen = m.wall((-17.5, -9.24), (-17.5, -27.39))
    screen.panel(9.2, .41, 13.48, .29, SHADE, .14)
    block(m, -17.48, -28.28, -5.36, -27.39, 0, 4.12, BUFF, EDGE)


def terrace(m):
    # Tiers along the lower eastern edge descend toward the service street.
    block(m, 2.3, 8.29, 5.06, 27.8, 0, 18.25, BUFF, ROOF)
    block(m, 5.06, 10, 25.7, 27.8, 0, 17.21, BUFF, ROOF)
    block(m, 5.06, 6.23, 20.8, 10, 0, 13, BUFF, ROOF)
    block(m, 5.06, -8.75, 20.8, 6.23, 0, 11.56, BUFF, ROOF)
    block(m, 5, -9.24, 14.1, -8.75, 0, 12.4, BUFF, ROOF)
    cladding(m, (25.7, 27.8), (5.06, 27.8), 0, 17.21, -.39)
    # Glazed spine below the steel stair head on the north side.
    head = m.wall((25.7, 27.8), (5.06, 27.8))
    head.panel(7.68, .6, 2.11, 15.78, DARK, .34)
    for level in (4.14, 8.26, 12.47, 16.32):
        head.box(7.68, level, 2.08, .45, .18, STEEL, .4)
        head.panel(7.68, level-.44, 1.91, .4, GOLD, .37)
    cladding(m, (25.7, 10), (25.7, 27.8), 0, 17.21, -.39)
    cladding(m, (20.8, -8.75), (20.8, 10), 0, 11.56)
    cladding(m, (14.1, -27.39), (14.1, -9.24), 0, 19.38)
    # Original estimate of the stepped, open-air terraces.
    n = 13 if m.detail else 6
    for j in range(n):
        x = 5.06+j*14.2/n
        h = 17.85-5.85*j/n
        block(m, x, -7.91, x+14.2/n, 8.66, 11.56, h, BASE, EDGE)
        if m.detail:
            for y in [-5.71, -1.12, 3.23, 6.26]:
                m.box(x+.31, y, h, .47, 1.13, .31, BUFF, top=LIME)
    if m.detail:
        for wall in m.walls(rectangle(14.63, 19.42, 21.22, 15.48)):
            wall.panel(wall.length/2, 17.32, wall.length, 1.06, SCREEN)
            wall.box(wall.length/2, 18.39, wall.length, .064, .08, STEEL)
            n = round(wall.length/2.5)
            for j in range(n):
                wall.box(wall.length*j/n, 17.22, .074, .074, 1.16, STEEL)
    side = m.wall((20.8, -8.75), (20.8, 10))
    for s in (4.28, 13.94):
        side.panel(s, .56, 5.92, 3.51, METAL)
        if m.detail:
            for j in range(10):
                side.panel(s, .82+.31*j, 5.92, .112, STEEL, .08)


def rooftop(m):
    # Tall central service spine from the elevation survey.
    block(m, -14.15, -4.74, -6.57, 5.11, 17.85, 22.63, BUFF, ROOF)
    block(m, -14.27, -4.86, -6.45, 5.23, 22.63, 22.89, LIME)
    block(m, -16.55, -26.66, 11.57, -12.46, 19.38, 19.65, BASE, SHADE)
    block(m, -14.17, -24.3, -3.64, -13.87, 19.65, 21.25, BUFF, ROOF)
    block(m, 1.56, -23.68, 9.22, -15.39, 19.65, 20.64, STEEL, METAL)
    for a, b in [((-14.15, 5.11), (-14.15, -4.74)), ((-3.64, -24.3), (-3.64, -13.87))]:
        wall = m.wall(a, b)
        z = 20.4 if a[0] < -5 else 19.91
        wall.panel(wall.length/2, z, wall.length-.72, 1.07, METAL)
        if m.detail:
            for i in range(5):
                wall.panel(wall.length/2, z+.09+.19*i, wall.length-.72, .06, STEEL, .086)
    if m.detail:
        for x in (3.49, 7.33):
            for y in (-21.58, -17.51):
                m.column(x, y, 20.64, 1.46, .16, STEEL, 16)
                m.column(x, y, 20.80, 1.27, .08, METAL, 16)
    # A see-through steel lift head at the north end of the terrace.
    block(m, 11.43, 20.1, 17.58, 26.62, 17.21, 18.72, METAL)
    block(m, 11.12, 19.83, 17.85, 26.89, 21.96, 22.3, METAL)
    for wall in m.walls(rectangle(14.5, 23.36, 5.94, 6.26)):
        n = 5 if m.detail else 2
        wall.panel(wall.length/2, 18.72, wall.length, 3.24, SCREEN if m.detail else DARK)
        for i in range(n):
            wall.box(i*wall.length/n, 18.71, .15, .15, 3.25, METAL)
        wall.box(wall.length/2, 20.79, wall.length, .16, .12, METAL)
        if m.detail:
            m.beam(wall.pt(.07, 18.78), wall.pt(wall.length-.07, 21.89), .068, METAL, 5)
    m.box(14.5, 23.36, 18.72, 1.1, 1.1, 3.24, STEEL)



def landing(m):
    # Glazed threshold only. Keep the braced span over the canal out
    # of the standalone lot, which cannot depend on another museum.
    for h in [.73, 4.22]:
        block(m, -15.2, 27.09, -10, 29.3, h, h+.25, METAL)
    for x in (-15.1, -10.1):
        m.box(x, 28.2, .98, .16, 1.95, 3.24, DARK)
        for y in (27.34, 29.16):
            m.box(x, y, .98, .19, .19, 3.24, METAL)
    block(m, -15.02, 27.12, -10.18, 27.31, .98, 4.22, GOLD)
    for i in range(4):
        m.box(-14.95+1.56*i, 29.16, .98, .1, .14, 3.24, METAL)
    m.light(-12.6, 28.07, 2.77, 4.13, "ffd48a")


def build(m):
    entrance(m)
    galleries(m)
    joints(m)
    terrace(m)
    rooftop(m)
    landing(m)
