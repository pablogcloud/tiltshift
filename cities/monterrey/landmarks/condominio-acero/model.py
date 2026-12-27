"""Condominio Acero · Monterrey, Nuevo León."""
from art import glass, metal, rectangle, warm


PLACE = dict(
    name='Condominio Acero',
    at=[-100.31141696, 25.66578027],
    angle=-10.15,
    group='building',
    view=[-1.1, 0.67, 35, 18.59, 60, -24],
    detail=104,
    replace=[[[-23.75, -21.9], [23.75, -21.9], [23.75, 23], [-23.75, 23]]],
    clear=[[(-24.7, -22.6), (24.7, -22.6), (24.7, 23.8), (-24.7, 23.8)]],
    anchor=[-10.8, 0.65, 80.9],
)


ALUMINUM = "d6d4cc"
RAIL = "768187"
GASKET = "283e45"
BASE = "abb3b5"
SHADE = glass("2c4954")


def commercial(m):
    # A recessed shop front carries two overhanging aluminium-clad floors.
    w, d, y = 47.3, 44.6, .55
    shops = rectangle(0, y, w-4.6, d-4.6)
    m.prism(shops, 0, 3.95, SHADE, cap=False)
    m.box(0, y, 3.94, w, d, 7.28, ALUMINUM, top="9b9e97")
    for face, wall in enumerate(m.walls(rectangle(0, y, w, d))):
        half = wall.length/2
        wall.panel(half, 4.03, wall.length, .17, BASE)
        for z in (4.88, 8.16):
            for j in (-1, 0, 1):
                s = half+j*wall.length*.305
                width = wall.length*(.203 if j else .242)
                # A broad solid service strip faces the neighbouring block.
                if face == 3 and j != 1:
                    continue
                wall.panel(s, z, width, 2.08, SHADE)
                if j == 1 and (z < 8) == (face == 0):
                    wall.panel(s+width*.31, z+.07, width*.33, 1.92, warm("63787b"), .067)
                if m.detail:
                    wall.box(s, z-.1, width+.26, .19, .11, BASE, .05)
                    for k in range(-2, 3):
                        wall.panel(s+k*width/6, z, .084, 2.09, BASE, .092)
        if m.detail:
            for n in range(1, 36):
                wall.panel(n*wall.length/36, 4.24, .038, 6.48, "c3c2ba", .02)
            wall.box(half, 10.94, wall.length, .19, .28, BASE)
        wall.panel(half, 10.77, wall.length, .15, RAIL, .063)
        if m.detail:
            for j in range(7):
                s = 2.1+(wall.length-4.2)*j/6
                wall.box(s, 0, .72, .79, 3.95, BASE, -1.35)
            # Slim terrace guard running in front of the recessed club.
            wall.box(half, 12.19, wall.length-.3, .12, .105, RAIL, -.16)
            for j in range(36):
                wall.panel(.19+(wall.length-.38)*j/35, 11.21, .073, 1, RAIL, -.16)
    for face, wall in enumerate(m.walls(shops)):
        h = wall.length/2
        if m.detail:
            for j in range(1, 19):
                wall.panel(j*wall.length/19, .05, .097, 3.89, RAIL, .085)
            wall.panel(h, 2.87, wall.length, .1, RAIL, .101)
            wall.panel(h, .04, wall.length, .31, BASE, .074)
        if face == 1:
            wall.box(h, 3.28, 11.6, 2.84, .29, GASKET, 1.31)
            for j in (-1, 1):
                wall.panel(h+j*1.29, .15, 2.43, 2.69, warm("8a928c"), .127)
                if m.detail:
                    wall.box(h+j*2.69, 0, .16, .22, 3.32, ALUMINUM, .11)
                    wall.box(h+j*.38, .65, .061, .08, 1.32, BASE, .21)
                m.light(*wall.xy(h+j*2.12, 1.28), 2.93, 4.45, "ffcc87", True)
        elif face != 3:
            wall.panel(h-9, .45, 4.3, 2.36, warm("8f8c7b"), .061)
            m.light(*wall.xy(h-9, 1.14), 2.96, 3.81, "ffcc89")
    m.box(0, y, 11.2, w-5.2, d-6.8, 2.9, SHADE, top=RAIL)
    m.box(0, y, 13.86, w-1.75, d-3, .42, BASE, top="9b9994")
    if m.detail:
        for wall in m.walls(rectangle(0, y, w-5.2, d-6.8)):
            for j in range(11):
                wall.box(j*wall.length/10, 11.21, .24, .26, 2.66, RAIL)


def checkerboard(m):
    # Each two-bay pair reverses the high and low red panel. The glass
    # behind it has no automatic lighting. Keep the same occupied rooms
    # at either distance, with unlit spandrels and silver glazing bars.
    sill, roof = 14.28, 65.18
    floor = (roof-sill)/16
    shape = rectangle(0, -.18, 43.55, 18.48)
    m.prism(shape, sill, roof, glass("6ca2a7"), cap=GASKET)
    for side, wall in enumerate(m.walls(shape)):
        n = 30 if side % 2 == 0 else 14
        step = wall.length/n
        for k in range(n):
            s = (k+.5)*step
            if m.detail:
                wall.panel(s, sill, step-.08, roof-sill,
                           glass(("7fa8aa", "80acb2", "6c9b9d", "6a9fa6")[k % 4]), .032)
                wall.panel(k*step, sill, .081, roof-sill, BASE, .131)
            for i in range(16):
                z = sill+i*floor
                upper = k % 2
                shift = (floor-1.09)*upper
                wall.panel(s, z+shift+.042, step-.073, 1.01,
                           "bf3645" if upper else "b53144", .075)
                if (17*(k//2+3)**2+11*i*i+7*i*(k//2)+side*27+13*i) % 103 < 10:
                    wall.panel(s, z+(.15 if upper else 1.15), step-.11, 1.86,
                               warm("79999b"), .098)
        if m.detail:
            for i in range(1, 16):
                wall.panel(wall.length/2, sill+i*floor-.034, wall.length, .068, RAIL, .15)


def roof(m):
    # The eastern cap is a single blade. The upper western rooms rise
    # above this line, with a separate, narrower service enclosure.
    m.box(0, -.18, 65.18, 41.7, 16.9, .83, SHADE)
    m.box(0, -.18, 66, 44.2, 18.98, .48, ALUMINUM, top="9c9e98")
    m.box(-7.75, .35, 66.45, 24.8, 14.95, 3.03, glass("314551"))
    m.box(-7.75, .35, 69.47, 25.75, 15.74, .35, ALUMINUM)
    m.box(-10.92, .45, 69.8, 11.44, 11.1, 6.2, "d0d1c9", top="a5a8a3")
    m.box(-10.92, .38, 75.89, 8.43, 7.6, 2.24, "bdc2bf", top=RAIL)
    if m.detail:
        for wall in m.walls(rectangle(-7.75, .35, 24.8, 14.95)):
            for j in range(14):
                wall.panel(j*wall.length/14, 66.5, .132, 3, BASE)
        for wall in m.walls(rectangle(-10.92, .45, 11.44, 11.1)):
            wall.panel(wall.length/2, 74.2, wall.length, .26, BASE, .062)
            for i in (-1, 1):
                wall.panel(wall.length/2+i*3.75, 70.53, 1.91, 1.88, RAIL)
                for j in range(5):
                    wall.panel(wall.length/2+i*3.75, 70.73+j*.34, 1.9, .101, BASE, .118)
        for wall in m.walls(rectangle(.4, -.18, 43, 17.9)):
            wall.box(wall.length/2, 67.1, wall.length, .09, .11, GASKET)
            for k in range(18):
                wall.panel(k*wall.length/18, 66.47, .071, .65, RAIL)
        # The service enclosure is set back from a narrow access walk.
        for x in (-14.57, -7.3):
            m.box(x, -.7, 77.97, 1.48, 4.35, .55, BASE)
            for y in (-1.62, .3):
                m.column(x, y, 78.45, .6, .24, RAIL, n=10, cap=GASKET)
        for i in range(2):
            m.box(-5.15, .24+i*.58, 72.04, 1.12, .18, 4.63, BASE)
    for y in (-2.19, 2.96):
        for x in (-14.5, -7.28):
            m.box(x, y, 78.13, .18, .18, 2.64, metal("596a72"))
        m.box(-10.9, y, 80.76, 7.54, .21, .24, GASKET)
        if m.detail:
            for j in range(3):
                x = -14.5+2.4*j
                m.beam((x, y, 78.24), (x+2.41, y, 80.79), .069, RAIL, n=4)
                m.beam((x, y, 80.79), (x+2.41, y, 78.24), .069, RAIL, n=4)
    for x in (-14.5, -7.28):
        m.box(x, .38, 80.76, .2, 5, .24, GASKET)


def build(m):
    commercial(m)
    checkerboard(m)
    roof(m)
