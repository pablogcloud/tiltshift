"""Parroquia San Nicolás de Bari · General Escobedo, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, brass, glass, metal, rectangle, warm


PLACE = dict(
    name='Parroquia San Nicolás de Bari',
    at=[-100.32224141, 25.80832561],
    angle=-97.5,
    group='building',
    view=[0.46, -1.81, 2.15, 20.39, 61, 119],
    detail=115,
    replace=[[[-10.83, -11.54], [10.12, -11.54], [10.12, 11.96], [-8.48, 11.96], [-8.48, 10.87],
      [-10.83, 10.87]]],
    lot={'ground': [[-12.2, -14.24], [11.99, -14.24], [11.99, 12.8], [-12.2, 12.8]],
     'surface': 'plaza'},
)


PLASTER = "f7f2e6"
SUN = "fff4db"
ROOF = "dbcfbc"
SHADE = "c4af96"
CARVING = "482e2b"
EDGE = "6b4433"
WOOD = "744331"
RECESS = "392723"
IRON = metal("4a3934")
BELL = brass("a37a45")
STONE = ashlar("c8b7a0")
C = -.355
Y = -11.54
T = .694


def crown(m, points, z):
    """Solid front parapet shaped between two sampled upper profiles."""
    for (x1, h1), (x2, h2) in zip(points, points[1:]):
        a, b = (C+x1, Y, h1), (C+x2, Y, h2)
        c, d = (C+x2, Y+T, h2), (C+x1, Y+T, h1)
        m.quad((C+x1, Y, z), (C+x2, Y, z), b, a, PLASTER)
        m.quad((C+x2, Y+T, z), (C+x1, Y+T, z), d, c, SHADE)
        m.quad(a, b, c, d, SUN)
    for x, h in (points[0], points[-1]):
        m.quad((C+x, Y, z), (C+x, Y+T, z), (C+x, Y+T, h), (C+x, Y, h), PLASTER)


def bell(m, offset, width, sill, spring):
    """Bell opening and bronze casting with the yoke between the jambs."""
    x, r = C+offset, width/2
    n = 14 if m.detail else 6
    top = 9.196
    for i in range(n):
        def rim(j, back, flat=False):
            a = pi*j/n
            return (x-r*cos(a), Y+T*back, top if flat else spring+r*sin(a))
        a, b, c, d = rim(i, 0), rim(i+1, 0), rim(i+1, 1), rim(i, 1)
        m.quad(a, b, rim(i+1, 0, True), rim(i, 0, True), PLASTER)
        m.quad(c, d, rim(i, 1, True), rim(i+1, 1, True), SHADE)
        m.quad(a, b, c, d, SHADE)
    if sill > 6.613:
        m.box(x, Y+T/2, 6.613, width, T, sill-6.613, PLASTER)
    y = Y+T*.535
    m.box(x, y, spring-.094, width, .122, .101, IRON)
    m.column(x, y, spring-.566, .041, .502, IRON, n=5)
    radius = .326 if offset == 0 else .272
    m.lathe(x, y, [(a*radius, spring-.79+b*radius) for a, b in
                   [(1, -.84), (.96, -.67), (.733, -.369), (.625, .49),
                    (.429, .65), (.228, .82)]], BELL, n=12 if m.detail else 7)
    m.column(x, y, spring-.795-radius, .047, .332, IRON, n=5)
    if offset == 0:
        for side in (-1, 1):
            p = x+side*(r+.188)
            m.box(p, Y-.076, sill, .378, .21, spring-sill, CARVING)
            for z in (sill, sill+.362, spring-.121):
                m.box(p, Y-.106, z, .519, .288, .129, CARVING)


def screen(m):
    """Three open arches over the retained central front."""
    limit = -3.277
    for x, width, z, spring in [(-2.411, .816, 7.02, 8.251), (0, 1.015, 6.613, 8.482),
                                (2.411, .816, 7.02, 8.251)]:
        start, end = x-width/2, x+width/2
        m.box(C+(limit+start)/2, Y+T/2, 6.613, start-limit, T, 2.583, PLASTER)
        bell(m, x, width, z, spring)
        limit = end
    m.box(C+(limit+3.277)/2, Y+T/2, 6.613, 3.277-limit, T, 2.583, PLASTER)
    # Shallow ogee cheeks, four tapered finials and the white cross.
    p = [(0, 10.383), (.312, 10.374), (.4, 10.313), (.482, 10.176),
         (.506, 9.746), (.853, 9.745), (1.117, 9.703), (1.355, 9.633),
         (1.61, 9.492), (1.754, 9.322), (2.511, 9.299), (2.81, 9.263), (3.277, 9.221)]
    crown(m, [(-x, h) for x, h in p[1:][::-1]]+p, 9.196)
    for sign in (-1, 1):
        for off, z in ((.727, 9.745), (1.827, 9.319)):
            x, y = C+sign*off, Y+T/2
            m.box(x, y, z, .311, .327, .067, EDGE)
            m.prism(rectangle(x, y, .318, .32), z+.064, z+.387, CARVING,
                    roof=rectangle(x, y, .058, .052))
    m.box(C, Y+.29, 10.379, .156, .138, 1.131, SUN)
    m.box(C, Y+.29, 11.047, .769, .156, .151, SUN)


def shoulder(m, sign):
    # Two arcs meeting at the break above the side door.
    n = 10 if m.detail else 4
    p = [(3.277+3.592*j/n, 6.66-.964*(j/n)**1.8) for j in range(n+1)]
    p.extend((6.869+3.606*j/n, 5.696-.811*(j/n)**1.87) for j in range(1, n+1))
    crown(m, p if sign > 0 else [(-x, h) for x, h in p[::-1]], 4.794)


def entrance(w, s, middle):
    """Recessed timber pairs and two semicircular stained transoms."""
    m = w.model
    r, z, h = (.909 if middle else 1.013), .378, 2.383
    n = 16 if m.detail else 8
    w.arch(s, z, 2*r+1.075, h+r+.5375, CARVING, .085, n=n)
    w.arch(s, z, 2*r+.167, h+r+.0835, RECESS, .124, n=n)
    w.arch(s, z, 2*r, h+r, WOOD if middle else warm("8f6644"), .141, n=n)
    w.panel(s, z, 2*r, h, WOOD, .151)
    w.panel(s, z, .036, h, RECESS, .172)
    w.box(s, z+h-.021, 2*r+.061, .091, .089, EDGE, .154)
    for sign in (-1, 1):
        t = s+sign*(r+.279)
        w.box(t, z, .463, .187, h, CARVING, .116)
        w.box(t, z, .621, .319, .428, CARVING, .167)
        w.box(t, z+h-.119, .656, .302, .117, CARVING, .135)
        if m.detail:
            w.box(t, z+.399, .628, .319, .07, EDGE, .172)
            w.box(t, z+h-.017, .697, .345, .054, EDGE, .149)
            w.box(s+sign*.096, z+.912, .055, .07, .266, BELL, .208)
            for i in range(2):
                p = s+sign*r*(i+.5)/2
                for j in range(5):
                    level = z+.074+j*.457
                    w.panel(p, level, r*.412, .383, RECESS, .182)
                    w.panel(p, level+.047, r*.347, .283, WOOD, .194)
                    w.panel(p, level+.06, .044, .247, EDGE, .221)
    if not middle:
        if m.detail:
            colors = ("845349", "7b562c", "445f77", "857143", "6d535d", "6d4836")
            for i in range(12):
                def p(j):
                    return w.pt(s+r*.949*cos(pi*j/12), z+h+r*.958*sin(pi*j/12), .157)
                m.tri(w.pt(s, z+h, .157), p(i), p(i+1), warm(colors[i//2]))
        for j in (1, 2, 3):
            m.beam(w.pt(s, z+h, .18),
                   w.pt(s+r*cos(j*pi/4), z+h+r*sin(j*pi/4), .18), .038, CARVING, n=4)
    else:
        for sign in (-1, 1):
            t = s+sign*1.187
            w.box(t, 2.761, .485, .177, 3.852, CARVING, .11)
            if m.detail:
                w.box(t, 4.307, .541, .215, .097, EDGE, .121)
        for z1, width in ((5.067, 3.086), (6.467, 3.19)):
            w.box(s, z1, width, .371, .146, CARVING, .203)
            if m.detail:
                w.box(s, z1+.124, width+.097, .407, .064, EDGE, .211)
    m.light(*w.pt(s, 2.457, 1.062), 3.444 if middle else 2.643, "ffdfa4")


def facade(m):
    w = m.wall((-10.83, Y), (10.12, Y))
    s = w.length/2
    w.box(s, 0, 20.95, T, 4.794, PLASTER, -T/2)
    w.box(s, 4.794, 6.554, T, 1.819, PLASTER, -T/2)
    for sign in (-1, 1):
        shoulder(m, sign)
        w.box(s+sign*2.153, .38, 1.528, .152, .534, CARVING, .069)
        for x, width, height in ((3.016, .588, 4.251), (10.187, .495, 4.178)):
            p = s+sign*x
            w.box(p, .334, width, .112, height-.334, CARVING, .064)
            m.tri(w.pt(p-width/2, height, .12), w.pt(p+width/2, height, .12),
                  w.pt(p, height+.398, .12), CARVING)
        entrance(w, s+sign*6.817, False)
    entrance(w, s, True)
    screen(m)
    for i in range(3):
        w.box(s, i*.126, 20.76-i*.272, 2.131-i*.424, .126, STONE,
              1.0655-i*.212, top="d5c6af")


def hall(m):
    m.prism([(-10.83, -10.846), (10.12, -10.846), (10.12, 11.96),
             (-8.48, 11.96), (-8.48, 10.87), (-10.83, 10.87)], 0, 4.823, PLASTER, cap=ROOF)
    m.box(C, .258, 4.823, 7.64, 22.208, 1.351, PLASTER, top=ROOF)
    # Skylight over the stepped central ceiling. The modern wings stay lower.
    for i in range(3):
        m.box(C, .16, 6.174+.105*i, 3.705-i*.393, 4.912-i*.429,
              .105, SUN, top="e7dcc8" if i != 2 else glass("708b91"))
    if m.detail:
        for i in range(5):
            m.box(C, .16+(i-2)*.982, 6.488, 2.931, .057, .067, IRON)
        m.box(C, .16, 6.491, .073, 4.016, .074, IRON)
    for side in (-1, 1):
        x = C+side*10.475
        w = m.wall((x, .59-side*10), (x, .59+side*10))
        w.box(10, 4.823, 20, .186, .155, PLASTER, -.093)
        w.panel(10, 0, 20, .287, SHADE, .013)
        for s in (3.1, 8.17, 13.32, 18.04):
            w.panel(s, 3.332, .797, .711, SHADE, .031)
            w.panel(s, 3.415, .608, .513, RECESS, .058)
            if m.detail:
                for j in range(3):
                    w.panel(s, 3.485+.17*j, .634, .04, EDGE, .071)
    back = m.wall((10.12, 11.96), (-8.48, 11.96))
    back.box(9.30, 4.825, 18.6, .216, .17, PLASTER, -.108)
    for s in (3.164, 15.47):
        back.panel(s, .217, 1.234, 2.19, RECESS, .027)
        back.panel(s, .242, 1.009, 2.021, WOOD, .057)
        back.box(s, 0, 1.51, .423, .245, STONE, .185)


def build(m):
    hall(m)
    facade(m)
