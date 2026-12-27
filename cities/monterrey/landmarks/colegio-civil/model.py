"""Colegio Civil Centro Cultural Universitario · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, glass, metal, rectangle, warm


PLACE = dict(
    name='Colegio Civil Centro Cultural Universitario',
    at=[-100.31594636, 25.6741636],
    angle=83,
    group='building',
    view=[-0.23, -4.68, 3.62, 18.88, 60.0, -105.0],
    detail=123,
    replace=[[[-41.9, -27.95], [41.9, -27.95], [41.9, 27.6], [-41.9, 27.6]]],
    clear=[[(-43.06, -30.45), (42.87, -30.45), (42.87, 28.84), (-43.06, 28.84)]],
)


CREAM = "eee6d4"
LIME = "f4ead6"
ANDESITE = ashlar("50403b")
CARVED = ashlar("d7c8b3")
BAND = "c3ad98"
RECESS = "776355"
LIP = "a28e78"
GLASS = glass("404247")
WARM = warm("ac8358")
IRON = metal("423b3a")
DOOR = "774730"
CLAY = "a55649"
DECK = "aa9985"
WIDTH = 83.74
DEPTH = 55.42
FRONT = -27.78
BACK = FRONT+DEPTH


def oculus(w, s, z, r):
    m = w.model
    n = 28 if m.detail else 9
    for i in range(n):
        a, b = pi*2*i/n, pi*2*(i+1)/n
        def p(t, f, d):
            return w.pt(s+r*f*cos(t), z+r*f*sin(t), d)
        m.tri(w.pt(s, z, .26), p(a, .71, .26), p(b, .71, .26), GLASS)
        if m.detail:
            m.quad(p(a, .7, .22), p(b, .7, .22), p(b, .8, .41), p(a, .8, .41), BAND)
            k = 1.24 if i%2 else 1.17
            m.quad(p(a, .8, .41), p(b, .8, .41), p(b, k, .4), p(a, 2.41-k, .4), LIME)
        else:
            m.quad(p(a, .7, .27), p(b, .7, .27), p(b, 1.17, .27), p(a, 1.17, .27), LIME)


def spiral(w, s, z, height):
    """Stone shafts below the central crest have a spiral flute."""
    m = w.model
    x, y = w.xy(s, .75)
    if not m.detail:
        m.column(x, y, z, .31, height, LIME, 7)
        return
    def ring_point(i, j):
        a = 2*pi*j/10+5.5*i/16
        r = .28 if j%2==0 else .21
        return x+r*cos(a), y+r*sin(a), z+height*i/16
    for k in range(16):
        for q in range(10):
            m.quad(ring_point(k, q), ring_point(k, q+1),
                   ring_point(k+1, q+1), ring_point(k+1, q), LIME)
    w.box(s, z-.25, .61, .71, .29, BAND, .72)
    w.box(s, z+height, .68, .74, .23, BAND, .72)


def finial(w, s, z, tall=False):
    m = w.model
    x, y = w.xy(s, .18)
    k = 1 if tall else .8
    w.box(s, z, .83*k, .78, .58*k, CARVED, .18)
    m.column(x, y, z+.58*k, .53*k, .42*k, CREAM, n=6, upper=.29*k)
    if m.detail:
        m.column(x, y, z+k, .22*k, .36*k, LIME, n=6, upper=.07*k)


def sash(w, s, z, h, lit, big=False, upper=False, simple=False):
    m = w.model
    width = 1.74 if big else 1.12
    w.panel(s, z, width, h, WARM if lit else GLASS, .23 if big else .13)
    if not m.detail:
        return
    d = .29 if big else .19
    w.panel(s, z-.06, width+.18, h+.14, RECESS, d-.12)
    w.panel(s, z, .088, h, IRON, d)
    w.panel(s, z+.68*h, width, .095, IRON, d)
    if simple:
        w.panel(s, z-.18, width+.32, .16, CARVED, .11)
        return
    w.box(s, z-.22, width+.42, .41, .16, BAND, d-.04)
    w.box(s, z+h+.03, width+.43, .38, .19, CARVED, d-.04)
    if upper:
        m.tri(w.pt(s-.75, z+h+.22, .25), w.pt(s+.75, z+h+.22, .25),
              w.pt(s, z+h+.49, .25), LIP)
    else:
        for k in (-2, -1, 1, 2):
            w.panel(s+.19*k, z, .056, h, IRON, d+.04)


def balcony(w, s, wide):
    m = w.model
    b = 2.43 if wide else 2.07
    w.box(s, 5.4, 2*b+.44, 1.76, .34, BAND, .87)
    w.box(s, 5.74, 2*b, .13, .91 if not m.detail else .12, IRON, 1.63)
    if not m.detail:
        return
    w.box(s, 6.74, 2*b, .14, .11, IRON, 1.63)
    for k in range(-9, 10):
        w.box(s+k*b/9, 5.84, .066, .09, .9, IRON, 1.63)
    for sign in (-1, 1):
        w.box(s+sign*b, 6.74, .14, 1.49, .11, IRON, .88)
        for k in (0, 1, 2):
            w.box(s+sign*(b-.14), 4.79+.2*k, .56, .86+.3*k, .23, CARVED, .43+.15*k)


def portal(w, s, principal):
    m = w.model
    half = 7.28 if principal else 3.31
    h = 11.89 if principal else 11.05
    w.box(s, 0, 2*half, .45, h, ANDESITE, -.09)
    w.box(s, .07, 2*half, .82, .78, CARVED, .23)
    w.box(s, 5.11, 2*half+.53, .94, .38, BAND, .38)
    w.box(s, 5.49, 2*half+.68, 1.17, .28, LIME, .41)
    w.box(s, h-.33, 2*half+.84, 1.08, .39, CREAM, .39)
    for sign in (-1, 1):
        u = s+sign*(half-.29)
        w.box(u, .84, .84, .85, h-.81, CARVED, .25)
        finial(w, u, h+.05, principal)
        if m.detail:
            w.box(u, 10.88, 1.05, 1.12, .24, BAND, .27)
            w.box(u, 4.71, 1.02, .97, .29, LIME, .31)
            for j in range(6):
                w.panel(u, 1.11+.55*j, .91, .094, LIP, .72)
    w.box(s, .21, 3.33, .61, 4.21, CARVED, .31)
    w.panel(s, .23, 2.59, 3.31, DOOR, .72)
    if not principal:
        w.panel(s, 3.56, 2.55, .66, GLASS, .72)
        w.panel(s, 3.56, .13, .66, BAND, .77)
    if m.detail:
        for sign in (-1, 1):
            w.box(s+1.49*sign, .23, .24, .85, 4.17, CREAM, .39)
            for k in range(2):
                w.panel(s+.63*sign, .55+1.33*k, .9, 1.17, "683d29", .75)
        w.box(s, 4.42, 3.68, 1.02, .26, LIME, .45)
    w.box(s, 0, 3.81, 1.43, .2, BAND, .71)
    w.box(s, 0, 4.04, .64, .11, CARVED, 1.74)
    if principal:
        w.box(s, 5.7, 5.07, .61, 6.28, CARVED, .19)
        w.arch(s, 5.74, 3.56, 4.39, LIME, .59, 12)
        w.arch(s, 5.74, 2.97, 3.96, GLASS, .72, 12)
        w.panel(s, 5.74, 2.38, 2.76, "504136", .79)
        if m.detail:
            for k in (-1, 0, 1):
                w.panel(s+.67*k, 5.77, .11, 3.54, IRON, .83)
            w.panel(s, 8.49, 2.95, .11, IRON, .83)
        for sign in (-1, 1):
            u = s+sign*4.69
            oculus(w, u, 8.45, 1.11)
            sash(w, u, 1.54, 2.26, False, big=True)
            t = s+sign*2.31
            w.box(t, 0, .99, .73, 12.62, CARVED, .32)
            w.box(t, .27, 1.13, 1.19, 1.1, BAND, .46)
            w.box(t, 5.72, 1.04, 1.14, 1.28, LIME, .59)
            spiral(w, t, 1.5, 3.02)
            for a in (-.29, .29):
                spiral(w, t+a, 7.22, 3.78)
            w.box(t, 11.31, 1.51, 1.42, .4, BAND, .49)
            w.box(t, 11.71, 1.26, 1.03, 1.84, LIME, .32)
            finial(w, t, 13.55, True)
    else:
        w.arch(s, 5.74, 3.63, 4.38, CARVED, .24, 8)
        w.panel(s, 5.77, 2.86, 3.32, DOOR, .28)
        for sign in (-1, 1):
            u = s+1.39*sign
            m.column(*w.xy(u, .5), 5.77, .28, 3.51, LIME, 7)
            w.panel(s+.54*sign, 6.17, .86, 2.63, GLASS, .36)
    b = 4.66 if principal else 2.39
    top = 13.31 if principal else 12.63
    for k in range(5):
        w.box(s, h+.05+(top-h)*k/5, 2*b*(1-.69*(k/4)**1.6), .87,
              (top-h)/5+.01, ANDESITE, .08)
    balcony(w, s, principal)
    if m.detail:
        for k in range(10):
            def rim(j):
                return w.pt(s+(2.36 if principal else 1.36)*cos(j*pi/10),
                            h-.46+.59*sin(j*pi/10), .83)
            m.beam(rim(k), rim(k+1), .136, LIME, n=5)
        for sign in (-1, 1):
            for j in range(4):
                def crest(i):
                    start = 1.03 if principal else .68
                    finish = 4.68 if principal else 2.39
                    u = (start+(finish-start)*i/4)*sign
                    return w.pt(s+u, top-(top-h)*(i/4)**1.76, .55)
                m.beam(crest(j), crest(j+1), .117, CREAM, n=5)
        if not principal:
            w.box(s, 6.61, .071, .18, 2.32, IRON, .45)
        else:
            for u in (-.66, 0, .66):
                w.panel(s+u, 6.43, .096, 2.1, BAND, .86)
            w.box(s, 8.44, 2.85, .16, .13, BAND, .91)
    m.light(*w.pt(s, 2.18, 2.13), 8.49, "ffcc83")
    if principal:
        for sign in (-1, 1):
            m.light(*w.pt(s+sign*3.28, 6.93, 1.97), 8.71, "ffdcab")


def frontage(m):
    w = m.wall((-WIDTH/2, FRONT), (WIDTH/2, FRONT))
    c = WIDTH/2
    portal(w, c, True)
    for sign in (-1, 1):
        portal(w, c+sign*28.31, False)
        for j, offset in enumerate((9.49, 12.77, 15.96, 22.16, 34.65, 37.89)):
            s = c+sign*offset
            for level in range(2):
                sash(w, s, 1.42+5.29*level, 2.12 if level==0 else 1.82,
                     (j+level+(1 if sign>0 else 0))%6 == 2, upper=level)
        for d in (19.08, 36.19):
            m.light(*w.pt(c+sign*d, 1.04, 1.37), 9.49, "ffdcac")
        t = c+sign*41.16
        w.box(t, 0, .93, .58, 11.38, CARVED, .25)
        finial(w, t, 11.38)


def glazing(m, x):
    """A shallow segmented canopy for each glazed court."""
    n = 8 if m.detail else 4
    front = -17.74
    rear = 16.72
    def p(i, y):
        t = 2*i/n-1
        return x+5.62*t, y, 11.18+1.32*(1-t*t)
    for j in range(n):
        a, b = p(j, front), p(j+1, front)
        c, d = p(j+1, rear), p(j, rear)
        m.quad(a, b, c, d, glass("94a5ac"))
        if j and m.detail:
            m.beam(a, d, .075, CREAM, n=4)
        for y in (front, rear):
            e, f = p(j, y), p(j+1, y)
            m.quad((*e[:2], 10.74), (*f[:2], 10.74), f, e, DECK)
        if m.detail:
            for k in range(12):
                y = front+(rear-front)*k/11
                m.beam(p(j, y), p(j+1, y), .082, LIME, n=4)
    for s in (-1, 1):
        m.box(x+5.62*s, -.51, 10.74, .32, 34.48, .63, CREAM, bottom=False)


def campus(m):
    # Courtyards either side of the main hall remain open to the sky.
    blocks = [
        (-41.87, FRONT, 41.87, -17.88, 10.74),
        (-41.87, 17.28, 41.87, BACK, 10.96),
        (-41.87, -17.88, -18.49, 17.28, 10.74),
        (18.49, -17.88, 41.87, 17.28, 10.74),
        (-7.41, -17.88, 7.41, 17.28, 11.54),
    ]
    for a, b, c, d, z in blocks:
        m.box((a+c)/2, (b+d)/2, 0, c-a, d-b, z, CREAM, top=CLAY, bottom=False)
    for i, w in enumerate(m.walls(rectangle(0, (FRONT+BACK)/2, WIDTH, DEPTH))):
        c = w.length/2
        w.box(c, 0, w.length+.09, .35, .83, CARVED, .03)
        w.box(c, 10.27, w.length+.29, .61, .17, LIP, .09)
        w.box(c, 10.44, w.length+.35, .71, .16, LIME, .11)
        w.box(c, 10.58, w.length, .41, .76, CREAM)
        if m.detail:
            w.box(c, 11.34, w.length+.34, .62, .12, BAND)
        if i:
            bays = 17 if i==2 else 12
            for j in range(bays):
                u = (j+.5)*w.length/bays
                for level in range(2):
                    sash(w, u, 1.39+5.18*level, 1.95, (j+level+2*i)%10 == 1,
                         upper=level, simple=True)
            for s in (.57, w.length-.57):
                w.box(s, 0, .87, .45, 11.34, CARVED, .11)
                if i==2:
                    finial(w, s, 11.34)
    for sign in (-1, 1):
        x = 12.95*sign
        m.box(x, -.3, 0, 11.11, 35.19, .08, CLAY, bottom=False)
        for s in (-1, 1):
            u = x+sign*s*5.54
            w = m.wall((u, 17.28*sign*s-.3), (u, -17.28*sign*s-.3))
            for j in range(6):
                a = (j+.5)*w.length/6
                w.arch(a, 6.44, 1.77, 2.98, GLASS, .09, 5)
                if m.detail:
                    w.arch(a, .18, 2.36, 4.23, RECESS, .12, 8)
                    w.box(a, 5.34, w.length/6, .41, .23, BAND, .13)
            if m.detail:
                w.box(w.length/2, 10.69, w.length, .59, .21, LIME, .09)
        m.light(x, -1.63, 3.22, 12.15, "ffc682")
        glazing(m, sign*25.18)
        if m.detail:
            for y in (-14.4, 9.11):
                m.box(sign*38.55, y, 10.74, 3.78, 6.31, .98, DECK, top=BAND, bottom=False)
                for j in (-1, 0, 1):
                    m.box(sign*38.55, y+1.75*j, 11.72, 1.63, 1.32, .41, RECESS, bottom=False)
    if m.detail:
        for sign in (-1, 1):
            x = 12.95*sign
            m.box(x, 17.37, 10.96, 11.26, .54, .38, BAND, bottom=False)
            m.box(x, -18, 10.74, 11.26, .54, .42, BAND, bottom=False)
            m.box(x, 17.07, 5.19, 11.12, .58, .32, CARVED, bottom=False)
            m.box(x, -17.76, 5.19, 11.12, .58, .32, CARVED, bottom=False)
            for end in (-1, 1):
                y = 17.28 if end==1 else -17.88
                wall = m.wall((x-5.44*end, y), (x+5.44*end, y))
                for j in range(3):
                    u = wall.length*(j+.5)/3
                    wall.arch(u, .15, 2.34, 3.95, RECESS, .13, 7)
                    wall.arch(u, 6.39, 1.73, 3.11, GLASS, .13, 7)
            m.box(sign*18.71, -.25, 10.74, .43, 35.11, .52, BAND, bottom=False)
            m.box(sign*7.21, -8.19, 11.54, .4, 19.34, .35, BAND, bottom=False)
    # The high point of the Aula Magna is above the stage behind the centerline.
    m.box(1.7, 7.46, 10.74, 16.28, 11.52, 4.35, CREAM, bottom=False)
    m.box(1.7, 7.46, 15.09, 16.53, 11.86, .27, BAND, top=CLAY, bottom=False)
    m.box(6.85, 8.1, 15.36, 5.12, 5.05, .88, DECK, bottom=False)
    for i, w in enumerate(m.walls(rectangle(1.7, 7.46, 16.28, 11.52))):
        n = 3 if i%2 else 4
        for k in range(n):
            t = (k+.5)*w.length/n
            w.panel(t, 13.18, 1.93, .94, RECESS)
            if m.detail:
                for j in range(3):
                    w.panel(t, 13.39+.23*j, 1.91, .08, BAND, .09)


def build(m):
    campus(m)
    frontage(m)
