"""Basílica y Parroquia de la Purísima Concepción · Monterrey, Nuevo León."""
from math import sqrt

from art import ashlar, glass, lit_stone, rectangle, warm


PLACE = dict(
    name='Basílica y Parroquia de la Purísima Concepción',
    at=[-100.32632382, 25.66974722],
    angle=81.8,
    group='building',
    view=[-0.75, -5.28, 15.51, 19.27, 59, -110],
    detail=123,
    replace=[[[-10.25, -26.45], [9.7, -26.45], [9.7, -17.3], [16.4, -17.3], [16.4, 1.6],
      [22.55, 1.6], [22.55, 20.4], [10.55, 20.4], [10.55, 24.7], [6.2, 26.9], [-6.2, 26.9],
      [-10.3, 24.6], [-10.3, 20.4], [-19.9, 20.4], [-19.9, 1.6], [-10.25, 1.6]],
     [[-12.2, -31.35], [-5.8, -31.35], [-5.8, -26.9], [-12.2, -26.9]]],
    lot={'ground': [[-13.9, -33], [-3.4, -33], [-3.4, -30.9], [11.6, -30.9], [11.6, -19],
                [19.3, -19], [19.3, -0.7], [24.1, -0.7], [24.1, 21.6], [14.8, 21.6],
                [14.8, 28.1], [-12.5, 28.1], [-12.5, 21.6], [-21.1, 21.6], [-21.1, 0],
                [-13.9, 0]],
     'surface': 'plaza'},
)


X, Y = -.47, 10.94
H = 19.48
NAVE, CROSSING = 8.08, 8.35
END = -29.64
SHELL = "e7dcc5"
REVEAL = "f7eee0"
GREY = "b5a692"
ROCK = ashlar("95836d")
WEATHERED = ashlar("9d8b71")
FRAME = "dfd7c6"
WOOD = "71422d"


def span(m, center, tangent, radius):
    x, y = center
    i, j = tangent
    return m.wall((x-radius*i, y-radius*j), (x+radius*i, y+radius*j))


def arched_end(w, height, inset, material, steps):
    """Fill a parabolic end with triangles at the two feet."""
    m = w.model
    def rim(i):
        t = 2*i/steps-1
        return w.pt((t+1)*w.length/2, height*(1-t*t), -inset)
    for j in range(steps):
        a, b = rim(j), rim(j+1)
        if j == 0:
            m.tri(a, (*b[:2], 0), b, material)
        elif j == steps-1:
            m.tri((*a[:2], 0), b, a, material)
        else:
            m.quad((*a[:2], 0), (*b[:2], 0), b, a, material)


def shell(w, length, other_radius, inset, kind):
    """Clip each barrel to two equal-height valleys at the crossing."""
    m = w.model
    n = 36 if m.detail else 14
    r = w.length*.5
    def point(index, depth=0, inside=False):
        u = 2*index/n-1
        x = r+u*(r-.53 if inside else r)
        z = (H-.58 if inside else H)*(1-u*u)
        # Bow the sanctuary end out from the line of the two altar doors.
        if kind == "apse" and depth == 0:
            depth = 4.33*u*u
        return w.pt(x, z, -depth)
    for i in range(n):
        a, b = point(i), point(i+1)
        c = point(i+1, length-other_radius*abs(2*(i+1)/n-1))
        d = point(i, length-other_radius*abs(2*i/n-1))
        m.quad(a, b, c, d, SHELL)
        if inset > 0:
            u, v = point(i, 0, True), point(i+1, 0, True)
            m.quad(u, v, b, a, REVEAL)
            m.quad(v, u, point(i, inset, True), point(i+1, inset, True), REVEAL)
    if kind == "apse":
        for i in range(n):
            a, b = point(i), point(i+1)
            first, last = (*a[:2], 0), (*b[:2], 0)
            if i == 0:
                m.tri(a, last, b, ROCK)
            elif i == n-1:
                m.tri(first, b, a, ROCK)
            else:
                m.quad(first, last, b, a, ROCK)
        return
    interior = m.wall(w.xy(.53), w.xy(w.length-.53))
    front = kind == "portal"
    end = glass("ad8752") if front else glass("657879")
    arched_end(interior, H-.58, inset, end, n)
    screen(interior, H-.58, inset, front, kind == "north")


def screen(w, h, inset, front, north):
    """Taper the mullions and horizontal rails to fit the reveal."""
    m = w.model
    c = w.length/2
    nx = 8 if front else 10
    ny = 9 if front else 7
    dx, dz = w.length/nx, h/ny
    for j in range(ny):
        k = (j+1)*dz
        if j < ny-1:
            width = 2*c*sqrt(1-k/h)
            w.panel(c, k-.083, width, .142, FRAME, .12-inset)
        for i in range(nx):
            s = dx*(i+.5)
            if abs(s-c)+.44*dx > c*sqrt(1-(j+.92)/ny):
                continue
            if front and j < 2:
                continue
            if (2*i+3*j+int(north)) % (5 if front else 9) == 1:
                w.panel(s, j*dz+.1, dx-.2, dz-.2,
                        warm("d2a762" if front else "978361"), .065-inset)
    for i in range(1, nx):
        t = 2*i/nx-1
        height = h*(1-t*t)
        w.box(i*dx, 0, .14 if m.detail else .19, .23, height, FRAME, .13-inset)
    if front:
        w.box(c, 0, .56, .71, h-.04, lit_stone("eee1c6"), .34-inset)
        w.box(c, 10.26, 9.83, .82, .47, FRAME, .41-inset)
        w.box(c, 3.45, 13.38, 1.15, .26, FRAME, .48-inset)
        for sign in (-1, 1):
            s = c+sign*3.31
            w.panel(s, .18, 5.78, 3.24, WOOD, .19-inset)
            w.box(s, 0, .3, .41, 15.1, FRAME, .26-inset)
            if m.detail:
                for k in (-2, -1, 0, 1, 2):
                    w.panel(s+k*1.09, .37, .89, 2.72, "90573c", .25-inset)
            m.light(*w.pt(s, 6.1, 1.3-inset), 10.8, "ffce86")
    elif m.detail:
        w.box(c, 0, w.length, .17, 1.1, GREY, .2-inset)
        w.panel(c, .2, 3.32, 3.08, WOOD, .23-inset)


def chapel(m, side, y):
    """A low stone-filled transverse arch under each side of the nave."""
    w = span(m, (X+side*10.07, y), (0, side), 3.03)
    height = 10.49
    n = 16 if m.detail else 6
    arched_end(w, height, .24, ROCK, n)
    def at(i, depth, inside=False):
        u = 2*i/n-1
        return w.pt(3.03+u*(2.69 if inside else 3.03),
                    (height-(.59 if inside else 0))*(1-u*u), -depth)
    for i in range(n):
        a, b = at(i, 0), at(i+1, 0)
        m.quad(a, b, at(i+1, 5), at(i, 5), SHELL)
        m.quad(at(i, 0, True), at(i+1, 0, True), b, a, REVEAL)
        if m.detail:
            m.quad(at(i+1, 0, True), at(i, 0, True), at(i, .24, True),
                   at(i+1, .24, True), GREY)


def tower(m):
    x, y = -10.1, -27.94
    width, depth = 4.64, 6.32
    # A cut through the upper, inner corner exposes the six belfry louvres.
    m.box(x, y, 0, width, depth, 35.03, WEATHERED, bottom=False)
    m.box(x-1.03, y, 35.03, 2.58, depth, 7.55, WEATHERED)
    m.box(x+1.29, y-2.76, 35.03, 2.06, .8, 7.55, WEATHERED)
    m.box(x+1.29, y+2.76, 35.03, 2.06, .8, 7.55, WEATHERED)
    m.box(x, y, 42.58, width, depth, .42, WEATHERED, top=GREY)
    for i in range(6):
        m.box(x+1.56, y, 35.48+i*1.11, 2.51, 5.38, .155, "dfd8c8")
    front, right, back, left = m.walls(rectangle(x, y, width, depth))
    for i in range(8):
        z = 4.04+i*3.71
        for w in (front, back):
            w.panel(w.length/2, z, .21, 1.32, "312d2b", .06)
        if m.detail:
            for w in (right, left):
                for sign in (-1, 1):
                    w.panel(w.length/2+sign*1.31, z, .17, 1.19, "423732", .065)
    m.box(x+1.04, y, 43, .47, .42, 3, REVEAL)
    m.box(x+1.04, y, 44.62, 2.52, .47, .39, REVEAL)
    m.light(x, y-4.61, 3.21, 19.82, "ffd38a")
    m.light(x-3.12, y-.91, 5.11, 12.6, "ffdb9e")


def sacristy(m):
    # The low volumes are kept below the crossing and clear of the plaza.
    m.box(12.88, -8.93, 0, 6.69, 16.51, 7.17, "cabea9", top="ad9c87", bottom=False)
    m.box(11.51, .55, 0, 4.05, 2.6, 7.17, GREY, bottom=False)
    w = m.wall((16.225, -17.185), (16.225, -.675))
    for i in range(5):
        s = 1.96+i*3.14
        w.panel(s, 1.31, 1.23, 2.04, glass("585956"), .09)
        w.panel(s, 4.62, 1.23, 1.86, warm("998266") if i == 1 else glass("585956"), .09)
    if m.detail:
        w.box(w.length/2, 6.87, w.length+.21, .52, .31, FRAME, .085)
        for i in range(3):
            m.box(13.85, -4.77-3.24*i, 7.17, 1.67, 1.52, .49, "c6c2b7", top="dfdccb")
    for sign in (-1, 1):
        x = X+sign*7.33
        m.box(x, 21.14, 0, 5.04, 5.12, 7.21, ROCK, top=GREY, bottom=False)
        w = span(m, (x, 23.7), (-1, 0), 2.52)
        w.panel(2.31, .13, 1.42, 2.65, WOOD, .09)
        w.panel(2.31, 3.21, 1.42, .75, glass("596366"), .09)
        w.box(2.31, 2.9, 1.92, .77, .13, FRAME, .37)


def build(m):
    shell(span(m, (X, END), (1, 0), NAVE), Y-END, CROSSING, 4.89, "portal")
    shell(span(m, (X, 26.75), (-1, 0), NAVE), 26.75-Y, CROSSING, 0, "apse")
    shell(span(m, (-19.86, Y), (0, -1), CROSSING), X+19.86, NAVE, 1.35, "south")
    shell(span(m, (22.52, Y), (0, 1), CROSSING), 22.52-X, NAVE, 1.35, "north")
    for side in (-1, 1):
        for i in range(4):
            chapel(m, side, -20.67+i*6.28)
    m.box(X, -27.47, 0, 14.96, 5.67, .14, GREY, bottom=False)
    sacristy(m)
    tower(m)
