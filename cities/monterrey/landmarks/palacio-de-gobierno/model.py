"""Palacio de Gobierno de Nuevo León · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, glass, lit_stone, metal, rectangle, warm


PLACE = dict(
    name='Palacio de Gobierno de Nuevo León',
    at=[-100.3092533, 25.6725711],
    angle=-7.8,
    group='building',
    view=[0.35, -3.8, 3.38, 18.77, 64, -15],
    detail=123,
    replace=[[[-44, -28.9], [-39.6, -28.9], [-39.6, -26.9], [-15.4, -26.9], [-15.4, -31.45],
      [15.4, -31.45], [15.4, -26.9], [39.6, -26.9], [39.6, -28.9], [44, -28.9], [44, 29.6],
      [-44, 29.6]]],
    clear=[[(-45.38, -34.3), (45.38, -34.3), (45.38, 31.4), (-45.38, 31.4)]],
)


STONE = ashlar("dec2ab")
SHADOW = "a5806d"
TRIM = "f2d5b6"
SHAFT = lit_stone("e6bfa2")
LEDGE = "bd9781"
IRON = "473c39"
TILE = "b55f53"
DARK = glass("34444c")


def lintel(w, s, z, width, height, door, active):
    """Shallow segmental arches above the long French windows."""
    m = w.model
    tint = warm("9f7654") if active else DARK
    if not m.detail:
        w.panel(s, z, width, height, tint, .07)
        return
    rise = .72 if door else .32
    for r, d, ink in ((width*.5+.33, .055, LEDGE), (width*.5+.20, .10, TRIM),
                      (width*.5, .15, IRON), (width*.5-.12, .20, tint)):
        spring = z+height-rise
        w.panel(s, z, 2*r, height-rise, ink, d)
        for i in range(4):
            a, b = i*pi/4, (i+1)*pi/4
            h = rise+r-width*.5
            m.tri(w.pt(s, spring, d), w.pt(s+r*cos(a), spring+h*sin(a), d),
                  w.pt(s+r*cos(b), spring+h*sin(b), d), ink)
    w.panel(s, z, .09, height-rise, IRON, .255)
    w.panel(s, z+height-rise-.32, width, .10, IRON, .26)
    if not door:
        w.panel(s, z, width, .59, IRON, .29)
        w.panel(s, z+.77, width+.15, .09, IRON, .33)
    else:
        w.panel(s, z, width, height-rise-.30, "5e4036", .31)
    w.panel(s, z+height+.06, .31, .37, SHADOW, .16)


def exterior(w, count, side):
    """Return windows and the irregular rhythm of the north gallery."""
    m = w.model
    d = w.length/count
    for i in range(count):
        for floor, sill in enumerate((.89, 7.4)):
            rear = side == 2
            if rear and not floor and i in (1, 3, 13, 15):
                continue
            door = rear and not floor and i in (2, 14)
            s = d*(i+.5)
            lit = not door and (3*i+4*floor+side) % 11 in (1, 6)
            lintel(w, s, .12 if door else sill, 2.42 if door else 1.6,
                   4.53 if door else 3.52, door, lit)
            if m.detail and (floor or not rear):
                w.box(s, sill-.20, 2.18, .58, .18, LEDGE, .22)
    if m.detail:
        for j in range(count+1):
            s = max(.32, min(w.length-.32, j*d))
            w.panel(s, 6.84, .42, 5.86, LEDGE, .055)
            w.box(s, 12.45, .62, .28, .32, TRIM, .11)


def wings(m, sign):
    # A paired outer bay, a single round portal and two more paired bays.
    w = m.wall((-39.6, -26.9), (39.6, -26.9))
    for i, x in enumerate((18.5, 24.5, 30.05, 35.9)):
        s = w.length/2+sign*x
        for floor, z in enumerate((1.57, 7.52)):
            door = i == 2 and not floor
            for offset in ((0,) if i == 2 else (-.93, .93)):
                lintel(w, s+offset, z, 2.15 if i == 2 else 1.48, 4.2 if door else 3.57,
                       door, not door and (i+sign*floor+int(offset*2)) % 6 == 1)
            if m.detail:
                span = 3.02 if i == 2 else 4.35
                w.box(s, z-.22, span, .62, .19, LEDGE, .22)
                w.panel(s, z+3.95, .6, .61, TRIM, .14)
                for k in (-1, 1):
                    m.beam(w.pt(s, z+4.52, .28), w.pt(s+k*span*.5, z+3.83, .28),
                           .10, SHADOW, 4)
    for x in (sign*15.4, sign*21.52, sign*27.45, sign*32.7, sign*39.22):
        w.panel(w.length/2+x, 6.98, .47, 5.8, LEDGE, .049)
    steps(m, sign*27.5, -26.9, 24.02, 2.35, 1.5)
    corner(m, sign)


def steps(m, x, y, width, depth, height):
    count = 9 if m.detail else 2
    for i in range(count):
        m.box(x, y-depth*(i+.5)/count, 0, width, depth/count,
              height*(count-i)/count, LEDGE if i % 2 else "d3b39b", bottom=False)


def corner(m, sign):
    """Two stacked open balconies at the south corners."""
    x = sign*41.8
    w = m.wall((-44, -23.6), (44, -23.6))
    for floor, z in enumerate((1.52, 7.49)):
        lintel(w, 44+x, z, 1.87, 3.62, not floor, floor and sign > 0)
        m.box(x, -26.26, z-.59, 4.48, 5.34, .56, LEDGE, top=TRIM)
        for off in (-1.94, 1.94):
            m.column(x+off, -28.55, z-.05, .235, 5.47, SHAFT, n=8 if m.detail else 4,
                     upper=.195, cap=False)
            if m.detail:
                m.box(x+off, -28.55, z+5.1, .6, .6, .37, TRIM)
        m.box(x, -28.67, z+.09, 4.15, .10, .55, IRON)
        m.box(sign*43.82, -26.21, z+.09, .1, 4.76, .55, IRON)
    m.box(x, -26.26, 0, 4.39, 5.34, .94, SHADOW, top=False, bottom=False)
    m.box(x, -26.26, 12.84, 4.67, 5.64, 1.42, LEDGE, top=TRIM)
    for t in (-1.97, 1.97):
        urn(m, x+t, -28.51, 14.26)
    m.light(x, -27.0, 6, 6.5, "ffbd79")


def urn(m, x, y, z):
    if m.detail:
        m.box(x, y, z, .57, .57, .37, LEDGE)
        m.lathe(x, y, [(.14, z+.36), (.31, z+.73), (.17, z+.95), (.07, z+1.36)], TRIM, 6)
    else:
        m.column(x, y, z, .33, 1.17, TRIM, 4, .08)


def crown(m):
    # The three descending stages follow the profile of the central attic.
    for w, w2, z, top in ((6.2, 4.1, 15.38, 16.27), (4.1, 3.4, 16.27, 17.42),
                          (3.4, 4.03, 17.42, 17.79), (4.03, .84, 17.79, 18.48)):
        m.prism(rectangle(0, -30.81, w, .87), z, top, LEDGE if w != 3.4 else TRIM,
                roof=rectangle(0, -30.81, w2, .87), cap=top == 18.48 and TRIM or False)
    m.box(0, -30.81, 18.47, 1.21, 1.12, .57, TRIM)
    # The copper figure appears in the 1910 centenary album, plate 393.
    copper = metal("c99554")
    m.column(0, -30.81, 19.04, .24, 1.75, copper, 6, .28)
    m.column(0, -30.81, 20.77, .19, .39, copper, 6, .13)
    for k in (-1, 1):
        m.beam((k*.15, -30.75, 20.42), (k*.87, -30.23, 21.9),
               .32, copper, 4, .035)
    m.beam((-.18, -30.81, 20.56), (-.92, -31.22, 20.73), .12, copper, 4, .078)
    m.column(-.92, -31.22, 19.12, .056, 3.01, copper, 4)
    if m.detail:
        m.box(0, -31.29, 16.04, .95, .21, 1.04, SHADOW)
        for sign in (-1, 1):
            urn(m, sign*1.75, -30.81, 17.78)
            m.beam((sign*.94, -31.3, 17.4), (sign*1.60, -31.3, 15.85), .18, TRIM, 5)


def portico(m):
    steps(m, 0, -31.35, 30.76, 2.85, 1.58)
    m.box(0, -28.10, 0, 30.8, 6.5, 1.58, SHADOW, top="e0c5ab", bottom=False)
    w = m.wall((-15.4, -24.85), (15.4, -24.85))
    for i in range(8):
        x = (i-3.5)*4.16
        m.column(x, -30.47, 1.86, .55, 10.19, SHAFT, 12 if m.detail else 6,
                 .46, cap=False)
        m.box(x, -30.47, 1.58, 1.56, 1.56, .42, LEDGE, top=TRIM)
        m.box(x, -30.47, 12.61, 1.48, 1.48, .38, TRIM)
        m.column(x, -30.47, 11.69, .45, 1.0, LEDGE, 8 if m.detail else 4, .78)
        if m.detail:
            m.column(x, -30.47, 1.99, .73, .40, TRIM, 10, .56)
            m.column(x, -30.47, 11.48, .57, .22, TRIM, 10)
            w.box(15.4+x, 1.6, .88, .4, 11.25, LEDGE, .1)
        if i in (0, 3, 4, 7):
            m.light(x, -31.2, 2.4, 8.1, "ffc187")
        if i == 7:
            continue
        s = 15.4+x+2.08
        door = i == 3
        z, width = (1.58, 2.44) if door else (3.41, 1.35)
        pane = "503c33" if door else (warm("64807e") if i in (1, 4) else glass("336367"))
        w.arch(s, z, width+.38, 7.78-z, SHADOW, .078, 6)
        w.arch(s, z, width, 7.61-z, pane, .14, 6)
        if m.detail:
            w.panel(s, z, .09, 7.21-z, IRON, .21)
            w.panel(s, 6.55 if door else 5.5, width, .11, IRON, .24)
            w.box(s, 3.23 if not door else 6.15, width+.65, .39, .17, TRIM, .12)
    m.box(0, -28.1, 12.84, 30.93, 7.04, 1.93, LEDGE, top=TILE)
    m.box(0, -31.55, 13.3, 31.14, .58, .29, TRIM)
    m.box(0, -31.43, 14.38, 31.62, 1.09, .45, TRIM)
    m.box(0, -31.04, 14.82, 30.95, .51, .66, SHADOW, top=TRIM)
    if m.detail:
        for i in range(54):
            m.box((i-26.5)*.56, -31.38, 14.8, .15, .22, .58, TRIM)
    for i in range(8):
        urn(m, (i-3.5)*4.16, -30.98, 15.41)
    crown(m)
    m.light(0, -31.88, 15.25, 6.5, "ffce93")


def courtyard(m, inner):
    m.cap(inner, .04, "c1a48b")
    m.sides(inner, 0, inner, 13.01, SHADOW)
    for j, w in enumerate(m.walls(inner)):
        for i in range(5):
            s = (i+.5)*4
            for floor in range(2):
                z = .74+floor*6.18
                w.arch(s, z, 3.36, 4.82, "634d45", .09, 6 if m.detail else 3)
                if m.detail:
                    w.panel(s, z, 1.45, 3.08, IRON, .15)
        if m.detail:
            for i in range(5):
                w.box(4*i+.08, .1, .66, .59, 12.85, LEDGE, .28)
            w.box(10, 6.11, 20, .62, .43, TRIM, .34)
        w.box(10, 12.72, 20.04, .49, .65, TRIM, .15)
        if j % 2:
            m.light(*w.pt(10, 3.1, 1.55), 9, "ffc88e")


def roofs(m):
    """The smaller courts have pale raised covers. Most of the roof is red."""
    m.box(0, -17.79, 13.01, 29.8, 13.26, 1.73, "ebd8c1", top=TILE, bottom=False)
    for x, y, width, length, top in ((-28, -12, 13, 13, "ebe4ca"),
                                       (28, -10, 13, 14, "e4e3df"),
                                       (28, 13, 13, 15, "f1e2b7"),
                                       (-28, 11, 17, 10, "dbd8ce")):
        m.box(x, y, 13.01, width, length, 1.18, "ecd8c3", top=top, bottom=False)
        if x < 0 < y:
            m.box(x, 20.1, 13.01, width-1, 8.2, .98, "b6968e", top=TILE, bottom=False)
            continue
        m.box(x, y, 14.19, 6.5, 6.48, .61, "c8bda4", top=top, bottom=False)
        if m.detail:
            for i in (-1, 0, 1):
                m.box(x+i*2.10, y, 14.79, .11, 6.43, .075, LEDGE)
    m.box(-3.02, 21.2, 13.01, 13.04, 5.74, 1.53, "ccb8a3", top=TILE, bottom=False)
    for sign in (-1, 1):
        x = 17.82*sign
        m.box(x, 1.58, 13.01, 2.84, 40.74, .52, "f1e1d0", top="ac9b8f", bottom=False)
        if m.detail:
            for i in range(6):
                m.box(x-sign*1.78, -14.35+i*6.17, 13.01, 1.02, 5.54, .48, "d6cac2",
                      bottom=False)
            m.box(sign*11.6, 5.4, 13.01, .36, 28, .53, TRIM, bottom=False)
    if m.detail:
        for x, y, n in ((-39.5, -16, 4), (-39.5, 14, 3), (-22.6, .0, 2),
                        (38.74, -9, 5), (24.5, 1.7, 1), (9.08, 20.5, 2)):
            for i in range(n):
                for j in range(2):
                    x1, y1 = x+2.16*j, y+3.24*i
                    m.box(x1, y1, 13.01, 2.04, 2.8, 1.08, "99908a", top="d9d2c8", bottom=False)
                    m.column(x1, y1, 14.08, .66, .16, "726e68", 8)


def build(m):
    outer = [(-44, -23.6), (-39.6, -23.6), (-39.6, -26.9), (-15.4, -26.9),
             (-15.4, -24.85), (15.4, -24.85), (15.4, -26.9), (39.6, -26.9),
             (39.6, -23.6), (44, -23.6), (44, 29.6), (-44, 29.6)]
    inner = rectangle(0, 5.92, 20, 20)[::-1]
    m.sides(outer, 0, outer, 13.01, STONE)
    m.cap(outer, 13.01, TILE, [inner])
    walls = m.walls(outer)
    for i in (2, 6, 9, 10, 11):
        w = walls[i]
        s = w.length/2
        w.box(s, 0, w.length, .29, .67, SHADOW)
        w.box(s, 6.41, w.length+.1, .44, .38, LEDGE, .10, TRIM)
        w.box(s, 12.49, w.length+.45, .81, .56, TRIM, .08)
        w.box(s, 13.02, w.length+.21, .43, 1.02, SHADOW, top=TRIM)
        bays = 4 if i in (2, 6) else (15 if i == 10 else 9)
        if m.detail:
            w.box(s, 12.05, w.length+.06, .38, .41, LEDGE, .13)
            w.box(s, 13.91, w.length+.44, .52, .21, TRIM)
            for j in range(bays*5):
                w.panel((j+.5)*w.length/(bays*5), 13.16, .25, .69, TRIM, .27)
            for j in range(bays):
                w.box((j+.5)*w.length/bays, 13.05, .51, .52, 1.18, TRIM)
        if i in (2, 6, 9, 11):
            for j in range(bays):
                urn(m, *w.xy((j+.5)*w.length/bays), 14.14 if m.detail else 14.02)
        if i >= 9:
            exterior(w, 17 if i == 10 else 13, i-8)
    courtyard(m, inner)
    roofs(m)
    wings(m, -1)
    wings(m, 1)
    portico(m)
