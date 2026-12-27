"""Templo del Sagrado Corazón de Jesús · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, glass, metal, rectangle, warm, washed


PLACE = dict(
    name='Templo del Sagrado Corazón de Jesús',
    at=[-100.30983856, 25.6733414],
    angle=-6.65,
    group='building',
    view=[-1.9, -2.95, 7.8, 19.74, 66.0, -18.0],
    detail=129,
    replace=[[[-13.16, -20.17], [-4.48, -20.17], [-4.48, -27.51], [4.72, -27.51], [4.72, -20.17],
      [7.76, -20.17], [7.76, 23.78], [-7.12, 23.78], [-7.12, -7.68], [-13.16, -7.68]]],
    lot={'ground': [[-14.61, -21.15], [-5.17, -21.15], [-5.17, -28.7], [5.84, -28.7],
                [5.84, -21.15], [8.73, -21.15], [8.73, 24.98], [-8.36, 24.98],
                [-8.36, -6.59], [-14.61, -6.59]],
     'surface': 'plaza'},
)


PLASTER = "eadbc5"
IVORY = "f7ead1"
CORNICE = "a59680"
BELT = "d2bfa4"
STONE = ashlar("b8a88f")
ROOF = "ada392"
SLATE = "766d60"
SOFFIT = "8b7964"
IRON = metal("433f39")
BELL = metal("85613a")
DARK = "3e3733"
PANES = glass("504b44")
GOLD = warm("b68951")
WASH = washed("ecd2a9")
Y = -23.23
X = .15


def framed(w, x, z, width, height, pane=PANES):
    w.panel(x, z-.22, width+.54, height+.5, CORNICE, .06)
    w.panel(x, z, width, height, DARK, .09)
    if w.model.detail:
        w.panel(x, z+.16, width-.25, height-.32, pane, .12)
        w.box(x, z-.17, width+.6, .32, .17, BELT, .11)
        w.box(x, z+height+.13, width+.68, .39, .15, IVORY, .12)
        for j in (1, 2, 3):
            w.panel(x, z+j*height*.25, width-.17, .087, IRON, .163)
        w.panel(x, z+.14, .087, height-.29, IRON, .168)


def nave(m):
    # Vault springing above deep, unbroken wall bays on Zaragoza.
    first = -20.42
    last = 24.43
    mid = (first+last)/2
    length = last-first
    m.box(X, mid, 0, 14.22, length, 15.32, PLASTER, top=ROOF, bottom=False)
    m.box(X, mid, 0, 14.57, length+.11, 1.03, STONE, bottom=False)
    m.box(X, mid, 15.05, 14.78, length+.31, .47, CORNICE, top=BELT)
    m.box(X, mid, 15.46, 14.95, length+.41, .25, IVORY, top=SLATE)
    n = 10 if m.detail else 4
    for i in range(n):
        def point(j, y):
            t = j*pi/n
            return X-6.86*cos(t), y, 15.68+1.04*sin(t)
        m.quad(point(i, first), point(i+1, first), point(i+1, last), point(i, last), ROOF)
        for y, t in [(first, 1), (last, -1)]:
            a = point(i if t==1 else i+1, y)
            b = point(i+1 if t==1 else i, y)
            m.tri(a, b, (X, y, 15.57), CORNICE)
        if m.detail:
            for j in range(1, 7):
                y = first+j*length/7
                m.beam(point(i,y), point(i+1,y), .073, SLATE, 4)
    for side in (-1, 1):
        x = X+side*7.11
        face = m.wall((x, first), (x, last)) if side>0 else m.wall((x, last), (x, first))
        step = length/7
        for i in range(8):
            s = min(length-.58, max(.58, i*step))
            face.box(s, 0, 1.69, 1.12, 15.43, PLASTER, .44)
            face.box(s, 15.28, 1.98, 1.68, .6, CORNICE, .41, top=IVORY)
            if m.detail:
                face.box(s, 0, 1.84, 1.18, 1.1, STONE, .5)
                face.box(s, 14.87, 1.91, 1.24, .21, BELT, .49)
                face.box(s, 15.86, 2.03, 1.63, .18, IVORY, .42, top=SLATE)
        for i in range(7):
            s = (i+.5)*step
            if side<0 and i>=5:
                continue
            framed(face, s, 9.42, 1.87, 4.15, GOLD if i in (2, 5) else PANES)
            if side>0 and i==2:
                face.box(s, 0, 3.24, .31, 5.28, BELT, .034)
                face.panel(s, .08, 2.71, 4.65, SOFFIT, .21)
                face.panel(s, .08, 2.31, 4.36, DARK, .24)
                face.box(s, 4.76, 3.57, .89, .39, CORNICE, .38)
                if m.detail:
                    face.box(s, 5.13, 3.9, 1.15, .16, IVORY, .49)
                    face.panel(s, .11, .1, 4.31, IRON, .28)
    for z in (0, 15.02):
        m.box(X, first, z, 15.87, 1.07, 15.09 if not z else .7,
              PLASTER if not z else CORNICE, top=IVORY)
    # Lower, attached south-west room ends before the neighboring low roof.
    m.box(-10.43, -13.82, 0, 7.29, 13.72, 13.31, PLASTER, top=ROOF, bottom=False)
    m.box(-10.42, -13.82, 13.05, 7.61, 14.08, .38, CORNICE, top=BELT)
    m.box(-10.42, -13.82, .0, 7.48, 13.83, .97, STONE, bottom=False)
    for w in [m.wall((-14.075, -20.68), (-6.82, -20.68)),
              m.wall((-14.075, -6.96), (-14.075, -20.68))]:
        for i in range(1 if w.length<10 else 2):
            for z in (2.64, 8.24):
                framed(w, 3.57+i*6.32, z, 1.68, 3.23)
    rear = m.wall((7.26, last), (-6.96, last))
    for side in (-1, 1):
        framed(rear, 7.11+side*4.87, 10.14, 1.44, 3.1)


def curved(w, s, base, span, h, top, thickness, twin):
    # Open soffit on both faces. The moulding follows the arch in front.
    m, r = w.model, span/2
    spring = base+h-r
    n = 8 if m.detail else 4
    for j in range(n):
        a, b = pi*j/n, pi*(j+1)/n
        def at(t, d, rr=r):
            return w.pt(s+rr*cos(t), spring+rr*sin(t), d)
        def head(t, d):
            return w.pt(s+r*cos(t), top, d)
        m.quad(at(b, 0), at(a, 0), head(a, 0), head(b, 0), PLASTER)
        if m.detail or not twin:
            m.quad(at(a, -thickness), at(b, -thickness),
                   head(b, -thickness), head(a, -thickness), BELT)
            m.quad(at(a, 0), at(b, 0), at(b, -thickness), at(a, -thickness), SOFFIT)
        if m.detail:
            for q, t, c in ((.052, .22, IVORY), (.084, .095, CORNICE)):
                m.quad(at(a, q), at(a, q, r+t), at(b, q, r+t), at(b, q), c)
    if m.detail:
        for side in (-1, 1):
            w.box(s+side*(r+.078), base, .156, .19, h-r, IVORY, .022)
            w.box(s+side*(r+.086), spring-.18, .32, .31, .18, CORNICE, .065)
        w.box(s, base+h-.09, .264, .29, .31, IVORY, .081)


def column(w, u, z1, z2, scale):
    m = w.model
    r = .222*scale
    x, y = w.xy(u, .236*scale)
    m.column(x, y, z1+.29*scale, r, z2-z1-.64*scale, IVORY, 8, upper=r*.86)
    w.box(u, z1, r*2.76, scale*.57, .33*scale, BELT, .2*scale)
    m.column(x, y, z2-.49*scale, 1.02*r, .33*scale, CORNICE, 8, upper=1.43*r)
    w.box(u, z2-.19*scale, r*3.11, scale*.63, .19*scale, IVORY, .2*scale)


def stage(m, index, z, top, width, span, pair=False):
    mid = width/2
    post = (width-span)/2
    wide = (span-.19)/2 if pair else span
    rise = top-z
    cap = top-min(.69, .094*rise)
    m.box(X, Y, z, width+.18, width+.18, min(.31, rise*.07), BELT)
    base = z+min(.31, rise*.07)
    for a, b in rectangle(X, Y, width-post, width-post):
        m.box(a, b, base, post, post, cap-base, PLASTER, top=False, bottom=False)
    for w in m.walls(rectangle(X, Y, width, width)):
        if pair:
            w.box(mid, base, .19, .63, cap-base, BELT, -.31)
        for i in (-1, 1) if pair else [0]:
            curved(w, mid+i*(wide+.19)*.5, base, wide, (cap-base)*.89,
                   cap, min(.71, post*.87), pair)
        for sign in (-1, 1):
            u = mid+sign*(mid-post/2)
            if m.detail and index<4:
                scale = min(1.09, post/1.59)
                for dx in ([.295*scale, -.295*scale] if index<3 else [0]):
                    column(w, u+dx, base, cap-.23, scale)
                w.box(u, cap-.26, post+.095, .83*scale, .26, BELT, .223*scale)
                w.box(u, cap-.11, post+.37, 1.09*scale, .19, IVORY, .224*scale)
            else:
                w.box(u, base, post*.74, .29, cap-base, IVORY, .093)
        if index==1 and m.detail:
            w.box(mid, base+.73, span+.16, .21, .12, BELT, -.11)
            for j in range(9):
                w.box(mid-span/2+(j+.5)*span/9, base, .088, .102, .77, IRON, -.106)
    eave = min(.96, width*.2)
    m.box(X, Y, cap, width+eave, width+eave, top-cap, CORNICE, top=SLATE)
    if m.detail:
        m.box(X, Y, cap+.42*(top-cap), width+eave+.11, width+eave+.11,
              .23*(top-cap), IVORY)
        if index==2:
            m.box(X, Y, cap-1.18, .22, 4.79, .19, DARK)
            m.lathe(X, Y, [(1.06, base+2.4), (.99, base+2.59), (.64, base+2.81),
                           (.49, cap-1.48), (.19, cap-1.1)], BELL, 10)
            m.column(X, Y, base+2.11, .106, .42, IRON, 6)


def entrance(m):
    stairs = 7 if m.detail else 3
    for j in range(stairs):
        d = 1.64/stairs
        m.box(X, -28.52+(j+.5)*d, 0, 5.91, d, (j+1)*1.04/stairs,
              STONE, top=BELT, bottom=False)
    m.box(X, Y, 0, 8.11, 8.11, 1.04, STONE, top=IVORY, bottom=False)
    # The door stands behind the three-sided entrance arch and below
    # the recessed front window. Preserve an open landing to the side portals.
    w = m.wall((-3.91, -23.35), (4.21, -23.35))
    w.box(4.06, 1.04, 4.23, 2.98, 14.63, SOFFIT, -1.48)
    w.arch(4.06, 1.04, 3.73, 5.43, CORNICE, .051, 9)
    w.arch(4.06, 1.04, 3.38, 5.35, DARK, .084, 9)
    w.arch(4.06, 1.07, 3.08, 5.16, "6b412f", .123, 9)
    w.arch(4.06, 8.49, 3.17, 5.63, DARK, .051, 9)
    w.arch(4.06, 8.65, 2.85, 5.29, PANES, .107, 9)
    if m.detail:
        for j in range(12):
            x = X+(j-5.5)*.297
            m.box(x, -27.11, 3.51, .038, .051, .59+.317*cos((j-5.5)*.293), IRON)
        m.box(X, -27.15, 3.51, 4.01, .29, .082, IRON)
        for dx in (-1.98, 1.98):
            m.box(X+dx, -27.27, 1.04, .073, .097, 2.54, IRON)
            m.box(X+dx, -27.27, 3.56, .145, .143, .25, BELL)
        w.arch(4.06, 4.45, 3.01, 1.67, GOLD, .154, 9)
        w.panel(4.06, 1.11, .11, 3.73, IRON, .179)
        for x in (2.29, 5.83):
            w.box(x, 4.39, .22, .24, .46, WASH, .22)
            m.light(*w.pt(x, 4.49, .41), 3.95, "ffd091", bulb=True)
        for dx in (-4.03, 4.03):
            a = X+dx
            m.box(a, -27.95, .0, .28, .29, 2.59, CORNICE, bottom=False)
            for t in (1.18, 2.37):
                m.box(a, -26.94, t, .104, 2.2, .086, IRON)
            for j in range(10):
                m.box(a, -27.9+j*.204, 1.06, .066, .067, 1.46, IRON)
            m.column(a, -27.95, 2.59, .196, .26, CORNICE, 5, upper=.03)
        for side in (-1, 1):
            x = X+side*3.45
            m.box(x, -27.99, .0, 1.04, .29, 1.04, STONE, bottom=False)
            for t in (1.18, 2.37):
                m.box(x, -27.99, t, 1.21, .087, .086, IRON)
            for j in range(6):
                m.box(x-.5+j*.2, -27.99, 1.06, .066, .067, 1.46, IRON)
            x = X+side*2.88
            m.box(x, -27.96, 0, .142, .14, 2.64, IRON, bottom=False)
            for j in range(3):
                m.box(X+side*(2.21+.173*j), -27.28, 1.04, .062, 1.08, 1.73, IRON)
            m.light(X+side*2.52, -27.4, 1.86, 3.86, "efcb9b")
    for dx in [-1, 1]:
        m.light(X+dx*3.62, Y-3.12, 2.33, 4.09, "ffc78b")


def build(m):
    nave(m)
    entrance(m)
    stage(m, 0, 1.04, 7.75, 7.96, 3.82)
    stage(m, 1, 7.75, 15.42, 7.42, 3.34)
    stage(m, 2, 15.42, 22.84, 6.26, 3.02, True)
    stage(m, 3, 22.84, 26.47, 4.06, 1.71)
    stage(m, 4, 26.47, 28.09, 1.79, .81)
    m.light(X, Y-1.29, 19.37, 3.63, "fad699")
    if m.detail:
        # A deeper frieze and double shadow below each projecting ledge.
        for z, width in ((7.75, 7.96), (15.42, 7.42), (22.84, 6.26)):
            for w in m.walls(rectangle(X, Y, width, width)):
                w.box(width/2, z-.91, width+.29, .63, .17, CORNICE, .142)
                w.box(width/2, z-.72, width+.61, .77, .103, IVORY, .165)
                for j in range(15):
                    w.box((j+.5)*width/15, z-.65, .161, .135, .154, BELT, .47)
    if m.detail:
        for x, y in rectangle(X, Y, 3.75, 3.75):
            m.column(x, y, 26.47, .104, .42, CORNICE, 5)
            m.column(x, y, 26.89, .173, .24, IVORY, 5, upper=.03)
    m.box(X, Y, 28.06, .14, .14, 1.65, IRON)
    m.box(X, Y, 29.05, 1.09, .14, .14, IRON)
