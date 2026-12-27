"""Parroquia de San Juan Bautista de García · García, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, brass, glass, lit_stone, metal, rectangle, warm


PLACE = dict(
    name='Parroquia de San Juan Bautista de García',
    at=[-100.59455544, 25.81219414],
    angle=-22.9,
    group='building',
    view=[-0.28, -3.5, 5.25, 19.92, 62, 51],
    detail=123,
    replace=[[[-10.05, -20.32], [3.6, -20.32], [3.6, -18.36], [9.62, -18.36], [9.62, 13.38],
      [8.55, 13.38], [8.55, 21.27], [-8.78, 21.27], [-8.78, 13.38], [-10.05, 13.38]]],
    lot={'ground': [[-10.35, -20.7], [-4.32, -20.7], [-4.32, -21.25], [-2.83, -21.25],
                [-2.83, -23.8], [2.41, -23.8], [2.41, -21.25], [3.82, -21.25],
                [3.82, -18.54], [9.94, -18.54], [9.94, 13.48], [8.68, 13.48], [8.68, 21.52],
                [-8.9, 21.52], [-8.9, 13.48], [-10.35, 13.48]],
     'surface': 'plaza'},
)


WALL = "f8edca"
IVORY = "ffefbe"
STONE = ashlar("d1ae7b")
SAND = "e4bd78"
GOLD = "c68e4e"
TRIM = "95613a"
SOFFIT = "bca26f"
DARK = "493727"
IRON = metal("51483e")
WOOD = "633927"
PANE = glass("506063")
LEAD = metal("72685c")
FRONT = -20.32
BACK = 21.27


def cross(m, x, y, z, h, w):
    m.box(x, y, z, w, w, h, IRON)
    m.box(x, y, z+h*.65, h*.63, w+.03, w, IRON)
    if m.detail:
        for sign in (-1, 1):
            m.box(x+sign*h*.276, y, z+h*.569, w*.59, w*.64, h*.167, IRON)


def finial(m, x, y, z, r):
    m.box(x, y, z, r*2.33, r*2.33, r*1.4, SAND)
    if m.detail:
        m.lathe(x, y, [(r*u, z+r*v) for u, v in
                ((.69, 1.4), (.71, 1.7), (.98, 2.39), (.78, 3.03), (.46, 3.36), (.15, 3.97))], GOLD, 7)
    else:
        m.column(x, y, z+r*1.4, r, 2.57*r, GOLD, n=4, upper=r*.13)


def opening(w):
    m = w.model
    s = w.length/2
    a, b = s-1.08, s+1.08
    h, spring = 4.93, 13.19
    for u in (a/2, w.length-a/2):
        w.box(u, 9.94, a, .75, h, WALL, -.375)
    if m.detail:
        for u in (.44, w.length-.44):
            w.box(u, 10.29, .44, .22, 4.43, IVORY, out=.064)
            w.box(u, 10.07, .58, .35, .27, SAND, out=.107)
            w.box(u, 14.43, .61, .37, .22, SAND, out=.11)
        for u in (a, b):
            w.box(u, 9.97, .093, .66, 3.21, SOFFIT, -.37)
    n = 13 if m.detail else 6
    for i in range(n):
        def p(j, d=0, top=False):
            t = pi*j/n
            return w.pt(s+1.08*cos(t), 14.87 if top else spring+1.08*sin(t), d)
        m.quad(p(i+1), p(i), p(i, 0, True), p(i+1, 0, True), WALL)
        m.quad(p(i, -.75), p(i+1, -.75), p(i+1, -.75, True), p(i, -.75, True), SOFFIT)
        m.quad(p(i), p(i+1), p(i+1, -.75), p(i, -.75), TRIM)
    if m.detail:
        for level in (10.18, 10.94):
            w.box(s, level, 2.28, .08, .049, IRON, -.23)
        for i in range(-4, 5):
            w.box(s+i*.231, 10.19, .041, .065, .75, IRON, -.23)


def tower(m):
    x, y = -7.05, -17.32
    m.box(x, y, 0, 6, 6, 9.66, WALL)
    for z, size, h, c in ((9.56, 6.17, .16, GOLD), (9.72, 6.35, .22, SAND),
                          (14.69, 5.76, .21, GOLD), (14.9, 5.92, .24, SAND), (15.14, 6.13, .16, IVORY),
                          (19.53, 5.54, .14, SAND), (19.67, 5.74, .16, GOLD)):
        m.box(x, y, z, size, size, h, c)
    for i, w in enumerate(m.walls(rectangle(x, y, 5.54, 5.54))):
        opening(w)
        if i in (0, 1):
            u, v = w.xy(2.77, -1.05)
            w.box(2.77, 13.02, 2.31, .32, .21, DARK, -1.05)
            m.lathe(u, v, [(.7, 11.51), (.72, 11.63), (.53, 11.88), (.39, 12.72),
                           (.15, 13.01)], brass("956a41"), 11 if m.detail else 6)
            if m.detail:
                m.column(u, v, 11.33, .1, .72, DARK, 6)
        if i==0:
            m.light(*w.pt(2.77, 11.76, -.38), 7.8, "ffd793")
    m.box(x, y, 15.3, 5.29, 5.29, 4.25, WALL)
    for i, w in enumerate(m.walls(rectangle(x, y, 5.29, 5.29))):
        for u in (.28, w.length-.28):
            w.box(u, 15.31, .52, .21, 4.14, IVORY)
        if i<2 or m.detail:
            w.clock(w.length/2, 17.64, .78, .08, face=lit_stone("fbebd2"), ink=IRON)
        if m.detail:
            w.box(w.length/2, 15.56, w.length+.24, .28, .12, SAND)
    for a, b in rectangle(x, y, 5.13, 5.13):
        finial(m, a, b, 19.83, .232)
    m.box(x, y, 19.83, 3.33, 3.33, .58, IVORY)
    m.prism(rectangle(x, y, 3.59, 3.59), 20.41, 21.89, WALL, SAND, roof=rectangle(x, y, 1.06, 1.06))
    m.box(x, y, 21.89, .98, .98, 1.09, WALL)
    for w in m.walls(rectangle(x, y, .98, .98)):
        w.arch(.49, 22.07, .24, .63, DARK, .041, n=5)
    m.box(x, y, 22.98, 1.24, 1.24, .13, GOLD)
    cross(m, x, y, 23.11, 1.51, .07)


def moulding(w, s, bottom, top, r):
    m = w.model
    x, y = w.xy(s, .413)
    m.column(x, y, bottom, r, top-bottom, SAND, n=9 if m.detail else 5, upper=r*.84)
    for v in (bottom, top-.22):
        w.box(s, v, r*2.92, r*2.84, .22, SAND, out=.42, top=IVORY)
        if m.detail:
            m.column(x, y, v+.19, 1.27*r, .09, GOLD, n=9, upper=r*1.11)


def front(m):
    w = m.wall((-4.05, FRONT), (3.6, FRONT))
    c = w.length/2
    w.box(c, 1, 7.57, .26, 8.78, WALL, .028)
    for z, span, depth, h, shade in ((5.74, 7.65, .77, .24, GOLD), (5.98, 7.84, .83, .27, SAND),
                                       (6.25, 7.71, .68, .15, IVORY), (9.13, 7.77, .64, .28, SAND),
                                       (9.41, 7.86, .9, .21, GOLD), (9.62, 7.87, .89, .18, SAND)):
        w.box(c, z, span, depth, h, shade, .284)
    for sign in (-1, 1):
        for off in (1.87, 3.23):
            u = c+off*sign
            w.box(u, .05, .67, .81, 1.13, STONE, .4)
            moulding(w, u, 1.18, 5.74, .233)
            moulding(w, u, 6.41, 9.17, .187)
        w.arch(c+sign*2.54, 6.91, .84, 1.78, "dfc8a3", .22, 9)
    w.arch(c, 1.09, 3.16, 4.43, GOLD, .221, 17)
    w.arch(c, 1.09, 2.86, 4.27, DARK, .258, 17)
    if m.detail:
        for sign in (-1, 1):
            u = c+sign*.702
            w.panel(u, 1.13, 1.36, 2.72, WOOD, .284)
            for i in range(3):
                w.panel(u, 1.32+i*.826, 1.11, .61, "79412a", .316)
        for i in range(13):
            t = pi*i/12
            m.beam(w.pt(c, 3.89, .29), w.pt(c+1.395*cos(t), 3.89+1.395*sin(t), .29), .033, IRON, n=4)
    w.box(c, 5.16, .42, .36, .45, SAND, .29)
    w.box(c, 6.57, 2.2, .44, 2.2, SAND, .24)
    w.panel(c, 6.77, 1.73, 1.78, PANE, .48)
    w.box(c, 8.64, 2.42, .59, .16, GOLD, .32)
    if m.detail:
        for i in range(9):
            w.box(c+.181*(i-4), 6.77, .035, .04, 1.8, IRON, .513)
    # Opposed S-shaped rakes meet at the central niche.
    for sign in (-1, 1):
        profile = [(0, 12.57), (.51, 12.39), (.89, 11.98), (1.33, 11.79),
                   (1.94, 11.81), (2.35, 11.38), (2.74, 10.91), (3.23, 10.57), (3.77, 10.38)]
        for (a, h), (b, g) in zip(profile, profile[1:]):
            i, j = c+sign*a, c+sign*b
            for d in (.27, -.34):
                m.quad(w.pt(i, 9.8, d), w.pt(j, 9.8, d), w.pt(j, g, d), w.pt(i, h, d), WALL)
            m.quad(w.pt(i, h, -.34), w.pt(j, g, -.34), w.pt(j, g, .27), w.pt(i, h, .27), SAND)
            m.beam(w.pt(i, h, .3), w.pt(j, g, .3), .105, GOLD, n=5)
        for d, v in ((1.93, 11.81), (3.61, 10.45)):
            finial(m, *w.xy(c+sign*d, -.04), v, .196)
    w.arch(c, 10.44, 1.16, 1.44, SAND, .33, 9)
    w.arch(c, 10.58, .82, 1.11, SOFFIT, .35, 9)
    cross(m, *w.xy(c, .06), 12.55, 1.46, .083)
    for i in range(7):
        w.box(c, 0, 4.81, 3.32-.389*i, .151*(i+1), STONE, 1.66-.1945*i, top=IVORY)
    m.light(*w.pt(c, 4.41, 1.51), 9.53, "ffda91")
    m.light(*w.pt(c, 8.25, 1.12), 7.7, "ffdea1")


def build(m):
    m.box(-.225, .475, 0, 7.65, 41.59, 9.2, WALL, top="d1c19f")
    m.box(-7.05, -.47, 0, 6, 27.7, 7.28, WALL, top="c3b092")
    m.box(6.61, -2.49, 0, 6.02, 31.74, 7.28, WALL, top="c3b092")
    m.box(-6.415, 17.325, 0, 4.73, 7.89, 6.62, WALL, top="c9b99c")
    m.box(6.075, 17.325, 0, 4.95, 7.89, 6.62, WALL, top="c9b99c")
    for x, y, depth in ((-9.91, -.47, 27.7), (9.48, -2.49, 31.74), (-8.64, 17.325, 7.89), (8.41, 17.325, 7.89)):
        m.box(x, y, 0, .31, depth, .96, STONE)
        m.box(x, y, 7.28 if depth>9 else 6.62, .28, depth, .28, IVORY)
    for x in (-3.976, 3.526):
        m.box(x, .475, 9.2, .149, 41.59, .13, LEAD)
    for side, (a, b) in enumerate((((-10.05, 13.38), (-10.05, -14.32)), ((9.62, -18.36), (9.62, 13.38)))):
        w = m.wall(a, b)
        for j in range(5):
            u = w.length*(j+.52)/5
            w.arch(u, 3, 1.26, 3.04, SOFFIT, .059, 9)
            shade = warm("aa8047") if (side+j)%3==0 else PANE
            w.arch(u, 3.12, 1.05, 2.82, shade, .085, 9)
            if m.detail:
                w.panel(u, 3.11, .056, 2.76, IRON, .114)
                w.panel(u, 4.42, 1.06, .055, IRON, .117)
                w.box(u, 2.9, 1.46, .27, .19, SAND, .085)
        if side:
            w.box(w.length/2, 1, 2.39, .23, 3.61, SAND, .08)
            w.panel(w.length/2, 1, 1.83, 3.31, WOOD, .22)
    right = m.wall((3.6, -18.36), (9.62, -18.36))
    for c, r, d in ((SAND, .657, .06), (PANE, .516, .088)):
        for i in range(16):
            def p(j):
                return right.pt(3.01+r*cos(j*pi/8), 5.15+r*sin(j*pi/8), d)
            m.tri(right.pt(3.01, 5.15, d), p(i), p(i+1), c)
    for x in (-6.43, 6.24):
        m.box(x, BACK-.15, 6.62, 4.52, .3, .28, IVORY)
    rear = m.wall((3.6, BACK), (-4.05, BACK))
    rear.box(3.825, 8.92, 7.69, .28, .43, SAND)
    tower(m)
    front(m)
