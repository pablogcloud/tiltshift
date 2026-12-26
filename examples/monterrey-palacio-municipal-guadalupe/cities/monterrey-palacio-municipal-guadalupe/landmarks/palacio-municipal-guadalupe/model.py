"""Antiguo Palacio Municipal de Guadalupe · Guadalupe, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, brass, glass, metal, rectangle, warm


PLACE = dict(
    name='Antiguo Palacio Municipal de Guadalupe',
    at=[-100.25998977, 25.67732942],
    angle=90.22,
    group='building',
    view=[0, -2.43, 4.39, 19.77, 62, -66],
    detail=123,
    replace=[[[-18, -18.75], [18, -18.75], [18, -4.83], [19.24, -4.83], [19.24, 14.93],
      [0.25, 14.93], [0.25, 17.94], [-20.18, 17.94], [-20.18, -4.83], [-18, -4.83]]],
    lot={'ground': [[-18.8, -19.09], [-5.59, -19.09], [-5.59, -22.25], [5.59, -22.25],
                [5.59, -19.09], [18.78, -19.09], [18.78, -5.33], [19.86, -5.33],
                [19.86, 15.58], [1.01, 15.58], [1.01, 18.63], [-20.83, 18.63],
                [-20.83, -5.33], [-18.8, -5.33]],
     'surface': 'plaza'},
)


STUCCO = "f9f4e7"
BODY = "ede9df"
RIM = "fff8ec"
BUFF = ashlar("d1c7b9")
ANTIQUE = ashlar("bf9f8e")
PINK = "c78f79"
DUSK = "997c71"
STONE = ashlar("888078")
TREAD = "817a72"
SEAM = "615953"
IRON = metal("44454a")
JOIN = metal("799596")
DOOR = "49322b"
VIEW = glass("375858")
SKY = glass("47676b")
PANE = glass("4c504f")
WARM = warm("b8915d")
ROOF = "cdc1ab"
FRONT = -16.47


def arc(w, c, z, r, rise, out, trim, radius=.12):
    m = w.model
    n = 16 if m.detail else 8
    def pt(i):
        t = pi*i/n
        return w.pt(c-r*cos(t), z+rise*sin(t), out)
    for i in range(n):
        m.beam(pt(i), pt(i+1), radius, trim, n=6)


def balcony(m, a, b):
    length = b-a
    x = (a+b)/2
    y = -18.51
    m.box(x, y, 1.28, length, .33, .18, BUFF, top=RIM)
    m.box(x, y, 2.03, length+.052, .38, .17, STUCCO, top=RIM)
    for u in (a+.14, x, b-.14):
        m.box(u, y, 1.39, .31, .35, .66, STUCCO)
    if m.detail:
        for i in range(22):
            u = a+.41+i*(length-.82)/21
            m.lathe(u, y, [(.083, 1.46), (.123, 1.54), (.068, 1.74), (.11, 1.86), (.071, 2.03)], BODY, n=5)
    else:
        for i in range(12):
            m.box(a+.48+i*(length-.96)/11, y, 1.46, .139, .17, .57, BODY)


def court(w, c, index):
    m = w.model
    # The pediment frames a pair of tall windows in each of the former court rooms.
    for sign in (-1, 1):
        u = c+sign*1.025
        w.box(c+sign*3.22, 1.29, .94, .31, 5.46, STUCCO, .135)
        for z in (1.43, 6.42):
            w.box(c+sign*3.22, z, 1.24, .61, .23, BUFF, .195)
        w.box(u, 1.57, 2.03, .34, 4.44, STUCCO, .084)
        w.panel(u, 1.71, 1.57, 4.06, DOOR, .276)
        w.panel(u, 1.83, 1.33, 3.8, WARM if (index<0 and sign==1) else PANE, .32)
        w.box(u, 1.49, 2.06, .53, .19, BUFF, .18)
        if m.detail:
            for r in (-.32, .32):
                w.panel(u+r, 1.84, .067, 3.79, DOOR, .359)
            for j in range(1, 7):
                w.panel(u, 1.84+.54*j, 1.35, .08 if j==4 else .051, DUSK, .364)
    for z, span, h, d, tint in ((5.99, 4.62, .26, .53, RIM), (6.6, 5.1, .25, .66, BUFF),
                                (6.85, 5.54, .19, .7, RIM)):
        w.box(c, z, span, d, h, tint, .21)
    for sign in (-1, 1):
        w.box(c+sign*2.19, 6.11, .28, .45, .65, BUFF, .43)
    n = 16 if m.detail else 7
    for i in range(n):
        def p(j, d, rim):
            t = pi*j/n
            return w.pt(c-2.6*cos(t), 6.95+(.19+.947*sin(t) if rim else 0), d)
        for d in (.438, -.22):
            m.quad(p(i, d, False), p(i+1, d, False), p(i+1, d, True), p(i, d, True), STUCCO)
        m.quad(p(i, .438, True), p(i+1, .438, True), p(i+1, -.22, True), p(i, -.22, True), BUFF)
    arc(w, c, 7.09, 2.67, 1.03, .48, "ae9983", .155)
    arc(w, c, 7.11, 2.67, 1.03, .545, RIM, .067)
    if m.detail:
        for j in range(12):
            def rim(i):
                return w.pt(c+.20*cos(pi*i/6), 7.49+.20*sin(pi*i/6), .48)
            m.tri(w.pt(c, 7.49, .5), rim(j), rim(j+1), BUFF)


def portico(m):
    wall = m.wall((-18, FRONT), (18, FRONT))
    for sign in (-1, 1):
        x = sign*14
        m.box(x, -13.97, 1.29, 8, 5, 5.91, BODY)
        court(wall, x+18, sign)
        balcony(m, x-3.96, x+3.96)
    # Recessed entry at the back of a five-metre-deep, enclosed porch.
    behind = m.wall((-10, -11.47), (10, -11.47))
    behind.arch(10, 1.29, 3.24, 4.52, BUFF, .112, n=12)
    behind.arch(10, 1.29, 2.89, 4.26, VIEW, .166, n=12)
    for i in (-2, -1, 1, 2):
        u = 10+i*3.91
        behind.box(u, 1.29, 2.58, .29, 3.99, BUFF, .087)
        behind.panel(u, 1.29, 2.17, 3.76, DOOR, .267)
    m.box(0, -13.96, 6.46, 20.2, 5.04, .67, STUCCO, top=ROOF)
    wall.box(18, 6.22, 20.12, .69, .48, ANTIQUE, .068)
    wall.box(18, 6.67, 20.18, .84, .23, STUCCO, .083)
    for z, depth, h, shade in ((6.94, .33, .23, BUFF), (7.17, .68, .21, RIM), (7.38, .42, .31, STUCCO),
                               (7.69, .56, .13, BUFF)):
        wall.box(18, z, 36.23, depth, h, shade, .09)
    for i in range(4):
        u = -6+4*i
        m.box(u, FRONT+.33, 1.28, .78, .78, .47, ANTIQUE, top=BUFF)
        m.column(u, FRONT+.33, 1.75, .302, 4.14, ANTIQUE, n=12 if m.detail else 7, upper=.252)
        for z, r, h, c in ((1.65, .396, .17, PINK), (5.78, .339, .11, DUSK), (5.89, .39, .21, PINK)):
            m.column(u, FRONT+.33, z, r, h, c, n=8)
        m.box(u, FRONT+.33, 6.1, .86, .86, .21, BUFF, top=STUCCO)
    # The modern glass screen is recessed behind the four stone columns.
    for k in range(10):
        u = 9-2*k
        shade = VIEW if k in (0, 1, 3, 6, 8) else SKY
        wall.panel(u+18, 1.36, 1.96, 4.78, shade, -1.12)
        if m.detail:
            wall.panel(u+18, 3.37, 1.94, .74, "86a6a4", -1.049)
        if abs(u)>1:
            wall.panel(u+18, 1.51, 1.52, 2.38, PANE if k!=7 else WARM, -1.05)
        else:
            wall.panel(u+18, 1.33, 1.95, 3.34, "203a3b", -1.058)
        if m.detail:
            wall.box(u+17, 1.32, .055, .093, 4.95, JOIN, -1.005)
            wall.panel(u+18, 4.67, 1.99, .064, JOIN, -.968)
            wall.panel(u+18, 3.01, 1.99, .057, "bcc8bb", -.959)
    arc(wall, 18, 7.76, 2.42, 1.24, -.05, BUFF, .192)
    m.box(0, FRONT+.06, 8.78, .157, .21, .35, SEAM)
    m.lathe(0, FRONT+.06, [(.268, 8.28), (.25, 8.39), (.18, 8.53), (.122, 8.82)], brass("a7804b"), 9)
    for u in (-13.9, -4, 4, 13.9):
        m.light(u, FRONT-.96, 4.34, 8.25, "ffd899")
    m.light(0, FRONT-.98, 7.82, 7.2, "ffdc9d")
    for sign in (-1, 1):
        m.box(17.87*sign, -10.54, 7.21, .26, 11.41, .47, STUCCO, top=BUFF)
        m.box(10.12*sign, -13.88, 7.09, .24, 4.81, .39, STUCCO, top=BUFF)
    if m.detail:
        for i in range(36):
            u = i*.55+8.33
            wall.box(u, 6.43, .123, .149, .253, BUFF, .457)
        for sign in (-1, 1):
            m.box(sign*7.69, -18.55, 1.27, 4.96, .13, .11, RIM)


def plinth(m):
    m.box(0, -11.75, 0, 36, 13.99, 1.29, BODY, top=BUFF)
    m.box(0, -18.57, 0, 36.18, .43, .22, STUCCO)
    m.box(0, -18.53, 1, 36.19, .48, .23, RIM)
    for i in range(9):
        depth = 3.38-.351*i
        m.box(0, -18.67-depth/2, 0, 9.88, depth, 1.29*(i+1)/9, STONE, top=TREAD)
    for sign in (-1, 1):
        x = 5.13*sign
        m.box(x, -20.307, 0, .38, 3.27, .28, STUCCO)
        for i in range(9):
            depth = 3.24-i*.359
            m.box(x, -18.68-depth/2, .28, .38, depth, .136*(i+1), STUCCO)
        m.beam((x, -21.91, .39), (x, -18.71, 1.59), .174, BUFF, n=4)


def annex(m):
    # The old jail was removed for this three-storey municipal addition.
    x0, x1 = -20.18, 19.24
    outline = [(x0, -4.83), (x1, -4.83), (x1, 14.93), (.25, 14.93), (.25, 17.94), (x0, 17.94)]
    m.prism(outline, 0, 12.8, BODY, cap=ROOF)
    m.box(0, -8.15, 1.29, 36, 6.64, 6.02, BODY, top=ROOF)
    for i, w in enumerate(m.walls(outline)):
        c = w.length/2
        w.box(c, 12.8, w.length, .31, .48, BODY, -.111, top=STUCCO)
        w.box(c, 13.19, w.length, .48, .14, BUFF)
        if i==0:
            for dx in (-13.88, 13.88):
                w.box(c+dx, 6.38, 4.1, 1.55, 7.52, STUCCO, -.69)
            for j in (-1, 0, 1):
                u = c+1.81*j
                w.box(u, 9.34, .94, .21, 2.65, BUFF, .051)
                w.panel(u, 9.47, .68, 2.43, RIM, .169)
            continue
        if i==3:
            continue
        for z in (.05, 4.1, 8.1):
            w.box(c, z, w.length, .23, .21, BUFF, -.006)
        for j in range(6):
            u = w.length*(j+.57)/6.14
            for k in range(3):
                z = .91+k*4.02
                if m.detail:
                    w.box(u, z, 1.91, .16, 2.55, STUCCO, .02)
                w.panel(u, z+.16, 1.54, 2.21, WARM if (i*5+k*23+j)%13==1 else PANE, .139)
                if m.detail:
                    w.panel(u, z+.16, .058, 2.21, JOIN, .18)
                    w.panel(u, z+1.79, 1.54, .082, JOIN, .176)
                    w.box(u, z+.04, 1.88, .38, .12, BUFF, .08)
        if i==1:
            w.box(6.81, 0, 2.39, .39, 3.71, BUFF, .086)
            w.panel(6.81, .14, 2.02, 3.37, VIEW, .31)
            m.light(*w.pt(6.81, 2.8, .98), 5.72, "fed196")
    for x in (-12.5, 11.59):
        m.box(x, 7.63, 12.8, 4.51, 4.68, 1.05, STUCCO, top=BUFF)
        if m.detail:
            for y in (5.31, 9.94):
                for i in range(4):
                    m.box(x, y, 12.98+.17*i, 3.15, .11, .083, STONE)


def build(m):
    plinth(m)
    portico(m)
    annex(m)
