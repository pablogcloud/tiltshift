"""Palacio Municipal de General Escobedo · General Escobedo, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, brass, glass, metal, warm


PLACE = dict(
    name='Palacio Municipal de General Escobedo',
    at=[-100.32265683, 25.80791801],
    angle=172,
    group='building',
    view=[0.87, -3.0, 2.1, 19.55, 65.0, -151.0],
    detail=133,
    replace=[[[-21.53, -17.53], [21.23, -17.53], [21.23, 15.23], [5.51, 15.23], [5.51, 5.47],
      [-7.94, 5.47], [-7.94, 15.23], [-20.72, 15.23], [-20.72, 3.4], [-21.53, 3.4]]],
    lot={'ground': [[-22.72, -19.34], [-3.91, -19.34], [-3.91, -20.13], [3.92, -20.13],
                [3.92, -19.34], [21.81, -19.34], [21.81, 16.25], [-22.72, 16.25]],
     'surface': 'plaza'},
)


LIME = "f6f3e9"
CREAM = "fff8e8"
SHADE = "ddd6c6"
LEDGE = "443430"
DARK = "302625"
OAK = "664436"
RECESS = "3d2a23"
BARE = "cbbda4"
SILL = ashlar("afa394")
TREAD = "a89d90"
PLATFORM = "b9a992"
PANE = glass("394e56")
SKY = glass("4e6469")
LIT = warm("c89c60")
IRON = metal("363536")
CAST = brass("9b7641")
CENTER = -.15
FRONT = -17.53
WALL = -14.67
PITCH = 3.42
BASE = .58
ROOF = 9.35


def court(m):
    # The two wings have different widths and a common eave above the rear opening.
    outline = [(-21.53, WALL), (21.23, WALL), (21.23, 15.23), (5.51, 15.23),
               (5.51, 5.47), (-7.94, 5.47), (-7.94, 15.23), (-20.72, 15.23),
               (-20.72, 3.4), (-21.53, 3.4)]
    m.prism(outline, 0, ROOF, LIME, cap=BARE)
    for i, w in enumerate(m.walls(outline)):
        c = w.length/2
        w.box(c, ROOF, w.length, .34, .28, LEDGE, -.083, top=OAK)
        if m.detail:
            w.box(c, 9.59, w.length+.071, .42, .092, DARK, -.068, top=OAK)
        if i in (0, 8):
            continue
        w.box(c, 0, w.length, .22, BASE+.044, LEDGE, -.06, top=SILL)
        count = (0, 8, 4, 2, 3, 2, 3, 3, 0, 5)[i]
        for j in range(count):
            u = (j+.5)*w.length/count
            service = (i == 4 and j == 1) or (i == 1 and j == 5)
            for floor, z in enumerate((1.53, 5.28)):
                door = service and floor == 0
                tint = OAK if door else LIT if (i+3*j+2*floor)%9 == 0 else SKY
                s = .08 if door else z
                h = 3.52 if door else 2.23
                w.panel(u, s, 1.76, h, RECESS, .035)
                w.panel(u, s+.11, 1.43, h-.23, tint, .068)
                if m.detail:
                    w.panel(u, s+.11, .085, h-.23, OAK, .097)
                    w.panel(u, s+h-.58, 1.46, .089, LEDGE, .099)
                    if not door:
                        w.box(u, s-.085, 1.85, .23, .12, SHADE, .055)
            if service:
                w.box(u, 3.78, 2.31, .592, .172, LEDGE, .21)
                w.box(u, 0, 2.11, .537, .08, TREAD, .259)
    # Small ducts and access covers, set below the parapet from the square.
    for sign in (-1, 1):
        x = sign*13.63
        m.box(x, 7.61, ROOF, 3.81, 2.24, .36, SHADE, top=CREAM)
        if m.detail:
            for dx in (-.96, .96):
                m.column(x+dx, 7.61, 9.71, .693, .14, SILL, n=10, cap=IRON)
                for k in (-2, -1, 0, 1, 2):
                    m.box(x+dx+.196*k, 7.61, 9.846, .073, .98, .039, SILL)
            m.box(x, 2.8, ROOF, .56, 7.46, .27, SHADE)
            for y in (1, 3, 5):
                m.box(x, y, ROOF, .62, .14, .31, SILL)
        m.box(sign*8.7, -4, ROOF, 1.17, 2.06, .41, SILL, top=SHADE)


def span(m, x, front, back, spring, r, upper, tall=False):
    # Through openings. The upper and lower faces both continue into the reveals.
    n = (21 if tall else 12) if m.detail else (9 if tall else 6)

    def at(j, y, add=0):
        a = j*pi/n
        return (x-(r+add)*cos(a), y, spring+(r+add)*sin(a))

    for j in range(n):
        a, b = at(j, front), at(j+1, front)
        c, d = at(j+1, back), at(j, back)
        m.quad(a, b, (b[0], front, upper), (a[0], front, upper), LIME)
        m.quad(c, d, (d[0], back, upper), (c[0], back, upper), SHADE)
        m.quad(a, b, c, d, SHADE)
        if not tall:
            continue
        # Dark voussoirs around the balcony arch. The keystone stands proud.
        key = j == n//2
        depth = front-(.17 if key else .092)
        rise = .62 if key else .431
        a, b = at(j, depth), at(j+1, depth)
        c, d = at(j+1, depth, rise), at(j, depth, rise)
        m.quad(a, b, c, d, DARK if j%2 else LEDGE)
        m.quad(a, at(j, front), at(j+1, front), b, DARK)
        m.quad(d, c, at(j+1, front, rise), at(j, front, rise), OAK)
        if key:
            for k in (j, j+1):
                m.quad(at(k, depth), at(k, depth, rise), at(k, front, rise), at(k, front), DARK)


def office_windows(m, x, i, side):
    for floor, z in enumerate((1.36, 5.1)):
        h = 2.47 if floor else 2.56
        lit = (i, floor, side) in ((2, 1, 1), (1, 0, -1), (4, 0, 1), (0, 1, -1))
        tint = LIT if lit else (SKY if floor else PANE)
        m.box(x, WALL-.058, z, 2.12, .22, h, LEDGE)
        m.box(x, WALL-.178, z+.174, 1.64, .063, h-.362, tint)
        if m.detail:
            m.box(x, WALL-.231, z+.152, .105, .072, h-.329, OAK)
            m.box(x, WALL-.232, z+.725, 1.65, .074, .091, OAK)
            m.box(x, WALL-.131, z-.071, 2.24, .37, .117, DARK)


def arcade(m, side):
    # Five open bays either side of the entrance.
    z = 2.57
    r = 1.402
    c = CENTER+side*12.258
    m.box(c, -16.1, 4.397, 18.244, 2.86, .522, LIME, top=BARE)
    m.box(c, -17.55, 4.871, 18.264, .29, .252, LEDGE, top=OAK)
    m.box(CENTER+side*20.76, -15.95, BASE, 1.24, 2.56, 3.817, LIME)
    m.box(CENTER+side*20.94, WALL-.093, 4.919, .852, .42, 4.431, LIME)
    for i in range(5):
        x = CENTER+side*(4.93+i*PITCH)
        office_windows(m, x, i, side)
        span(m, x, FRONT, FRONT+.532, z, r, 4.397)
        if m.detail:
            m.box(x, FRONT-.07, 4.393, .196, .18, .165, IRON, top=OAK)
    for j in range(6):
        x = CENTER+side*(3.22+j*PITCH)
        width = PITCH-2*r
        m.box(x, FRONT+.266, BASE, width, .532, 4.397-BASE, LIME)
        m.box(x, FRONT+.266, BASE, .78, .738, .377, LEDGE)
        m.box(x, FRONT+.266, z-.149, .756, .721, .16, LEDGE)
        if m.detail:
            m.box(x, FRONT+.266, z-.201, .67, .621, .062, OAK)
    m.box(c, -16.162, 0, 18.237, 3.066, BASE, PLATFORM, top=CREAM)
    m.box(c, -18.366, 0, 18.18, 1.334, .639, SILL, top=BARE)
    m.box(c, -18.99, 0, 18.25, .273, .703, LEDGE, top=OAK)


def landing(m):
    m.box(CENTER, -16.134, 0, 6.298, 2.96, BASE, SILL, top=CREAM)
    n = 5 if m.detail else 3
    step = 2.28/n
    for i in range(n):
        m.box(CENTER, -19.89+step*(i+.5), 0, 5.685, step+.012, BASE*(i+1)/n, TREAD, top=PLATFORM)
    for side in (-1, 1):
        x = CENTER+side*3.093
        m.box(x, -18.696, 0, .498, 2.532, .739, LEDGE, top=OAK)
        m.box(x, -19.62, 0, .624, .612, 1.001, LEDGE, top=OAK)
        m.box(x, -19.62, .97, .697, .693, .111, DARK, top=OAK)


def balcony(m):
    x = CENTER
    front = -17.876
    m.box(x, -16.49, 4.456, 5.23, 3.674, .363, LEDGE, top=OAK)
    m.box(x, -16.492, 4.789, 5.452, 3.708, .157, DARK, top=OAK)
    m.box(x, -18.27, 5.989, 4.94, .107, .095, IRON)
    for side in (-1, 1):
        m.box(x+side*2.39, -17.93, 5.99, .09, .698, .091, IRON)
        m.box(x+side*2.05, -17.362, 4.029, .51, .923, .451, LEDGE)
        m.box(x+side*2.05, -17.19, 3.739, .367, .53, .315, DARK)
    count = 22 if m.detail else 10
    for i in range(count+1):
        m.box(x-2.395+4.79*i/count, -18.256, 4.936, .061, .06, 1.06, IRON)
    for s in (-1, 1):
        c = x+s*2.783
        m.box(c, -16.256, BASE, .679, 3.24, 10.158, LIME)
        m.box(c, -17.51, BASE, .773, .911, .426, DARK)
        m.box(c, -17.535, 6.764, .779, .872, .188, LEDGE)
        m.box(c, -17.549, 10.534, .864, .864, .276, LEDGE)
        m.box(c, -17.549, 10.81, .693, .694, .273, OAK)
        r = .458
        base = [(c-r, -17.549-r, 11.083), (c+r, -17.549-r, 11.083),
                (c+r, -17.549+r, 11.083), (c-r, -17.549+r, 11.083)]
        for a, b in zip(base, base[1:]+base[:1]):
            m.tri(a, b, (c, -17.549, 12.65), DARK)
    span(m, x, front, -17.167, 6.928, 2.447, 10.071, True)
    m.box(x, -14.913, ROOF, 5.119, .594, .724, SHADE)
    m.box(x, -16.272, 10.071, 4.953, 3.208, .539, LIME, top=BARE)
    m.box(x, -17.9, 10.443, 5.148, .346, .264, LEDGE, top=OAK)
    m.box(x, -17.911, 9.953, 4.925, .318, .179, LEDGE)
    for s in (-1, 1):
        m.box(x+s*2.433, -17.817, 6.802, .572, .627, .185, LEDGE)
    # Small suspended bell below the arch of the municipal balcony.
    m.box(x, -17.533, 8.985, .087, .095, .403, IRON)
    m.lathe(x, -17.533, [(.293, 8.474), (.243, 8.562), (.15, 8.857),
                          (.145, 8.937), (.061, 8.995)], CAST, n=9 if m.detail else 6)
    m.column(x, -17.533, 8.343, .059, .193, DARK, n=6)


def doors(m):
    x = CENTER
    y = WALL-.131
    m.box(x, y, BASE, 4.226, .443, 3.723, LEDGE)
    m.box(x, y-.246, BASE, 3.487, .123, 3.174, SHADE)
    m.box(x, y-.341, BASE, 2.651, .193, 2.802, RECESS)
    for sign in (-1, 1):
        m.box(x+sign*.611, y-.451, BASE+.038, 1.178, .088, 2.592, OAK)
        if m.detail:
            for z in (.78, 1.801, 2.465):
                m.box(x+sign*.611, y-.51, z, .89, .04, .52 if z>1 else .845, LEDGE)
            m.box(x+sign*.19, y-.555, 1.427, .059, .084, .469, CAST)
    m.box(x, y-.391, 3.414, 2.719, .042, .177, LIT)
    # Tall divided lights and radiating fan over the double balcony doors.
    z = 7.016
    m.box(x, y, 4.946, 2.592, .302, z-4.946, RECESS)
    m.box(x, y-.166, 4.995, 2.152, .052, z-4.995, PANE)
    n = 15 if m.detail else 7
    for i in range(n):
        def point(j, r):
            a = j*pi/n
            return x-r*cos(a), y-.205, z+r*sin(a)
        m.tri((x, y-.205, z), point(i, 1.081), point(i+1, 1.081), SKY)
        m.quad(point(i, 1.081), point(i, 1.297), point(i+1, 1.297), point(i+1, 1.081), RECESS)
    if m.detail:
        for i in range(1, 6):
            a = i*pi/6
            m.beam((x, y-.228, z), (x-1.087*cos(a), y-.228, z+1.087*sin(a)), .045, OAK, n=5)
        for j in range(-2, 3):
            m.box(x+.392*j, y-.239, 4.976, .074, .069, z-4.976, OAK)
        for j in range(1, 5):
            m.box(x, y-.259, 4.921+.51*j, 2.179, .059, .085, OAK)
    m.light(x, -17.284, 3.892, 6.4, "ffd59c")
    m.light(x, -17.001, 7.46, 6.1, "ffc77b")
    for side in (-1, 1):
        m.light(x+side*10.321, -16.824, 3.921, 5.484, "ffdcad")


def build(m):
    court(m)
    arcade(m, -1)
    arcade(m, 1)
    landing(m)
    balcony(m)
    doors(m)
