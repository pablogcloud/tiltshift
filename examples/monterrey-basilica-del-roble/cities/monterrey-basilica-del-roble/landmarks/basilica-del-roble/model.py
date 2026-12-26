"""Basílica de Nuestra Señora del Roble · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, brass, glass, lit_stone, metal, rectangle, warm


PLACE = dict(
    name='Basílica de Nuestra Señora del Roble',
    at=[-100.31468538, 25.67245719],
    angle=-7,
    group='building',
    view=[3.9, -5.8, 27.53, 18.56, 61.0, 40.0],
    detail=123,
    replace=[[[-12.86, -43.67], [15.57, -43.67], [15.57, 10.98], [22.25, 10.98], [22.25, 31.46],
      [10.6, 31.46], [10.6, 44.27], [-10.21, 44.27], [-10.21, 31.46], [-12.86, 31.46]],
     [[17.64, -2.13], [28.99, -2.13], [28.99, 10.43], [17.64, 10.43]]],
    lot={'ground': [[-14.4, -47.55], [17.34, -47.55], [17.34, -3.61], [30.55, -3.61],
                [30.55, 11.87], [23.49, 11.87], [23.49, 32.93], [11.9, 32.93], [11.9, 45.69],
                [-11.7, 45.69], [-11.7, 33.14], [-14.47, 33.14]],
     'surface': 'plaza'},
)


X = 1.35
TX, TY = 23.24, 4.36
WALL = ashlar("c3a282")
PINK = ashlar("d1ab92")
MOLD = "a87e63"
TRIM = "e2c29e"
SAND = "edc468"
IVORY = "f0e1c7"
BRONZE = metal("504334")
CORNICE = "826048"
ROOF = "6f4d43"
DARK = "4d3630"
PANE = glass("484249")
WARM = warm("9b724b")


def arcade(w, s, z, r, h, top):
    """Build one of the high triplets, with real shade through the soffit."""
    m = w.model
    if not m.detail:
        w.arch(s, z, 2*r, h, DARK, .07, 6)
        return
    n = 9
    spring = z+h-r
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        def at(t, depth, radius=r):
            return w.pt(s+radius*cos(t), spring+radius*sin(t), depth)
        def cap(t, d):
            return w.pt(s+r*cos(t), top, d)
        m.quad(at(b, 0), at(a, 0), cap(a, 0), cap(b, 0), PINK)
        m.quad(at(a, -.93), at(b, -.93), cap(b, -.93), cap(a, -.93), MOLD)
        m.quad(at(a, 0), at(b, 0), at(b, -.93), at(a, -.93), WALL)
        m.quad(at(a, .07), at(a, .07, r+.22), at(b, .07, r+.22), at(b, .07), TRIM)
    for sign in (-1, 1):
        w.box(s+sign*(r+.11), z, .22, .26, h-r, TRIM)
        w.box(s+sign*(r+.13), spring-.22, .39, .39, .22, MOLD, .08)


def open_stage(m, z, k):
    size = 10.78-.13*k
    top = z+7.85
    half = size/2
    gap, r = 2.68, .89
    m.box(TX, TY, z, size+.59, size+.59, .42, MOLD, top=TRIM)
    m.box(TX, TY, z+.42, size+.12, size+.12, .61, WALL)
    if m.detail:
        p = half-gap-r
        for a, b in rectangle(TX, TY, size-p, size-p):
            m.box(a, b, z+1.03, p, p, 6.82, PINK, top=False, bottom=False)
    for w in m.walls(rectangle(TX, TY, size, size)):
        if m.detail:
            for i in (-1, 1):
                w.box(half+i*gap/2, z+1.03, gap-2*r, .93, 6.82, PINK, -.465)
            for t in (.43, size-.43):
                w.box(t, z+1.02, .78, .19, 6.83, WALL, .044)
                for j in range(5):
                    w.panel(t, z+1.77+j*1.2, .89, .33, TRIM, .16)
        else:
            w.panel(half, z+1.03, size, 6.82, PINK, 0)
        for j in (-1, 0, 1):
            arcade(w, half+j*gap, z+1.03, r, 5.48, top)
        w.box(half, top-.26, size+.16, .36, .26, TRIM, .08)
    m.box(TX, TY, top, size+.44, size+.44, .55, WALL, top=TRIM)
    if m.detail:
        m.box(TX, TY, z+5.67, 3.39, 8.69, .38, BRONZE)
        m.lathe(TX, TY, [(1.41, z+2.74), (1.42, z+2.94), (.94, z+3.72),
                          (.78, z+5.21), (.24, z+5.76)], brass("92643a"), n=12)
        m.column(TX, TY, z+2.49, .17, .98, BRONZE, n=6)


def tower(m):
    """Seven stages over the base. All four clock faces share one time."""
    m.box(TX, TY, 0, 11.43, 11.43, 10.7, WALL, bottom=False)
    m.box(TX, TY, 10.7, 10.91, 10.91, 32.19, PINK, bottom=False)
    for height in (10.64, 18.76, 26.77, 34.67):
        m.box(TX, TY, height, 11.59, 11.59, .32, MOLD, top=TRIM)
    for w in m.walls(rectangle(TX, TY, 10.91, 10.91)):
        c = w.length/2
        for j in (0, 1, 2):
            z = 12.51+7.98*j
            for a in (-1, 0, 1):
                s = c+a*2.31
                w.arch(s, z, 1.38, 4.46, DARK, .1, 6)
                if m.detail:
                    w.arch(s, z-.19, 1.83, 4.9, TRIM, .045, 7)
                    w.box(s, z-.21, 2.05, .53, .17, MOLD, .21)
                    for k in range(5):
                        w.panel(s, z+.44+k*.61, 1.34, .095, MOLD, .18)
        for u in (.43, w.length-.43):
            w.box(u, 10.75, .81, .25, 32.17, WALL, .11)
            if m.detail:
                for j in range(25):
                    w.panel(u, 11.38+1.23*j, .95, .38, TRIM, .27)
        if m.detail:
            w.clock(c, 38.96, 2.1, .28, face=lit_stone("f7e7c8"), ink=DARK)
            for j in range(24):
                def p(i, r):
                    return w.pt(c+r*cos(i*pi/12), 38.96+r*sin(i*pi/12), .11)
                m.quad(p(j, 1.97), p(j, 2.48), p(j+1, 2.48), p(j+1, 1.97), CORNICE)
        else:
            for i in range(12):
                def p(j):
                    return w.pt(c+2.11*cos(j*pi/6), 38.96+2.11*sin(j*pi/6), .1)
                m.tri(w.pt(c, 38.96, .1), p(i), p(i+1), IVORY)
            w.panel(c, 38.96, .33, 1.68, DARK, .16)
            w.panel(c+.56, 38.96, 1.29, .32, DARK, .16)
        m.light(*w.pt(c, 37.5, 2.31), 11.7, "ffd994")
    for k in range(3):
        open_stage(m, 42.89+8.4*k, k)
    m.box(TX, TY, 68.09, 11.45, 11.45, .49, MOLD)
    m.box(TX, TY, 68.58, 12.13, 12.13, .42, TRIM)
    m.box(TX, TY, 69, 12.68, 12.68, .36, CORNICE)
    m.prism(rectangle(TX, TY, 12.68, 12.68), 69.36, 71.62, ROOF, TRIM,
            roof=rectangle(TX, TY, .83, .83))
    m.box(TX, TY, 71.62, .28, .28, 3.38, BRONZE, bottom=False)
    m.box(TX, TY, 73.73, 2.35, .31, .26, BRONZE)
    m.light(TX, TY, 64.16, 15.6, "ffcc82")


def pediment(w, s, z, width, lift, tint):
    m = w.model
    p, q, r = w.pt(s-width/2, z, .13), w.pt(s+width/2, z, .13), w.pt(s, z+lift, .13)
    m.tri(p, q, r, tint)
    a = min(width/36, .19)
    for point in (p, q):
        m.beam(point, r, a, CORNICE, n=4)
    w.box(s, z-.37, width+.52, .65, .37, MOLD, .17)


def door(w, s, z, wide=False):
    width = 3.19 if wide else 2.43
    w.box(s, z, width+.96, .56, 4.87, TRIM, .06)
    w.panel(s, z, width+.14, 4.53, DARK, .41)
    if w.model.detail:
        for sign in (-1, 1):
            w.panel(s+sign*.255*width, z+.14, .46*width, 4.22, "764b38", .48)
            w.box(s+sign*(width/2+.35), z, .26, .67, 4.71, WALL, .23)
    pediment(w, s, z+5.14, width+1.11, 1.09, WALL)


def porch(m):
    # Leave the colonnade open all the way back to the entrance doors.
    for i in range(6):
        m.box(X, -40.94+.36*i, 0, 28.61, 11.29-.72*i,
              .155*(i+1), WALL, top=TRIM, bottom=False)
    for u in (-13.21, -9.58, -6.17, -2.09, 2.09, 6.17, 9.58, 13.21):
        x, y = X+u, -42.81
        m.box(x, y, .93, 1.39, 1.39, .31, CORNICE)
        m.column(x, y, 1.24, .75, .37, BRONZE, 10, upper=.62)
        m.column(x, y, 1.61, .57, 8.24, IVORY, 12 if m.detail else 7, upper=.47)
        m.column(x, y, 9.85, .61, .76, BRONZE, 8, upper=.92)
        m.box(x, y, 10.61, 1.75, 1.75, .23, BRONZE, bottom=False)
        if m.detail:
            for p, q in rectangle(x, y, 1.15, 1.15):
                m.column(p, q, 10.12, .17, .43, BRONZE, 5, upper=.22)
    for z, h, a, tint in ((10.84, .48, 28.95, MOLD), (11.32, .93, 28.54, WALL),
                           (12.25, .39, 29.53, TRIM), (12.64, .32, 29.82, CORNICE)):
        m.box(X, -39.41, z, a, 8.87+.38*(a-28.54), h, tint, top="c2ae97")
    for i, w in enumerate(m.walls(rectangle(X, -39.41, 28.32, 8.45))):
        w.box(w.length/2, 12.96, w.length+.17, .39, .89, WALL)
        if m.detail:
            w.box(w.length/2, 13.85, w.length+.33, .59, .17, MOLD)
            n = 8 if not i%2 else 3
            for j in range(n):
                w.box((j+.5)*w.length/n, 12.96, .35, .6, 1.01, TRIM)
    w = m.wall((-12.86, -35.31), (15.56, -35.31))
    for j in (-1, 0, 1):
        s = w.length/2+j*9.33
        door(w, s, .93, wide=not j)
        m.light(*w.pt(s, 3.19, 1.74), 10.39, "ffcb80")
    # No figure, text or image reproduction in the tympanum or mosaic panel.
    w.box(w.length/2, 7.11, 12.18, .35, 3.28, SAND, .07)
    if m.detail:
        for u in (-11, -4.07, 4.07, 11):
            m.box(X+u, -39.11, 10.36, .33, 7.72, .51, MOLD)
    for s in (-11.64, -.1, 11.64):
        m.light(X+s, -43.33, 2.16, 8.73, "ffdc9e")


def clerestory(w, s, z, width, height, glowing=False):
    w.arch(s, z, width, height, WARM if glowing else PANE, .23, 8 if w.model.detail else 5)
    if w.model.detail:
        w.arch(s, z-.18, width+.53, height+.49, MOLD, .12, 9)
        w.box(s, z-.24, width+.74, .48, .27, TRIM, .16)
        for k in (-1, 1):
            w.panel(s+k*width*.18, z, .093, height-.29, BRONZE, .27)
        w.panel(s, z+height-width/2, width, .11, BRONZE, .27)


def longitudinal(m):
    m.box(X, -2.07, 0, 28.42, 66.48, 11.92, WALL, top="c8aa89", bottom=False)
    m.box(X, -2.94, 11.92, 17.36, 65.68, 9.74, WALL, bottom=False)
    w = m.wall((X-8.68, -35.78), (X+8.68, -35.78))
    w.panel(8.68, 12.92, 17.36, 8.73, SAND, .075)
    for k in (-1, 0, 1):
        clerestory(w, 8.68+k*4.39, 14.13, 2.38, 4.91, not k)
    pediment(w, 8.68, 21.66, 18.57, 3.7, SAND)
    if m.detail:
        # A ring in place of the sculpted crest.
        def rim(i, r):
            return w.pt(8.68+r*cos(i*pi/10), 23.15+r*sin(i*pi/10), .28)
        for i in range(20):
            m.quad(rim(i, .76), rim(i, 1.08), rim(i+1, 1.08), rim(i+1, .76), CORNICE)
    m.light(X, -37.96, 18.59, 11.83, "ffd984")
    for sign in (-1, 1):
        exterior = X+sign*14.21
        w = m.wall((exterior, -13.25-22.06*sign), (exterior, -13.25+22.06*sign))
        w.box(22.06, 11.31, 44.11, .53, .61, MOLD, .13)
        w.box(22.06, 11.92, 44.38, .56, .59, TRIM, .13)
        s = 6.53 if sign<0 else 31.33
        door(w, s, .17)
        m.light(*w.pt(s, 3.54, .89), 9.76, "ffdc95")
        if m.detail:
            for d in (1.12, 22.8, 43.24):
                w.box(d, 0, .68, .57, 11.41, WALL, .14)
        x = X+8.68*sign
        upper = m.wall((x, -12.64-23.14*sign), (x, -12.64+23.14*sign))
        for j in range(8):
            u = (j+.5)*upper.length/8
            if j%2 == int(sign>0):
                clerestory(upper, u, 13.17, 2.86, 4.93, j==4)
            if m.detail:
                upper.box(j*upper.length/8+.31, 12.13, .59, .47, 8.73, WALL, .18)
        upper.box(upper.length/2, 20.48, upper.length, .55, .61, MOLD, .17)
        upper.box(upper.length/2, 21.09, upper.length, .73, .57, TRIM, .19)
        if m.detail:
            for j in range(27):
                upper.box((j+.5)*upper.length/27, 20.86, .33, .49, .31, CORNICE, .22)
        m.quad((X, -35.77, 25.21), (X+sign*9.19, -35.77, 21.8),
               (X+sign*9.19, 29.9, 21.8), (X, 29.9, 25.21), ROOF)
    m.box(X, -2.94, 21.66, 18.36, 65.75, .16, CORNICE)
    m.box(X, -2.94, 25.11, .49, 65.86, .29, MOLD)
    far = m.wall((X+8.68, 29.9), (X-8.68, 29.9))
    pediment(far, 8.68, 21.66, 18.44, 3.64, WALL)


def transept(m):
    # Two pitched arms stop below the principal ridge.
    for sign, x in ((-1, -12.86), (1, 21.65)):
        roof_x = X+sign*8.57
        depth = abs(x-roof_x)
        y = 18.46
        a = (x+roof_x)*.5
        m.box(a, y, 0, depth, 18.21, 16.63, WALL, bottom=False)
        for u in (-1, 1):
            m.quad((x, y, 20.01), (x, y+u*9.33, 16.64),
                   (roof_x, y+u*9.33, 16.64), (roof_x, y, 20.01), ROOF)
        w = m.wall((x, y-9.105*sign), (x, y+9.105*sign))
        pediment(w, w.length/2, 16.63, 18.53, 3.41, WALL)
        clerestory(w, w.length/2, 8.86, 2.39, 5.76)
        for u in (.55, w.length-.55):
            w.box(u, 0, .99, .37, 16.37, PINK, .16)
        if m.detail:
            m.box(a, y, 19.95, depth, .43, .29, CORNICE)
            for z in (1.51, 7.14):
                w.box(w.length/2, z, w.length+.11, .42, .36, TRIM, .19)
    # Low east connection adjoining the tower.
    m.box(16.69, 6.76, 0, 2.46, 15.38, 10.41, WALL, top=TRIM, bottom=False)
    m.box(17.36, 28.82, 0, 8.87, 4.61, 11.64, WALL, top=TRIM, bottom=False)
    # Round apse and shoulder behind the nave.
    arc = 12 if m.detail else 7
    x, y = .52, 35.19
    ring = [(x-9.33, 29.79), (x+9.33, 29.79)]
    ring.extend((x+9.33*cos(i*pi/arc), y+9.33*sin(i*pi/arc)) for i in range(arc+1))
    m.prism(ring, 0, 17.89, WALL, MOLD)
    m.prism(ring, 17.89, 18.32, TRIM)
    for i, w in enumerate(m.walls(ring)):
        if i >= 2 and i%2==0:
            clerestory(w, w.length/2, 11.33, 1.42, 4.27, i==6)
    ridge = (x, y, 20.22)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri((*a, 18.32), (*b, 18.32), ridge, ROOF)


def build(m):
    longitudinal(m)
    transept(m)
    porch(m)
    tower(m)
