"""Antigua Estación Cadereyta · Cadereyta Jiménez, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, brick, glass, metal, rectangle, warm


PLACE = dict(
    name='Antigua Estación Cadereyta',
    at=[-99.98920052, 25.60732045],
    angle=-16.8,
    group='building',
    view=[-1.42, -0.55, 2.81, 20.35, 69.0, 60.0],
    detail=118,
    replace=[[[-16.31, -3.96], [-8.76, -3.96], [-8.76, -4.02], [12.92, -4.02], [12.92, 3.91],
      [4.32, 3.91], [4.32, 4.7], [0.73, 4.7], [0.73, 3.91], [-8.76, 3.91], [-8.76, 3.94],
      [-16.31, 3.94]]],
    clear=[[(-17.04, -6.59), (17.02, -6.59), (17.02, 6.6), (-17.04, 6.6)]],
)


LIME = "e4dbc7"
FILL = "cebea2"
STONE = ("98775b", "ab9070", "997e65", "b09876", "866851", "b39670")
MORTAR = ashlar("b09877")
DARK = "66513d"
CUT = "bda689"
PLINTH = ashlar("afa18c")
PAVEMENT = "ccc1a8"
WOOD = "64533f"
PINE = "8e795e"
FRAME = "4c5746"
CAVITY = "302a25"
PANE = glass("3e4340")
IRON = metal("504d44")
SIGNAL = warm("c7a271")
METAL = ("994f37", "97503b", "98523c", "a75e42", "9c553c", "ad6b4b", "8a4936")
FASCIA = "594232"
RUST = "924b35"
CREST = "b47451"
W, E, T = -8.67, 13.12, 3.89
XARCH = -15.49


def course(w, s, z, width, height, count, depth=.13):
    """Dressed jambs with alternating long and short blocks."""
    if not w.model.detail:
        w.box(s, z, width, depth, height, STONE[2], depth*.38)
        return
    unit = height/count
    for j in range(count):
        length = width*(1.09 if j%2 else .89)
        w.box(s, z+j*unit, length, depth, unit-.013,
              STONE[(int(2*s)+j*5)%6], depth*.37)


def bay(w, s, kind):
    m = w.model
    wide = kind == "express"
    window = kind == "sash"
    width = 2.06 if wide else 1.19 if not window else .91
    z = 1.32 if window else .26
    h = 3.42-z
    w.panel(s, z, width+.09, h+.04, CAVITY, .059)
    course(w, s-width/2-.18, z, .36, h, 6 if window else 9)
    course(w, s+width/2+.18, z, .36, h, 6 if window else 9)
    w.box(s, 3.4, width+.81, .19, .35, STONE[1], .047)
    if not m.detail:
        w.panel(s, z, width-.13, h-.13, PANE if window else WOOD, .071)
        return
    n = 5 if wide else 3
    for j in range(n):
        pos = s+(width+.78)*((j+.5)/n-.5)
        w.panel(pos, 3.41, (width+.76)/n-.024, .34,
                STONE[(j+int(s*2))%6], .155)
    w.box(s, 3.4, .34, .24, .435, STONE[4], .068)
    w.panel(s, z+.076, width-.12, h-.19, PANE, .072)
    for sign in (-1, 1):
        w.box(s+sign*(width/2-.058), z, .103, .091, h-.03, FRAME, .073)
    if window:
        w.box(s, z-.17, width+.49, .24, .18, CUT, .089)
        w.panel(s, z+1.36, width-.08, .08, PINE, .09)
        for j in range(-2, 3):
            w.panel(s+j*width*.179, z+.07, .034, h-.18, IRON, .11)
        w.panel(s, z+.61, width-.09, .045, IRON, .114)
    else:
        boards = 11 if wide else 7
        for i in range(boards):
            x = s+(width-.18)*((i+.5)/boards-.5)
            tint = (WOOD, PINE, "72614c", "887156")[(i+int(s))%4]
            w.panel(x, z+.039, (width-.17)/boards-.013,
                    h-.13 if wide else h-.66, tint, .11)
        for level in (.81, 2.49):
            w.box(s, level, width-.16, .08, .11,
                  FRAME if not wide else DARK, .127)
        if wide:
            w.box(s, z, .066, .11, h-.068, IRON, .142)
        else:
            w.box(s, 2.75, width-.08, .12, .106, FRAME, .107)
            for x in (-.26, 0, .26):
                w.panel(s+x, 2.76, .061, .54, PINE, .11)


def station(m):
    m.box((W+E)/2, 0, .23, E-W, T*2, 4.47, LIME, bottom=False)
    m.box((W+E)/2, 0, .24, E-W+.09, T*2+.072, .91, PLINTH, bottom=False)
    # Rock-faced dado stops at each doorway.
    front = m.wall((W, -T), (E, -T))
    back = m.wall((E, T), (W, T))
    office = m.wall((4.28, 4.61), (.76, 4.61))
    m.box(2.52, 4.17, .22, 3.52, .88, 4.33, LIME, bottom=False)
    m.box(2.52, 4.18, .23, 3.61, .94, .99, PLINTH, bottom=False)
    bays = [
        (front, [(1.98, "sash"), (3.86, "door"), (5.78, "sash"),
                 (9.19, "sash"), (11.32, "sash"), (15.23, "express"), (19.63, "door")]),
        (back, [(2.67, "express"), (6.63, "sash"), (14.24, "sash"),
                (16.49, "door"), (18.84, "sash")]),
        (office, [(.94, "sash"), (2.58, "sash")]),
        (m.wall((W, T), (W, -T)), [(1.54, "sash"), (3.89, "door"), (6.24, "sash")]),
        (m.wall((E, -T), (E, T)), [(3.12, "sash"), (4.66, "sash")])]
    for w, openings in bays:
        course(w, .17, .28, .48, 4.55, 13, .19)
        course(w, w.length-.17, .28, .48, 4.55, 13, .19)
        if m.detail:
            count = max(1, round(w.length/.83))
            for i in range(count):
                pos = w.length*(i+.5)/count
                if any(abs(pos-s)<1.31 for s, kind in openings if kind!="sash"):
                    continue
                w.box(pos, 1.16, w.length/count-.017, .19, .14, CUT, .099)
                for row in (0, 1):
                    w.panel(pos, .29+.4*row, w.length/count-.05, .38,
                            STONE[(i*5+row*3)%6], .055)
        for s, kind in openings:
            bay(w, s, kind)
    m.box(E+.136, 0, 3.72, .285, 3.31, .11, STONE[1])
    for x in (4.64, 10.99):
        m.box(x, 5.061, .22, .114, .114, 3.934, IRON)
        if m.detail:
            m.box(x, 5.06, .25, .18, .18, .37, DARK)
            for s in (-1, 1):
                m.beam((x, 5.06, 3.46), (x+s*.56, 4.98, 4.12), .05, IRON, n=4)
    for y in (-4.89, 4.89):
        m.box(2.22, y, 4.05, 22.17, .17, .25, FRAME)
        if m.detail:
            for i in range(14):
                x = -8.12+1.58*i
                m.beam((x, y*.78, 3.85), (x, y*1.045, 4.21),
                       .073, DARK, n=4)


def gable(m, x, side):
    """Paired stepped parapets sit above the profiled corrugated-metal roof."""
    def at(y, h, depth=0):
        return (x+side*depth, y, h)
    for sign in (-1, 1):
        a, b = sign*4.04, sign*1.09
        for dep in (-.17, .17):
            m.quad(at(a, 4.46, dep), at(b, 4.46, dep), at(b, 6.59, dep),
                   at(a, 5.32, dep), LIME)
        m.quad(at(a, 5.32, -.17), at(a, 5.32, .17), at(b, 6.59, .17),
               at(b, 6.59, -.17), CUT)
        m.box(x, a, 4.61, .45, .39, .87, STONE[1])
        m.box(x, a, 5.35, .54, .52, .17, DARK)
        m.beam(at(a, 5.31), at(b, 6.58), .305, STONE[2], n=4)
    m.box(x, 0, 4.51, .34, 2.22, 2.18, LIME)
    m.box(x, 0, 6.56, .52, 2.49, .23, STONE[2])
    m.box(x, 0, 6.78, .46, 1.31, .37, CUT)
    m.box(x, 0, 7.13, .49, 1.06, .11, STONE[2])
    m.quad(at(-1.09, 6.39, -.17), at(-1.09, 6.39, .17), at(-1.09, 6.66, .17),
           at(-1.09, 6.66, -.17), FILL)
    if side < 0:
        m.column(x, 0, 7.2, .041, .71, IRON, 6)
    n = 14 if m.detail else 8
    for i in range(n):
        def point(j, r):
            angle = 2*pi*j/n
            return at(r*cos(angle), 5.87+r*sin(angle), .226)
        m.tri(at(0, 5.87, .215), point(i, .37), point(i+1, .37), FILL)
        m.quad(point(i, .37), point(i, .61), point(i+1, .61),
               point(i+1, .37), STONE[(i*5)%6])
    m.box(x+side*.226, 0, 5.73, .065, .135, .272, CAVITY)
    if m.detail:
        m.box(x+side*.221, 0, 6.82, .069, .94, .24, MORTAR)
        for s in (-1, 1):
            m.beam(at(s*.63, 6.78, .08), at(s*.36, 7.16, .08),
                   .14, STONE[1], 6)


def metal_roof(m):
    x1, x2, half = W+.055, E-.055, 5.55
    for sign in (-1, 1):
        def pt(x, d, dz=0):
            return x, sign*d, 6.42-2.21*d/half+dz
        sheets = 25 if m.detail else 3
        for i in range(sheets):
            a, b = (x1+(x2-x1)*j/sheets for j in (i, i+1))
            m.quad(pt(a, 0), pt(b, 0), pt(b, half), pt(a, half),
                   METAL[(i*3+(i//3)+int(sign))%7])
            if m.detail:
                m.beam(pt(a, 0, .03), pt(a, half, .03), .036, CREST, n=4)
                m.beam(pt((a+b)/2, 0), pt((a+b)/2, half), .024, FASCIA, n=4)
                if (i+2*sign)%13 == 0:
                    m.quad(pt(a, .36, .04), pt(b, .36, .04), pt(b, 1.88, .04),
                           pt(a, 1.88, .04), "b98264")
        m.quad(pt(x1, 0, -.13), pt(x1, half, -.13), pt(x2, half, -.13),
               pt(x2, 0, -.13), WOOD)
        m.box((x1+x2)/2, half*sign, 3.997, x2-x1+.49, .14, .245, FASCIA)
        for x in (x1, x2):
            m.beam(pt(x, 0), pt(x, half), .133, FASCIA, n=4)
    m.box((x1+x2)/2, 0, 6.38, x2-x1, .2, .15, CREST)
    # A second apron wraps the express end. Its eave is clear of the two windows.
    m.quad((E-.04, -4.04, 4.93), (16.08, -5.29, 4.12),
           (16.08, 5.29, 4.12), (E-.04, 4.04, 4.93), RUST)
    for sign in (-1, 1):
        m.tri((E-.04, 4.04*sign, 4.93), (16.08, 5.29*sign, 4.12),
              (E-.04, 5.55*sign, 4.21), METAL[4])
        m.beam((E-.05, 5.51*sign, 4.16), (16.1, 5.29*sign, 4.1), .132, FASCIA, 4)
    m.box(16.08, 0, 3.93, .14, 10.72, .2, FRAME)
    if m.detail:
        for j in range(-5, 6):
            m.beam((E+.08, j*.71, 4.93), (16.1, j*.93, 4.14), .04, CREST, n=4)
        for j in range(-2, 3):
            m.beam((E, j*1.68, 3.77), (16, j*1.97, 4.02), .087, DARK, n=4)
    for z, b, h in ((5.6, .61, 1.5), (6.79, .71, .11),
                    (7.02, .67, .37), (7.37, .78, .15)):
        m.box(-2.78, -1.51, z, b, b, h, brick("aa5c42"), top=RUST)
    if m.detail:
        m.box(-2.78, -1.51, 7.52, .43, .43, .039, DARK)


def portal(m):
    """An open transverse arch bears the outer end of a lower waiting shelter."""
    x = XARCH
    for sign in (-1, 1):
        y = sign*3.36
        m.prism(rectangle(x, y, 1.57, 1.88), .19, 1.91, MORTAR, cap=CUT,
                roof=rectangle(x, y, 1.03, 1.32))
        m.box(x, y, 1.9, 1.16, 1.53, .23, DARK)
        m.box(x, y, 2.13, .98, 1.34, 2.07, LIME)
        m.box(x, y+sign*.49, 2.11, 1.04, .45, 2.31, MORTAR)
        m.box(x, y+sign*.53, 4.38, 1.18, .52, .21, STONE[4])
        if m.detail:
            for j in range(5):
                z = .26+.33*j
                b = 1.84-.109*j
                d = 1.55-.105*j
                m.box(x, y, z, d, b, .285, STONE[(j*5+1)%6])
            for j in range(6):
                m.box(x, y+sign*.502, 2.13+j*.369, 1.06, .411, .34,
                      STONE[(j+int(sign))%6])
    n = 16 if m.detail else 8
    for i in range(n):
        def arc(j, d, extra=0):
            a = pi*j/n
            return x+d, (2.69+extra)*cos(a), 2.13+(1.75+extra)*sin(a)
        def cap(j, d):
            y = arc(j, d)[1]
            return x+d, y, 5.42-.257*abs(y)
        for side in (-1, 1):
            d = side*.45
            m.quad(arc(i, d), cap(i, d), cap(i+1, d), arc(i+1, d), LIME)
            r = .53 if i in (n/2-1, n/2) else .41
            m.quad(arc(i, d*1.05), arc(i, d*1.05, r), arc(i+1, d*1.05, r),
                   arc(i+1, d*1.05), STONE[(i*3+1)%6])
        m.quad(arc(i, -.45), arc(i, .45), arc(i+1, .45), arc(i+1, -.45), DARK)
        m.quad(cap(i, -.45), cap(i, .45), cap(i+1, .45), cap(i+1, -.45), CUT)
    for sign in (-1, 1):
        for d in (-.45, .45):
            m.quad((x+d, sign*2.69, 4.17), (x+d, sign*4.03, 4.17),
                   (x+d, sign*4.03, 4.385), (x+d, sign*2.69, 4.73), LIME)
        m.beam((x, 0, 5.43), (x, sign*4.11, 4.397), .245, STONE[1], 4)
    if m.detail:
        m.box(x-.49, 0, 4.67, .11, 1.92, .34, CUT)
    mid = (x+W)/2
    m.box(mid, 0, 4.26, W-x, 7.57, .26, FRAME, top=IRON)
    for y in (-3.56, 3.56):
        m.box(mid, y, 3.95, W-x, .32, .34, DARK)
        m.box(mid, y, 4.19, W-x, .42, .07, CUT)
    if m.detail:
        for j in range(6):
            m.box(x+.69+j*1.1, 0, 4.13, .13, 6.85, .14, PINE)
        for j in range(10):
            m.box(mid, -.06+(j-4.5)*.726, 4.52, W-x, .075, .048, IRON)
        m.column(mid, 0, 3.88, .15, .36, SIGNAL, 6)
    m.light(mid, 0, 3.87, 7.36, "fbc475", bulb=True)


def build(m):
    m.box(0, 0, 0, 33.11, 12.04, .275, PLINTH, top=PAVEMENT, bottom=False)
    if m.detail:
        for y in (-5.93, 5.93):
            m.box(0, y, .265, 33.11, .12, .08, CUT)
    station(m)
    metal_roof(m)
    gable(m, W, -1)
    gable(m, E, 1)
    portal(m)
