"""Antigua Estación del Golfo · Monterrey, Nuevo León."""
from art import ashlar, brick, glass, rectangle, shingle, warm


PLACE = dict(
    name='Antigua Estación del Golfo',
    at=[-100.309715, 25.6850649],
    angle=173.3,
    group='building',
    view=[0.05, -1.12, 6.45, 19.67, 61.0, 160.0],
    detail=123,
    replace=[[[-26.1, -8.2], [-10.63, -8.2], [-10.63, -9.2], [0.94, -9.2], [0.94, -8.2],
      [25.05, -8.2], [25.05, 4.2], [0.94, 4.2], [0.94, 11.45], [-20.6, 11.45], [-20.6, 6.1],
      [-26.1, 6.1]]],
    lot={'ground': [[-29.7, -12.3], [28.6, -12.3], [28.6, 5.24], [2.12, 5.24], [2.12, 12.72],
                [-21.91, 12.72], [-21.91, 7.15], [-29.7, 7.15]],
     'surface': 'plaza'},
)


PLASTER = brick("f1eade")
STONE = ashlar("acaa9e")
STONE_EDGE = "c8c3b6"
WOOD = "5d392e"
TIMBER = "44302a"
ROOF = shingle("9b4b3a")
EAVES = "723929"
RIDGE = "ca7758"
SLATE = glass("3e5256")
X = -4.845


def hips(m, x, y, z, w, d, top, w2, d2):
    m.box(x, y, z-.27, w, d, .27, EAVES, top=False)
    m.prism(rectangle(x, y, w, d), z, top, ROOF, cap=RIDGE, roof=rectangle(x, y, w2, d2))
    if m.detail:
        for i in (-1, 1):
            for j in (-1, 1):
                m.beam((x+i*w/2, y+j*d/2, z), (x+i*w2/2, y+j*d2/2, top), .061,
                       RIDGE, 4)


def dormer(m, x, y, dx, dy, z, large=False):
    """The gablets face either the main platform or an end wall."""
    width, h = (2.7, 1.92) if large else (1.92, 1.17)
    depth = 2.5 if large else 2.28
    cx, cy = x-dx*depth*.5, y-dy*depth*.5
    w, d = (depth, width) if dx else (width, depth)
    m.box(cx, cy, z, w, d, h, WOOD, top=False)
    f = m.wall((x+dy*width/2, y-dx*width/2), (x-dy*width/2, y+dx*width/2))
    f.panel(width/2, z+.11, width-.52, h-.14, SLATE, .06)
    if m.detail:
        f.panel(width/2, z+.11, .13, h-.14, TIMBER, .13)
    w2, d2 = (.99, .2) if dx else (.2, .99)
    m.prism(rectangle(cx, cy, w+.65, d+.65), z+h, z+h+(.97 if large else .62),
            ROOF, cap=RIDGE, roof=rectangle(cx, cy, w2, d2), bottom=True)


def flue(m, x, y, z, top):
    m.box(x, y, z, .87, .96, top-z, PLASTER)
    m.box(x, y, top-.16, 1.11, 1.18, .18, STONE_EDGE, top="67504a")
    if m.detail:
        for dx in (-.38, 0, .38):
            for dy in (-.41, .41):
                m.box(x+dx, y+dy, top, .15, .19, .36, STONE_EDGE)
        m.box(x, y, top+.32, 1.08, 1.16, .12, STONE)


def window(w, s, z, width, h, lit, door=False):
    pane = warm("978060") if lit else SLATE
    if not w.model.detail:
        w.panel(s, z, width, h, WOOD if door else pane, .048)
        return
    w.panel(s, z, width+.2, h, TIMBER, .065)
    w.panel(s, z+.11, width-.13, h-.14, pane, .14)
    w.panel(s, z, .076, h, WOOD, .205)
    w.panel(s, z+h*.65, width, .097, WOOD, .207)
    w.box(s, z+h-.015, width+.47, .23, .23, WOOD, .13)
    if door:
        w.panel(s, z, width+.06, 1.54, WOOD, .18)
        w.panel(s, z+.2, width-.12, 1.09, TIMBER, .24)
    else:
        w.box(s, z-.07, width+.34, .21, .13, STONE_EDGE, .1)


def brackets(w, count):
    m = w.model
    if not m.detail:
        return
    for i in range(count):
        s = w.length*(i+1)/(count+1)
        m.beam(w.pt(s, 2.18, .15), w.pt(s, 3.73, 2.23), .126, TIMBER, 5)
        w.box(s, 3.71, .17, 2.36, .22, TIMBER, 1.25)
        w.box(s, 1.9, .24, .25, 2.21, TIMBER, .1)


def platform(m):
    # The projecting roof turns both outer corners without posts in the path.
    low = [(-28.72, 6.21), (-28.72, -11.18), (27.62, -11.18), (27.62, 4.41)]
    high = [(-26, 6.21), (-26, -8.11), (25, -8.11), (25, 4.41)]
    for a, b, c, d in zip(low, low[1:], high, high[1:]):
        m.quad((*a, 3.88), (*b, 3.88), (*d, 5.11), (*c, 5.11), ROOF)
        m.quad((*a, 3.7), (*b, 3.7), (*b, 3.88), (*a, 3.88), EAVES)
        if m.detail:
            m.quad((*a, 3.7), (*c, 4.88), (*d, 4.88), (*b, 3.7), TIMBER)
    m.box(-.55, -9.8, 0, 56.83, 3.77, .13, "b87d62", bottom=False)
    for x in (-23, -13.5, X, 4.55, 14.55, 24):
        m.light(x, -11.23, 3.58, 5.83, "ffc381", True)


def tower(m):
    walls = m.walls(rectangle(X, 1.125, 11.57, 20.65))
    m.box(X, 1.125, 0, 11.57, 20.65, 16.75, PLASTER, top=False, bottom=False)
    for i, w in enumerate(walls):
        c = w.length/2
        if i % 2 == 0:
            for j in range(4):
                s = c+(j-1.5)*2.15
                for level in range(3):
                    z, h = ((5.5, 3.03), (9.29, 3.07), (13.68, 1.34))[level]
                    window(w, s, z, 1.12, h, (i+j+level*3) % 7 == 2)
                    if m.detail:
                        for k in (-1, 1):
                            w.panel(s+k*.77, z-.4, .18, h+.77, STONE_EDGE, .076)
            if i == 0:
                w.arch(c, .13, 4.13, 4.65, TIMBER, .13, 9)
                w.arch(c, .13, 3.52, 4.38, WOOD, .20, 8)
                for k in (-1, 1):
                    w.panel(c+k*.84, .73, 1.27, 2.71, SLATE, .245)
            else:
                for k in (-1, 0, 1):
                    window(w, c+2.32*k, .19, 1.62, 3.17, k == 0, True)
        else:
            for j in range(6):
                s = c+(j-2.5)*3.03
                window(w, s, 13.62, 1.42, 1.28, (j+i) % 5 == 2)
                if i == 1 and j >= 4:
                    window(w, s, 9.44, 1.42, 2.7, False)
                    window(w, s, 5.41, 1.3, 2.75, j == 5)
                    window(w, s, .47, 1.32, 3.31, False, True)
        for level, tint in ((5.03, STONE), (8.85, STONE), (13.07, STONE), (15.41, WOOD)):
            w.box(c, level, w.length, .23, .24, tint, .08)
    hips(m, X, 1.125, 16.65, 13.31, 22.18, 22.83, .31, 11.86)
    for sign in (-1, 1):
        y = 1.125+sign*5.93
        m.column(X, y, 22.73, .114, .86, TIMBER, 6, .06)
        dormer(m, X, 1.125+sign*9.68, 0, sign, 18.48, True)
        for step in (-1, 1):
            x, y = X+5.63*sign, 1.125+10.19*step
            turret(m, x, y)
            dormer(m, X+sign*4.91, 1.125+step*4.36, sign, 0, 18.16, True)
        flue(m, X+3.47*sign, 1.125-1.41*sign, 18, 21.98)


def turret(m, x, y):
    n = 12 if m.detail else 6
    m.column(x, y, 0, .79, 16.81, STONE, n)
    m.column(x, y, 16.68, .76, .86, STONE, n, .93)
    m.column(x, y, 17.54, .93, 1.32, STONE_EDGE, n, .045)
    if m.detail:
        for z in (.25, 3.64, 4.98, 8.84, 13.06, 15.59, 16.85, 17.52):
            radius = .96 if z > 17 else .84
            m.column(x, y, z, radius, .13, STONE_EDGE, n)


def wing(m, west):
    x0, x1, end = (.94, 25.05, 4.2) if west else (-26.1, -10.63, 6.1)
    side = x1 if west else x0
    x, y = (x0+x1)*.5, (end-8.2)*.5
    width, depth = x1-x0, end+8.2
    m.box(x, y, 0, width, depth, 9.91, PLASTER, bottom=False, top=False)
    front, right, rear, left = m.walls(rectangle(x, y, width, depth))
    flank = right if west else left
    for w in (front, rear, flank):
        c = w.length/2
        w.box(c, 0, w.length, .29, .49, STONE, .06)
        w.box(c, 5.43, w.length, .24, .17, STONE_EDGE, .09)
        w.box(c, 9.48, w.length, .49, .32, EAVES, .11)
    for step in (-1, 1):
        edge = y+step*(depth*.5-.12)
        m.box(side, edge, 0, .41, .51, 9.7, STONE, bottom=False)
        if m.detail:
            for j in range(12):
                m.box(side, edge, .66+j*.78, .68, .79, .35, STONE_EDGE)
    for j in range(4):
        s = (j+.5)*flank.length/4
        window(flank, s, 5.67, 1.28, 2.93, j in ((1,) if west else (2,)))
        window(flank, s, 1.41, .97, 1.21, j == 0)
    brackets(flank, 3)
    n = 9 if west else 5
    for i in range(n):
        s = (i+.5)*width/n
        if west or i != 2:
            window(front, s, 5.67, 1.34, 2.93, (i+int(west)) % 5 == 2)
        door = i % 3 == 1
        window(front, s, .12 if door else 1.21, 1.58 if door else 1.26,
               3.26 if door else 1.95, i % 5 == 0, door)
        if west or i < 2:
            r = (i+.5)*width/n if west else width-s
            window(rear, r, 5.63, 1.31, 2.82, i % 5 == 1)
            window(rear, r, .23, 1.25, 3.14, False, True)
    brackets(front, 6 if west else 4)
    # Slopes terminate against the taller pavilion wall.
    wall = .94 if west else -10.63
    sign = 1 if west else -1
    ridge_end = side-sign*5.42
    edge = side+sign*.75
    eave_width = abs(edge-wall)
    m.box((edge+wall)/2, y, 9.73, eave_width, depth+1.53, .25, EAVES, top=False)
    upper = rectangle((ridge_end+wall)*.5, y, abs(ridge_end-wall), .21)
    m.prism(rectangle((edge+wall)*.5, y, eave_width, depth+1.53), 9.98, 13.76,
            ROOF, cap=RIDGE, roof=upper)
    for j in range(3 if west else 2):
        for k in (-1, 1):
            if not west and k == 1:
                continue
            xx = wall+sign*(4.34+j*(6.72 if west else 5.55))
            dormer(m, xx, y+k*(depth*.5-.64), 0, k, 10.59)
    dormer(m, side-sign*.55, y, sign, 0, 10.91)
    flue(m, side-sign*4.47, y-2.4, 10.4, 14.54)


def return_wing(m):
    """Deep eastern return and polygonal upper bay overlooking the platform."""
    x = -15.615
    m.box(x, 8.775, 0, 9.97, 5.35, 9.77, PLASTER, bottom=False, top=False)
    hips(m, x, 7.1, 9.92, 11.07, 9.86, 13.61, .34, 4.65)
    rear = m.wall((-10.63, 11.45), (-20.6, 11.45))
    end = m.wall((-20.6, 11.45), (-20.6, 6.1))
    for w, n in ((rear, 3), (end, 2)):
        for j in range(n):
            s = (j+.5)*w.length/n
            window(w, s, 5.61, 1.21, 2.91, False)
            window(w, s, 1.34, 1.21, 2, j == 0)
    dormer(m, x, 11.53, 0, 1, 10.72)
    bay = [(-20.83, -8.13), (-19.93, -9.21), (-16.9, -9.21), (-16, -8.13)]
    m.prism(bay, 4.96, 9.87, PLASTER, bottom=True)
    for i, w in enumerate(m.walls(bay)[:3]):
        for j in range(2 if i == 1 else 1):
            s = w.length*(j+.5)/(2 if i == 1 else 1)
            window(w, s, 5.64, .93, 3.01, False)
    m.prism([(-21.59, -7.71), (-20.17, -9.72), (-16.66, -9.72), (-15.24, -7.71)],
            9.81, 11.84, ROOF, roof=rectangle(-18.42, -5.36, .47, .42), bottom=True)


def build(m):
    wing(m, True)
    wing(m, False)
    return_wing(m)
    tower(m)
    platform(m)
