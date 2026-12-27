"""Parroquia de Nuestra Señora de Guadalupe, San Pedro · San Pedro Garza García, Nuevo León."""
from art import brass, metal, rectangle, warm


PLACE = dict(
    name='Parroquia de Nuestra Señora de Guadalupe, San Pedro',
    at=[-100.402155469, 25.664430033],
    angle=157.2,
    group='building',
    view=[-0.85, -2.95, 6.41, 19.83, 61, 171],
    detail=54,
    replace=[[[-7.08, -19.65], [7.08, -19.65], [7.08, 6.94], [10.65, 6.94], [10.65, 19.01],
      [-10.65, 19.01], [-10.65, 6.94], [-7.08, 6.94]]],
    lot={'ground': [[-8.73, -23.7], [8.73, -23.7], [8.73, 5.9], [11.67, 5.9], [11.67, 19.94],
                [-11.67, 19.94], [-11.67, 5.9], [-8.73, 5.9]],
     'surface': 'plaza'},
)


# Plaza Juárez. The dark nave stands back from a much taller, empty white frame.
CREAM = 'ecebe5'
SOFFIT = 'b4aea2'
SHADE = '948a79'
CAP = 'dfdcd3'
PAVING = 'c3bfb5'
STONE = 'b4aca1'
BRICK = '674738'
FIRED = '805441'
GLAZE = '3c3836'
GLINT = warm('cf9857')
OAK = '935736'
YOKE = metal('35312f')
BELL = brass('92704a')
REVEAL = '392f2c'
STAIR = 1.39
PIER = 6.365
BEAM = 18.71
NAVE = 12.31
HIGH = 14.16


def steps(m):
    # Outer stair, then a landing continuing all the way to the timber doors.
    count = 10 if m.detail else 4
    start = -23.38
    for i in range(count):
        u = i/count
        y = start + 3.73*u
        top = STAIR*(i+1)/count
        m.box(0, (y-16.95)/2, 0, 16.91-2.58*u, -16.95-y, top, STONE, top=PAVING)
    if m.detail:
        for sign in (-1, 1):
            m.box(sign*6.88, -18.31, STAIR, .215, 2.57, .274, CREAM)
            m.box(sign*6.88, -18.31, STAIR+.274, .233, 2.61, .054, CAP)


def portal(m):
    # Three dark pairs of doors with sliding timber panels at either side.
    w = m.wall((-5.98, -16.956), (5.98, -16.956))
    center = w.length/2
    w.panel(center, STAIR, w.length, 2.89, REVEAL, .045)
    for i in (-1, 1):
        s = center+4.78*i
        w.box(s, STAIR, 2.34, .126, 2.76, OAK, .086)
        if m.detail:
            for k in range(7):
                w.panel(s+.29*(k-3), STAIR+.046, .234, 2.63,
                        '864c30' if k % 2 else 'a5633f', .159)
    for i in (-1, 0, 1):
        x = 2.35*i
        for j in (-1, 1):
            u = center+x+j*.575
            w.panel(u, STAIR+.027, 1.064, 2.54, '302b26', .071)
            if m.detail:
                w.panel(u, STAIR+1.89, .973, .625, GLINT if not i else GLAZE, .081)
                w.box(u, STAIR+.092, .98, .04, .835, '513e32', .089)
                w.box(u-.39*j, STAIR+.82, .048, .123, .539, BELL, .113)
        w.box(center+x, STAIR, .077, .139, 2.72, OAK, .134)
    for x in (-3.525, -1.175, 1.175, 3.525):
        w.box(center+x, STAIR, .139, .181, 2.756, OAK, .157)
    for x in (-3.14, 3.14):
        m.light(x, -17.41, 3.82, 4.72, 'ffd7a1')


def clinker(m):
    # The wall has a strong vertical division left of centre. Keep the deep
    # reveals behind the bell posts and cast a real shadow on the door heads.
    m.box(0, -17.07, 4.12, 12.08, 1.06, 8.47, BRICK)
    m.box(-4.34, -17.612, 4.16, 3.33, .052, 8.39, '49372e')
    m.box(1.688, -17.65, 4.16, 8.71, .15, 8.39, '684536')
    m.box(0, -17.11, 12.59, 12.12, 1.14, .096, '887061')
    m.box(0, -17.313, 4.054, 12.07, .75, .092, REVEAL)
    if not m.detail:
        return
    # Offset fired brick on the right portion. Individual faces avoid flat
    # graphic markings. Deliberately omit the lettering.
    w = m.wall((-2.61, -17.725), (6.0, -17.725))
    for j in range(22):
        for i in range(14):
            s = .211+i*.586+.284*(j % 2)
            index = (i*7+j*3+i*j) % 6
            tint = ('78503d', '724c38', '5a3d30', '79503a', '6c4433', '815946')[index]
            w.panel(s, 4.225+j*.376, .389, .247, tint, .019)
    for i in range(13):
        m.box(-5.881+i*.258, -17.65, 4.186, .051, .081, 8.293, GLAZE)


def bells(m):
    for i, r in enumerate((.283, .379, .407, .379, .283)):
        x, y = (i-2)*1.921, -18.32
        h = r*2.109
        z = 18.207
        m.box(x, y, z, .129, .162, BEAM-z+.021, YOKE)
        m.box(x, y, z-.066, 1.592*r, .168, .133, YOKE)
        if m.detail:
            m.lathe(x, y, [(r*.98, z-h), (r*1.052, z-h+.071), (r*.722, z-h*.708),
                           (r*.523, z-h*.266), (r*.463, z-.125), (r*.178, z-.036)],
                    BELL, n=9)
            m.column(x, y, z-h-.078, r*.127, .125, YOKE, n=5)
            m.column(x, y, z-h-.129, r*.193, .065, BELL, n=6)
        else:
            m.column(x, y, z-h, r, h, BELL, n=6, upper=r*.362)
    m.light(0, -18.69, 18.19, 5.19, 'ffce88')


def frame(m):
    for sign in (-1, 1):
        x = sign*PIER
        m.box(x, -17.97, STAIR, .654, 2.811, BEAM-STAIR, CREAM)
        if m.detail:
            m.box(x-.337*sign, -17.899, STAIR, .027, 2.601, BEAM-STAIR, 'd1cdbe')
    m.box(0, -17.97, BEAM, 13.384, 2.811, .827, CREAM)
    m.box(0, -19.217, 18.013, .231, 1.103, 7.537, CREAM)
    for sign in (-1, 1):
        m.box(sign*1.166, -19.217, 23.434, 2.118, 1.103, .274, CREAM)
    bells(m)


def crown(m, x, y, z, w, d):
    m.box(x, y, z, w, d, .224, CREAM, top='b7b5af')
    if m.detail:
        for wall in m.walls(rectangle(x, y, w-.12, d-.12)):
            wall.box(wall.length/2, z+.224, wall.length+.073, .099, .177, CAP)
        for i in range(1, int(d/3)):
            m.box(x, y-d/2+i*3.01, z+.224, w-.473, .043, .049, 'd0cbc1')


def hall(m):
    # The returns are lower than the rear altar. Use the set-back concrete
    # ribs, brick and deep clerestory as a restrained reading of the sides.
    m.box(0, -5.235, 0, 13.38, 23.43, NAVE, FIRED)
    m.box(0, 12.675, 0, 20.93, 12.41, 12.79, BRICK)
    m.box(0, 12.685, 12.79, 13.542, 12.3, HIGH-12.79, SOFFIT)
    for side, start, end in ((1, -16.95, 6.48), (-1, 6.48, -16.95)):
        w = m.wall((side*6.69, start), (side*6.69, end))
        w.box(w.length/2, .076, w.length, .16, 1.21, SOFFIT)
        w.box(w.length/2, NAVE-1.792, w.length, .195, 1.6, GLAZE)
        w.box(w.length/2, NAVE-2.026, w.length, .214, .246, CREAM)
        for j in range(7):
            t = .18+j*(w.length-.36)/6
            w.box(t, 0, .292, .479, NAVE, CREAM)
            if m.detail and j < 6:
                for n in range(4):
                    p = t+.613+n*.853
                    w.panel(p, NAVE-1.737, .772, 1.492, GLINT if (j+n) % 5 == 0 else '4a4d4c', .121)
        if m.detail:
            c = 13.67 if side == 1 else 9.76
            w.box(c, 0, 2.236, .237, 3.288, OAK, .089)
            w.panel(c, .053, .081, 3.208, REVEAL, .224)
            w.box(c, 3.288, 2.87, 1.41, .197, CREAM, .574)
            m.light(*w.pt(c, 3.008, .74), 3.743, 'ffd496')
    crown(m, 0, -5.226, NAVE, 14.125, 23.47)
    crown(m, 0, 12.74, HIGH, 14.19, 12.92)
    for sign in (-1, 1):
        crown(m, 8.797*sign, 12.75, 12.79, 4.15, 12.91)
        m.box(sign*8.786, 6.416, 0, 3.612, .143, 12.777, FIRED)
        for y in (6.66, 12.74, 18.665):
            m.box(sign*10.5, y, 0, .325, .334, 12.79, CREAM)
    back = m.wall((10.466, 18.881), (-10.466, 18.881))
    back.box(back.length/2, 0, back.length, .161, 1.457, SHADE)
    for i in range(7):
        back.box(.17+i*3.431, 0, .228, .39, 12.79 if i in (0, 6) else HIGH, SOFFIT)
    if m.detail:
        for x in (1.792, 19.16):
            back.box(x, 0, 1.85, .28, 3.224, REVEAL)
            back.box(x, 3.224, 2.49, .964, .169, CREAM, .456)


def build(m):
    steps(m)
    hall(m)
    portal(m)
    clinker(m)
    frame(m)
