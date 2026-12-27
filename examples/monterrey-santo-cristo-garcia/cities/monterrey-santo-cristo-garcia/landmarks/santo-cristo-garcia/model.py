"""Capilla del Santo Cristo de la Agonía · García, Nuevo León."""
from math import cos, pi, sin, sqrt

from art import brass, circle, glass, metal, warm


PLACE = dict(
    name='Capilla del Santo Cristo de la Agonía',
    at=[-100.597229813, 25.811829507],
    angle=-169.6,
    group='building',
    view=[1.94, -2.65, 3.19, 20.48, 60, 145],
    detail=38,
    replace=[[[-5.12, -10.34], [5.38, -10.34], [5.38, -7.51], [4.2, -7.51], [4.2, 2.43],
      [10.28, 2.43], [10.28, 10.67], [-5.12, 10.67]]],
    lot={'ground': [[-6.72, -15.38], [6.43, -15.38], [6.43, 1.68], [12.46, 1.68], [12.46, 11.38],
                [-6.72, 11.38]],
     'surface': 'plaza'},
)


# The old north entrance to Santo Cristo. Its short sacristy turns west,
# towards the little passage beside the fenced forecourt.
F = -10.34
R = 10.67
DOOR = -1.226
BELL = (3.956, -8.924)
WALL = "f1e8d8"
WHITE = "faf0df"
SHADOW = "d6c4ab"
VAULT = "d0bda3"
BUFF = "e2bc85"
OCHRE = "c69152"
EDGE = "dfa969"
RUST = "a96c36"
SEAM = "a48773"
TRIM = "815535"
NUT = "6b4133"
WOOD = "59362a"
DARK = "372623"
ABYSS = "614532"
LEAD = metal("4e453c")
GRILLE = metal("463a37")
COPPER = brass("88704a")
CLAY = "9e6952"
PAVING = "c69779"
SAPPHIRE = "39528b"
GLASS = glass("53565a")
LAMP = warm("bb8752")


def finial(m, x, y, z, r):
    m.box(x, y, z, r*1.57, r*1.57, .164, BUFF)
    m.column(x, y, z+.153, r*.86, .116, RUST, 6, upper=r)
    m.column(x, y, z+.264, r, .115, EDGE, 6, upper=.47*r)
    if m.detail:
        m.column(x, y, z+.371, .45*r, .071, OCHRE, 6, upper=.119*r)


def cell(m, a, b):
    w = m.wall(a, b)
    mid = w.length/2
    r, base, spring, head = .658, 7.472, 10.032, 11.186
    jamb = mid-r
    for x in (jamb/2, w.length-jamb/2):
        w.box(x, base, jamb, .405, head-base, WALL, -.202)
    for x in (mid-r, mid+r):
        w.box(x, spring-.089, .218, .456, .118, OCHRE, -.181)
    n = 12 if m.detail else 6
    def point(i, d=0, top=False):
        angle = pi*i/n
        return w.pt(mid+r*cos(angle), head if top else spring+r*sin(angle), d)
    for i in range(n):
        m.quad(point(i+1), point(i), point(i, 0, True), point(i+1, 0, True), WALL)
        m.quad(point(i, -.405), point(i+1, -.405), point(i+1, -.405, True),
               point(i, -.405, True), SHADOW)
        m.quad(point(i), point(i+1), point(i+1, -.405), point(i, -.405), SEAM)
    if m.detail:
        for u in (.149, w.length-.149):
            w.box(u, base+.059, .135, .108, 3.337, WHITE, .01)
        for u in (mid-r-.079, mid+r+.079):
            w.box(u, 7.673, .089, .081, 2.324, SHADOW, .014)


def lantern(m):
    x, y = BELL
    m.box(x, y, 0, 2.848, 2.832, 7.439, WALL)
    for z, width, h, c in ((7.16, 3.043, .121, TRIM), (7.255, 3.217, .164, EDGE),
                           (7.414, 3.063, .136, OCHRE)):
        m.box(x, y, z, width, width, h, c)
    pts = [(x+i*1.256, y+j*1.256) for i, j in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]
    for a, b in zip(pts, pts[1:]+pts[:1]):
        cell(m, a, b)
    m.box(x, y, 10.195, 1.996, .182, .165, WOOD)
    m.column(x, y, 9.93, .075, .278, LEAD, 8)
    m.lathe(x, y, [(.417, 9.166), (.415, 9.259), (.336, 9.335), (.238, 9.8),
                    (.172, 9.94)], COPPER, 12 if m.detail else 6)
    m.column(x, y, 9.147, .423, .075, DARK, 10)
    if m.detail:
        m.column(x, y, 9.016, .081, .157, LEAD, 7)
    for z, width, h, c in ((11.001, 2.631, .151, OCHRE), (11.149, 2.731, .141, BUFF),
                           (11.276, 2.882, .116, RUST), (11.38, 2.97, .132, EDGE)):
        m.box(x, y, z, width, width, h, c)
    for a, b in pts:
        finial(m, a, b, 11.447, .236)
    # A small octagonal cap with blue diamonds, a vented pinnacle and iron cross.
    m.column(x, y, 11.469, 1.302, .505, WALL, 8, upper=1.205, phase=pi/8)
    m.column(x, y, 11.942, 1.286, .119, OCHRE, 8, phase=pi/8)
    m.column(x, y, 12.055, 1.217, 1.304, BUFF, 8, upper=.331, phase=pi/8)
    for i in range(8):
        a = i*pi/4
        def pt(s, h):
            r = 1.147-.627*h
            return x+r*cos(a)-s*sin(a), y+r*sin(a)+s*cos(a), 12.055+h
        m.quad(pt(0, .39), pt(.201, .67), pt(0, .937), pt(-.201, .67), SAPPHIRE)
    m.column(x, y, 13.337, .352, .676, WALL, 8, phase=pi/8)
    if m.detail:
        for w in m.walls(circle(x, y, .352, 8, pi/8)):
            w.panel(w.length/2, 13.445, .099, .366, ABYSS, .019)
    m.column(x, y, 13.981, .411, .175, OCHRE, 8, upper=.169, phase=pi/8)
    m.box(x, y, 14.138, .056, .055, .822, LEAD)
    m.box(x, y, 14.582, .686, .058, .056, LEAD)
    if m.detail:
        m.box(x, y, 14.746, .352, .043, .045, LEAD)
    m.light(x, y-.39, 8.802, 2.467, "ffb968")


def face(m):
    f = m.wall((0, F), (1, F))
    c = DOOR
    # Two blind niches flank a barred rectangular opening. Each pair of
    # shallow pilasters has its own plinth and capital.
    f.arch(c, .127, 1.743, 2.788, RUST, .064)
    f.arch(c, .128, 1.611, 2.67, DARK, .073)
    f.arch(c, .14, 1.411, 2.514, WOOD, .087)
    f.box(c, .115, 1.912, .348, .122, SEAM, .16)
    if m.detail:
        for i in range(-3, 4):
            f.box(c+i*.198, .176, .015, .031, 1.931, DARK, .102)
        for z in (.498, 1.628):
            f.box(c, z, 1.379, .057, .054, LEAD, .127)
        f.box(c, .143, .052, .043, 2.464, TRIM, .138)
    for side in (-1, 1):
        s = c+1.567*side
        f.arch(s, 4.456, .733, 1.385, SHADOW, .029)
        f.arch(s, 4.467, .599, 1.294, "917357", .044)
        f.box(s, 4.317, .865, .277, .145, TRIM, .107, top=EDGE)
        for dx in (.828, 2.278):
            u = c+dx*side
            outer = dx>2
            if outer:
                f.box(u, 0, .282, .181, 3.17, OCHRE, .079)
                f.box(u, 2.853, .432, .304, .151, RUST, .118)
            elif m.detail:
                f.box(u, .148, .08, .094, 2.93, OCHRE, .041)
            f.box(u, 3.251, .387, .282, .722, EDGE, .118)
            f.box(u, 3.957, .249, .213, 2.211, OCHRE, .09)
            f.box(u, 6.038, .399, .309, .202, EDGE, .132)
            if m.detail:
                f.box(u, 3.914, .432, .317, .092, RUST, .142)
                f.box(u, 4.006, .287, .256, .163, BUFF, .099)
                f.box(u, 6.244, .472, .343, .079, RUST, .151)
    f.panel(c, 4.266, 1.131, 1.672, TRIM, .047)
    f.panel(c, 4.358, .972, 1.477, GLASS, .073)
    f.box(c, 4.179, 1.314, .363, .17, OCHRE, .149, top=RUST)
    if m.detail:
        for i in range(-3, 4):
            f.box(c+.133*i, 4.342, .036, .042, 1.528, GRILLE, .147)
        f.box(c, 5.742, 1.036, .055, .049, GRILLE, .141)
    for z, width, h, col, d in ((3.006, 5.354, .161, RUST, .351),
                                  (3.146, 5.504, .139, EDGE, .423),
                                  (6.28, 4.947, .137, OCHRE, .311)):
        f.box(c, z, width, d, h, col, d/2-.023)
    crown(m)
    for u in (c-2.155, c+2.155):
        m.light(*f.pt(u, 3.938, .319), 3.564, "ffcf87")


def crown(m):
    w = m.wall((0, F), (1, F))
    x = DOOR
    # Stepped frontispiece with corner scrolls and a shallow central cartouche.
    for i, (s, z, width, head) in enumerate([(0, 6.323, 7.417, 6.82),
                                            (0, 6.778, 5.78, 7.273),
                                            (0, 7.243, 3.866, 7.71)]):
        w.box(x+s, z, width, .534, head-z, WHITE, -.254)
        w.box(x+s, head-.09, width+.143, .754, .132, OCHRE, -.141)
        if m.detail:
            w.box(x+s, head-.186, width+.071, .622, .114, RUST, -.15)
            w.box(x+s, head+.036, width+.17, .785, .067, EDGE, -.144)
        for sign in (-1, 1):
            finial(m, x+sign*(width/2-.28), F+.036, head+.069, .204)
    w.arch(x, 7.303, 1.238, .998, OCHRE, .251)
    w.arch(x, 7.333, 1.051, .88, RUST, .265)
    w.box(x, 7.684, 1.026, .628, .432, WHITE, -.113)
    w.box(x, 8.02, .393, .439, .384, EDGE, -.083)
    m.column(x, F+.061, 8.398, .278, .49, BUFF, 4, upper=.106, phase=pi/4)
    m.column(x, F+.061, 8.884, .059, .491, TRIM, 6)
    if m.detail:
        for sign in (-1, 1):
            pts=[]
            for i in range(10):
                a, r = i*pi/5, .401-i*.031
                pts.append(w.pt(x+sign*(3.081-r*sin(a)), 6.956-r*cos(a), .199))
            m.rail(pts, .072, EDGE, 5)
        for dx, z in ((3.086, 4.735), (-3.214, 4.668)):
            w.box(x+dx, z, .266, .359, .181, OCHRE, .165)


def vault(m, mid):
    # Intersection of two shallow barrel vaults. Split the diagonal creases
    # explicitly rather than smoothing over the groins with a dome.
    n = 7 if m.detail else 3
    h, half, depth = 6.449, 3.311, 5.132

    def pt(i, j):
        a, b = i/n, j/n
        rise = 2.133*sqrt(max(0, 1-min(a*a, b*b)))
        return DOOR+a*half, mid+b*depth, h+rise
    for i in range(-n, n):
        for j in range(-n, n):
            a, b, c, d = pt(i, j), pt(i+1, j), pt(i+1, j+1), pt(i, j+1)
            if i == -j-1:
                m.quad(b, c, d, a, VAULT)
            else:
                m.quad(a, b, c, d, VAULT)
    for i in range(-n, n):
        for p, q in ((pt(i, -n), pt(i+1, -n)), (pt(n, i), pt(n, i+1)),
                     (pt(i+1, n), pt(i, n)), (pt(-n, i+1), pt(-n, i))):
            m.quad((p[0], p[1], 6.365), (q[0], q[1], 6.365), q, p, SHADOW)


def buttress(m, x, y, z, width, length, direction):
    bottom = [(x, y), (x+length, y), (x+length, y+width), (x, y+width)]
    front = x+(length-.46)*direction
    top = [(front, y), (front+.46, y), (front+.46, y+width), (front, y+width)]
    m.prism(bottom, 0, z, WALL, WHITE, roof=top)


def nave(m):
    m.box(-1.205, .165, 0, 7.83, 21.01, 6.427, WALL, top=SHADOW)
    m.box(3.288, 1.511, 0, 1.83, 18.184, 5.328, WALL, top=VAULT)
    for mid in (-4.994, 5.268):
        vault(m, mid)
    for side in (-1, 1):
        x = DOOR+3.552*side
        m.box(x, .17, 6.415, .483, 20.998, .467, WHITE, top=SHADOW)
        if side == -1:
            for y in (-9.866, -.395, 9.244):
                buttress(m, -6.095, y, 6.191, .967, 1.166, 1)
    m.box(-1.288, 10.532, 6.331, 7.589, .324, .619, WALL, top=WHITE)
    m.box(7.20, 6.55, 0, 6.16, 8.24, 5.396, WALL, top=VAULT)
    for y in (2.443, 8.887):
        buttress(m, 10.201, y, 4.654, .912, 1.867, 0)
        m.box(10.232, y+.461, 4.644, .834, .961, .461, WALL)
    for a, b in (((10.28, 2.446), (10.28, R)), ((10.28, R), (4.156, R)),
                 ((4.152, 2.446), (10.28, 2.446))):
        w = m.wall(a, b)
        w.box(w.length/2, 5.341, w.length, .224, .254, WHITE, -.105, top=BUFF)
    if m.detail:
        for w, j in ((m.wall((10.281, 2.451), (10.281, R)), 4.088),
                     (m.wall((10.28, R), (5.12, R)), 2.294)):
            w.panel(j, 2.177, 1.085, 1.63, TRIM, .043)
            w.panel(j, 2.259, .911, 1.428, GLASS, .054)
            for dx in (-.331, 0, .331):
                w.box(j+dx, 2.231, .053, .041, 1.518, GRILLE, .097)
        for x in (-3.72, 1.333):
            m.box(x, R+.069, 5.929, .284, .363, .215, OCHRE)
        west = m.wall((4.207, -7.406), (4.207, 2.424))
        west.arch(1.437, .132, 1.566, 2.67, RUST)
        west.arch(1.437, .131, 1.354, 2.55, WOOD, .062)
        m.light(*west.pt(1.445, 2.358, .174), 3.948, "ffca82")


def rail(w, runs):
    m = w.model
    span = w.length/runs
    w.box(w.length/2, 0, w.length, .163, 1.017, WALL)
    w.box(w.length/2, 1.008, w.length, .207, .089, SEAM)
    for i in range(runs+1):
        w.box(span*i, 0, .202, .214, 2.231, WHITE)
    for z in (1.139, 2.177):
        w.box(w.length/2, z, w.length, .063, .049, GRILLE)
    for i in range(runs):
        for j in range(6 if m.detail else 3):
            u = span*(i+(j+.5)/(6 if m.detail else 3))
            w.box(u, 1.096, .039 if m.detail else .052, .047, 1.135, GRILLE)
        if m.detail:
            u = span*(i+.5)
            for dx in (-.228, .228):
                m.beam(w.pt(u, 1.254), w.pt(u+dx, 1.642), .018, GRILLE, 4)
                m.beam(w.pt(u+dx, 1.642), w.pt(u, 2.033), .018, GRILLE, 4)


def court(m):
    y = -14.792
    m.box(.015, (F+y)/2, .019, 11.584, F-y, .096, CLAY, top=PAVING)
    m.box(4.992, (F+2.43)/2, .011, 1.611, 2.43-F, .108, CLAY, top=PAVING)
    rail(m.wall((-5.758, y), (-3.468, y)), 1)
    rail(m.wall((-1.425, y), (5.79, y)), 4)
    rail(m.wall((-5.758, y), (-5.758, F)), 2)
    rail(m.wall((5.79, y), (5.79, -6.95)), 3)
    rail(m.wall((5.79, -4.962), (5.79, 2.43)), 3)
    if m.detail:
        # Gate hung open on the inside, away from the public sidewalk.
        for end in (-3.462, -1.427):
            for i in range(4):
                m.box(end, y+.149+i*.222, .133, .041, .041, 1.911, GRILLE)
            for z in (.18, 1.176, 2.013):
                m.box(end, y+.502, z, .057, 1.042, .048, GRILLE)
    m.light(-2.35, F-.747, 1.581, 3.415, "ffbb78")


def build(m):
    nave(m)
    lantern(m)
    face(m)
    court(m)
