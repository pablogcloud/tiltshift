"""Acería de la planta Guerrero · San Nicolás de los Garza, Nuevo León."""
from math import atan2, cos, hypot, sin, tau

from art import along, edges, metal, rectangle, standing_seam


PLACE = dict(
    name='Acería de la planta Guerrero',
    at=[-100.29981, 25.72176],
    angle=-3,
    group='building',
    view=[39.12, 58.87, 19.27, 17.16, 58, -129],
    detail=158,
    replace=[[[-50, -100], [49, -100], [49, 103], [-28, 103], [-28, 65], [-50, 65]],
     [[25, 161], [51, 161], [51, 207], [25, 207]],
     [[31, 210], [46, 210], [46, 225], [31, 225]],
     [[12, 114], [34, 114], [34, 132], [12, 132]],
     [[89, -102], [116, -102], [116, -72], [89, -72]]],
    lot={'ground': [[-52, -102], [54, -102], [54, -76], [86, -99], [87, -106], [119, -106],
                [119, -69], [91, -69], [54, -43], [54, 17], [77, 17], [77, 88], [56, 116],
                [46, 135], [46, 155], [54, 155], [54, 226], [24, 226], [22, 157], [29, 157],
                [29, 137], [8, 137], [8, 108], [-31, 108], [-31, 67], [-52, 67]],
     'surface': 'plaza'},
)


# North is towards the collector stack. The mill and reduction plant beyond
# the two lower roof junctions belong to different industrial buildings.
PANEL = "909c94"
COOL = "708884"
SHADE = "415458"
DARK = "2b3739"
FRAME = metal("424447")
IRON = metal("604b3e")
ROOF = standing_seam("71665d")
CHUTE = metal("8e8276")
TIN = metal("b4c1bd")
DUCT = metal("ced4ce")
STEPS = "bc9260"
RUST = "91553e"
RED = "b34330"


def post(m, x, y, z, top, size, tint=FRAME):
    m.box(x, y, z, size, size, top-z, tint, bottom=False)


def girder(m, a, b, base, height, bays, tint=FRAME):
    for h in (base, base+height):
        m.beam((*a, h), (*b, h), .35, tint, 4)
    for k in range(bays):
        p = along(a, b, k/bays)
        q = along(a, b, (k+1)/bays)
        m.beam((*p, base), (*q, base+height), .225, tint, 4)
        if m.detail:
            m.beam((*p, base+height), (*q, base), .169, tint, 4)
            m.beam((*p, base), (*p, base+height), .254, tint, 4)


def deck(m, x, y, w, d, z):
    m.box(x, y, z-.66, w, d, .66, FRAME, top="70685d")
    if m.detail:
        ring = rectangle(x, y, w-.16, d-.16)
        for a, b in edges(ring):
            m.wire((*a, z+1.14), (*b, z+1.14), .09, STEPS)
            for s in (0, .5):
                p = along(a, b, s)
                m.wire((*p, z), (*p, z+1.14), .084, STEPS)


def charging_house(m):
    # One roof plane steps in at the northwest corner. The two lengths
    # share the same rise, without a second roof underneath the notch.
    ring = PLACE["replace"][0]
    m.prism(ring, 0, 39, PANEL, cap=False)
    for i, w in enumerate(m.walls(ring)):
        n = max(2, round(w.length/12))
        w.panel(w.length/2, .15, w.length, 4.15, SHADE)
        if i in (1, 2):
            w.panel(w.length/2, 4.4, w.length, 34.4, COOL)
        if i in (0, 3, 5):
            w.panel(w.length/2, 28, w.length, 2.7, "aa9363")
        for k in range(n):
            a = w.length*(k+.5)/n
            if k%5 == 1 or (i == 2 and k == 2):
                w.panel(a, 0, 7.15, 8.95, DARK, .17)
                w.box(a, 8.9, 8.1, 1.2, .49, IRON, .5)
                if m.detail:
                    for z in range(2, 9):
                        w.panel(a, z, 6.95, .16, SHADE, .23)
                    m.light(*w.pt(a, 8.53, 1.45), 14.5, "ffc582")
            if m.detail:
                s = k*w.length/n
                w.box(s+.24, .02, .49, .48, 39.04, SHADE, .13)
                for j in range(1, 5):
                    w.panel(s+j*w.length/(5*n), 9.85, .14, 28.7, "778984", .115)
                if k%3 == 0:
                    w.panel(a, 19.7, 2.6, 1.4, DARK, .15)
                    w.panel(a, 35.1, 3.3, 1.25, DARK, .15)
        w.box(w.length/2, 38.45, w.length, .54, .81, FRAME, .15)

    def height(x):
        return 47.15-8.15*abs(x-7)/(57 if x < 7 else 42)

    for x, u, v in [(-50, -28, 65), (-28, 7, 103), (7, 49, 103)]:
        h, t = height(x), height(u)
        m.quad((x, -100, h), (u, -100, t), (u, v, t), (x, v, h), ROOF)
        for y in (-100, v):
            a, b = (x, y, 39), (u, y, 39)
            if h == 39:
                m.tri(a, b, (u, y, t), PANEL)
            elif t == 39:
                m.tri(a, b, (x, y, h), PANEL)
            else:
                m.quad(a, b, (u, y, t), (x, y, h), PANEL)
        if m.detail:
            for j in range(1, 6):
                sx = x+(u-x)*j/6
                m.beam((sx, -100, height(sx)+.11), (sx, v, height(sx)+.11),
                       .135, "8c7d71", 4)
    m.quad((-28, 65, 39), (-28, 103, 39), (-28, 103, height(-28)),
           (-28, 65, height(-28)), PANEL)
    m.box(7, 1.5, 47.04, 1, 203.1, .32, CHUTE)
    # Raised intake hoods above the two east furnaces.
    for x, y, d in [(25, 40, 62), (23, -50, 74)]:
        m.prism(rectangle(x, y, 32, d), 39.2, 49.2, IRON, cap=False)
        m.prism(rectangle(x, y, 32, d), 49.2, 56.4, ROOF, roof=rectangle(x, y, 13, d-8))
        for side in (-1, 1):
            m.box(x+side*16.06, y, 46.3, .54, d, 1.5, DARK)
        if m.detail:
            for j in range(8):
                m.box(x+16.4, y+(j-3.5)*d/8, 40, .77, .65, 9.25, FRAME)


def headframe(m):
    # Short enclosed heads and diagonal braces leave daylight visible
    # under the connecting rail. The pale high ridge is not a solid wall.
    for y, w, cap in [(-33, 18, RED), (58, 22, "868575")]:
        x = 17
        m.box(x, y, 46.4, w, 17, 19.6, "746859", top=IRON)
        m.box(x, y, 65.95, w-5, 13, 7.8, PANEL)
        for i in (-1, 1):
            for j in (-1, 1):
                post(m, x+i*(w/2-.41), y+j*8, 46, 79, .86)
        m.box(x, y, 75.1, w-6, 11.8, 6.5, cap, top=CHUTE)
        if m.detail:
            for u in (56.8, 63, 69.8, 75):
                deck(m, x, y, w+2.4, 18.8, u)
            for z in (59, 63.4, 68.6):
                m.box(x-w/2-.71, y, z, 1.4, 14.2, .72, DARK)
            m.column(x+2.5, y+2, 81.6, .18, 2.82, FRAME, 6)
        m.light(x+4, y+3, 82.57, 8.9, "ff5231", True)
        m.light(x-9.5, y-9.5, 58.6, 18, "ffd79b")
    for s in (-1, 1):
        x = 17+s*3.5
        girder(m, (x, -33), (x, 58), 76, 5.15, 11, IRON)
        for j in range(4):
            y = -31+j*22
            m.beam((x, y, 75.9), (x, y+11, 52), .6, FRAME, 4)
            m.beam((x, y+11, 52), (x, y+22, 75.9), .6, FRAME, 4)
            post(m, x, y+11, 46, 54.1, 1.29)
            if m.detail:
                m.beam((x, y+5.47, 64), (x, y+16.53, 64), .35, IRON, 4)
                m.beam((x, y+5.47, 64), (x, y+11, 75.71), .3, IRON, 4)
                m.beam((x, y+16.53, 64), (x, y+11, 75.71), .3, IRON, 4)
    m.box(17, 12.5, 75.63, 7.6, 91, .78, "604c3c")
    m.box(17, 18, 81.12, 6.25, 109, 1.31, ROOF)
    m.box(17, 18, 76.24, 4.1, 109, 3.2, IRON)
    for x in (14.15, 19.85):
        girder(m, (x, 59), (x, 72), 76, 5.1, 2)
        m.beam((x, 64, 70), (x, 71.8, 76), .43, IRON, 4)
    # Short lower sleeve visible above the near end of the ridge.
    m.box(6, -68, 46.8, 9.5, 11, 11.6, SHADE, top=ROOF)
    m.box(6, -68, 58.4, 11.1, 11.7, 1.4, CHUTE)
    for x in (3.6, 8.4):
        girder(m, (x, -68), (x+7, -34), 56, 3.6, 5, IRON)
    m.beam((6, -68, 57.8), (13, -34, 57.8), 2, CHUTE, 5)
    if m.detail:
        for x in (13.95, 20.05):
            m.wire((x, -36, 82.98), (x, 72, 82.98), .091, STEPS)
            for j in range(12):
                y = -36+108*j/11
                m.wire((x, y, 82.38), (x, y, 82.98), .087, STEPS)


def transfer(m):
    # The high diagonal covered passage meets an independent tower.
    x, y = 102.5, -87
    for a, b in rectangle(x, y, 24, 27):
        post(m, a, b, 0, 64.12, 1.61)
    m.box(x, y, 0, 16.5, 16, 61.1, IRON, bottom=False)
    m.box(x, y, 56.2, 25.9, 28.5, 7.4, RUST, top=ROOF)
    for j in range(1, 7):
        z = j*8.1
        m.box(x, y, z, 26.5, 28.5, .96, IRON)
        if m.detail:
            for a, b in edges(rectangle(x, y, 24, 27)):
                m.beam((*a, z+.3), (*b, z+8.25), .34, FRAME, 4)
                m.beam((*b, z+.3), (*a, z+8.25), .34, FRAME, 4)
                m.wire((*a, z+1.95), (*b, z+1.95), .115, STEPS)
                for t in (.25, .5, .75):
                    p = along(a, b, t)
                    m.beam((*p, z-7.6), (*p, z+1.1), .235, FRAME, 4)
    a, b = (17, -24), (102, -87)
    length, angle = hypot(85, 63), atan2(-63, 85)
    m.box(59.5, -55.5, 59.6, length, 6.5, 4.56, IRON, angle, top=ROOF)
    for sign in (-1, 1):
        dx, dy = -sign*3.34*sin(angle), sign*3.34*cos(angle)
        girder(m, (a[0]+dx, a[1]+dy), (b[0]+dx, b[1]+dy), 59.1, 5, 11)
    m.light(x+11, y+12, 57, 16, "ffbf86")
    m.light(83, -71, 59, 14, "fff1c5")


def duct(m, path, radius, tint, n):
    # Carry each bend's circular section into both adjoining runs. This
    # avoids open gaps at the elbows, even when the elbow turns up.
    def vector(a, b):
        v = [x-y for x, y in zip(a, b)]
        return [x/hypot(*v) for x in v]

    def normal(a, b):
        v = [a[j-2]*b[j-1]-a[j-1]*b[j-2] for j in range(3)]
        return [x/hypot(*v) for x in v]

    u = (0, 0, 1)
    for j, p in enumerate(path):
        a = vector(p, path[j-1]) if j else vector(path[1], p)
        b = vector(path[j+1], p) if j+1 < len(path) else a
        tangent = [x+y for x, y in zip(a, b)]
        v = normal(tangent, u)
        u = normal(v, tangent)
        ring = [tuple(c+radius*(x*cos(tau*k/n)+y*sin(tau*k/n)) for c, x, y in zip(p, u, v))
                for k in range(n)]
        if j:
            for (a, b), (q, r) in zip(edges(previous), edges(ring)):
                m.quad(a, b, r, q, tint)
        previous = ring


def manifold(m):
    # Silver air trunks follow the apron-facing wall, then descend onto a
    # braced trestle which crosses the service lane above traffic.
    n = 10 if m.detail else 6
    duct(m, [(30, -81, 50.4), (37, -83, 52.5), (43, -82, 52.5),
             (45.5, -78, 52.5), (45.5, 58, 52.5), (42.5, 64, 52.5),
             (41, 70, 57.5), (38, 73, 62), (29, 73, 62), (25, 67, 57),
             (23.6, 60, 55)], 2.67, CHUTE, n)
    duct(m, [(24, 46, 54), (24, 49, 59), (26, 54, 62.6), (30, 60, 62.6),
             (30, 65, 62.6), (29, 70, 62)], 2.16, CHUTE, n)
    for y in (28, 40):
        p = [(38, y, 48.6), (49, y, 48.6), (54, y, 46.9),
             (59, y, 42.4), (69.8, y, 21), (70.3, y, 17.3), (70.3, y, 14)]
        duct(m, p, 2.85, DUCT, n)
        if m.detail:
            for k in range(10):
                a = along(p[3], p[4], (k+.16)/10)
                b = along(p[3], p[4], (k+.22)/10)
                m.beam(a, b, 2.91, "889395", 10)
    if m.detail:
        for y in range(-76, 57, 8):
            m.beam((45.5, y, 52.5), (45.5, y+.27, 52.5), 2.78, FRAME, n)
            m.box(45, y, 39.2, 1.1, 1.14, 11.5, FRAME)
        duct(m, [(47, -88, 18), (50.8, -86, 18), (51.65, -82, 18),
                 (51.65, 80, 18), (51.2, 84, 18), (47, 87, 18)], 1.76, RUST, 10)
        for y in range(-80, 80, 10):
            m.box(50.9, y, 15.72, 4.52, .75, .76, FRAME)
            m.beam((49, y, 12.45), (52.7, y, 16.15), .35, IRON, 4)
            m.beam((51.65, y, 18), (51.65, y+.34, 18), 1.9, FRAME, 10)
    path = [(70, 24), (70, 77), (54, 100), (38, 128), (38, 165)]
    for sign in (-1, 1):
        pipes, rails = [], []
        for i, a in enumerate(path):
            b = path[max(0, i-1)]
            c = path[min(i+1, len(path)-1)]
            v = atan2(c[1]-b[1], c[0]-b[0])
            dx, dy = -sign*sin(v), sign*cos(v)
            pipes.append((a[0]+2.18*dx, a[1]+2.18*dy, 14.4))
            rails.append((a[0]+4.76*dx, a[1]+4.76*dy))
        duct(m, pipes, 2.1, TIN, n)
        for a, b in zip(rails, rails[1:]):
            if m.detail:
                girder(m, a, b, 11.45, 6.2, 5, "797d79")
            else:
                m.beam((*a, 11.9), (*b, 11.9), .62, FRAME, 4)
    for a in path[:-1]:
        m.box(*a, 11.08, 10.25, 2.6, 1.18, FRAME)
        if a != (54, 100):
            for sx in (-3.7, 3.7):
                post(m, a[0]+sx, a[1], 0, 11.88, .95)
            m.beam((a[0]-3.7, a[1], 1), (a[0]+3.7, a[1], 11.8), .35, FRAME, 4)
    m.box(70, 25.09, 11.65, 9.3, 2.27, 5.49, "828886")
    for i in (0, 1, 2):
        x, y = (16.2, 23, 29.8)[i], (120, 126, 120)[i]
        h = (21.3, 24.8, 21.8)[i]
        m.column(x, y, 0, 3.28, h, metal("92acb4"), n)
        m.column(x, y, h, 3.28, 1.52, TIN, n, .82)
        if m.detail:
            for z in (1, 10, h-.47):
                m.column(x, y, z, 3.41, .35, SHADE, n, cap=False)
            post(m, x, y, h, 26.55, .41)
    deck(m, 22.9, 122, 16.5, 6.3, 26.6)
    for x in (16, 30):
        post(m, x, 122, 20, 26.4, .67, IRON)
    m.light(68, 39, 17.7, 22.5, "ffcb83")
    m.light(33, 122, 22.5, 21.2, "dff5ff")


def filter_house(m):
    # Red attic over a light-grey row of ribbed hopper bays.
    for x in (26, 50):
        for y in range(162, 208, 9):
            post(m, x, y, 0, 18, .73)
            if y < 205 and m.detail:
                m.beam((x, y, .8), (x, y+9, 10.1), .23, FRAME, 4)
    m.box(38, 184.5, 10.03, 25.2, 46.3, 8.02, TIN)
    m.box(38, 184.5, 17.98, 25.8, 46.9, 3.51, RED)
    for i in range(5):
        y = 166.5+i*9
        for x in (32, 44):
            m.prism(rectangle(x, y, 3.3, 2.1), 4, 10.05, "6a7978",
                    roof=rectangle(x, y, 11.6, 8.85), cap=False)
        if m.detail:
            for x in (25.3, 50.7):
                m.box(x, y, 10.13, .31, .29, 11.47, FRAME)
    for s in (-1, 1):
        a, b = 38, 38+13.28*s
        m.quad((a, 160.5, 22.5), (a, 208.5, 22.5), (b, 208.5, 21.5),
               (b, 160.5, 21.5), "b6a997")
        for y in (161.1, 207.9):
            m.tri((a, y, 22.5), (b, y, 21.5), (a, y, 21.5), RED)
    if m.detail:
        for w in m.walls(rectangle(38, 184.5, 25.24, 46.36)):
            for i in range(7):
                w.panel(w.length/2, 10.52+i*1.05, w.length, .17, "73817f", .07)
    for x in (30, 46):
        m.column(x, 208, 3.6, 4.2, 6.7, TIN, 10)
        for dx in (-2.6, 2.6):
            post(m, x+dx, 209, 0, 4.1, .68)
        m.beam((x, 207.4, 6.9), (38.6, 218, 8.5), 1.59, CHUTE, 7)
    m.light(54, 186, 18, 19, "ffcd89")
    m.light(24, 164, 13, 17, "c2eafb")


def stack(m):
    # Spiral maintenance stair wraps the 2016 stack. The upper deck has
    # a dark open throat and a continuous rim, not a solid top.
    x, y = 38.6, 217.9
    n = 24 if m.detail else 11
    m.column(x, y, 0, 4.22, 6, FRAME, n, cap=False)
    m.column(x, y, 6, 3.96, 90.8, DUCT, n, cap="29292b")
    for j in range(6):
        u = tau*j/6
        m.beam((x+6.65*cos(u), y+6.65*sin(u), .75),
               (x+2.35*cos(u), y+2.35*sin(u), 14.37), 1.43, TIN, 6)
        m.box(x+6.47*cos(u), y+6.47*sin(u), 0, 2.54, 2.65, 1.81, "857865")
    if m.detail:
        for j in range(26):
            z = 6.8+3.44*j
            m.column(x, y, z, 3.985, .065, SHADE, n, cap=False)
        m.column(x, y, 96.14, 5.14, .79, CHUTE, n, cap=False)
    for z in (15.6, 37.5, 58.9, 79.1, 96.1):
        m.column(x, y, z, 4.7 if z<96 else 4.95, .85, CHUTE, n, cap="707170")
    turns = 4
    count = turns*(24 if m.detail else 10)
    for i in range(count):
        def pt(k, r, raise_by=0):
            a = k*tau*turns/count
            return (x+r*cos(a), y+r*sin(a), 2.8+k*93.25/count+raise_by)
        m.quad(pt(i, 3.93), pt(i, 5.27), pt(i+1, 5.27), pt(i+1, 3.93), STEPS)
        m.quad(pt(i, 5.27, -.34), pt(i+1, 5.27, -.34),
               pt(i+1, 5.27), pt(i, 5.27), IRON)
        if m.detail:
            m.wire(pt(i, 5.27, 1.02), pt(i+1, 5.27, 1.02), .093, STEPS)
            m.wire(pt(i, 5.27), pt(i, 5.27, 1.02), .082, FRAME)
    m.column(x, y, 96.95, 3.44, .05, DARK, n, cap="28282a")
    for s in (-1, 1):
        m.light(x+4.1*s, y, 97, 9.9, "ff3b23", True)
        m.light(x+4.3*s, y, 15, 24, "e2f5ff")
    m.light(x, y+4.1, 58.7, 9, "ff6437", True)


def build(m):
    charging_house(m)
    headframe(m)
    transfer(m)
    manifold(m)
    filter_house(m)
    stack(m)
