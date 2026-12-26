"""Antiguo Banco Mercantil de Monterrey · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, glass, metal, warm, washed


PLACE = dict(
    name='Antiguo Banco Mercantil de Monterrey',
    at=[-100.31101188, 25.66732767],
    angle=-10.4,
    group='building',
    view=[0.93, -2.13, 6.9, 19.83, 61, -37],
    detail=123,
    replace=[[[-11.39, -19.93], [4.64, -19.93], [7.28, -19.34], [9.54, -17.96], [11.08, -15.62],
      [11.72, -12.99], [11.72, 20.58], [-8.19, 20.58], [-8.19, 11.23], [-11.39, 11.23]]],
    lot={'ground': [[-12.31, -20.98], [4.69, -20.98], [7.75, -20.68], [9.43, -19.91],
                [10.98, -18.57], [12.44, -16.25], [13.49, -13.55], [13.49, 21.59],
                [-9.36, 21.59], [-9.36, 12.18], [-12.31, 12.18]],
     'surface': 'plaza'},
)


STONE = "d7c6b2"
FACED = ashlar("d9c8b4")
CUT = "e8d9c7"
EDGE = "f4ead7"
SHADOW = "ac957c"
PLINTH = ashlar("b9a894")
SLATE = "555352"
MORTAR = "baa993"
WOOD = "9a5b30"
GRID = metal("3d3834")
BRASS = metal("9b7548")
IRON = "272828"
DARK = glass("343539")
GLASS = glass("4b575c")
LIT = warm("bf9364")
WASH = washed("e1d1ba")
SLAB = "afa499"
CAP = "ada599"
CX, CY, R = 4.94, -13.15, 6.78


def corner(t, out=0):
    a = t*pi/2
    return CX+(R+out)*sin(a), CY-(R+out)*cos(a)


def edge(m, a, b, out=0):
    return m.wall(corner(a, out), corner(b, out))


def plan(count, out=0):
    return ([(-11.39-out, -19.93-out)] +
            [corner(i/count, out) for i in range(count+1)] +
            [(11.72+out, 20.58+out), (-8.19-out, 20.58+out),
             (-8.19-out, 11.23+out), (-11.39-out, 11.23+out)])


def opening(w, s, z, width, height, tint, arch=False, offset=0, secure=False):
    """Stone reveals, timber sash and narrow transom. Only the ground is barred."""
    near = w.model.detail
    outer = width+.21
    for f, t, a, b in ((.045, SHADOW, outer, height+.13),
                        (.084, WOOD if not secure else IRON, width, height),
                        (.12, tint, width-.16, height-.09)):
        if not near and f<.1:
            continue
        if arch:
            w.arch(s, z, a, b, t, offset+f, 7 if near else 4)
        else:
            w.panel(s, z, a, b, t, offset+f)
    if near:
        w.box(s, z-.16, width+.36, .28, .17, CUT, offset+.115)
        w.panel(s, z+height*.68, width-.08, .077,
                GRID if secure else WOOD, offset+.137)
        if secure:
            for i in range(-3, 4):
                w.panel(s+i*width*.114, z, .034, height*.85, GRID, offset+.155)
        elif width>1.38:
            w.panel(s, z, .055, height-.13, WOOD, offset+.154)


def pier(w, s, colossal=False):
    m = w.model
    if colossal:
        x, y = w.xy(s, .03)
        m.column(x, y, 1.13, .36, 8.16, STONE, 10 if m.detail else 6, upper=.29)
        w.box(s, 0, .9, .63, 1.15, PLINTH, .17)
        w.box(s, 9.27, .8, .59, .43, CUT, .18)
    else:
        w.box(s, .12, .57, .34, 9.32, STONE, .07)
    if m.detail:
        for z, width, height in ((1.12, .95, .14), (1.26, .8, .16),
                                 (9.11, .67, .17), (9.54, .95, .22)):
            w.box(s, z, width, .58, height, EDGE, .22)
        for dx in (-.25, .25):
            m.column(*w.xy(s+dx, .41), 9.34, .18, .25, CUT, 6, upper=.22)
        w.box(s, 10.28, .62, .37, 3.56, CUT, .115)
        w.box(s, 13.16, .83, .41, .52, STONE, .15)
        w.box(s, 13.62, .77, .48, .2, EDGE, .19)
        for sign in (-1, 1):
            m.beam(w.pt(s+sign*.34, 13.47, .34),
                   w.pt(s+sign*.12, 13.17, .36), .095, EDGE)
        m.ellipsoid(*w.xy(s, .361), 13.37, .14, .14, .16, CUT, 6, 4)
        for z in (6.16, 7.07, 7.98, 8.89):
            w.panel(s, z, .48, .035, MORTAR, .386 if colossal else .26)


def urn(w, s):
    m = w.model
    w.box(s, 14.74, .77, .61, 1.27, STONE, .09)
    if m.detail:
        w.box(s, 15.94, .96, .72, .18, EDGE, .11)
        x, y = w.xy(s, .07)
        for z, r, h, r2 in ((16.11, .23, .13, .185), (16.24, .18, .31, .29),
                            (16.55, .31, .22, .14), (16.77, .14, .12, .065)):
            m.column(x, y, z, r, h, CUT, 7, upper=r2)
    else:
        w.box(s, 16.01, .37, .43, .62, CUT, .07)


def crest(w, s, main=False, out=.16):
    """Stepped stone cartouches. Finish the east and south tablets without statuary."""
    m = w.model
    w.box(s, 14.86, 3.94, .71, 1.23, STONE, out)
    for z, width, height, tint in ((16, 4.19, .18, EDGE), (16.18, 3.57, .21, CUT),
                                   (16.38, 2.84, .29, STONE), (16.66, 1.85, .31, CUT),
                                   (16.95, 1.35, .22, EDGE), (17.16, .85, .39, STONE)):
        w.box(s, z, width, .75, height, tint, out)
    if m.detail:
        w.panel(s, 15.08, 3.39, .71, CUT, out+.38)
        for sign in (-1, 1):
            m.beam(w.pt(s+sign*.57, 16.65, out+.38),
                   w.pt(s+sign*1.68, 16.32, out+.38), .22, EDGE, 6)
            m.ellipsoid(*w.xy(s+sign*.77, out+.38),
                        16.53, .31, .31, .31, STONE, 7, 4)
    if main:
        m.column(*w.xy(s, out), 17.55, .091, 3.19, BRASS, 7, upper=.048)
    else:
        x, y = w.xy(s, out)
        m.column(x, y, 17.55, .24, .47, BRASS, 6, upper=.35)
        m.column(x, y, 18.02, .36, .31, GRID, 6, upper=.073)
    m.light(*w.pt(s, 15.63, out+.79), 5.14, "ffd2a2")


def rail(w, z, out):
    """Use small, solid spindles at screen scale. At distance keep the handrail."""
    mid = w.length/2
    w.box(mid, z, w.length+.04, .32, .15, CUT, out)
    w.box(mid, z+.84, w.length+.035, .33, .13, EDGE, out)
    if w.model.detail:
        count = max(1, round(w.length/.413))
        for i in range(count):
            x = (i+.5)*w.length/count
            w.box(x, z+.13, .135, .18, .72, CUT, out)
            w.box(x, z+.24, .205, .218, .21, STONE, out)


def gate(w, s, width, depth=0):
    m = w.model
    w.panel(s, 0, width, 4.91, IRON, depth+.21)
    if m.detail:
        w.panel(s, .13, width-.28, 2.84, DARK, depth+.245)
        w.panel(s, 2.99, width-.16, .12, BRASS, depth+.27)
        for i in range(-4, 5):
            x = s+i*(width-.31)/9
            w.panel(x, .12, .048, 4.61, GRID, depth+.267)
        w.box(s, 0, width, .85, .145, PLINTH, depth+.31)
        for i in (-1, 1):
            m.beam(w.pt(s+i*(width/2-.24), 4.55, depth+.29),
                   w.pt(s, 3.51, depth+.29), .052, GRID, 5)


def rotunda(m):
    for j in range(3):
        w = edge(m, j/3, (j+1)/3, .14)
        gate(w, w.length/2, w.length)
        v = edge(m, j/3, (j+1)/3, .738)
        rail(v, 10.22, .05)
        if m.detail:
            for x in (.38, v.length-.38):
                v.box(x, 9.37, .24, .8, .45, CUT, -.35)
                v.box(x, 9.67, .33, 1.04, .27, EDGE, -.31)
    for j in range(6):
        w = edge(m, j/6, (j+1)/6, .032)
        s = w.length/2
        opening(w, s, 5.98, 1.34, 3.23, GLASS if j != 3 else LIT, arch=True)
        opening(w, s, 10.59, 1.4, 2.93, GLASS if j != 1 else LIT)
        rail(w, 14.83, .12)
    for j in (1, 2):
        t = j/3
        w = edge(m, t-.03, t+.03, .06)
        s = w.length/2
        w.box(s, 0, .93, .74, 1.35, PLINTH, .07)
        w.box(s, 1.26, .71, .63, 3.64, CUT, .08)
        w.box(s, 1.35, .97, .84, .18, EDGE, .09)
        w.box(s, 4.53, .94, .77, .28, EDGE, .11)
        w.box(s, 5.79, .48, .32, 3.56, STONE, .12)
        w.box(s, 10.22, .49, .39, 3.29, CUT, .1)
        if m.detail:
            w.box(s, 2.81, .17, .61, .13, GRID, .51)
            m.column(*w.xy(s, .64), 2.76, .22, .64, GRID, 6, upper=.265)
            m.column(*w.xy(s, .64), 3.4, .31, .28, GRID, 6, upper=.04)
        m.light(*w.pt(s, 3.07, .95), 6.91, "ffd196", bulb=True)
    for z, h, r, tint in ((4.69, .22, .33, EDGE), (4.91, .7, .19, CUT),
                           (5.61, .25, .38, EDGE), (9.84, .36, .934, CUT)):
        n = 12 if m.detail else 6
        p = [corner(i/n, r) for i in range(n+1)]
        p += [corner(i/n, -.23) for i in reversed(range(n+1))]
        m.prism(p, z, z+h, tint, bottom=True)
    w = edge(m, .4, .6, .1)
    crest(w, w.length/2, main=True, out=.05)


def morelos(w):
    n = w.model.detail
    pier(w, .44)
    pier(w, 4.01)
    pier(w, w.length-.23, True)
    opening(w, 2.16, .17, 1.78, 4.31, DARK, True, secure=True)
    opening(w, 2.16, 5.91, 1.85, 3.22, GLASS, True)
    opening(w, 2.16, 10.69, 1.75, 2.81, LIT)
    for i in range(4):
        x = 5.75+i*2.73
        opening(w, x, 1.43, 1.72, 3.32, DARK, secure=True)
        opening(w, x, 5.91, 1.74, 3.14, LIT if i == 2 else GLASS, True)
        opening(w, x, 10.69, 1.73, 2.83, GLASS)
    w.box(2.16, 9.79, 4.34, 1.07, .44, CUT, .39)
    if n:
        for x in (.61, 1.23, 3.07, 3.69):
            w.box(x, 9.15, .23, .86, .71, SHADOW, .27)
    rail(w.model.wall(w.xy(.28, .75), w.xy(4.04, .75)), 10.23, 0)
    rail(w, 14.83, .09)
    for x in (.44, 3.94, 12.61, w.length-.19):
        urn(w, x)
    crest(w, 8.67)


def zaragoza(w):
    """Northern offices have groups of three, without the giant order."""
    m = w.model
    joins = [.21, 5.43, 10.65, 15.87, 19.48, 24.15, 28.82, w.length-.22]
    for i, (a, b) in enumerate(zip(joins, joins[1:])):
        if i == 3:
            x = (a+b)/2
            gate(w, x, 2.57)
            opening(w, x, 5.95, 1.78, 3.24, GLASS, True)
            opening(w, x, 10.6, 1.78, 2.89, GLASS)
            m.light(*w.pt(x, 3.85, .79), 6.39, "ffc77e")
            continue
        rental = i>=4
        slots = 3 if rental else 2
        step = (b-a-.57)/slots
        for j in range(slots):
            x = a+.285+(j+.5)*step
            width = step*.74
            opening(w, x, 1.28, width, 3.44, DARK, rental, secure=True)
            opening(w, x, 5.89, width, 3.19, LIT if (i+2*j)%6 == 4 else GLASS, True)
            opening(w, x, 10.69, width+.03, 2.74,
                    LIT if (i*5+j)%7 == 1 else GLASS)
    rail(w, 14.83, .09)
    for i, s in enumerate(joins):
        pier(w, s, i<4)
        if i!=2:
            urn(w, s)
    crest(w, 8.27)


def rear(m):
    m.box(-6.66, -.85, 14.26, 7.58, 21.12, 2.94, SLAB, top=CAP, bottom=False)
    m.box(1.44, 16.41, 14.26, 7.58, 5.81, 4.88, SLAB, top=CAP, bottom=False)
    for x, y, z, dx, dy in ((-6.66, -.85, 17.2, 7.58, 21.12),
                            (1.44, 16.41, 19.14, 7.58, 5.81)):
        m.box(x, y, z, dx+.23, dy+.3, .28, CUT, bottom=False)
        if m.detail:
            for w in m.walls([(-dx/2+x, y-dy/2), (dx/2+x, y-dy/2),
                              (dx/2+x, y+dy/2), (-dx/2+x, y+dy/2)]):
                n = int(w.length/2.6)
                if n<2:
                    continue
                w.row(n, z-1.39, 1.07, 1.29, SLATE)
                for row in range(4):
                    w.row(n, z-1.29+row*.24, 1.31, .067, CAP, out=.07)
    if m.detail:
        for w in (m.wall((11.72, 20.58), (-8.19, 20.58)),
                  m.wall((-11.39, 11.23), (-11.39, -19.93))):
            for z in (6.17, 10.69):
                w.row(round(w.length/3.9), z, 2.31, 1.29, GLASS, .85)
        for x, y, z, dx, dy in ((-6.66, -.85, 17.48, 7.54, 21.08),
                                (1.44, 16.41, 19.42, 7.54, 5.8)):
            m.box(x, y, z, dx-.33, dy-.32, .08, CAP, bottom=False)
            for side in (-1, 1):
                m.box(x+side*(dx/2-.11), y, z, .22, dy, .185, STONE, bottom=False)
                m.box(x, y+side*(dy/2-.1), z, dx-.44, .22, .185, STONE, bottom=False)
            for j in range(1, int(dy/2.7)):
                m.box(x, y-dy/2+2.7*j, z+.08, dx-.5, .107, .07, CUT, bottom=False)
        for y in (-11.1, 9.41):
            m.box(1.84, y, 14.84, 10.12, .28, .17, CAP, bottom=False)
        m.box(6.82, -.85, 14.84, .29, 20.33, .17, CAP, bottom=False)
        for s in (-1, 1):
            m.box(-6.66+s*2.81, -.83, 17.56, .24, 20.41, .144, STONE, bottom=False)
        for w in [m.wall((11.72, 20.58), (-8.19, 20.58)),
                  m.wall((-8.19, 20.58), (-8.19, 11.23)),
                  m.wall((-8.19, 11.23), (-11.39, 11.23)),
                  m.wall((-11.39, 11.23), (-11.39, -19.93))]:
            w.box(w.length/2, 14.84, w.length+.14, .42, .55, STONE)
            w.box(w.length/2, 15.39, w.length+.18, .55, .18, EDGE)


def build(m):
    n = 12 if m.detail else 6
    m.prism(plan(n), 0, 14.41, FACED, cap=SLAB)
    for z, height, out, tint in ((5.47, .23, .17, CUT), (9.79, .36, .31, WASH),
                                 (13.74, .36, .28, STONE), (14.35, .49, .54, CUT)):
        m.prism(plan(n, out), z, z+height, tint, cap=SLAB if z>14 else EDGE)
    if m.detail:
        for z, d, h, tint in ((.81, .095, .29, PLINTH), (1.18, .075, .13, CUT),
                              (5.25, .18, .15, SHADOW), (9.98, .37, .14, CUT),
                              (13.62, .15, .16, SHADOW), (14.16, .3, .23, EDGE)):
            m.prism(plan(n, d), z, z+h, tint)
        for w in (m.wall((-11.39, -19.93), corner(0)), m.wall(corner(1), (11.72, 20.58))):
            count = round(w.length/.55)
            for j in range(count):
                w.box((j+.5)*w.length/count, 14.05, .22, .41, .22, CUT, .27)
    morelos(m.wall((-11.39, -19.93), corner(0)))
    zaragoza(m.wall(corner(1), (11.72, 20.58)))
    rotunda(m)
    rear(m)
