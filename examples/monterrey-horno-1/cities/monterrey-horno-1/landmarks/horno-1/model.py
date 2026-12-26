"""Alto Horno No. 1 · Monterrey, Nuevo León."""
from math import cos, pi, sin, tau

from art import brick, circle, metal, rectangle


PLACE = dict(
    name='Alto Horno No. 1',
    at=[-100.28052924, 25.67622766],
    angle=8,
    group='building',
    view=[-1.13, 1.03, 23.05, 19.43, 63, 14],
    detail=130,
    replace=[[[-19.2, -8.6], [9.5, -8.6], [9.5, -3.15], [-19.2, -3.15]],
     [[-21.9, 5.65], [-14.9, 5.65], [-14.9, 12.65], [-21.9, 12.65]],
     [[14, -3.8], [26, -3.8], [26, 9.4], [14, 9.4]]],
    lot={'ground': [[-22.8, -10.5], [10.5, -10.5], [14, -5.5], [27, -5.5], [27, 10.5],
                [23.5, 14], [13.2, 14], [10, 6.5], [4, 1], [-10, 1], [-13, 14],
                [-22.8, 14]],
     'surface': 'lawn'},
)


# The spacing and minor fittings are approximate. The three principal heights
# follow the published dimensions of the surviving ironworks.
SOOT = "29252a"
STEEL = "403c40"
GREY = metal("766967")
IRON = metal("4a484b")
BRICK = brick("b7563c")
TILE = brick("cf714c")
FLUE = (-18.4, 9.15)
HEARTH = (20, 2.8)
ROW = -5.86
STOVES = [-16.2, -10.5, -4.8, .9, 6.6]


def railings(m, x, y, z, radius, n):
    # Narrow open drum-top gallery, with two courses of guard rail.
    posts = circle(x, y, radius, n)
    for a, b in posts:
        m.beam((a, b, z-.05), (a, b, z+1.04), .063, SOOT, 4)
    for dz in (.56, 1.04):
        m.edge(posts, z+dz, .048, STEEL, 4)


def stack(m):
    x, y = FLUE
    m.box(x, y, 0, 7, 7, .42, "8d877b")
    m.box(x, y, .42, 6.81, 6.81, .41, TILE)
    m.box(x, y, .83, 6.64, 6.64, 7.79, BRICK)
    # Pyramidal shoulders between the square foot and tapering octagon.
    lower = [(x+a, y+b) for a, b in [(-3.12, -3.32), (3.12, -3.32), (3.32, -3.12),
                                     (3.32, 3.12), (3.12, 3.32), (-3.12, 3.32),
                                     (-3.32, 3.12), (-3.32, -3.12)]]
    foot = circle(x, y, 3.13, 8, -5*pi/8)
    m.sides(lower, 8.62, foot, 10.85, BRICK)
    m.column(x, y, 10.85, 3.13, 35.28, TILE, 8, 1.99, cap=False, phase=pi/8)
    for w in m.walls(rectangle(x, y, 6.64, 6.64)):
        w.arch(3.32, 1.72, 3.37, 5.09, "7b392c", .048, 8)
        w.arch(3.32, 1.72, 2.99, 4.85, brick("aa4d34"), .087, 8)
    for z, top, r, end, tint in ((46.13, 46.49, 2.12, 2.12, BRICK),
                                 (46.49, 48.45, 2.08, 2.08, TILE),
                                 (48.45, 48.99, 2.08, 2.33, BRICK),
                                 (48.99, 49.46, 2.34, 2.34, TILE),
                                 (49.46, 50, 2.17, 2.17, BRICK)):
        m.column(x, y, z, r, top-z, tint, 8, end, cap=SOOT if top == 50 else tint,
                 phase=pi/8)
    for i in range(8):
        a = pi/8+i*pi/4
        m.beam((x+3.13*cos(a), y+3.13*sin(a), 10.84),
               (x+1.99*cos(a), y+1.99*sin(a), 46.19), .104, "5f3b30", 4)
    if m.detail:
        for j in range(19):
            z = 11.47+j*1.88
            r = 3.16-1.14*(z-10.85)/35.28
            m.column(x, y, z, r, .063, "8d4d3e", 8, cap=False, phase=pi/8)
        for w in m.walls(circle(x, y, 2.08, 8, pi/8)):
            w.arch(w.length/2, 46.47, 1.15, 1.64, "9c4d39", .04, 6)
            w.arch(w.length/2, 46.47, .89, 1.47, TILE, .08, 6)
    m.light(x-3.97, y, 1.1, 16, "ff8147")
    m.light(x-3.21, y-.35, 29.7, 17, "ff8349")
    m.light(x, y-4.28, 3.4, 19, "ff6332")
    m.light(x, y-2.83, 47, 10, "fc6650")


def stove(m, x, i):
    # Riveted shells and narrower extensions. Shoulders meet the galleries.
    y = ROW
    n = 18 if m.detail else 10
    tint = ["52464a", "574a4b", "5a5051"][i%3]
    m.column(x, y, 0, 2.68, .43, "857973", n)
    m.column(x, y, .43, 2.55, 23.49, tint, n, cap=False)
    m.column(x, y, 23.92, 2.55, 1.14, IRON, n, 1.21, cap=False)
    m.column(x, y, 25.06, 1.21, 1.16, GREY, n, .88)
    m.column(x, y, 26.22, .79, 13.78, metal("544e50"), n, .67, cap=SOOT)
    m.column(x, y, 23.48, 2.9, .29, SOOT, n, cap=STEEL)
    m.column(x, y, 2.12, 2.63, .26, STEEL, n, cap=False)
    if m.detail:
        for j in range(11):
            m.column(x, y, 4.1+1.82*j, 2.582, .066, "342c2f", n, cap=False)
        for j in range(12):
            a = tau*j/12
            u, v = cos(a), sin(a)
            m.box(x+2.53*u, y+2.53*v, .4, .2, .11, 3.91, STEEL, a)
            m.beam((x+2.43*u, y+2.43*v, 22.91), (x+2.94*u, y+2.94*v, 23.48),
                   .063, SOOT, 4)
        railings(m, x, y, 23.77, 2.87, 12)
        for z, r in ((25.4, 1.2), (25.73, 1.13), (26.09, .99), (37, .77), (39.86, .72)):
            m.column(x, y, z, r, .124, STEEL, n, cap=False)
        for a in range(4):
            u, v = cos(pi*.25+a*pi*.5), sin(pi*.25+a*pi*.5)
            m.wire((x+2.84*u, y+2.84*v, 23.77), (x+.68*u, y+.68*v, 37.06), .022, SOOT)
    for dy in (-3, 3):
        m.light(x, y+dy, 1.63, 10.8, "ec0c48")
    m.light(x, y-.93, 26.39, 9.2, "ff285b")


def gallery(m):
    # Service landings bridge pairs of stoves on each side of the row.
    for x in STOVES[:-1]:
        for side in (-1, 1):
            y = ROW+side*1.96
            m.box(x+2.85, y, 23.55, 3.3, 1.03, .23, "766966")
            if m.detail:
                d = y+side*.51
                for u in (x+1.3, x+2.85, x+4.4):
                    m.box(u, d, 23.7, .1, .09, 1.12, STEEL)
                for z in (24.24, 24.81):
                    m.box(x+2.85, d, z, 3.18, .08, .09, STEEL)
    # Manifold behind the five stoves, with a downcomer and elbow.
    y = ROW+3.37
    m.rail([(-16.2, y, 25.03), (8.73, y, 25.03), (9.68, y, 24.67),
            (10.11, y, 23.89), (10.11, y, 1.4), (9.64, y, .65), (7.7, y, .65), (6.94, ROW+2.13, .65)],
           .5, IRON, 8)
    for x in STOVES:
        m.beam((x, y, 25.03), (x, ROW+.55, 25.03), .44, GREY, 8)
    if m.detail:
        for z in range(2, 24, 3):
            m.column(10.11, y, z, .58, .13, GREY, 8, cap=False)
        # Ladder on the outermost shell.
        for x in (6.22, 6.98):
            m.box(x, ROW-2.69, 4, .09, .11, 20.92, SOOT)
        for i in range(47):
            m.box(6.6, ROW-2.69, 4.1+i*.44, .85, .09, .07, STEEL)


def furnace(m):
    x, y = HEARTH
    # The furnace is elevated above the garden on a small masonry plinth.
    m.box(x, y, 0, 12, 13.2, 2.5, BRICK, top="8c806e")
    m.box(x, y, 2.49, 11.84, 13.04, .2, "8b9273")
    for j in range(10):
        m.box(x, -5.15+.166*j, 0, 3.4, .18, .268*(j+1), "a36346")
    # A grassy bank descends behind the exposed brickwork.
    m.quad((14.08, 9.25, 2.7), (25.92, 9.25, 2.7), (23.28, 13.69, .04),
           (14.14, 13.69, .04), "808e4c")
    for u, v in ((14.08, 14.14), (25.92, 23.28)):
        m.tri((u, 9.25, 2.7), (v, 13.69, .04), (u, 9.25, .04), BRICK)
    for dx in (-5.82, -1.8, 1.8, 5.82):
        m.box(x+dx, -3.86, 0, .38, .48, 2.75, "9a4c36")
    n = 18 if m.detail else 10
    # Open support ring under the narrow hearth.
    m.column(x, y, 2.65, 2.79, 3.87, "403934", n)
    for a, b in circle(x, y, 3.45, 8):
        m.column(a, b, 2.65, .23, 4.32, IRON, 6)
        m.column(a, b, 2.6, .36, .65, GREY, 6)
    m.column(x, y, 6.52, 4.6, .63, STEEL, n)
    # The two intersecting cones of the furnace are 24 m tall.
    m.column(x, y, 7.15, 3.42, 4.8, "68564c", n, 4.13, cap=False)
    m.column(x, y, 11.95, 4.13, 19.2, "745f51", n, 3.28, cap=SOOT)
    m.column(x, y, 30.46, 3.99, .35, STEEL, n)
    m.column(x, y, 31.15, 3.62, .36, SOOT, n)
    for z, r in ((7.2, 4.3), (11.95, 4.24), (20.4, 3.87), (27.8, 3.56)):
        m.column(x, y, z, r, .23, IRON, n, cap=False)
    if m.detail:
        for z, r in ((7.15, 4.5), (30.81, 3.94)):
            railings(m, x, y, z, r, 14)
        for j in range(13):
            z = 8.12+1.72*j
            r = 4.19-abs(11.95-z)*(.148 if z < 11.95 else .0442)
            m.column(x, y, z, r, .14, "392c2b", n, cap=False)
        for j in range(9):
            a = tau*j/9
            path = [(x+r*cos(a), y+r*sin(a), z) for r, z in
                    [(3.57, 7.2), (4.21, 11.95), (3.37, 30.6)]]
            m.rail(path, .104, "3c3430", 5)
            for k in range(4):
                r = 4.15-k*.22
                m.box(x+r*cos(a), y+r*sin(a), 13.5+k*4.46, .26, .37, .46, SOOT, a)
        for j in range(5):
            m.box(x, -3.81, .19+j*.47, 11.8, .07, .08, "d47650")
        for a, b in circle(x, y, 3.41, 8):
            m.beam((a, b, 6.52), (a, b, 8.24), .17, GREY, 6)
            m.beam((a, b, 7.57), (x+(a-x)*1.16, y+(b-y)*1.16, 8.7), .15, IRON, 6)
        m.column(x, y, 31.49, 3.58, .14, GREY, 18, cap="241f22")
    m.light(x-4.42, y, 10, 13, "f56d38")
    m.light(x+1, y-4.78, 5.9, 14, "ff6437")
    m.light(x+1.8, y+3.23, 29, 11, "ff733b")


def crossing(m):
    # Elevated pipe bridge and the rising flight to the rim of the vessel.
    a, b, c = (7, -4, 23.7), (11.7, -1.5, 23.7), (16.81, 1.27, 30.75)
    d = (16.81, 1.27, 23.7)
    m.beam((6.55, -3.39, 22.82), (17.5, 2.31, 22.82), .32, GREY, 8)
    for u, v in ((a, d), (b, c)):
        x0, y0, z0 = u
        x1, y1, z1 = v
        for h in (0, -.23):
            m.quad((x0-.37, y0+.61, z0+h), (x0+.37, y0-.61, z0+h),
                   (x1+.37, y1-.61, z1+h), (x1-.37, y1+.61, z1+h), STEEL)
        for s in (-1, 1):
            x, y = .32*s, -.6*s
            m.beam((x0+x, y0+y, z0-.17), (x1+x, y1+y, z1-.17), .18, IRON, 4)
            for h in ((.53, 1.04) if m.detail else (1.04,)):
                m.beam((x0+x, y0+y, z0+h), (x1+x, y1+y, z1+h), .061, GREY, 4)
            for j in range(8 if m.detail else 4):
                k = j/(7 if m.detail else 3)
                xx, yy = x0+(x1-x0)*k+x, y0+(y1-y0)*k+y
                m.box(xx, yy, z0+(z1-z0)*k-.18, .11, .11, 1.26, STEEL)
        if m.detail and z1 > z0:
            for j in range(20):
                k = j/20
                m.box(x0+(x1-x0)*k, y0+(y1-y0)*k, z0+(z1-z0)*k, .38, 1.39, .15,
                      GREY, .49)


def build(m):
    stack(m)
    for i, x in enumerate(STOVES):
        stove(m, x, i)
    gallery(m)
    furnace(m)
    crossing(m)
