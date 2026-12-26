"""Parroquia y Santuario de Nuestra Señora de Fátima · San Pedro Garza García, Nuevo León."""
from art import ashlar, brass, brick, glass, metal, rectangle, warm


PLACE = dict(
    name='Parroquia y Santuario de Nuestra Señora de Fátima',
    at=[-100.37164604, 25.64940227],
    angle=-178,
    group='building',
    view=[-0.37, -3.3, 6.0, 19.26, 56.0, 151.0],
    detail=123,
    replace=[[[-10.6, -34.8], [10.6, -34.8], [16, -26], [16, 9.28], [20.74, 9.28], [20.74, 19.69],
      [16, 19.69], [16, 27.45], [6.61, 34.48], [-6.61, 34.48], [-16, 27.45], [-16, 19.69],
      [-20.74, 19.69], [-20.74, 9.28], [-16, 9.28], [-16, -26]]],
    lot={'ground': [[-12.9, -39.84], [12.9, -39.84], [12.9, -33.16], [17.89, -33.16],
                [17.89, 8.22], [22.6, 8.22], [22.6, 20.84], [17.86, 20.84], [17.86, 29.92],
                [8.07, 36.15], [-8.07, 36.15], [-17.86, 29.92], [-17.86, 20.84],
                [-22.6, 20.84], [-22.6, 8.22], [-17.89, 8.22], [-17.89, -33.16],
                [-12.9, -33.16]],
     'surface': 'plaza'},
)


# Along each edge, six low supports alternate with the lifted tips of the shell.
# The transverse span at the sanctuary interrupts the 7.2 m rhythm of the nave.
EDGE = [
    (-34.8, 9.26, 4.83), (-25.8, 16, 17.43), (-22.2, 14.16, 3.07),
    (-18.6, 16, 17.67), (-15, 14.16, 3.07),
    (-11.4, 16, 17.67), (-7.8, 14.16, 3.07),
    (-4.2, 16, 17.67), (-.6, 14.16, 3.07),
    (3, 16, 17.61), (6.6, 14.16, 3.07),
    (13.6, 20.74, 17.98), (20.6, 14.16, 3.07),
    (25.8, 15.97, 17.32), (34.8, 7.82, 3.19),
]
ROOF = "dec896"
FASCIA = "f8eed9"
PIER = "eee1c4"
PLINTH = ashlar("c9bba7")
GRILLE = metal("918778")
RED = brick("955442")
DARK = "3d3834"
PANE = glass("49515c")
AMBER = warm("ad8149")


def membrane(m, sign, k):
    """Straight generators between each length of ridge and a diagonal eave."""
    y0, x0, h0 = EDGE[k]
    y1, x1, h1 = EDGE[k+1]
    a, b = (sign*x0, y0, h0), (sign*x1, y1, h1)
    n = 8 if m.detail else 3

    def point(i, j):
        u, v = i/n, j/n
        x = sign*(x0+(x1-x0)*v)*u
        y = y0+(y1-y0)*v
        # Four corner heights define a ruled saddle. Reverse its twist on the
        # other side of every valley to keep a continuous, folded ridge.
        ridge = 18-.38*((k%2)*(1-v)+((k+1)%2)*v)
        z = ridge*(1-u)+(h0+(h1-h0)*v)*u
        return x, y, z

    for i in range(n):
        for j in range(n):
            quad = [point(i, j), point(i+1, j), point(i+1, j+1), point(i, j+1)]
            if sign < 0:
                quad.reverse()
            m.quad(*quad, ROOF)
    m.beam(a, b, .171, FASCIA, n=4)
    if m.detail and k%2:
        m.beam(point(0, 0), point(n, 0), .11, FASCIA, n=4)
    return a, b


def screen(m, a, b, sign, index):
    """Inclined upper glazing above a solid folded plinth."""
    if sign < 0:
        a, b = b, a
    w = m.wall(a[:2], b[:2])
    s = w.length/2
    z = 2.77
    w.box(s, 0, w.length+.07, .26, z, PLINTH, -.14)
    w.box(s, z, w.length+.09, .34, .23, FASCIA, -.08)
    def hi(t):
        return a[2]*(1-t)+b[2]*t
    def at(t, height, offset):
        return w.pt(t*w.length, height, offset)
    m.quad(at(0, 3, -.11), at(1, 3, -.11), at(1, b[2], -.11), at(0, a[2], -.11), PANE)
    # Secondary ribs meet the roof directly, alternating with narrow strips
    # of warm glazing. Only the glass is emissive.
    up = 1 if b[2]>a[2] else 0
    foot = 1-up
    m.beam(at(.47, 3.03, .11), at(up, hi(up)-.13, .055), .22, PIER, n=4)
    m.beam(at(foot, 3.01, .11), at(up, hi(up)-.12, .08), .26, PIER, n=4)
    if m.detail:
        for j in range(1, 6):
            t = j/6
            h = hi(t)-3.12
            if h<.19:
                continue
            w.panel(t*w.length, 3.09, .059, h, GRILLE, -.04)
            if (index+j)%4==1 and h>2:
                lower = min(hi(t), hi(t+.145))-.34
                if lower>3.12:
                    w.panel((t+.076)*w.length, 3.11, .132*w.length, lower-3.11, AMBER, -.07)
        for j in range(1, 5):
            h = 3+2.43*j
            t = (h+.12-a[2])/(b[2]-a[2])
            if 0<t<1:
                w.panel(w.length*(t+up)/2, h, w.length*abs(t-up), .069, GRILLE, -.04)
    if index%4==0:
        m.light(*w.pt(s, 1.37, .78), 5.96, "f6cb8f")


def truss(m, front):
    y, d, z = EDGE[0 if front else -1]
    w = m.wall((-d, y), (d, y)) if front else m.wall((d, y), (-d, y))
    if not front:
        w.box(d, 0, 2*d, .42, z, PLINTH, -.19)
    m.tri(w.pt(0, z, -.13), w.pt(d*2, z, -.13), w.pt(d, 18, -.13), PANE)
    for u in (0, 2*d):
        m.beam(w.pt(u, z), w.pt(d, 18), .216, FASCIA, 4)
    for j in range(-2, 3):
        s = d+.39*d*j
        height = (18-z)*(1-abs(j)*.39)
        for a in (-1, 1):
            u = s+d*.195*a
            m.beam(w.pt(u, z, .26), w.pt(s, height+z-.06, .08),
                   .39 if not j else .29, PIER, 4, r2=.21)
    for j in range(-10, 11):
        h = (18-z)*(1-(abs(j)+.45)/10.58)
        if h<.3:
            continue
        s = d+j*.094*d
        if m.detail:
            w.panel(s, z, .067, h, GRILLE, -.046)
            if j%3==1:
                for k in range(1, int(h/1.66)):
                    w.panel(s+.046*d, z+k*1.66, .094*d, .063, GRILLE, -.04)
        if j%4 in (0, 1) and h>.69:
            w.panel(s+.042*d, z+.05, .077*d, h-.36, AMBER, -.081)
    if front:
        w.panel(d, 1.31, 2*d, z-1.31, glass("586973"), -.12)
        for k in (-1, 0, 1):
            s = d+4.61*k
            w.panel(s, 1.31, 3.31, 2.82, DARK, .07)
            w.panel(s, 1.31, 2.97, 2.57, "774e3a", .15)
            w.panel(s, 1.31, .085, 2.51, FASCIA, .19)
            if m.detail:
                for a in (-1, 1):
                    w.panel(s+.65*a, 2.25, .29, .31, AMBER, .19)
            m.light(*w.pt(s, 2.93, .96), 6.12, "ffe1a4")
        w.box(d, 4.67, 20.66, 3.88, .22, FASCIA, 1.68, "ddceb8")
        for sign in (-1, 1):
            m.column(*w.xy(d+3.22*sign, 1.59), 1.31, .18, 3.36, FASCIA, 8)
            w.box(d+8.43*sign, 1.31, .23, 3.85, 3.37, "738180", 1.68)
        for i in range(8):
            w.box(d, 0, 20.07+.19*i, .58, 1.31*(8-i)/8, PLINTH, .15+.54*i, "e7d8bf")
        if m.detail:
            for side in (-1, 1):
                s = d+5.36*side
                for out, h in ((.99, 1.07), (3.72, .33)):
                    m.column(*w.xy(s, out), h, .053, .98, GRILLE, 6)
                m.beam(w.pt(s, 2.05, .99), w.pt(s, 1.31, 3.72), .074, GRILLE, 6)
    else:
        for sign in (-1, 1):
            w.box(d+sign*4, .21, 1.34, .23, 2.44, DARK, .16)
        m.light(*w.pt(d, 3, 1.2), 8.31, "ffda94")


def pylon(m, sign):
    """Tapered brick shafts with a vertical slot for the four bells."""
    x, y = sign*10.33, -34.17
    m.prism(rectangle(x, y, 3.09, 3.32), 0, 17.73, RED,
            roof=rectangle(x, y, 2.12, 2.92))
    for j in (-1, 1):
        m.prism(rectangle(x, y+j*1.16, 2.12, .61), 17.73, 24.97, RED,
                roof=rectangle(x, y+j*1.16, 1.72, .55))
    m.box(x, y, 24.97, 1.72, 2.88, 1.38, FASCIA)
    m.box(x, y-.16, 26.35, .143, .14, 3.35, DARK, bottom=False)
    m.box(x, y-.16, 28.36, 2.07, .16, .16, DARK)
    if m.detail:
        for j in range(4):
            z = 18.21+1.76*j
            m.box(x, y, z+1.13, .38, 2.49, .14, DARK)
            m.lathe(x, y, [(.55, z), (.53, z+.12), (.34, z+.44),
                           (.28, z+.91), (.12, z+1.18)], brass("b89257"), 9)
            m.column(x, y, z-.19, .063, .63, DARK, n=5)
        for j in range(5):
            z = 2.67+2.97*j
            m.box(x+sign*(1.56-z*.027), y-.21, z, .16, .29, .51, DARK)
    else:
        m.box(x, y, 17.73, .74, 1.82, 7.24, DARK)
    m.light(x+1.61*sign, y-1.94, 2.06, 13.82, "ffca8a")


def build(m):
    for sign in (-1, 1):
        for j in range(len(EDGE)-1):
            a, b = membrane(m, sign, j)
            screen(m, a, b, sign, j)
        for y, x, z in EDGE[2:-1:2]:
            m.box(sign*x, y, 0, .68, .61, z, PIER)
        pylon(m, sign)
    truss(m, True)
    truss(m, False)
