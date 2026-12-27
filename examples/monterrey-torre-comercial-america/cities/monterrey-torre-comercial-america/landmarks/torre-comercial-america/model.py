"""Torre Comercial América · San Pedro Garza García, Nuevo León."""
from math import cos, pi, sin
from art import curtain, glass, glow, metal, scale, silvered, warm


PLACE = dict(
    name='Torre Comercial América',
    at=[-100.3330386, 25.6483874],
    angle=-21.8,
    group='building',
    view=[-2.07, 3.02, 61.24, 18.15, 60, -2.2],
    detail=87,
    replace=[[[-26, -21.4], [26, -20.1], [26.5, 21.6], [-26, 21.6]]],
    lot={'ground': [[27.09, -21.17], [27.61, 22.7], [-27.1, 22.7], [-27.1, -22.53]],
     'surface': 'plaza'},
)


GRANITE = "b29480"
LIGHT = "d5b9a1"
BRONZE = metal("ac8465")
RIB = "775c52"
DEEP = glass("243b49")
SPANDREL = silvered("536779")


def square(r, cut):
    a = r-cut
    return [(-a, -r), (a, -r), (r, -a), (r, a), (a, r), (-a, r), (-r, a), (-r, -a)]


def podium(m):
    # The southern terrace ends before the taller parking building at the rear.
    apron = [(-25.26, -20.97), (25.48, -19.75), (25.68, 21.01), (-25.42, 21.01)]
    m.prism(apron, 0, 13.55, GRANITE, "b9b1a6")
    for i, wall in enumerate(m.walls(apron)):
        n = 9 if i % 2 == 0 else 7
        mid = wall.length/2
        step = (wall.length-1.6)/n
        for k in range(n):
            s = .8+step*(k+.5)
            wall.panel(s, .36, step-1.12, 8.35, DEEP, .09)
            wall.panel(s, 9.9, step-1.12, 2.16, SPANDREL, .09)
            if m.detail:
                wall.panel(s, 4.8, step-1.12, .15, RIB, .15)
                for sign in (-1, 1):
                    wall.panel(s+sign*step*.12, .37, .16, 8.31, "76635a", .16)
        if m.detail:
            for j in range(n+1):
                wall.box(.8+step*j, 0, 1.03, .68, 9.4, LIGHT, out=.28)
        wall.box(mid, 8.75, wall.length+.28, .9, .44, LIGHT, out=.16)
        wall.box(mid, 12.89, wall.length+.52, 1.1, .68, "cfb398", out=.19)
        wall.panel(mid, 13.71, wall.length, .18, BRONZE, .16)
    front = m.walls(apron)[0]
    centre = front.length/2
    for s in (centre-5.44, centre, centre+5.44):
        front.panel(s, .09, 3.9, 8.51, warm("6c7776"), .22)
        front.box(s, 3.6, 4.46, .45, .33, RIB, out=.29)
        m.light(*front.xy(s, 1.2), 4.27, 8, "ffc277")
    front.box(centre, 8.08, 16.77, 2.15, .93, LIGHT, out=.19)
    for s in (centre-8, centre+8):
        front.box(s, 0, .97, 1.61, 8.36, GRANITE, out=.37)
        front.box(s, 0, 1.4, 1.87, .94, RIB, out=.31)
    # Low clerestory bays at the perimeter of the upper terrace.
    for x in (-21.3, 21.3):
        for y in (7.55, 14.75):
            m.box(x, y, 13.55, 4.65, 4.3, .69, "998576", top=SPANDREL)


def arch(m, wall):
    # Four true half-round headers stand clear of the hipped cap.
    n = 14 if m.detail else 8
    centre = wall.length/2
    def point(i, radius, offset):
        a = pi*i/n
        return wall.pt(centre+radius*cos(a), 121.5+radius*sin(a), offset)
    for i in range(n):
        m.tri(wall.pt(centre, 121.5, .12), point(i, 5.03, .12), point(i+1, 5.03, .12), SPANDREL)
        m.quad(point(i, 5, .24), point(i, 5.72, .24), point(i+1, 5.72, .24), point(i+1, 5, .24), LIGHT)
        m.quad(point(i, 5.72, .24), point(i, 5.72, -1.2), point(i+1, 5.72, -1.2), point(i+1, 5.72, .24), GRANITE)
        m.tri(wall.pt(centre, 121.5, -1.2), point(i+1, 5.72, -1.2), point(i, 5.72, -1.2), RIB)
    if m.detail:
        for z, w in ((122.27, 9.55), (123.36, 8.93), (124.45, 7.8), (125.54, 5.72)):
            wall.panel(centre, z, w, .126, "4a5254", .186)


def roof(m):
    base = square(15.6, 2.54)
    m.prism(base, 117.26, 121.76, SPANDREL, "81685c")
    for i, side in enumerate(m.walls(base)):
        mid = side.length/2
        if i % 2 == 0:
            arch(m, side)
            side.box(mid, 117.18, side.length+1.67, 2.02, .72, BRONZE, out=.22)
            side.box(mid, 120.95, side.length+1.29, 1.33, .51, LIGHT, out=.07)
            side.panel(mid, 119.27, side.length, .24, RIB, .09)
        if m.detail:
            for sign in (-1, 1):
                side.box(mid+sign*(mid-.2), 117.71, .5, .98, 4.54, "70574a", out=.34)
    # The roof is capped rather than pointed. Bronze seams run up the pitched faces.
    top = square(6.5, 1.43)
    m.prism(base, 121.75, 127.37, "67534a", "93877a", roof=top)
    if m.detail:
        for i in range(0, 8, 2):
            for j in (i, i+1):
                m.beam((*base[j], 121.86), (*top[j], 127.57), .21, LIGHT, 5)
        m.box(.1, -.1, 127.35, 7.22, 7.1, .65, RIB, top="aaa397")
        for x in (-3.3, 3.3):
            m.box(x, 0, 127.64, .4, 7.4, .35, BRONZE)
    else:
        m.box(0, 0, 127.37, 7.35, 7.35, .63, "928173")


def facade(m, wall):
    centre = wall.length/2
    # Recessed uninterrupted central glazing separates the horizontal granite strips.
    wall.panel(centre, 28.2, 9.35, 71.1, glass("4c6270"), .13)
    for side in (-1, 1):
        s = centre+side*8.96
        wall.box(centre+side*4.88, 13.64, .61, .72, 103.9, "59483e", out=.18)
        wall.box(centre+side*(centre-.4), 28.2, .81, .78, 89.4, RIB, out=.26)
        for k in range(20):
            z = 29.23+3.47*k
            wall.panel(s, z, 7.29, 1.01, GRANITE, .094)
            if m.detail:
                wall.panel(s, z+1.01, 7.29, .135, LIGHT, .18)
                if side < 0:
                    wall.panel(centre, z, 9.29, .13, "2a414a", .22)
        for dx in (5.4, 9.97, 13.02):
            t = centre+side*dx
            wall.box(t, 100.51, 1.12, 1.2, 16.9, BRONZE, out=.6)
            if m.detail:
                wall.panel(t, 100.77, .62, 16.32, glow("c89d6f"), 1.24)
                wall.box(t, 116.51, 1.72, 1.6, .6, LIGHT, out=.55)
                wall.box(t, 100.3, 1.51, 1.52, .64, GRANITE, out=.55)
        m.light(*wall.xy(centre+side*9.35, 1.4), 102.4, 7.9, "ffbe6d")
        wall.box(s, 97.12, 8.64, .67, 3.65, GRANITE, out=.27)
        for dx in (-2.55, 0, 2.55):
            wall.panel(s+dx, 97.87, 1.89, 2.22, DEEP, .67)
    wall.box(centre, 117.09, wall.length+.75, 1.9, .63, LIGHT, out=.37)
    for j in range(7):
        s = centre+(j-3)*4.16
        if j == 3:
            continue
        wall.box(s, 13.57, 1.22, 1.13, 14.62, BRONZE, out=.48)
        if m.detail:
            wall.box(s, 13.57, 1.74, 1.69, .82, LIGHT, out=.38)
            wall.panel(s, 14.6, .74, 13.14, glow("be966a"), 1.1)
    if m.detail:
        wall.row(12, 28.18, 69, .094, "62727a", out=.063)
        for i in range(29):
            wall.panel(centre, 14.13+i*3.56, wall.length-.01, .106, "3b4448", .07)
        wall.panel(centre, 18.07, wall.length, .64, LIGHT, .14)


def build(m):
    podium(m)
    shaft = square(16.19, 2.82)
    m.prism(shaft, 13.54, 117.51, curtain("3f5667"), "9d8772")
    for i, wall in enumerate(m.walls(shaft)):
        if i % 2 == 0:
            facade(m, wall)
        else:
            wall.panel(wall.length/2, 27.14, wall.length, 72.2, DEEP, .073)
            if m.detail:
                for z in (14.23, 17.91, 97.62, 100.33, 116.99):
                    wall.box(wall.length/2, z, wall.length+.43, 1.15, .54, GRANITE, out=.12)
    m.prism(scale(shaft, 1.07), 27.57, 28.22, GRANITE, LIGHT, bottom=True)
    m.prism(scale(shaft, 1.04), 100.28, 100.89, BRONZE, GRANITE, bottom=True)
    roof(m)
