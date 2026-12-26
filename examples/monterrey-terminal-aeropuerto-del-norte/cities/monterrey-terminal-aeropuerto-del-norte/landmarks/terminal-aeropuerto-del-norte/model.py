"""Terminal del Aeropuerto Internacional del Norte · General Zuazua, Nuevo León."""
from math import cos, sin

from art import along, clear_glass, edges, lit, metal, rectangle, silvered


PLACE = dict(
    name='Terminal del Aeropuerto Internacional del Norte',
    at=[-100.23834482, 25.8599102],
    angle=58.2,
    group='building',
    view=[2.15, -0.22, 4.1, 19.54, 64, -35],
    detail=113,
    replace=[[[-26, -4], [-11, -4], [-11, -8], [2, -8], [2, -6], [10, -6], [10, -2], [25, -2],
      [25, -8], [34.5, -8], [34.5, 11], [22, 11], [22, 14], [-26, 14]]],
    lot={'ground': [[-27.5, -5.5], [-17, -5.5], [-17, -16.5], [5, -16.5], [5, -9.5], [12, -9.5],
                [12, -4], [23, -4], [23, -10], [35.8, -10], [35.8, 13], [23.5, 13],
                [23.5, 15.8], [-27.5, 15.8]],
     'surface': 'plaza'},
)


WHITE = "e4e4df"
IVORY = "f4f1e9"
SHADE = "a5b4b7"
EDGE = "72828a"
ROOF = "b6b5ad"
SEAM = "889497"
BLUE = "144774"
CAP = "234961"
FRAME = metal("424b54")
SHADOW = "293239"
SILVER = metal("c7d2d5")
GREEN = clear_glass("5a8281")
SKY = silvered("588795")


def envelope(m):
    # West high hall, stepped apron wing, lower east link and extension.
    tall = [(-26, -4), (-11, -4), (-11, -8), (-2, -8), (-2, .7),
            (22, .7), (22, 14), (-26, 14)]
    lower = [(-2, -8), (2, -8), (2, -6), (10, -6), (10, -2),
             (25, -2), (25, 11), (22, 11), (22, .7), (-2, .7)]
    for ring, h in [(lower, 5.7), (tall, 9.18)]:
        m.prism(ring, 0, h, WHITE, cap=ROOF)
        for w in m.walls(ring):
            mid = w.length/2
            w.box(mid, h-.13, w.length, .21, .28, IVORY, -.08)
            if m.detail:
                w.panel(mid, .03, w.length, .44, SHADE, .035)
                w.panel(mid, 3.7, w.length, .045, SHADE, .04)
                for i in range(1, round(w.length/4)):
                    w.panel(i*w.length/round(w.length/4), .49, .039, h-.73, SHADE)
    front = m.wall((-26, -4), (-11, -4))
    front.panel(10.4, 5.31, 2.11, 1.85, EDGE)
    front.panel(10.4, 5.39, 1.98, 1.72, GREEN, .061)
    front.box(10.4, 5.32, 2.25, .23, .12, IVORY, .1)
    end = m.wall((-26, 14), (-26, -4))
    for u in (4, 7.8, 13.7):
        end.panel(u, 4.7, 1.48, 2.06, GREEN)
        end.box(u, 4.62, 1.71, .25, .12, IVORY, .08)
        if m.detail:
            end.panel(u, 4.7, .073, 2.06, FRAME, .083)
    end.panel(2.7, .06, 1.9, 2.88, SHADE, .071)
    if m.detail:
        for x in (5.6, 8.7):
            m.box(x, -.84, 5.7, .88, 1.42, .3, SHADE, top=EDGE)
        link = m.wall((10, -2), (25, -2))
        for x in (3.8, 7.7):
            link.panel(x, 3.71, 2.23, .63, GREEN, .084)
        link.panel(12.27, .09, 1.7, 2.87, EDGE, .088)
        link.panel(12.27, .14, 1.58, 2.76, SHADE, .111)
        link.box(12.27, 3.09, 1.85, .36, .09, IVORY, .18)
        m.light(*link.pt(12.3, 2.88, .67), 4.93, "ffd6a4")
    # Silver annex. Long folded glazing breaks occur between projecting fins.
    m.box(29.75, 1.5, 0, 9.5, 19, 6.2, SILVER, top=ROOF, bottom=False)
    front = m.wall((25, -8), (34.5, -8))
    side = m.wall((34.5, -8), (34.5, 11))
    for wall in (front, side):
        wall.box(wall.length/2, 6.15, wall.length, .25, .23, SILVER)
        for i in range(1, 4):
            wall.panel(wall.length/2, i*1.51, wall.length, .092, EDGE)
    for i in range(4):
        s = 1.83+1.79*i
        front.panel(s, .15, .83, 6.06, CAP, .066)
        front.panel(s, .17, .58, 6, SKY, .078)
        for j in (-1, 1):
            front.box(s+.49*j, .03, .25, .48, 6.27, SILVER, .23)
    side.panel(13.64, 0, 2.73, 3.48, EDGE, .06)
    side.panel(13.64, .08, 2.45, 3.26, FRAME, .1)
    side.box(13.64, 3.47, 3.21, 1.22, .13, SILVER, .57)
    if m.detail:
        side.row(4, 4.57, .83, 2.2, GREEN, margin=2)
        m.light(*side.pt(13.64, 3.26, .95), 4.8, "ffdcaf")


def airside(m):
    # Light-touch interpretation of the apron doors. The raised square
    # projecting through the roof is distinct from the entrance canopy.
    apron = m.wall((22, 14), (-26, 14))
    apron.panel(24, 1, 43.9, 2.41, EDGE, .064)
    apron.panel(24, 1.13, 43.55, 2.13, GREEN, .094)
    apron.row(9, 5.55, 1.59, 2.52, EDGE, margin=3.6, out=.084)
    apron.row(9, 5.64, 1.42, 2.35, GREEN, margin=3.6, out=.137)
    if m.detail:
        apron.row(9, 5.64, 1.42, .063, CAP, margin=3.6, out=.168)
    for s in (6.7, 24.5, 40.3):
        apron.panel(s, .04, 3.72, 3.46, CAP, .115)
        apron.panel(s, .12, 3.54, 3.07, SKY, .14)
        apron.box(s, 3.49, 4.83, 1.54, .2, WHITE, .74)
        if m.detail:
            for ds in (-1.76, 0, 1.76):
                apron.box(s+ds, .03, .081, .13, 3.29, SILVER, .162)
            apron.box(s, 3.39, 2.26, .14, .054, lit("ffe7be"), 1.06)
        m.light(*apron.pt(s, 3.02, .86), 6.7, "ffde9d")
    if m.detail:
        apron.row(28, 1, 2.41, .095, CAP, margin=1.25, out=.116)
    x, y = 17.48, 9.8
    m.box(x, y, 9.11, 5.68, 4.15, 1.1, SHADE)
    m.box(x, y, 10.13, 6.4, 4.81, .23, IVORY)
    a, b = rectangle(x, y, 5.6, 4), rectangle(x, y, 5.88, 4.33)
    m.prism(a, 10.35, 11.98, SKY, cap=False, roof=b)
    m.box(x, y, 11.95, 6.4, 4.85, .29, IVORY, top=SHADE)
    for (p, q), (r, t) in zip(edges(a), edges(b)):
        for j in range(3 if m.detail else 1):
            u, v = along(p, q, j/3), along(r, t, j/3)
            m.beam((*u, 10.28), (*v, 12), .092, WHITE, 4)
    for dx, dy, h in ((1.3, -.65, 2.97), (-.85, .25, 1.77)):
        m.column(x+dx, y+dy, 12.21, .064, h, FRAME, 5, .044)
    m.light(x, y-1.77, 10.96, 3.1, "e7fdff")
    if m.detail:
        for i in range(2):
            yy = 7.46+i*1.13
            m.box(-17, yy, 9.18, 2.5, .95, .61, EDGE, top=SHADE)
            for xx in (-17.72, -16.28):
                m.column(xx, yy, 9.79, .37, .093, FRAME, 9)
        for x in (-20.2, -11.1, -2.1, 7):
            m.box(x, 5.15 if x < -3 else 7.36, 9.18, .062, 17.59 if x < -3 else 12.76,
                  .047, SEAM)
        for x in (-22, 5, 27):
            z = 9.18 if x < 0 else 5.7 if x < 20 else 6.2
            m.column(x, 4, z, .24, .62, SILVER, 8, cap=EDGE)
        m.light(18.75, 9.16, 15.11, 2.21, "ff6b46", True)


def check_in(m):
    # White inset under a deep blue lintel. Keep the arrival route under
    # the canopy open at both ends.
    entry = m.wall((-11, -8), (-2, -8))
    for s in (.32, 8.68):
        entry.box(s, .01, .64, .7, 10.47, BLUE, .28)
    entry.box(4.5, 8.84, 8.99, .71, 1.64, BLUE, .29)
    m.box(-6.5, -5.13, 9.16, 9, 5.96, 1.28, WHITE, top=IVORY)
    entry.box(4.5, 8.12, 7.73, .56, .74, IVORY, .205)
    entry.panel(4.5, 0, 7.74, 8.15, CAP, .071)
    entry.panel(4.5, 3.31, 7.42, 4.67, GREEN, .094)
    entry.panel(4.5, .05, 7.45, 3.14, clear_glass("72928e"), .116)
    for j in range(5):
        entry.box(.75+j*1.88, .05, .102, .13, 8.11, SILVER, .144)
    for z in (3.08, 6.14):
        entry.box(4.5, z, 7.54, .18, .11, SILVER, .16)
    if m.detail:
        entry.box(4.5, 3.38, 7.52, .19, .084, lit("ffe5b4"), .21)
        for x in (4.24, 4.76):
            entry.box(x, 1.05, .067, .15, .64, WHITE, .21)
    for x in (-9, -4):
        m.light(x, -8.71, 2.31, 4.17, "ffe1b3")
    m.light(-6.5, -8.78, 8.54, 4.22, "90c5ef")
    for x in (-22.7, 6.91, 22.4):
        y, h = (-4.72, 9.37) if x < 0 else (-6.6, 6.01) if x<10 else (-2.27, 5.94)
        m.column(x, y, 0, .067, h, SILVER, 5, .044)
        m.column(x, y, 0, .19, .35, EDGE, 5)


def grille(m):
    # A porous entrance screen built from a staggered triangular mesh.
    # Keep the top strip continuous across the open side passages.
    a, b, y = -16, 3.8, -14.85
    m.prism([(a, y), (b, y), (b, -6), (2, -6), (2, -8), (-11, -8),
             (-11, -4), (a, -4)], 5, 5.5, FRAME, cap="737879", bottom=True)
    m.box((a+b)/2, y, 4.32, b-a, .21, 1.21, SHADOW)
    for x, length in ((a, 10.85), (b, 8.85)):
        m.box(x, y+length/2, 4.31, .23, length, 1.21, FRAME)
    for j in range(4):
        x = a+.071+(b-a-.142)*j/3
        m.box(x, y, 0, .18, .36, 5.42, FRAME)
        if m.detail:
            m.box(x, y, .08, .36, .51, .14, EDGE)
    # Front serves as the edge of a covered gallery running parallel to
    # the hall, with no opaque surface between porch and forecourt.
    cols, rows = (30, 6) if m.detail else (12, 2)
    def node(i, j):
        x = a+(b-a)*i/cols
        z = .12+5.24*j/rows
        if i and i < cols:
            x += (.25 if m.detail else .47)*sin(i*2.21+j*2.45+.55*cos(j*i))
        if j and j < rows:
            z += (.27 if m.detail else .57)*cos(j*4.33-i*2.69+.67*sin(i*j))
        return x, y-.171, z
    for j in range(rows):
        for i in range(cols):
            p, q, r, t = node(i, j), node(i+1, j), node(i, j+1), node(i+1, j+1)
            diag = (p, t) if sin(5*i-j*1.88)>0 else (q, r)
            m.wire(*diag, .052 if m.detail else .097, "646b73")
            m.wire(p, r, .053 if m.detail else .103, "444e54")
            if m.detail and (3*i+5*j)%7 < 4:
                crossing = (q, r) if diag[0] == p else (p, t)
                m.wire(*crossing, .043, "53616a")
            if m.detail and j+2 <= rows and i+2 <= cols and (4*i-3*j)%5 < 2:
                m.wire(q, node(i+2, j+2), .041, "858a8c")
            if m.detail or not j:
                m.wire(p, q, .045 if m.detail else .085, "58636a")
    for x, length in ((a-.153, 10.74), (b+.153, 8.74)):
        for j in range(12 if m.detail else 5):
            start = -14.8+length*j/(12 if m.detail else 5)
            end = -14.8+length*(j+1)/(12 if m.detail else 5)
            m.wire((x, start, 4.4), (x, end, 5.46), .048, "68727b")
            if m.detail:
                m.wire((x, start, 5.4), (x, end, 4.37), .043, "7c8589")
    if m.detail:
        for x in (-14, -10, -6, -2, 2):
            m.box(x, -11.44, 4.95, .06, 5.98, .062, lit("fff0c5"))
            m.light(x, -13.82, 2.37, 4.16, "ffce94")
        for x in (a+.25, b-.25):
            m.light(x, y-.48, 3.76, 3.88, "d5e8fd")
    else:
        for x in (-10, -2):
            m.light(x, -13.77, 2, 6.25, "ffdd9d")


def build(m):
    envelope(m)
    airside(m)
    check_in(m)
    grille(m)
