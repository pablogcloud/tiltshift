"""Centro Roberto Garza Sada de Arte, Arquitectura y Diseño · Santa Catarina, Nuevo León."""
from art import along, clear_glass, metal, rectangle, silvered, warm, washed


PLACE = dict(
    name='Centro Roberto Garza Sada de Arte, Arquitectura y Diseño',
    at=[-100.422254, 25.661973],
    angle=23,
    group='building',
    view=[-3.2, -2.5, 12, 18.94, 69.8, 5],
    detail=109,
    replace=[[[-49.5, -13.5], [49.5, -13.5], [49.5, 13.5], [-49.5, 13.5]]],
    lot={'ground': [[-50.77, -14.77], [50.77, -14.77], [50.77, 14.77], [-50.77, 14.77]],
     'surface': 'lawn'},
)


# The southwest and northeast abutments stand at different grades.
# x follows the 99 m long axis. Each front has its high corner at the left.
END = 49.5
HEEL = 27.5
WIDTH = 13.5
EDGE = 11.7
TOP = 31.1
STONE = "b7b7af"
LEDGE = "c9c9bf"
FACE = "c3c1b7"
DARK = "545c5e"
SEAM = "858884"
REVEAL = "49565e"
PANE = silvered("477688")
LOBBY = warm("49636d")
RAIL = metal("78949a")
BALUSTRADE = clear_glass("8baab1")
GRASS = "a7b870"
PATH = "cac4b5"


def datum(x):
    return 3.36 if x < 0 else .18


def fold(s, t):
    # A 77 m sloping edge gives onto a ruled surface. Its opposite
    # boundary first follows the base, then climbs to the common ridge.
    heel = datum(s)
    top = 24.48 + (s < 0)*.65
    outer = ((77*t-END)*s, -EDGE*s, top+(heel-top)*t)
    if t <= .5:
        toe = ((44*t-END)*s, (4*t-1)*EDGE*s, datum(-s))
    else:
        toe = along((-HEEL*s, EDGE*s, datum(-s)), (0, 0, 17), 2*t-1)
    return outer, toe


def shade(m, s):
    # A pair of folded fans meet along the diagonal. Short shadows
    # from the stepped formwork reveal how the concrete turns.
    count = 72 if m.detail else 18
    for i in range(count):
        t = i/count
        a, b = fold(s, t)
        c, d = fold(s, t+1/count)
        # Leave a low doorway in the fan on the level, eastern side.
        gate = count//6
        if s == -1 and gate <= i < 2*gate:
            # Trim back the fan and return a vertical wall inside the opening.
            high = 3.15
            e = along(b, a, (high-b[2])/(a[2]-b[2]))
            f = along(d, c, (high-d[2])/(c[2]-d[2]))
            p = (b[0]+2.45, b[1], b[2])
            q = (d[0]+2.45, d[1], d[2])
            g, h = (*p[:2], high), (*q[:2], high)
            m.quad(e, g, h, f, DARK)
            tint = LOBBY if gate*1.21 <= i+.5 < gate*1.68 else REVEAL
            m.quad(p, g, h, q, tint)
            if i == gate:
                m.quad(b, p, g, e, STONE)
            if i == 2*gate-1:
                m.quad(f, h, q, d, STONE)
            if m.detail:
                m.beam(g, h, .11, RAIL, 4)
                if i%2 == 0:
                    m.beam(p, g, .12, RAIL, 4)
                m.beam(along(p, g, .79), along(q, h, .79), .065, RAIL, 4)
            b, d = e, f
        if m.detail:
            u, v = along(a, c, .72), along(b, d, .72)
            crest = (u[0], u[1]-.03*s, u[2]-.215)
            toe = (v[0]+s*.12, v[1]-.02*s, v[2]-.115)
            m.quad(a, b, toe, crest, washed("c8c5b6") if i%6 else washed("c3c0ae"))
            m.quad(crest, toe, d, c, "a4a69e")
            m.tri(c, a, crest, STONE)
            m.tri(b, d, toe, DARK)
        else:
            m.quad(a, b, d, c, washed("c8c5b6") if i%2 else "acafa3")
    # A solid fascia along the visor shelters the folds.
    a = fold(s, 0)[0]
    b = fold(s, 1)[0]
    c = (b[0], -WIDTH*s, b[2])
    d = (a[0], -WIDTH*s, a[2])
    m.quad(a, b, c, d, STONE)
    if m.detail:
        for i in range(1, 14):
            m.wire(along(a, b, i/14), along(d, c, i/14), .026, SEAM)
    for t in (.09, .2, .33, .47):
        u, v = fold(s, t)
        x, y, z = along(v, u, .092)
        m.light(x+1.1*s, y-.6*s, z-.46, 11.4, "ffdcaa")
        x, y, z = along(v, u, .53)
        m.light(x+2*s, y, z-1.26, 13.2, "ffe3b0")


def elevation(m, s):
    a = fold(s, 0)[0]
    b = fold(s, 1)[0]
    y = -WIDTH*s
    h, k = a[2], b[2]
    # Concrete panels with quiet offsets, drawn without automatic windows.
    if m.detail:
        for i in range(22):
            u = i*4.5-END
            v = u+4.5
            stop = min(HEEL, v)
            if u < HEEL:
                z, w = [h+(k-h)*(x+END)/77 for x in (u, stop)]
                tint = [FACE, "c0bfb6", "c2c0b7", "c4c2b9"][i%4]
                m.quad((s*u, y, z), (s*stop, y, w), (s*stop, y, TOP), (s*u, y, TOP), tint)
            if v > HEEL:
                w = max(HEEL, u)
                m.quad((s*w, y, k), (s*v, y, k), (s*v, y, TOP), (s*w, y, TOP), FACE)
            if i:
                z = max(k, h+(k-h)*(u+END)/77)
                m.wire((s*u, y-.02*s, z), (s*u, y-.02*s, TOP), .016, SEAM)
        for i in range(1, 23):
            z = TOP-1.35*i
            if z <= k:
                break
            x = max(-END, HEEL-(z-k)*77/(h-k))
            m.wire((s*x, y-.02*s, z), (s*END, y-.02*s, z), .025 if i%4 == 0 else .014, SEAM)
    else:
        m.quad((-s*END, y, h), (s*HEEL, y, k), (s*HEEL, y, TOP), (-s*END, y, TOP), FACE)
        m.quad((s*HEEL, y, k), (s*END, y, k), (s*END, y, TOP), (s*HEEL, y, TOP), FACE)
    slit = [(-28, 21.25), (-8, 15.85), (10, 10.45), (24, 5.05)]
    for left, z in slit if s == 1 else slit[:-1]:
        right = 28.5
        mid = (right+left)*s/2
        width = right-left
        if m.detail:
            m.box(mid, y-.036*s, z-.09, width+.2, .11, 1.01, REVEAL)
            n = max(3, round(width/2.12))
            for i in range(n):
                u = s*(left+(i+.5)*width/n)
                m.box(u, y-.12*s, z, width/n-.082, .078, .81, PANE if i%7 == 1 else LOBBY)
            m.box(mid, y-.15*s, z-.11, width+.29, .325, .1, LEDGE)
        else:
            m.box(mid, y-.06*s, z, width, .17, .91, LOBBY)

def plinth(m):
    # The uphill entrance tucks under a bank while the opposite fan
    # opens directly onto the walk. Keep the crossing open at z = 0.
    east = [(HEEL, -WIDTH), (END, -WIDTH), (END, EDGE), (HEEL, -EDGE)]
    m.prism(east, 0, datum(1), STONE, cap=SEAM)
    vestibule = [(34.25, -3.91), (37.42, -3.91), (44.76, 3.91), (41.97, 3.91)]
    m.prism(vestibule, 0, .16, STONE, cap=PATH)
    m.light(39.23, .7, 2.63, 5.38, "ffcf92")
    m.box(-40.55, 0, 0, 17.9, 27, datum(-1), STONE, top=GRASS, bottom=False)
    m.box(-40.55, 0, .34, 17.97, 27.04, 2.67, "a5ae7e", bottom=False)
    m.box(-49.25, 0, .15, .59, 27.11, 3.31, "b2b2a9", bottom=False)
    m.box(-28.2, 0, 2.78, 7.13, 26.88, .56, SEAM, top=GRASS)
    for s in (-1, 1):
        x0, x1, x2 = -31.61, -24.7, -16.6
        bank = [(x0, 2.31*s), (x2, 3.08*s), (x2, 13.5*s), (x0, 13.5*s)]
        crest = [(x0, 1.84*s), (x1, 1.84*s), (x1, 13.5*s), (x0, 13.5*s)]
        if s < 0:
            bank, crest = bank[::-1], crest[::-1]
        m.prism(bank, 0, 3.36, GRASS, GRASS, roof=crest)
        m.beam((x1, 1.83*s, 3.24), (x2, 3*s, .186), .168, LEDGE, 4)
        m.box(-29.6, s*1.96, 0, 9.73, .33, 3.03, STONE, bottom=False)
        m.box(-31.36, s*.94, 0, .28, 1.82, 2.76, LOBBY, bottom=False)
        if m.detail:
            m.box(-31.14, s*.93, 1.26, .16, 1.84, .13, RAIL)
    m.box(-24.64, 0, 2.83, .43, 3.88, .52, LEDGE)
    m.light(-27, 0, 2.52, 6.47, "ffcf93")
    m.box(5, 0, .011, 73, 4.52, .08, PATH, bottom=False)
    m.box(0, 0, .01, 5.32, 27.27, .14, PATH, bottom=False)
    if m.detail:
        for x in range(-30, 40, 3):
            if abs(x) > 3:
                m.wire((x, -2.25, .101), (x, 2.25, .101), .027, "a2a39b")


def endwall(m, s):
    # A glazed landing and galleries are set deep into each end.
    x = END*s
    base, lintel = datum(s), 25.45
    m.box(48.94*s, 0, lintel, 1.12, 27, TOP-lintel, STONE, top=False)
    for v in (-9, 9):
        m.box(48.92*s, v, base, 1.16, 9, lintel-base, STONE, top=False, bottom=False)
    m.box(44.49*s, 0, base, .43, 9, lintel-base, DARK)
    for v in (-4.5, 4.5):
        m.box(46.43*s, v, base, 4.78, .3, lintel-base, "8d908b")
    m.box(46.82*s, 0, base, 5.16, 8.98, .33, LEDGE)
    m.box(46.45*s, 0, lintel-.22, 4.57, 8.99, .42, STONE)
    for i in range(4):
        z = 3.65+i*5.4
        m.box(44.76*s, 0, z, .16, 8.84, 4.72, LOBBY)
        m.box(46.61*s, 0, z-.33, 4.47, 8.96, .46, FACE)
        if m.detail:
            m.box(48.92*s, 0, z+.12, .096, 8.96, 1.11, BALUSTRADE)
            m.box(48.92*s, 0, z+1.21, .135, 8.96, .082, RAIL)
            for j in range(-2, 3):
                m.box(44.96*s, 1.49*j, z, .17, .12, 4.84, DARK)
            if s < 0 and i < 3:
                # The returning flight is visible behind the outer run.
                m.box(46.9*s, 3.21, z+2.49, 3.77, 1.81, .36, FACE)
                m.box(46.9*s, -3.21, z-.21, 3.77, 1.81, .36, FACE)
                for k in (1, -1):
                    x = (46.94+.86*k)*s
                    h = z+1.35*(1-k)
                    for j in range(18):
                        m.box(x, k*(j-8.5)*.286, h+.15*j, 1.68, .31, .17, STONE)
                    m.beam((x-.77, -k*2.56, h+1.04),
                           (x-.77, k*2.56, h+3.75), .069, RAIL, 4)
    if s > 0:
        m.box(48.52, 0, base, .27, 8.8, 3.23, LOBBY)
        for y in (-2.81, -1.42, 0, 1.42, 2.81):
            m.box(48.74, y, base, .19, .12, 3.24, REVEAL)
    if m.detail:
        for i in range(1, 22):
            z = TOP-i*1.35
            if z < base:
                break
            for side in (-1, 1):
                v = 4.53 if z < lintel else 0
                m.wire((x+s*.025, side*v, z), (x+s*.025, side*WIDTH, z), .019, SEAM)
    m.light(46.3*s, 0, 7.6, 8.85, "ffdbaf")


def courts(m):
    specs = [(-36, -4.28, 7.31, 15.54, 22.56),
             (0, -.2, 26.71, 9.12, 20.7),
             (36, 4.28, 7.31, 15.54, 22.56)]
    openings = [rectangle(x, y, w, d) for x, y, w, d, z in specs]
    m.cap(rectangle(0, 0, 99, 27), TOP, "d1d0c6", openings)
    for (x, y, w, d, z), cut in zip(specs, openings):
        ring = cut[::-1]
        m.sides(ring, z, ring, TOP, DARK)
        m.cap(cut, z, "898b87")
        for j in range(2):
            a = z+.52+4.59*j
            small = rectangle(x, y, w-.25, d-.25)[::-1]
            m.sides(small, a, small, min(TOP-.77, a+3.97), PANE)
            if m.detail:
                for s in (-1, 1):
                    m.box(x, y+(d-.38)*s/2, a-.35, w-.2, .39, .47, STONE)
                    m.box(x+(w-.38)*s/2, y, a-.35, .39, d-.2, .47, STONE)
        if m.detail:
            for i in range(4):
                a, b = cut[i], cut[(i+1)%4]
                m.beam((*a, TOP-.12), (*b, TOP-.12), .18, FACE, 4)
            if x == 0:
                for u in (-7, 7):
                    m.box(u, y, 26, 2.32, d, .46, LEDGE)
                    for v in (u-1.13, u+1.13):
                        m.box(v, y, 26.45, .135, d, .96, BALUSTRADE)
                        m.box(v, y, 27.35, .15, d, .08, RAIL)
            else:
                for u in (-1, 1):
                    for i in range(18):
                        m.box(x+u*1.29, y+(i-8.5)*.29*u, z+i*.15+(u+1)*1.35,
                              2.3, .31, .17, LEDGE)
    if m.detail:
        for v in (-13.21, 13.21):
            m.box(0, v, TOP, 98.98, .56, .215, LEDGE, bottom=False)
        for u in (-49.2, 49.2):
            m.box(u, 0, TOP, .54, 26, .215, LEDGE, bottom=False)
        for u in (-45, -27, -18, 18, 27, 45):
            m.wire((u, -13.08, TOP+.032), (u, 13.08, TOP+.032), .043, "aeafa9")
        for u in (-49, 49):
            for v in (-13, 13):
                m.light(u, v, TOP+.42, 1.82, "ea5442", True)


def build(m):
    plinth(m)
    for side in (-1, 1):
        shade(m, side)
        elevation(m, side)
        endwall(m, side)
    courts(m)
