"""Catedral Metropolitana de Monterrey · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, brass, circle, glass, lit_stone, metal, pavers, rectangle


PLACE = dict(
    name='Catedral Metropolitana de Monterrey',
    at=[-100.309532, 25.665688],
    angle=-97.5,
    group='building',
    view=[0.95, -7.28, 8.52, 19.14, 58.0, 122.0],
    detail=123,
    replace=[[[-11.65, -28.75], [12.5, -28.75], [12.5, -3.5], [15.65, -3.5], [15.65, 20.95],
      [12.6, 20.95], [12.6, 30.7], [-15, 30.7], [-15, 0.15], [-12.7, 0.15], [-12.7, -15.1],
      [-11.65, -15.1]]],
    lot={'ground': [[-15.8, -42.7], [14.9, -42.7], [14.9, -4], [17.15, -4], [17.15, 22.6],
                [14.9, 22.6], [14.9, 32.4], [-16.55, 32.4], [-16.55, -3.3], [-15.8, -3.3]],
     'surface': 'plaza'},
)


WALL = "ebd8b2"
IVORY = "f4e6c7"
SOFFIT = "bda07d"
CARVING = ashlar("c5a281")
TRIM = "966e53"
DARK = "574238"
PANE = glass("48464b")
IRON = metal("51453c")
FRONT = -28.34
C = .44
NORTH, SOUTH = -7.68, 8.59


def cross(m, x, y, z, h, a, tint):
    m.box(x, y, z, a, a, h, tint)
    m.box(x, y, z+.61*h, h*.62, a+.035, a, tint)


def pinnacle(m, x, y, z, r=.2):
    m.box(x, y, z, 2.2*r, 2.2*r, 1.8*r, SOFFIT, bottom=False)
    m.column(x, y, z+1.8*r, 1.24*r, 1.52*r, IVORY, 6, upper=.57*r)
    m.column(x, y, z+3.32*r, .76*r, 2.21*r, TRIM, 5, upper=.21*r)


def passage(w, s, z, r, h, lintel, thickness, n):
    """A genuinely open arch with shaded soffit and two masonry faces."""
    m = w.model
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        def rim(t, inward, top=False):
            return w.pt(s+r*cos(t), lintel if top else z+h-r+r*sin(t), -inward)
        p, q = rim(a, 0), rim(b, 0)
        d, e = rim(a, thickness), rim(b, thickness)
        m.quad(q, p, rim(a, 0, True), rim(b, 0, True), IVORY)
        m.quad(d, e, rim(b, thickness, True), rim(a, thickness, True), SOFFIT)
        m.quad(p, q, e, d, CARVING)


def bell(w, s, z, scale):
    """Bronze casting and yoke, entirely within the arch."""
    m = w.model
    if not m.detail:
        return
    w.box(s, z, 2.39*scale, .25, .19, DARK, -.38)
    x, y = w.xy(s, -.38)
    m.lathe(x, y, [(.61*scale, z-1.59*scale), (.6*scale, z-1.49*scale),
                   (.4*scale, z-1.16*scale), (.32*scale, z-.36*scale),
                   (.09*scale, z)], brass("927242"), 7)
    m.column(x, y, z-1.69*scale, .098, .57, DARK, 5)


def belfry(m):
    x, y = SOUTH, -24.35
    for k in range(3):
        width, z = 6.64-.22*k, 12.86+6.03*k
        opening = 1.98-.105*k
        half = width/2
        m.box(x, y, z, width+.56, width+.56, .29, TRIM, top=IVORY)
        m.box(x, y, z+.29, width+.31, width+.31, .46, WALL)
        if m.detail:
            # The corner piers are shared by the four faces.
            post = half-1.26-opening/2
            for sx in (-1, 1):
                for sy in (-1, 1):
                    m.box(x+sx*(half-post/2), y+sy*(half-post/2), z+.74,
                          post, post, 4.84, WALL, top=False, bottom=False)
        for w in m.walls(rectangle(x, y, width, width)):
            if m.detail:
                w.box(half, z+.74, 2.52-opening, .89, 4.84, IVORY, -.445)
                for delta in (-half+.32, -half+.83, 0, half-.83, half-.32):
                    u = half+delta
                    m.column(*w.xy(u, .095), z+1, .21, 3.68, IVORY, n=7, upper=.174)
                    for level in (.73, 4.67):
                        w.box(u, z+level, .49, .44, .29, SOFFIT, .14)
                for sign in (-1, 1):
                    u = half+sign*1.26
                    passage(w, u, z+.75, opening/2, 3.78, z+5.58, .74, 8)
                    bell(w, u, z+3.67, .93-.1*k)
                    w.box(u, z+4.85, .48, .28, .53, CARVING, .1)
                    w.panel(u, z+5.03, .23, .19, IVORY, .27)
                w.box(half, z+5.46, width+.37, .43, .14, TRIM, .13)
            else:
                w.panel(half, z+.75, width, 4.83, WALL, 0)
                for a in (-1.26, 1.26):
                    w.arch(half+a, z+.75, opening, 3.84, DARK, .07, 5)
                w.box(half, z+5.16, width+.27, .36, .29, SOFFIT, .14)
        m.box(x, y, z+5.58, width+.51, width+.51, .45, IVORY)
    z = 30.95
    if m.detail:
        for a, b in rectangle(x, y, 5.8, 5.8):
            pinnacle(m, a, b, z, .32)
    drum = circle(x, y, 3.11, 8, pi/8)
    m.prism(drum, z, z+1.78, WALL)
    for w in m.walls(drum):
        c = w.length/2
        if m.detail:
            for a in (-.95, .95):
                w.box(c+a, z, .27, .23, 1.71, IVORY, .1)
            for j in range(12):
                def p(i):
                    return w.pt(c+.46*cos(i*pi/6), z+.84+.46*sin(i*pi/6), .08)
                m.tri(w.pt(c, z+.84, .08), p(j), p(j+1), SOFFIT)
        else:
            w.panel(c, z+.54, .67, .67, SOFFIT)
    m.column(x, y, z+1.78, 3.22, .3, TRIM, 8, phase=pi/8)
    # Alternate ribs on the domical cap catch late light.
    profile = [(2.92, 33.03), (2.63, 34.4), (1.95, 35.36), (1.14, 36.14)]
    m.lathe(x, y, profile, IVORY, 32 if m.detail else 12)
    if m.detail:
        for a, b in circle(0, 0, 1, 20):
            roof = [(x+r*a, y+r*b, h) for r, h in profile]
            for p, q in zip(roof, roof[1:]):
                m.beam(p, q, .066, SOFFIT, n=4)
    m.column(x, y, 36.14, 1.39, .35, TRIM, n=8, phase=pi/8)
    for w in m.walls(rectangle(x, y, 1.86, 1.86)):
        if m.detail:
            w.box(.21, 36.49, .42, .42, 2.52, WALL, -.21)
            passage(w, .93, 36.49, .51, 2.17, 39.01, .4, 5)
        else:
            w.panel(.93, 36.49, 1.86, 2.52, WALL, 0)
            w.panel(.93, 36.49, .97, 1.91, DARK)
    m.box(x, y, 39.01, 2.36, 2.36, .28, SOFFIT)
    m.column(x, y, 39.29, 1.07, .77, IVORY, 8, upper=.23)
    cross(m, x, y, 40.06, 2.44, .16, IRON)
    for sign in (-1, 1):
        m.light(x+sign*3.36, y-4.38, 15.59, 10.27, "ffd18b")


def clock(m):
    x, y = NORTH, -24.46
    w = m.wall((x-3.59, FRONT), (x+3.59, FRONT))
    m.box(x, y, 12.86, 7.18, 7.76, 6.77, WALL, bottom=False)
    if m.detail:
        w.clock(3.59, 16.34, 1.38, .11, face=lit_stone("f4e5c8"), ink=DARK)
    else:
        for i in range(12):
            def pt(j):
                return w.pt(3.59+1.33*cos(j*pi/6), 16.34+1.33*sin(j*pi/6), .12)
            m.tri(w.pt(3.59, 16.34, .12), pt(i), pt(i+1), IVORY)
        w.panel(3.59, 16.34, .18, .99, DARK, .17)
        w.panel(3.99, 16.34, .88, .19, DARK, .17)
    for a in (-1, 1):
        w.box(3.59+3.18*a, 12.86, .5, .39, 9.44, IVORY, .14)
        if m.detail:
            w.box(3.59+2.15*a, 12.86, .17, .27, 6.63, SOFFIT, .06)
        side = m.wall((x+3.59*a, y-3.88*a), (x+3.59*a, y+3.88*a))
        side.arch(3.88, 14.1, 2.11, 3.21, SOFFIT)
        side.arch(3.88, 14.1, 1.65, 2.87, PANE, .1)
    w.box(3.59, 19.38, 7.41, .96, .25, TRIM, -.2)
    # The center bell sits above its two companions.
    for offset in (-1, 0, 1):
        s = 3.59+1.79*offset
        z = 19.63 if offset else 20.47
        if not offset:
            w.box(s, 19.63, 1.15, .72, .84, WALL, -.36)
        w.box(s-.9, 19.63, .62, .72, 2.76, IVORY, -.36)
        passage(w, s, z, .59, 2.03, z+2.76, .72, 7 if m.detail else 3)
        bell(w, s, z+1.53, .55)
    w.box(6.28, 19.63, .62, .72, 2.76, IVORY, -.36)
    for k in (-1, 1):
        w.box(3.59+k*.9, 22.39, .62, .72, .84, WALL, -.36)
        w.box(3.59+k*2, 22.39, 3.15, .96, .25, TRIM, -.36)
        m.beam(w.pt(3.59+k*1.57, 22.65, -.27), w.pt(3.59, 23.91, -.27),
               .24, SOFFIT, n=4)
        if m.detail:
            for u in (1.55, 3.3):
                pinnacle(m, *w.xy(3.59+k*u, -.27), 22.57, .22)
    m.tri(w.pt(2.78, 23.22), w.pt(4.4, 23.22), w.pt(3.59, 23.88), WALL)
    cross(m, x, FRONT+.26, 23.8, .96, .12, TRIM)


def portal(m):
    w = m.wall((C-4.5, FRONT-.13), (C+4.5, FRONT-.13))
    c = 4.5
    w.box(c, 0, 9, .65, 12.93, CARVING, -.325)
    for z, width, depth in ((.34, 9, .34), (5.84, 9.13, .41), (6.31, 9.49, .57),
                            (11.82, 9.26, .36), (12.42, 9.38, .57), (12.91, 9.76, .63)):
        w.box(c, z, width, depth, .31, TRIM if width < 9.4 else IVORY, depth*.5)
    for z, a, h, tint in ((.25, 3.57, 4.96, IVORY), (6.99, 2.9, 4.39, WALL),
                         (13.42, 1.97, 2.96, SOFFIT)):
        w.arch(c, z, a, h, tint, .14, 9)
        w.arch(c, z+.01, a-.56, h-.34, DARK if z < 6 else PANE, .19, 9)
    if m.detail:
        for sign in (-1, 1):
            for z, width in ((13.41, .27), (13.88, .31), (14.19, .23)):
                u = c+sign*(3.17+.32*cos(z*8))
                w.box(u, z, width*2, .43, .25, IVORY, .19)
        for u in (-.39, 0, .39):
            w.panel(c+u, .28, .07, 4.23, "73503d", .22)
        w.panel(c, 7, .08, 3.79, TRIM, .23)
        w.panel(c, 9.57, 2.22, .09, TRIM, .22)
        for i in range(13):
            u = (i-6)*.67
            w.box(c+u, 6.13, .32, .38, .19, SOFFIT, .3)
            w.box(c+u, 12.19, .32, .38, .23, WALL, .3)
    for sign in (-1, 1):
        t = c+3.1*sign
        for z in (1.62, 7.58):
            w.arch(t, z, 1.39, 2.38, TRIM, .09, 7)
            w.arch(t, z+.04, .99, 2.02, SOFFIT, .18, 7)
            if m.detail:
                w.box(t, z-.23, 1.61, .73, .25, IVORY, .25)
                for i in (-1, 1):
                    m.beam(w.pt(t+i*.81, z+2.46, .23), w.pt(t+i*.13, z+3.14, .23),
                           .124, IVORY, n=5)
        for u in (2.07, 4.23):
            v = c+sign*u
            if m.detail:
                for z, h in ((.67, 4.93), (6.62, 4.96)):
                    w.box(v, z, .81, .88, .73, IVORY, .35)
                    m.column(*w.xy(v, .49), z+.73, .34, h-.73, WALL, 9, upper=.285)
                    w.box(v, z+h-.23, .74, .87, .38, SOFFIT, .42)
                    w.box(v, z+h+.15, .9, .97, .21, IVORY, .42)
            else:
                w.box(v, .55, .65, .95, 11.37, IVORY, .45)
        m.light(*w.pt(t, 1.35, 1.88), 12.3, "ffd18f")
    w.box(c, 13.22, 8.1, .68, 1.09, CARVING, -.35)
    w.box(c, 14.31, 5.43, .72, 1.04, WALL, -.37)
    # Curved pediment, set back from the projecting shafts below.
    for j in range(12):
        a, b = pi*j/12, pi*(j+1)/12
        def arc(t, d):
            return w.pt(c+2.11*cos(t), 15.35+2.01*sin(t), d)
        m.tri(w.pt(c, 15.35, -.06), arc(a, -.06), arc(b, -.06), IVORY)
        m.quad(arc(a, -.06), arc(a, -.89), arc(b, -.89), arc(b, -.06), SOFFIT)
        m.tri(w.pt(c, 15.35, -.89), arc(b, -.89), arc(a, -.89), WALL)
    for sign in (-1, 1):
        for u, h in ((4.13, 1.34), (2.22, 2.87)):
            s = c+sign*u
            w.box(s, 13.19, .71, .94, h, IVORY, .32)
            if m.detail:
                pinnacle(m, *w.xy(s, .32), 13.19+h, .18)
    cross(m, C, FRONT+.13, 17.24, 1.75, .25, SOFFIT)
    m.light(*w.pt(c, 9.86, 2.61), 10.96, "ffdfa5")


def crossing(m):
    x, y = 2.83, 16.65
    drum = circle(x, y, 6.32, 8, pi/8)
    m.prism(drum, 13.81, 18.44, WALL, IVORY)
    for w in m.walls(drum):
        s = w.length/2
        w.arch(s, 15.67, 1.61, 2.26, PANE, .11, 6)
        if m.detail:
            w.arch(s, 15.51, 2.01, 2.63, SOFFIT, .055, 6)
            w.box(.24, 14.64, .46, .4, 3.81, IVORY, .04)
            w.box(s, 15.48, 2.09, .26, .21, IVORY, .11)
    for z, t, r in ((18.44, TRIM, 6.5), (18.65, IVORY, 6.52)):
        m.column(x, y, z, r, .21, t, 8, cap=IVORY, phase=pi/8)
    m.lathe(x, y, [(5.9, 18.86), (5.23, 20.12), (4.27, 21.13),
                   (2.77, 22.04), (1.08, 22.47)], IVORY, 24 if m.detail else 12)
    m.column(x, y, 22.47, 1.17, .25, SOFFIT, 8)
    m.column(x, y, 22.72, .97, 1.36, WALL, 8, phase=pi/8)
    if m.detail:
        for w in m.walls(circle(x, y, .97, 8, pi/8)):
            w.arch(w.length/2, 22.81, .37, 1.14, DARK, .054, 4)
    m.column(x, y, 24.08, 1.08, .16, SOFFIT, 8)
    m.column(x, y, 24.24, .98, .75, IVORY, 8, upper=.13)
    cross(m, x, y, 24.99, 1.1, .095, IRON)
    for u in (-5.63, 5.63):
        m.light(x+u, y-5.36, 16.14, 11.41, "ffda95")


def vault(m, x, lo, hi, z, half, h):
    n = 10 if m.detail else 5
    for j in range(n):
        a, b = pi*j/n, pi*(j+1)/n
        def pt(t, y):
            return x+half*cos(t), y, z+h*sin(t)
        m.quad(pt(b, lo), pt(a, lo), pt(a, hi), pt(b, hi), IVORY)
        m.tri((x, lo, z), pt(a, lo), pt(b, lo), WALL)
        m.tri((x, hi, z), pt(b, hi), pt(a, hi), WALL)


def nave(m):
    # The lower parish offices south of the nave form a separate building.
    m.box(1.66, 2.44, 0, 13.43, 56.19, 13.34, WALL, bottom=False)
    vault(m, 1.66, -24.12, 30.54, 13.34, 5.84, 1.48)
    if m.detail:
        for x in (-4.83, 8.26):
            m.box(x, 2.44, 13.34, .42, 56.19, .67, IVORY, bottom=False)
            m.box(x, 2.44, 13.99, .55, 56.19, .13, SOFFIT, bottom=False)
        for x in (-14.63, -5.26):
            m.box(x, 15.25, 14.78, .43, 30.59, .64, IVORY, bottom=False)
            m.box(x, 15.25, 15.42, .55, 30.59, .14, SOFFIT, bottom=False)
    m.box(-8.49, -8.72, 0, 7.79, 21.47, 10.62, WALL, top=SOFFIT, bottom=False)
    m.box(10.12, -10.34, 0, 4.34, 21.95, 11.1, WALL, top=SOFFIT, bottom=False)
    m.box(-9.81, 15.25, 0, 10.56, 30.59, 14.78, WALL, bottom=False)
    vault(m, -9.81, .03, 30.52, 14.78, 4.45, 1.23)
    m.box(10.45, 13.7, 0, 4.83, 33.73, 12.43, WALL, top=SOFFIT, bottom=False)
    m.box(11.94, 15.79, 0, 7.61, 11.42, 13.87, WALL, bottom=False)
    for a, b, z, n in (((-15.09, 30.51), (-15.09, .04), 14.78, 4),
                        ((-12.39, 1.15), (-12.39, -19.22), 10.62, 3),
                        ((12.29, -20.35), (12.29, -3.16), 11.1, 3),
                        ((12.87, -3.13), (12.87, 10.08), 12.43, 2),
                        ((15.75, 10.1), (15.75, 21.42), 13.87, 2),
                        ((12.87, 21.5), (12.87, 30.5), 12.43, 1),
                        ((12.82, 30.57), (-15.03, 30.57), 12.43, 4)):
        w = m.wall(a, b)
        w.box(w.length/2, z-.37, w.length+.11, .47, .29, TRIM)
        for k in range(n):
            u = (k+.5)*w.length/n
            w.arch(u, z-4.73, 1.65, 2.97, PANE, .12, 6)
            if m.detail:
                w.arch(u, z-4.91, 2, 3.38, SOFFIT, .06, 8)
                w.box(u, z-4.93, 2.16, .48, .16, IVORY, .17)
                v = .43+k*w.length/n
                w.box(v, 0, .81, .88, z-.37, CARVING, .21)
                for zz in (z-3.8, z-1.73):
                    w.box(v, zz, .91, .97, .23, TRIM, .24)
                pinnacle(m, *w.xy(v), z, .24)
    w = m.wall((-15.09, 0), (-5.09, 0))
    w.box(.49, 0, .98, .96, 14.78, SOFFIT, .27)
    w.box(9.51, 0, .98, .96, 14.78, SOFFIT, .27)
    w.arch(5, 10.84, 1.64, 2.77, PANE, .12, 6)
    w.box(5, 13.84, 9.82, .61, .31, TRIM, .21)
    w = m.wall((-15.09, 9.83), (-15.09, .23))
    w.arch(4.92, .11, 3.12, 5.76, SOFFIT)
    w.arch(4.92, .11, 2.46, 5.13, DARK, .13)
    if m.detail:
        for s in (2.97, 6.87):
            w.box(s, 0, .48, .73, 6.52, IVORY, .27)
        w.box(4.92, 6.52, 5.37, .9, .37, TRIM, .27)
    m.light(*w.pt(4.93, 2.63, 1.27), 11.12, "ffda98")


def build(m):
    m.box(0, -35.05, 0, 27.42, 13.85, .096, pavers("b46951"), bottom=False)
    # The western gate opens directly onto the church forecourt.
    if m.detail:
        for side in (-1, 1):
            for j in range(5):
                x = C+side*(2.54+2.64*j)
                y = -41.62
                m.box(x, y, 0, .51, .51, 2.27, WALL, bottom=False)
                m.box(x, y, 2.27, .63, .63, .16, SOFFIT, bottom=False)
                pinnacle(m, x, y, 2.43, .13)
                if j:
                    a = x-1.32*side
                    m.box(a, y, .096, 2.27, .33, .33, IVORY, bottom=False)
                    for k in range(-3, 4):
                        m.box(a+.29*k, y, .42, .069, .068, 1.54, IRON, bottom=False)
                    for h in (.51, 1.78):
                        m.box(a, y, h, 2.31, .12, .081, IRON, bottom=False)
    nave(m)
    crossing(m)
    m.box(C, -24.06, 0, 23.9, 8.56, 12.86, WALL, bottom=False)
    for x in (NORTH, SOUTH):
        m.box(x, -24.06, 12.21, 7.96, 8.96, .65, IVORY, bottom=False)
        if m.detail:
            outer = -11.51 if x == NORTH else 12.39
            start, end = (-19.78, FRONT) if x == NORTH else (FRONT, -19.78)
            side = m.wall((outer, start), (outer, end))
            side.arch(4.25, 5.71, 1.34, 2.61, SOFFIT, .07, 7)
            side.arch(4.25, 5.91, .97, 2.21, PANE, .12, 7)
            side.box(4.25, 11.74, 8.71, .42, .21, SOFFIT, .08)
            side.box(.59, 0, .98, .58, 12.21, IVORY, .13)
            side.box(7.87, 0, .98, .58, 12.21, IVORY, .13)
        w = m.wall((x-3.75, FRONT), (x+3.75, FRONT))
        w.panel(3.75, 3.39, 1.36, 2.68, SOFFIT, .065)
        w.panel(3.75, 3.58, 1.04, 2.23, PANE, .13)
        for u in (.41, 7.09):
            w.box(u, 0, .84, .59, 12.21, WALL, .23)
            if m.detail:
                for k in (9.11, 10.83, 11.68):
                    w.box(u, k, .91, .71, .24, SOFFIT, .24)
        w.box(3.75, 12.28, 8.22, .69, .24, TRIM, .17)
    portal(m)
    clock(m)
    belfry(m)
