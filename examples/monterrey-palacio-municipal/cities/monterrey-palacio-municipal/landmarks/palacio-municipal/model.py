"""Palacio Municipal de Monterrey · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import glass, metal, pavers, rectangle, warm, washed


PLACE = dict(
    name='Palacio Municipal de Monterrey',
    at=[-100.31081336, 25.66474128],
    angle=168,
    group='building',
    view=[2.47, -3.16, 8.0, 19.03, 64, -143],
    detail=142,
    replace=[[[-16.95, -30.88], [16.95, -30.88], [30.88, -16.95], [30.88, 16.95], [16.95, 30.88],
      [-16.95, 30.88], [-30.88, 16.95], [-30.88, -16.95]]],
    lot={'ground': [[-18.06, -31.9], [18.06, -31.9], [31.9, -18.06], [31.9, 18.06],
                [18.06, 31.9], [-18.06, 31.9], [-31.9, 18.06], [-31.9, -18.06]],
     'surface': 'plaza'},
)


PIER = "aaa18d"
PLINTH = "857968"
CAP = "cdc8ba"
GROOVE = "837a6b"
TRIM = metal("dbd9cd")
ALUMINIUM = "d8d9d4"
DEEP = "21252b"
SLATE = "424549"
CEILING = "978d7c"
VISION = glass("2b3b4b")
TINT = glass("344655")
LAMP = warm("ab8761")
COPPER = metal("ad6748")
BRONZE = metal("7d5138")
MARBLE = washed("e1ddd1")
ROOF = "c7c5bc"


def support(w, s):
    """Two deep blades stand free of the bottom storey on every side."""
    m = w.model
    w.box(s, 0, 3.88, 4.34, 25.79, PIER, -.36, CAP)
    if m.detail:
        w.box(s, 0, 3.98, 4.45, .44, PLINTH, -.36)
        w.box(s, 25.79, 3.99, 4.47, .18, CAP, -.36)
        for j in range(1, 9):
            w.panel(s, j*2.87, 3.88, .044, GROOVE, 1.83)
        w.panel(s, .46, .045, 25.32, GROOVE, 1.837)
        for side in (-1, 1):
            w.panel(s+side*1.83, .46, .085, 25.32, CAP, 1.84)
        w.box(s, 1.64, .91, .11, .17, BRONZE, 1.86)
    m.light(*w.pt(s, 2.05, 2.13), 10.65, "ffd9a9")


def screens(w, index):
    """A recessed plain lower floor, then three floors behind one sun screen."""
    m = w.model
    near = m.detail
    for s in (14.5, 44.5):
        support(w, s)
    w.panel(29.5, 5.3, 54.93, 4.49, VISION, -1.935)
    if near:
        for i in range(27):
            x = 2.95+2.04*i
            if (i+index*2) % 9 in (3, 4):
                w.panel(x, 6.29, 1.94, 2.21, LAMP, -1.892)
            w.box(x+1.02, 5.42, .094, .15, 4.32, DEEP, -1.91)
    for row in range(3):
        z = 10.65+row*3.79
        w.panel(29.5, z, 58.95, 2.59, VISION if row != 1 else TINT, .052)
        for i in range(29):
            if (7*i+5*row+index*3) % 19 < 3:
                w.panel(1.5+2*i, z+.08, 1.86, 2.36, LAMP, .1)
        if near:
            w.box(29.5, z-.21, 59.02, .22, .18, SLATE, .05)
    count = 59 if near else 29
    for i in range(count+1):
        x = .1+(58.8*i/count)
        if abs(x-14.5)<2.07 or abs(x-44.5)<2.07:
            continue
        w.box(x, 9.86, .122 if near else .219, .96, 11.88, ALUMINIUM, .43)
    w.box(29.5, 21.57, 59.04, .21, .26, TRIM, .02)


def open_hall(m):
    """Four internal piers frame the open approach and a glazed stair core."""
    floor = [(-16.8, -30.85), (16.8, -30.85), (30.85, -16.8), (30.85, 16.8),
             (16.8, 30.85), (-16.8, 30.85), (-30.85, 16.8), (-30.85, -16.8)]
    m.prism(floor, 0, .125, PLINTH, cap=pavers("d2c7b8"))
    for x in (-15, 15):
        for y in (-15, 15):
            m.box(x, y, 0, 3.02, 3.02, 5.52, PIER, bottom=False)
            if m.detail:
                m.box(x, y, 0, 3.08, 3.08, .41, PLINTH, bottom=False)
                m.box(x, y, 4.81, 3.61, 3.61, .35, CEILING)
    m.box(0, 1.8, 0, 20.3, 11.7, 5.21, TINT, bottom=False)
    if m.detail:
        for i, w in enumerate(m.walls(rectangle(0, 1.8, 20.3, 11.7))):
            count = 14 if i%2 == 0 else 8
            w.box(w.length/2, 3.46, w.length, .22, .35, TRIM, 0)
            for j in range(count+1):
                x = w.length*j/count
                w.box(x, 0, .11, .18, 4.97, TRIM)
                if j in (1, 3, count-2):
                    w.panel(x+.72, .29, 1.25, 2.94, LAMP, .046)
        for sign in (-1, 1):
            for i in range(18):
                m.box(sign*(8.3+.55*i), -11.8, 0, .57, 4.2,
                      (i+1)*.287, PIER, top=CAP, bottom=False)
            for y in (-13.95, -9.65):
                m.beam((sign*8.1, y, 1), (sign*18, y, 6.12), .105, TRIM, n=6)
                for i in range(6):
                    m.box(sign*(8.3+1.65*i), y, .26+.86*i, .122, .12, 1.04, TRIM)
    for x in (-15, 15):
        for y in (-20, 20):
            m.light(x, y, 4.33, 11.41, "ffda9e")
    m.box(0, 0, 5.16, 55.04, 55.04, .44, CEILING)
    m.box(0, 0, 5.56, 55, 55, 4.31, DEEP, bottom=False)
    m.box(0, 0, 9.76, 59, 59, 11.87, DEEP, top=ROOF)


def balcony(m):
    m.box(0, -29.56, 5.13, 18.45, 5.18, .38, SLATE)
    m.box(0, -31.91, 5.45, 18.46, .51, 3.02, MARBLE)
    m.box(0, -31.92, 8.47, 18.45, .47, 1.16, glass("9dabb3"))
    m.box(0, -31.95, 9.61, 18.64, .61, .16, TRIM)
    for x in (-8.96, 8.96):
        m.box(x, -29.56, 5.34, .47, 4.75, 3.12, MARBLE)
        m.box(x, -29.56, 8.46, .39, 4.75, 1.27, TRIM)
    if m.detail:
        for i in range(-8, 9):
            m.box(i*1.137, -32.17, 8.47, .1, .115, 1.15, TRIM)
        for i in range(-3, 4):
            m.box(i*2.29, -32.19, 5.57, .051, .08, 2.88, CAP)
        for x in (-7.94, 0, 7.94):
            m.light(x, -31.12, 4.65, 9.23, "ffe2b8")


def bell(m):
    """Unmarked round copper plaque beneath the bell. No seal or text."""
    n = 28 if m.detail else 12
    for i in range(n):
        def pt(index, r, y):
            angle = 2*pi*index/n
            return (r*cos(angle), y, 16.73+r*sin(angle))
        m.tri((0, -30.76, 16.73), pt(i, 2.38, -30.76),
              pt(i+1, 2.38, -30.76), COPPER)
        m.quad(pt(i, 2.38, -30.76), pt(i, 2.51, -30.68),
               pt(i+1, 2.51, -30.68), pt(i+1, 2.38, -30.76), BRONZE)
        m.quad(pt(i, 2.51, -30.68), pt(i, 2.51, -30.14),
               pt(i+1, 2.51, -30.14), pt(i+1, 2.51, -30.68), BRONZE)
    for sign in (-1, 1):
        m.beam((sign*.96, -29.35, 21.65), (sign*.56, -29.54, 23.54),
               .114, BRONZE, 6)
    m.box(0, -29.51, 23.45, 1.51, .4, .22, BRONZE)
    m.lathe(0, -29.58, [(.71, 22.02), (.72, 22.19), (.49, 22.46),
                        (.39, 23.13), (.22, 23.41)], COPPER, n=9)
    m.column(0, -29.58, 21.91, .13, .51, BRONZE, 6)
    m.column(-1.57, -27.98, 21.6, .114, 5.72, TRIM, 7, upper=.067)
    m.light(0, -31.17, 15.39, 8.85, "ffc392")


def roof(m):
    for w in m.walls(rectangle(0, 0, 58.52, 58.52)):
        w.box(w.length/2, 21.6, w.length+.3, .4, .64, CAP)
    m.box(0, 0, 21.63, 29.87, 29.87, .92, SLATE, bottom=False)
    m.box(0, 0, 22.55, 28.1, 28.1, .28, TRIM, bottom=False)
    skin = glass("849caa")
    rail = metal("bcc9c8")
    for w in m.walls(rectangle(0, 0, 27.5, 27.5)):
        a = w.pt(0, 22.83)
        b = w.pt(w.length, 22.83)
        m.tri(a, b, (0, 0, 24.48), skin)
        m.beam(a, (0, 0, 24.48), .155, rail, n=5)
        if m.detail:
            for i in range(1, 6):
                s = i*27.5/12
                z = 22.87+1.65*i/6
                m.beam(w.pt(s, z, -s), w.pt(27.5-s, z, -s), .079, rail, n=4)
                m.beam(w.pt(s, 22.87), w.pt(s, z, -s), .087, rail, n=4)
                m.beam(w.pt(27.5-s, 22.87), w.pt(27.5-s, z, -s), .087, rail, n=4)
            m.beam(w.pt(13.75, 22.87), (0, 0, 24.5), .114, rail, n=4)
    for x, y in ((7, -23), (-11, -24), (18, 7), (-21, 12)):
        m.box(x, y, 21.63, 4.67, 3.22, 1.14, PIER, top=CAP, bottom=False)
        if m.detail:
            for dx in (-1, 1):
                m.column(x+dx, y, 22.77, .77, .26, SLATE, 8)
                m.column(x+dx, y, 23.03, .56, .09, DEEP, 8)
    if m.detail:
        for x in (-21, 21):
            m.box(x, 0, 21.65, .71, 43, .3, CAP)
        for y in (-21, 21):
            m.box(0, y, 21.65, 42, .65, .3, CAP)


def build(m):
    open_hall(m)
    for i, w in enumerate(m.walls(rectangle(0, 0, 59, 59))):
        screens(w, i)
    balcony(m)
    bell(m)
    roof(m)
