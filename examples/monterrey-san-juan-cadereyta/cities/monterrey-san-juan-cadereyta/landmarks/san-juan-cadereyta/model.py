"""Parroquia de San Juan Bautista de Cadereyta · Cadereyta Jiménez, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, brass, circle, lit_stone, metal, pavers, rectangle


PLACE = dict(
    name='Parroquia de San Juan Bautista de Cadereyta',
    at=[-99.999813486, 25.590894078],
    angle=-96.57,
    group='building',
    view=[-2.4, -8.8, 5.37, 19.405, 60, 66.2],
    detail=76,
    replace=[[[-11, -24.9], [11, -24.9], [11, -18.65], [6.47, -18.65], [6.47, -0.21], [14, -0.21],
      [14, 14.4], [13.53, 14.4], [13.53, 24.47], [-14.25, 24.47], [-14.25, 0.66],
      [-6.47, 0.66], [-6.47, -18.65], [-11, -18.65]]],
    lot={'ground': [[-11.96, -42.25], [11.59, -42.25], [11.59, -17.56], [7.59, -17.56],
                [7.59, -1.15], [14.69, -1.15], [14.69, 25.13], [-15.15, 25.13],
                [-15.15, -0.45], [-7.56, -0.45], [-7.56, -17.56], [-11.96, -17.56]],
     'surface': 'plaza'},
)


# The square belfry faces the plaza at the north end of the west front.
# The clock and its two smaller bells were added on the south side.
LEFT, RIGHT = -8.07, 8.07
TOWER = -21.775
FRONT = -24.24
DRUM = 10.4
WALL = "f4e9d2"
LIME = "fff1d6"
BASE = "b69d85"
STONE = ashlar("ad9a81")
STONE_HI = "bcb09a"
PAINT = "88634f"
SHADOW = "664d42"
DADO = "9f7d68"
DARK = "3f332f"
DOOR = "624032"
PANE = "403e43"
VAULT = "d9cbb5"
ZINC = metal("484346")
GOLD = brass("b08751")


def cross(m, x, y, z, h, width):
    m.box(x, y, z, width, width, h, ZINC)
    m.box(x, y, z+.58*h, .59*h, width+.04, width, ZINC)


def finial(m, x, y, z, r):
    m.box(x, y, z, 2*r, 2*r, .97*r, WALL)
    m.column(x, y, z+.97*r, 1.09*r, 1.73*r, BASE, 6, upper=.54*r)
    m.column(x, y, z+2.7*r, .87*r, 1.39*r, LIME, 6, upper=.24*r)


def pointed(w, s, z, r, h, color, out):
    # Two circular segments meet at a pointed upper lancet.
    w.panel(s, z, 2*r, h-1.36*r, color, out)
    level = z+h-1.36*r
    for d in (-1, 1):
        def at(t):
            return w.pt(s+d*r*(2*cos(pi*t/3)-1), level+1.36*r*sin(pi*t/3)/sin(pi/3), out)
        for i in range(4):
            a, b = at(i/4), at((i+1)/4)
            p, q = (a, b) if d > 0 else (b, a)
            w.model.tri(w.pt(s, level, out), p, q, color)


def quatrefoil(w, s, z, r):
    for scale, out, paint in ((1.24, .07, PAINT), (1, .14, DARK)):
        def at(i):
            a = i*pi/16
            rad = scale*r*(.85+.15*cos(4*a))
            return w.pt(s+rad*cos(a), z+rad*sin(a), out)
        for i in range(32):
            w.model.tri(w.pt(s, z, out), at(i), at(i+1), paint)


def vault_arch(w, s, spring, r, lintel, depth):
    m = w.model
    n = 9 if m.detail else 4
    def pt(j, inside, high=False):
        a = pi*j/n
        return w.pt(s+r*cos(a), lintel if high else spring+r*sin(a), -inside)
    for j in range(n):
        p, q = pt(j, 0), pt(j+1, 0)
        b, c = pt(j, depth), pt(j+1, depth)
        m.quad(q, p, pt(j, 0, True), pt(j+1, 0, True), WALL)
        m.quad(b, c, pt(j+1, depth, True), pt(j, depth, True), BASE)
        m.quad(p, q, c, b, DADO)


def casting(w, s, z, size, recess):
    m = w.model
    w.box(s, z, size*1.76, .22, .19, DARK, -recess)
    x, y = w.xy(s, -recess)
    m.lathe(x, y, [(.65*size, z-1.31*size), (.6*size, z-1.18*size),
                   (.4*size, z-.84*size), (.34*size, z-.24*size),
                   (.08*size, z)], GOLD, 8 if m.detail else 5)
    if m.detail:
        m.column(x, y, z-size*1.45, .104, .52, DARK, 5)


def pedestal(m, x):
    m.box(x, TOWER, 0, 5.86, 6.25, 13.45, WALL, bottom=False, top=False)
    for z, h, paint in ((.01, .67, DADO), (9.71, .23, PAINT), (13.19, .4, SHADOW)):
        m.box(x, TOWER, z, 6.08, 6.47, h, paint, bottom=False)
    for i, w in enumerate(m.walls(rectangle(x, TOWER, 5.86, 6.25))):
        if (x == LEFT and i == 1) or (x == RIGHT and i == 3):
            continue
        if m.detail:
            for j in range(13):
                for s in (.26, w.length-.26):
                    w.panel(s, 1.43+j*.89, .52, .48, PAINT, .071)
            for z in (1.87, 6.92, 9.34, 10.24, 12.68):
                for u in (.91, w.length-.91):
                    w.panel(u, z, .128, .12, DARK, .084)
        else:
            for s in (.19, w.length-.19):
                w.panel(s, .67, .38, 12.52, DADO)
        if x == LEFT and i == 0:
            for z in (3.18, 11.62):
                if m.detail:
                    quatrefoil(w, 2.93, z, 1.06)
                else:
                    w.panel(2.93, z-.77, 1.43, 1.54, PANE)
        if m.detail and i:
            w.arch(w.length/2, 7.58, .89, 1.64, SHADOW)


def north(m):
    # There is daylight behind the principal bell, through all four faces.
    x, y = LEFT, TOWER
    pedestal(m, x)
    for u, v in rectangle(x, y, 4.45, 4.45):
        m.box(u, v, 13.59, 1.09, 1.09, 9.98, WALL, bottom=False, top=False)
    for i, w in enumerate(m.walls(rectangle(x, y, 5.54, 5.54))):
        vault_arch(w, 2.77, 20.32, 1.68, 23.57, 1.09)
        for s in (.32, 5.22):
            w.box(s, 13.59, .58, .23, 9.98, PAINT, .08)
            if m.detail:
                w.box(s, 13.59, .71, .33, .45, SHADOW, .09)
                w.box(s, 22.9, .73, .33, .31, SHADOW, .09)
        if m.detail:
            for s in (1, 4.54):
                m.column(*w.xy(s, .078), 13.75, .179, 6.56, LIME, 7)
                w.box(s, 20.12, .46, .48, .24, DADO, .04)
            w.box(2.77, 22.39, .64, .25, .65, DADO, .1)
            w.box(2.77, 22.37, 4.19, .18, .17, PAINT, .06)
            w.box(2.77, 14.26, 3.36, .116, .12, ZINC, -.56)
            for j in range(10):
                w.panel(1.25+j*.336, 13.62, .064, .68, ZINC, -.547)
        if i in (0, 3) or m.detail:
            casting(w, 2.77, 17.91 if i == 0 else 18.54,
                    1.34 if i == 0 else 1.01, .89)
    m.box(x, y, 23.57, 6.17, 6.17, .49, PAINT, top=BASE)
    m.column(x, y, 24.06, 2.87, 1.43, WALL, 8, phase=pi/8)
    if m.detail:
        for w in m.walls(circle(x, y, 2.87, 8, pi/8)):
            w.arch(w.length/2, 24.07, .79, .61, SHADOW)
    m.column(x, y, 25.49, 2.99, .19, DADO, 8, phase=pi/8)
    profile = [(2.71, 25.68), (2.54, 26.62), (1.83, 27.68), (.95, 28.18), (.2, 28.31)]
    m.lathe(x, y, profile, "b99e82", 20 if m.detail else 10)
    m.column(x, y, 28.31, .34, .26, PAINT, 8)
    cross(m, x, y, 28.57, 2.88, .143)
    if m.detail:
        for s in (-1, 1):
            m.box(x+s*.772, y, 30.06, .092, .14, .41, ZINC)
        m.box(x, y, 31.16, .44, .15, .081, ZINC)
    m.light(x, y-1.46, 17.07, 5.65, "ffd998")


def clock(w, s, z):
    m = w.model
    if m.detail:
        w.clock(s, z, 1.18, .153, face=lit_stone("fcf7e3"), ink=DARK, hour=10, minute=8)
        w.box(s, z-1.53, 2.74, .28, .17, PAINT, .125)
    else:
        def p(i):
            return w.pt(s+1.22*cos(i*pi/6), z+1.22*sin(i*pi/6), .13)
        for i in range(12):
            m.tri(w.pt(s, z, .13), p(i), p(i+1), lit_stone("fff3ce"))
        w.panel(s, z-.2, .16, 1.17, DARK, .17)
        w.panel(s+.35, z-.06, .7, .16, DARK, .17)


def south(m):
    x, y = RIGHT, TOWER
    pedestal(m, x)
    m.box(x, y, 13.59, 5.39, 5.39, 9.9, WALL, bottom=False)
    for z in (13.59, 18.38, 23.26):
        m.box(x, y, z, 5.98, 5.98, .34, SHADOW, top=BASE)
        if m.detail:
            m.box(x, y, z+.34, 5.64, 5.64, .19, DADO)
    for w in m.walls(rectangle(x, y, 5.39, 5.39)):
        for s in (.269, 5.121):
            w.panel(s, 13.97, .43, 9.2, PAINT, .079)
        if m.detail:
            pointed(w, 2.695, 14.13, .99, 3.48, PAINT, .09)
            pointed(w, 2.695, 14.13, .71, 3.11, PANE, .158)
            w.box(2.695, 17.58, .29, .29, .33, DADO, .155)
        else:
            w.arch(2.695, 14.13, 1.48, 3.22, PANE, .12, 5)
        clock(w, 2.695, 20.94)
    # The small twin bell openings on each face are separated by a thin pier.
    for u, v in rectangle(x, y, 4.16, 4.16):
        m.box(u, v, 23.6, .64, .64, 3.78, WALL, bottom=False)
    for i, w in enumerate(m.walls(rectangle(x, y, 4.8, 4.8))):
        w.box(2.4, 23.6, .46, .64, 3.78, DADO, -.32)
        for d in (-1, 1):
            s = 2.4+d*.995
            vault_arch(w, s, 25.47, .765, 27.38, .64)
            if m.detail and i in (0, 1):
                casting(w, s, 25.43, .71, .39)
        if m.detail:
            for u in (.29, 4.51):
                w.box(u, 23.69, .39, .16, 3.59, PAINT, .067)
            w.panel(2.4, 26.67, .66, .38, SHADOW, .093)
    m.box(x, y, 27.38, 5.07, 5.07, .27, PAINT)
    if m.detail:
        for u, v in rectangle(x, y, 4.51, 4.51):
            finial(m, u, v, 27.65, .26)
    m.prism(rectangle(x, y, 4.62, 4.62), 27.65, 28.56, WALL, roof=rectangle(x, y, 1.27, 1.27))
    m.column(x, y, 28.56, .8, .93, DADO, 8, upper=.19)
    cross(m, x, y, 29.49, 1.8, .122)
    m.light(x, y-3.94, 20.81, 5.4, "ffe7c3")


def front(m):
    w = m.wall((-5.16, FRONT), (5.16, FRONT))
    s = 5.16
    m.box(0, FRONT+.565, 0, 10.32, 1.13, 13.44, WALL, bottom=False)
    w.box(s, 12.83, 10.49, .77, .55, DADO, -.115)
    w.box(s, 13.36, 10.62, .92, .28, PAINT, -.15)
    # The raised central arc is flanked by progressively lower reverse curves.
    path = [(-5.16, 14.35), (-4.72, 14.5), (-4.44, 14.9), (-4.33, 15.37),
            (-3.52, 15.37), (-3.41, 16.22), (-2.57, 16.22)]
    n = 11 if m.detail else 5
    line = path+[(-2.57*cos(pi*i/n), 16.22+2.19*sin(pi*i/n)) for i in range(1, n)]
    line.extend([(-x, z) for x, z in path[::-1]])
    for (x, z), (u, h) in zip(line, line[1:]):
        a, b = w.pt(s+x, z), w.pt(s+u, h)
        c, d = w.pt(s+x, z, -.77), w.pt(s+u, h, -.77)
        m.quad(w.pt(s+x, 13.64), w.pt(s+u, 13.64), b, a, WALL)
        m.quad(w.pt(s+u, 13.64, -.77), w.pt(s+x, 13.64, -.77), c, d, WALL)
        m.quad(a, b, d, c, PAINT)
        m.quad(w.pt(s+x, z-.18, .083), w.pt(s+u, h-.18, .083),
               w.pt(s+u, h, .083), w.pt(s+x, z, .083), PAINT)
    for sign in (-1, 1):
        w.box(s+sign*2.34, 6.02, .47, .49, 6.81, PAINT, .088)
        w.box(s+sign*2.04, .015, .57, .66, 5.72, PAINT, .108)
        if m.detail:
            for a, z in ((4.03, 15.37), (3.06, 16.22)):
                finial(m, sign*a, FRONT+.31, z, .218)
            w.box(s+sign*2.6, 13.64, .3, .36, 2.63, PAINT, .01)
            w.box(s+sign*3.68, 13.64, .29, .31, 1.87, PAINT, .047)
            for i in range(6):
                w.panel(s+sign*(i*.803+.42), 12.96, .26, .28, LIME, .303)
    m.column(0, FRONT+.32, 18.35, .35, .72, WALL, 6, upper=.15)
    cross(m, 0, FRONT+.32, 19.07, 1.17, .105)
    w.arch(s, .085, 3.85, 5.37, BASE, .138, 9)
    w.arch(s, .086, 3.39, 5.08, DARK, .196, 9)
    w.panel(s, .12, 3.15, 3.49, DOOR, .26)
    w.box(s, 5.46, 5.21, 1.17, .49, PAINT, .379)
    w.box(s, 5.95, 5.46, 1.37, .21, BASE, .44)
    pointed(w, s, 6.16, 1.07, 3.87, DADO, .12)
    pointed(w, s, 6.17, .827, 3.51, PANE, .158)
    if m.detail:
        for sign in (-1, 1):
            for z in (.33, 1.42, 2.51):
                w.panel(s+sign*.79, z, 1.23, .85, "77513b", .287)
            for z in (.11, 5.12, 6.17, 12.2):
                w.box(s+sign*(2.04 if z < 6 else 2.34), z, .72, .74, .29, SHADOW, .112)
            w.box(s+sign*1.47, 6.17, .08, .87, .92, ZINC, .624)
        w.box(s, 3.49, 3.24, .19, .127, DADO, .27)
        for i in range(1, 14):
            a = pi*i/14
            m.beam(w.pt(s, 3.62, .252), w.pt(s+1.51*cos(a), 3.62+1.32*sin(a), .252), .025, ZINC, 4)
        for i in range(-7, 8):
            w.box(s+i*.206, 6.16, .047, .087, .91, ZINC, 1.036)
        w.box(s, 7.07, 3.1, .112, .105, ZINC, 1.04)
        w.box(s, 9.92, .21, .21, .64, PAINT, .19)
        w.box(s, 10.27, .55, .23, .13, PAINT, .19)
    m.light(0, FRONT-2.71, 7.48, 9.8, "ffdc9d")


def cupola(m):
    x, y = 0, DRUM
    ring = circle(x, y, 6.62, 8, pi/8)
    m.prism(ring, 13.02, 17.41, WALL)
    for w in m.walls(ring):
        s = w.length/2
        w.arch(s, 15.09, 1.45, 1.97, PANE, .113, 6)
        if m.detail:
            w.arch(s, 14.92, 1.83, 2.36, DADO, .058, 6)
            w.box(.28, 14.5, .49, .47, 2.81, BASE, .08)
            w.box(s, 14.92, 2.12, .39, .194, PAINT, .141)
    m.column(x, y, 17.41, 6.89, .38, DADO, 8, phase=pi/8)
    roof = [(6.19, 17.79), (5.41, 19.26), (4.34, 20.42), (2.9, 21.25), (.73, 21.91)]
    m.lathe(x, y, roof, "dfcfad", 24 if m.detail else 12)
    if m.detail:
        for i in range(8):
            t = pi*i/4
            m.rail([(r*cos(t), y+r*sin(t), z+.056) for r, z in roof], .105, LIME, 5)
    m.column(x, y, 21.91, .83, .34, PAINT, 8)
    m.column(x, y, 22.25, .58, .59, WALL, 8, upper=.135)
    cross(m, x, y, 22.84, 1.27, .103)
    for sign in (-1, 1):
        m.light(sign*5.89, y-5.26, 16.4, 8.93, "ffdcaf")


def barrel(m, a, b, r, z, h, side=False):
    n = 10 if m.detail else 5
    def pt(j, v):
        t = j*pi/n
        x, y = (v, DRUM-r*cos(t)) if side else (r*cos(t), v)
        return x, y, z+h*sin(t)
    for j in range(n):
        m.quad(pt(j+1, a), pt(j, a), pt(j, b), pt(j+1, b), VAULT)
        m.tri((a, DRUM, z) if side else (0, a, z), pt(j, a), pt(j+1, a), STONE_HI)
        m.tri((b, DRUM, z) if side else (0, b, z), pt(j+1, b), pt(j, b), STONE_HI)


def nave(m):
    m.box(0, .48, 0, 11.56, 47.98, 11.85, STONE, top=STONE_HI, bottom=False)
    m.box(0, .53, 11.85, 11.74, 47.88, .42, STONE_HI)
    barrel(m, -23.72, 24.225, 5.27, 12.27, 2.89)
    m.box(0, DRUM, 0, 27.54, 11.78, 12.57, STONE, bottom=False)
    barrel(m, -13.72, 13.72, 5.29, 12.57, 2.39, True)
    # The separate low rooms flanking the chancel stop at the south return.
    for side in (-1, 1):
        x = side*(13.53 if side > 0 else 14.25)
        xmax = abs(x)
        z = 8.64 if side > 0 else 9.86
        m.box(side*(xmax+5.5)/2, 19.18, 0, xmax-5.5, 10.58, z, STONE, top=BASE, bottom=False)
        m.box(side*(xmax+5.5)/2, 19.18, z, xmax-5.25, 10.81, .28, STONE_HI, top=VAULT)
        a = -.21 if side > 0 else .66
        edge = 14 if side > 0 else 14.25
        m.box(side*(edge+5.5)/2, (a+7)/2, 0, edge-5.5, 7-a, z-.24, STONE, bottom=False)
        m.box(side*(edge+5.5)/2, (a+7)/2, z-.24, edge-5.33, 7.21-a, .32, STONE_HI, top=VAULT)
        s = m.wall((side*5.78, -9.6-10.4*side), (side*5.78, -9.6+10.4*side))
        for i in range(3):
            t = i*6.01+4.12
            s.arch(t, 7.2, 1.29, 2.92, PANE, .139, 6)
            if m.detail:
                s.arch(t, 7.05, 1.69, 3.25, STONE_HI, .072, 6)
                s.box(t, 7.01, 1.79, .31, .18, BASE, .107)
        for y in (-17.85, -11.83, -5.82, -.62):
            m.box(side*6.08, y, 0, .78, 1.01, 10.03, STONE, bottom=False)
            if m.detail:
                m.box(side*6.08, y, 10.03, .897, 1.16, .28, STONE_HI)
        w = m.wall((side*13.77, DRUM-side*5.89), (side*13.77, DRUM+side*5.89))
        w.arch(5.89, 8.44, 1.96, 3.16, PANE, .134)
        if m.detail:
            w.arch(5.89, 8.28, 2.38, 3.54, STONE_HI, .064)
            for t in (.58, 11.2):
                w.box(t, .014, .98, .54, 12.54, STONE_HI, .16)
            # Only the north room opens on a street. Keep the rooms on
            # the school side closed along the lower adjoining roof.
            if side < 0:
                r = m.wall((x, 24.01), (x, 16.41))
                for t in (1.86, 5.74):
                    r.arch(t, 3.47, 1.31, 2.38, PANE, .069, 6)
                f = m.wall((-edge, 4.92), (-edge, .8))
                f.arch(2.06, .03, 1.54, 2.91, DOOR, .073, 6)
    r = m.wall((14.25, 24.47), (-14.25, 24.47))
    for u in (-10.7, -7.9, 7.9, 10.7):
        r.arch(14.25+u, 3.57, 1.24, 2.38, PANE, .106, 6)
    if m.detail:
        for u in (9.3, 19.2):
            r.box(u, 0, .93, .58, 11.9, STONE_HI, .12)
        r.arch(14.25, 8.28, 1.39, 2.53, STONE_HI, .071)
        r.arch(14.25, 8.39, 1.16, 2.24, PANE, .153)
    cupola(m)


def scallops(w, count):
    m = w.model
    step = w.length/count
    w.box(w.length/2, .012, w.length, .32, .78, WALL)
    if m.detail:
        w.box(w.length/2, .01, w.length, .37, .31, DADO)
    for i in range(count+1):
        s = step*i
        w.box(s, 0, .41, .45, 1.98, WALL)
        if m.detail:
            finial(m, *w.xy(s), 1.98, .176)
        if i == count:
            break
        n = 5 if m.detail else 2
        def at(j):
            t = j/n
            return s+t*step, 1.79-2.71*t*(1-t)
        for j in range(n):
            t, h = at(j)
            u, k = at(j+1)
            a, b = w.pt(t, h, .145), w.pt(u, k, .145)
            c, d = w.pt(t, h, -.145), w.pt(u, k, -.145)
            m.quad(w.pt(t, .78, .145), w.pt(u, .78, .145), b, a, WALL)
            m.quad(w.pt(u, .78, -.145), w.pt(t, .78, -.145), c, d, WALL)
            m.quad(a, b, d, c, PAINT)
        if m.detail:
            for j in range(1, 8):
                t = j/8
                m.beam(w.pt(s+step*t, 1.8-2.78*t*(1-t)), w.pt(s+step*t, 2.07), .031, ZINC, 4)
            w.box(s+step/2, 1.96, step, .076, .075, ZINC)


def court(m):
    y = -41.39
    x = 7.24
    m.box(0, (y+FRONT)/2, .022, 21.72, FRONT-y, .071, BASE, top=pavers("d9b99d"))
    if m.detail:
        m.box(0, (y+FRONT)/2, .096, 3.68, FRONT-y, .026, "e4cbac")
        m.box((x+1.84)/2, y+2.18, .096, x-1.84, 3.56, .026, "e4cbac")
    scallops(m.wall((-10.83, y), (x-2.1, y)), 4)
    scallops(m.wall((x+2.1, y), (10.83, y)), 1)
    scallops(m.wall((-10.83, -24.94), (-10.83, y+.22)), 4)
    scallops(m.wall((10.83, y+.22), (10.83, -24.94)), 4)
    # High semicircular gate with the two iron leaves swung in.
    w = m.wall((x-2.31, y), (x+2.31, y))
    for u in (.275, 4.345):
        w.box(u, 0, .55, .63, 2.86, WALL)
        w.box(u, 2.64, .76, .82, .25, PAINT)
    n = 15 if m.detail else 7
    for j in range(n):
        def pt(i, radius, d):
            a = pi*i/n
            return w.pt(2.31+radius*cos(a), 2.89+radius*sin(a), d)
        for d in (-.3, .3):
            m.quad(pt(j, 1.81, d), pt(j, 2.29, d), pt(j+1, 2.29, d), pt(j+1, 1.81, d), WALL)
        for r, color in ((1.81, SHADOW), (2.29, PAINT)):
            m.quad(pt(j, r, .3), pt(j+1, r, .3), pt(j+1, r, -.3), pt(j, r, -.3), color)
        if m.detail:
            m.beam(w.pt(2.31, 2.89), pt(j, 1.81, 0), .033, ZINC, 4)
    w.box(2.31, 2.83, 3.76, .143, .115, ZINC)
    w.box(2.31, 4.74, .32, .72, .54, DADO)
    if m.detail:
        for s in (.56, 4.06):
            for i in range(7):
                w.box(s, .137, .064, .062, 2.51, ZINC, -.18-i*.231)
            for z in (.32, 1.34, 2.56):
                w.box(s, z, .073, 1.62, .094, ZINC, -.853)
    m.light(x, y+.88, 2.98, 4.47, "ffc87f")


def build(m):
    nave(m)
    north(m)
    south(m)
    front(m)
    court(m)
