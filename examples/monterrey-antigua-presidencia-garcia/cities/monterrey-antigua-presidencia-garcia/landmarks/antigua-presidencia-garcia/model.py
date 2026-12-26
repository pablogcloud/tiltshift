"""Antigua Presidencia Municipal de García · García, Nuevo León."""
from math import cos, pi, sin

from art import along, glass, metal, warm


PLACE = dict(
    name='Antigua Presidencia Municipal de García',
    at=[-100.594689584, 25.811163239],
    angle=-171.1,
    group='building',
    view=[-2.49, -4.21, 2.08, 20.19, 58, 151],
    detail=45,
    replace=[[[-15.57, -16.69], [-8.1, -16.69], [-8.1, -17.66], [-4.32, -17.66], [-4.32, -16.69],
      [7.66, -16.69], [10.91, 13.64], [-8.38, 16.23]]],
    lot={'ground': [[-16.16, -17.24], [-8.23, -17.16], [-8.23, -17.78], [-4.19, -17.78],
                [-4.19, -17.16], [8.24, -17.24], [11.43, 14.13], [-9.01, 16.76]],
     'surface': 'plaza'},
)


# The north-facing front is asymmetric. One barred opening flanks the entry
# on the east, two on the west. The south lane clips the rear of the house.
F = -16.69
C = -6.21
A = (-15.57, F)
B = (7.66, F)
D = (-8.38, 16.23)
E = (10.91, 13.64)
PORCH = -10.68
TERRACE = 4.28
CHALK = "f2ebdf"
WALL = "e6decf"
BACK = "d9cdbd"
COOL = "c8b9a8"
WARM = "eac595"
SAND = "d6ac79"
CAP = "f7dcaf"
RIM = "f6e2c4"
SHADE = "b88e64"
CORNICE = "f7e7cc"
TILE = "bba697"
COURT = "ceb29a"
ARCH = "ab8d78"
DARK = "352722"
DOOR = "58362d"
BARS = metal("352f2f")
GLAZING = glass("524f4f")
LIT = warm("b78856")
GREEN = "567457"
SOIL = "7d5740"


def section(a, b, y):
    return along(a, b, (y-a[1])/(b[1]-a[1]))


def fascia(m, pts, y, thick, face, edge=None):
    """Extrude a convex front profile into the wall."""
    for i, p in enumerate(pts):
        q = pts[(i+1) % len(pts)]
        m.quad((p[0], y, p[1]), (p[0], y+thick, p[1]),
               (q[0], y+thick, q[1]), (q[0], y, q[1]), edge or face)
    p = pts[0]
    for q, r in zip(pts[1:-1], pts[2:]):
        m.tri((p[0], y, p[1]), (q[0], y, q[1]), (r[0], y, r[1]), face)
        m.tri((p[0], y+thick, p[1]), (r[0], y+thick, r[1]),
              (q[0], y+thick, q[1]), edge or face)


def mould(m, a, b, y, depth, height, tint):
    x, z = a
    u, w = b
    fascia(m, [(x, z), (u, w), (u, w+height), (x, z+height)], y, depth, tint, SHADE)


def pediment(m, x, z, radius, rise, roof=False):
    d = F-(.135 if roof else .187)
    fascia(m, [(x-radius, z), (x+radius, z), (x, z+rise)], d,
           .315 if roof else .19, WALL if roof else RIM, SAND)
    for sign in (-1, 1):
        u = x+sign*radius
        mould(m, (x, z+rise), (u, z), d-.085, .424 if roof else .286,
              .115 if roof else .09, WARM)
        if m.detail:
            mould(m, (x, z+rise+.11), (u, z+.11), d-.117,
                  .498 if roof else .32, .049, CAP)
    if roof:
        w = m.wall((0, F), (1, F))
        w.box(x, z+.066, .65, .115, .278, SAND, .198)
        if m.detail:
            w.panel(x, z+.092, .551, .215, RIM, .26)


def grille(m, x, light=False):
    w = m.wall((0, F), (1, F))
    w.panel(x, .14, 1.71, 2.63, SHADE, .028)
    w.panel(x, .18, 1.52, 2.51, DARK, .049)
    w.box(x, .112, 1.91, .362, .131, SAND, .175, top=CAP)
    w.box(x, 2.695, 2.13, .247, .139, WARM, .116, top=CAP)
    for sign in (-1, 1):
        w.box(x+.899*sign, .163, .125, .156, 2.55, WARM, .072)
    pediment(m, x, 2.82, 1.18, .514)
    if not m.detail:
        w.panel(x, .44, 1.376, 2.10, "564642", .058)
        for i in (-1, 0, 1):
            w.box(x+.513*i, .18, .074, .098, 2.616, BARS, .292)
        w.box(x, .843, 1.693, .12, .088, BARS, .28)
        return
    for i in (-1, 1):
        w.panel(x+i*.35, .827, .624, 1.68, LIT if light else GLAZING, .063)
        w.box(x+i*.351, 1.829, .622, .06, .055, DOOR, .073)
    for z in (.293, .692, .886, 1.653, 2.593):
        w.box(x, z, 1.71, .056, .045, BARS, .361)
    for i in range(-5, 6):
        u = x+i*.164
        z = 2.949-.056*abs(i)
        w.box(u, .214, .035, .038, z-.214, BARS, .362)
        m.column(u, F-.362, z, .049, .094, BARS, 5, upper=.009)
    for i in range(-2, 3):
        u = x+i*.323
        for sign in (-1, 1):
            m.beam((u-.145*sign, F-.391, .331), (u+.145*sign, F-.391, .701),
                   .017, BARS, 4)
    for sign in (-1, 1):
        for z in (.313, .862, 1.647, 2.61):
            w.box(x+.816*sign, z, .043, .346, .043, BARS, .182)


def tunnel(m):
    """The portal leads through the front range to the patio."""
    spring, radius = 2.36, .964
    n = 16 if m.detail else 8
    y = F-.09
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n

        def pt(t, v, r=radius):
            return C+r*cos(t), v, spring+r*sin(t)

        p, q, u, v = pt(a, F), pt(b, F), pt(a, PORCH), pt(b, PORCH)
        m.quad(p, q, v, u, ARCH)
        m.quad(q, p, (p[0], F, TERRACE), (q[0], F, TERRACE), CHALK)
        m.quad(u, v, (v[0], PORCH, TERRACE), (u[0], PORCH, TERRACE), WALL)
        m.quad(pt(a, y), pt(a, y, 1.151), pt(b, y, 1.151), pt(b, y), WARM)
        m.quad(pt(b, y), pt(a, y), p, q, SAND)
        m.quad(pt(a, y, 1.151), pt(a, F, 1.151), pt(b, F, 1.151),
               pt(b, y, 1.151), CAP)
        m.tri((C, F+.097, spring), pt(a, F+.097), pt(b, F+.097), DARK)
        if m.detail and i % 2:
            m.beam((C, F+.058, spring), pt(a, F+.058, .945), .027, BARS, 5)
    m.box(C, (F+PORCH)/2, .012, 1.931, PORCH-F, .112, COURT)
    m.box(C, F+.028, spring-.019, 1.933, .124, .08, DOOR)
    for sign in (-1, 1):
        x = C+sign*1.045
        m.box(x, F-.04, .008, .185, .108, spring, WARM)
        m.box(x, F-.098, spring-.114, .284, .2, .114, CAP)
        m.box(C+sign*.907, F+.652, .126, .099, 1.055, 2.221, DOOR)
        if m.detail:
            for top in (.343, 1.031, 1.718):
                m.box(C+sign*.841, F+.659, top, .046, .842, .484, DARK)
    fascia(m, [(C-.093, 3.174), (C+.093, 3.174), (C+.175, 3.655),
               (C-.175, 3.655)], F-.195, .211, CAP, SAND)
    m.light(C, F+.854, 2.235, 3.696, "ffc280")


def portico(m):
    for side in (-1, 1):
        u, v = C+1.434*side, F-.49
        m.box(u, v, .0, .751, .952, 1.141, WARM, top=CAP)
        m.box(u, v, 1.014, .805, .982, .125, CAP)
        if m.detail:
            for z, width in ((.038, .845), (.211, .8), (.312, .767), (.943, .765)):
                m.box(u, v, z, width, 1.011, .083, SAND if z == .211 else RIM)
            m.lathe(u, v, [(.296, 1.137), (.265, 1.211), (.291, 1.247),
                           (.247, 1.309), (.207, 1.337), (.175, 3.407),
                           (.217, 3.436), (.186, 3.512), (.238, 3.582),
                           (.304, 3.638)], WARM, 12)
        else:
            m.column(u, v, 1.117, .226, 2.539, WARM, 8, upper=.19)
        m.box(u, v, 3.627, .626, .694, .157, CAP)
        m.box(u, v, 3.758, .673, .738, .48, SAND)
        m.box(u, v, 4.141, .792, .814, .113, CAP)
    m.box(C, F-.42, 3.718, 3.274, .843, .486, WARM)
    m.box(C, F-.442, 4.083, 3.75, .924, .136, CAP)
    if m.detail:
        w = m.wall((0, F), (1, F))
        for i in range(-2, 3):
            u = C+i*.395
            w.box(u, 3.841, .172, .079, .193, RIM, .853)
            w.box(u, 3.855, .096, .059, .132, SAND, .903)
        for i in range(-10, 11):
            w.box(C+i*.167, 4.194, .081, .127, .091, RIM, .889)
    for i in (-1, 1):
        # The two sloping returns stop short of the central opening.
        a, b = (C+i*1.867, 4.181), (C+i*.823, 4.672)
        mould(m, a, b, F-.917, .928, .143, WARM)
        if m.detail:
            mould(m, (a[0], a[1]+.14), (b[0], b[1]+.14), F-.962, .977, .061, CAP)
            mould(m, (C+i*1.052, 4.181), b, F-.814, .826, .092, SHADE)
    for sign in (-1, 1):
        m.light(C+sign*1.53, F-.989, 2.148, 3.795, "ffd191")


def crest(m):
    # Curved shoulders and a ring of warm relief over the door.
    w = m.wall((0, F), (1, F))
    contour = [(-2.03, 4.92), (-1.31, 5.19), (-.88, 5.47), (-.61, 6.01),
               (-.45, 6.56), (.45, 6.56), (.61, 6.01), (.88, 5.47),
               (1.31, 5.19), (2.03, 4.92)]
    for (a, z), (b, h) in zip(contour, contour[1:]):
        fascia(m, [(C+a, 4.868), (C+b, 4.868), (C+b, h), (C+a, z)],
               F-.336, .596, WARM)
    w.box(C, 6.554, 1.012, .672, .196, CAP, .053)
    n = 16 if m.detail else 8
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        def pt(t, r):
            return (C+r*cos(t), F-.401, 5.759+r*sin(t))
        m.tri((C, F-.401, 5.759), pt(a, .454), pt(b, .454), SAND)
        if m.detail:
            m.beam(pt(a, .488), pt(b, .488), .047, CAP, 5)
    if m.detail:
        for side in (-1, 1):
            for i in range(3):
                m.beam((C+.073*side, F-.441, 5.69+i*.103),
                       (C+side*(.22+i*.051), F-.441, 5.54+i*.164), .052, WARM, 5)
        w.box(C, 5.654, .182, .093, .355, CAP, .428)


def front(m):
    a, b = section(A, D, PORCH), section(B, E, PORCH)
    m.prism([A, (C-.964, F), (C-.964, PORCH), a], 0, TERRACE, CHALK, TILE)
    m.prism([(C+.964, F), B, b, (C+.964, PORCH)], 0, TERRACE, CHALK, TILE)
    m.box(C, (F+PORCH)/2, 3.407, 1.931, PORCH-F-.013, TERRACE-3.407, CHALK, top=TILE)
    tunnel(m)
    portico(m)
    for x in (-10.886, -.765, 3.139):
        grille(m, x, x < -10)
    for x in (A[0]+.187, B[0]-.185):
        m.box(x, F-.053, 0, .353, .178, 4.669, WARM)
        m.box(x, F-.116, .012, .465, .316, 1.093, SAND)
        m.box(x, F-.153, 1.061, .546, .341, .128, CAP)
        if m.detail:
            m.box(x, F-.154, .119, .482, .333, .134, WARM)
            m.box(x, F-.112, 1.191, .439, .251, .093, RIM)
    xmid = (A[0]+B[0])/2
    width = B[0]-A[0]
    m.box(xmid, F+.041, TERRACE, width, .33, .591, CHALK)
    for z, w, h, col in ((4.591, .39, .136, SAND), (4.704, .506, .105, WARM),
                         (4.807, .616, .105, CAP)):
        m.box(xmid, F+.056, z, width+.133, w, h, col)
    pediment(m, -11.121, 4.876, 4.431, .642, True)
    pediment(m, 1.137, 4.876, 6.489, .754, True)
    crest(m)
    for x in (-11.4, 2.83):
        m.light(x, F-.419, .752, 4.473, "ffd299")


def coping(w, z):
    w.box(w.length/2, z-.051, w.length, .213, .335, WALL, -.109, top=RIM)
    if w.model.detail:
        w.box(w.length/2, z+.266, w.length, .311, .079, CORNICE, -.102)


def recessed(w, u, light, doorway=False):
    z = .151 if doorway else .762
    w.panel(u, z, 1.295, 2.789-z, DARK, .025)
    w.panel(u, z+.145, 1.018, 2.492-z, DOOR if doorway else LIT if light else GLAZING,
            .049)
    if w.model.detail:
        w.box(u, 2.754, 1.526, .229, .147, WARM, .073, top=RIM)
        w.box(u, z-.031, 1.425, .279, .135, SAND, .128)
        w.box(u, z+.015, .069, .071, 2.682-z, DOOR, .075)
        if doorway:
            w.arch(u, 2.507, 1.27, .871, DARK, .066)
        else:
            w.box(u, 1.885, 1.148, .066, .066, DOOR, .068)


def ranges(m):
    a, b = section(A, D, PORCH), section(B, E, PORCH)
    c, d = section(A, D, 10.65), section(B, E, 9.41)
    e, f, g, h = (-8.132, PORCH), (1.368, PORCH), (4.93, 9.41), (-4.88, 10.65)
    m.prism([a, e, h, c], 0, 4.065, WALL, "c3b5a7")
    m.prism([f, b, d, g], 0, 3.969, WALL, "c8b9ab")
    m.prism([c, h, g, d, E, D], 0, 4.185, BACK, "c2ae9e")
    for u, v, z in ((A, a, TERRACE), (a, c, 4.065), (c, D, 4.185),
                    (B, b, TERRACE), (b, d, 3.969), (d, E, 4.185),
                    (E, D, 4.185), (f, e, TERRACE), (e, h, 4.065),
                    (g, f, 3.969), (h, g, 4.185)):
        coping(m.wall(u, v), z)
    for u, v in ((D, A), (B, E)):
        w = m.wall(u, v)
        w.box(w.length/2, .052, w.length, .102, .488, COOL, .014)
        if m.detail:
            for x in (w.length*.312, w.length*.51, w.length*.714):
                w.box(x, 3.712, .293, .353, .211, SAND, .071)
                w.panel(x, 3.784, .193, .089, DARK, .253)
            for x in (w.length*.418, w.length*.62):
                w.panel(x, 2.486, 1.047, .52, DARK)
                w.panel(x, 2.55, .936, .398, GLAZING, .051)
                w.box(x, 2.439, 1.187, .123, .085, RIM, .037)
    rear = m.wall(E, D)
    for i in range(4):
        x = (i+.5)*rear.length/4
        if i == 1:
            rear.arch(x, .115, 1.782, 3.057, SAND, .039)
            rear.arch(x, .114, 1.524, 2.839, DARK, .06)
            rear.panel(x, .141, 1.394, 2.045, DOOR, .083)
            if m.detail:
                rear.box(x, .144, .092, .076, 2.114, DARK, .142)
                m.light(*rear.pt(x, 2.417, .12), 3.761, "ffc27c")
        else:
            recessed(rear, x, i == 3)
    for u, v, count in ((e, h, 5), (g, f, 5), (h, g, 2)):
        w = m.wall(u, v)
        for i in range(count):
            recessed(w, w.length*(i+.5)/count, i % 3 == 1, i % 2 == 0)
        m.light(*w.pt(.492*w.length, 2.631, .427), 5.07, "ffd999")
    m.prism([e, f, g, h], .017, .123, COURT)
    # Low planted beds keep the historic entrance passage clear.
    for i in (-1, 1):
        for j in (-1, 1):
            x, y = -1.702 + i*1.729 + j*.541, 4.239*j
            m.box(x, y, .121, 2.327, 5.691, .21, "a9684c", -.151, top=SOIL)
            m.box(x, y, .326, 2.071, 5.44, .291, GREEN, -.151)
            if m.detail:
                for k in range(-2, 3):
                    m.column(x+.147*k, y+.937*k, .611, .371, .169,
                             "839652" if k % 2 else "709353", 7, upper=.312)
    if m.detail:
        for x, y in ((-9.624, 4.96), (6.734, 6.541)):
            m.box(x, y, 3.969, 1.182, 1.545, .601, "b1a89d", top=COOL)
            m.column(x, y, 4.567, .439, .112, "897e74", 10)
            for i in range(4):
                m.box(x, y-.263+i*.173, 4.676, .646, .064, .041, COOL)


def build(m):
    ranges(m)
    front(m)
