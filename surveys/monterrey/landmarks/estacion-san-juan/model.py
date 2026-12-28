"""Estación de San Juan · Cadereyta Jiménez, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, metal


PLACE = dict(
    name='Estación de San Juan',
    at=[-99.83854357, 25.54539039],
    angle=-42.99,
    group='building',
    view=[1.03, 0.27, 1.42, 20.3, 69, 16],
    detail=97,
    replace=[[[-16.14, -4.57], [-7.11, -4.57], [-7.11, -5.47], [-1.44, -5.47], [-1.44, -4.57],
      [1.65, -4.57], [1.65, -5.42], [18.91, -5.42], [18.91, 4.55], [-16.14, 4.55]]],
    clear=[[(-16.83, -6.78), (19.48, -6.78), (19.48, 6.46), (-16.83, 6.46)]],
)


# The office looks toward the running line on the southwest. The end shelter
# and the freight dock share the raised stone foundation of the station.
NW = -9.41
SE = 15.62
Y = 4.02
LEFT = -16.14
RIGHT = 18.91
PORCH = .29
DOCK = 1.04
EAVE = 4.78
RIDGE = 6.805
HALF = 6.08
WALL = "c2ad8b"
STONE = ("c6b797", "c9b998", "d5c4a0", "c2ac8b", "bca789", "d2b893", "cbb390")
BASE = ashlar("ae9c80")
SILL = "927b60"
JOINT = "95836b"
WHITE = "e1cfad"
WOOD = "6f5340"
OAK = "8a664a"
TIMBER = "533d2f"
SHADE = "302a28"
DADO = "7c644f"
PANE = "394342"
FRAME = "40574f"
IRON = metal("534440")
CREST = "a5775b"
RUST = ("996750", "945b4a", "a56f56", "9f6b55", "96624e", "a4705a", "8e5848")
REPAIR = ("b29279", "b59882", "aa836c", "c5ad95", "b29581")


def masonry(w, z, top, phase, courses):
    # Staggered, unequal lime blocks. Recessed mortar remains visible
    # through the small joints and behind the quoin returns.
    if not w.model.detail:
        return
    h = (top-z)/courses
    for j in range(courses):
        a, i = 0, 0
        while a < w.length-.13:
            code = phase+i*17+j*47
            span = .76+.157*(code % 5)
            if i == 0 and j % 2:
                span *= .54
            width = min(w.length-a, span)
            if w.length-a-width < .4:
                width = w.length-a
            w.panel(a+width/2, z+j*h+.013, width-.034, h-.028, STONE[code % 7], .035)
            a += width
            i += 1


def arch_band(w, s, z, r, h, thick, paint):
    m = w.model
    n = 8 if m.detail else 4
    def pt(i, raise_by):
        a = pi*i/n
        return w.pt(s+r*cos(a), z+raise_by+h*sin(a), .103)
    for i in range(n):
        m.quad(pt(i+1, 0), pt(i, 0), pt(i, thick), pt(i+1, thick), paint)


def opening(w, s, z, width, h, pane=False, freight=False):
    m = w.model
    r = width/2
    lift = .256 if freight else .17
    top = z+h
    w.panel(s, z, width+.14, h+.058, SHADE, .071)
    w.panel(s, z+.056, width-.078, h-.042, PANE if pane else FRAME, .104)
    arch_band(w, s, top, r+.064, lift, .096, WOOD)
    arch_band(w, s, top-.055, r+.04, lift, .08, SHADE)
    # Slim wood returns and a dark transom under each relieving arch.
    if m.detail:
        for i in range(6):
            def at(j):
                t = pi*j/6
                return w.pt(s+r*cos(t), top+lift*sin(t), .102)
            m.tri(w.pt(s, top-.01, .102), at(i), at(i+1), SHADE)
        for sign in (-1, 1):
            w.box(s+sign*(r+.148), z, .178, .22, h+.07, WHITE, .036)
            w.box(s+sign*(r-.042), z, .087, .119, h, TIMBER, .117)
        w.box(s, top-.052, width+.071, .152, .093, TIMBER, .126)
        w.box(s, top+lift+.021, .213, .19, .221, WHITE, .085)
        w.box(s, z-.082, width+.32, .344, .14, SILL, .110)
        if pane:
            w.panel(s, z, .061, h, FRAME, .17)
            for j in range(1, 4):
                w.box(s, z+j*h/4, width, .089, .056, FRAME, .138)
        else:
            count = 10 if freight else 5
            for j in range(count):
                w.panel(s-r+(j+.5)*width/count, z+.094, width/count-.046, h-.18,
                        ("3b5050", "455950", "50615b")[j % 3], .143)
            if freight:
                for j in (-1, 1):
                    a = s+j*width*.25
                    for q in (-1, 1):
                        m.beam(w.pt(a-.22*width, z+.17 if q<0 else top-.19, .191),
                               w.pt(a+.22*width, top-.19 if q<0 else z+.17, .191),
                               .058, FRAME, 4)
                w.box(s, z+.063, .113, .098, h-.11, IRON, .173)
                w.box(s, top+.42, width+1.06, .178, .094, IRON, .118)
            else:
                w.box(s+.31, z+1.16, .143, .114, .071, IRON, .183)
    else:
        w.panel(s, top, width+.16, lift+.069, WHITE, .079)
        if pane:
            w.panel(s, z+h*.47, width, .092, DADO, .161)


def base(m):
    # Low passenger platform, taller stone bank for receiving and
    # dispatching freight. The deck is structural, separate from the lot.
    mid = (1.65+LEFT)/2
    m.box(mid, -.01, 0, 1.65-LEFT, 9.12, PORCH, BASE, top="cdbb9e", bottom=False)
    m.box(-4.275, -4.98, 0, 5.67, .98, PORCH, BASE, bottom=False)
    mid = (RIGHT+1.65)/2
    m.box(mid, -.435, 0, RIGHT-1.65, 9.97, DOCK-.13, BASE, bottom=False)
    m.box(mid, -.435, DOCK-.13, RIGHT-1.65, 9.97, .13, SILL, top="b19c7d")
    w = m.wall((1.65, -5.42), (RIGHT, -5.42))
    if m.detail:
        w.panel(w.length/2, .16, w.length, .42, "dac8a9", .058)
        w.box(w.length/2, DOCK-.14, w.length, .17, .072, TIMBER, .038)
        for j in range(4):
            hi = PORCH+.15*(j+1)
            m.box(.413+.35*j, -4.86, 0, .35, 1.09, hi, SILL, top="c2af92", bottom=False)
        m.box(-10.02, -4.876, 0, 3.312, .58, .14, WHITE, bottom=False)
        m.box(-10.02, 4.742, 0, 3.312, .431, .14, WHITE, bottom=False)
    else:
        m.box(.938, -4.86, 0, 1.403, 1.09, .65, SILL, bottom=False)


def sign(w, s, z):
    w.box(s, z, 3.21, .145, .443, TIMBER, .178)
    w.panel(s, z+.038, 3.09, .372, "ede4c6", .259)
    if not w.model.detail:
        return
    # Simple original solid strokes on the small nameboard.
    strokes = {
        "S": [(1, 1), (0, 1), (0, .5), (1, .5), (1, 0), (0, 0)],
        "A": [(0, 0), (.5, 1), (1, 0)],
        "N": [(0, 0), (0, 1), (1, 0), (1, 1)],
        "J": [(0, .27), (.24, 0), (1, 0), (1, 1), (.42, 1)],
        "U": [(0, 1), (0, 0), (1, 0), (1, 1)],
    }
    for i, glyph in enumerate("SAN JUAN"):
        if glyph == " ":
            continue
        def pt(a, b):
            return w.pt(s-1.244+i*.33+a*.184, z+.098+b*.25, .281)
        path = [pt(*p) for p in strokes[glyph]]
        for a, b in zip(path, path[1:]):
            w.model.beam(a, b, .017, SHADE, 4)
        if glyph == "A":
            w.model.beam(pt(.2, .39), pt(.8, .39), .017, SHADE, 4)


def walls(m):
    length = SE-NW
    m.box((SE+NW)/2, 0, PORCH, length, Y*2, 5.013, JOINT if m.detail else WALL,
          bottom=False, top=False)
    a = m.wall((NW, -Y), (SE, -Y))
    b = m.wall((SE, Y), (NW, Y))
    masonry(a, PORCH, 5.31, 1, 13)
    masonry(b, PORCH, 5.31, 6, 13)
    # Freight opening raised to the dock. The projecting agent's office
    # has its own deep masonry piers and two separate segmental windows.
    opening(a, -8.39-NW, PORCH, 1.08, 3.05)
    opening(a, -.58-NW, PORCH, 1.09, 3.05)
    opening(a, 7.82-NW, DOCK, 2.45, 2.79, freight=True)
    m.box(-4.275, -4.61, PORCH, 5.67, 1.57, 4.58, JOINT if m.detail else STONE[2],
          bottom=False)
    o = m.wall((-7.11, -5.395), (-1.44, -5.395))
    masonry(o, PORCH, 4.81, 3, 12)
    for off in (-.83, .83):
        opening(o, 2.835+off, 1.11, .96, 2.49, pane=True)
    for x, d in ((-7.11, -1), (-1.44, 1)):
        w = m.wall((x, -4.69-.68*d), (x, -4.69+.68*d))
        masonry(w, PORCH, 4.78, 3, 12)
        w.panel(.676, 1.26, .59, 2.1, PANE, .091)
    o.box(2.835, .299, 5.655, .119, .37, SILL, .031)
    sign(o, 3.18, 4.016)
    # Yard elevation. Openings on this less documented side are estimates.
    for x in (-6.53, -3.19, .11):
        opening(b, SE-x, 1.23, .96, 2.1, pane=True)
    opening(b, SE-8.7, DOCK, 2.27, 2.64, freight=True)
    for x, d in ((NW, -1), (SE, 1)):
        w = m.wall((x, -Y*d), (x, Y*d))
        masonry(w, PORCH, 5.31, 5, 13)
        # Stone gable closes the roof over the hall. The canopy beyond
        # the northwest gable is carried on timber and stays open.
        m.tri(w.pt(0, 5.303), w.pt(2*Y, 5.303), w.pt(Y, 6.69), WALL)
        if d == -1:
            opening(w, Y, PORCH, 1.45, 3.08)
            for k in (-2.73, 2.73):
                opening(w, Y+k, 1.24, 1.02, 2.11, pane=True)
        elif m.detail:
            w.panel(Y, 4.12, 1.03, .86, SHADE, .091)
            for j in range(4):
                w.box(Y, 4.19+j*.205, 1.04, .22, .069, WOOD, .135)


def shelter(m):
    # Two bents in the open waiting bay, with outward knee braces.
    for x in (-15.71, -12.68):
        for side in (-1, 1):
            y = side*3.93
            m.box(x, y, PORCH, .227, .227, 4.598, TIMBER)
            m.box(x, y, PORCH, .47, .488, .311, SILL)
            m.box(x, y, 4.27, .311, .298, .427, WOOD)
            if m.detail:
                for d in (-1, 1):
                    m.beam((x, y, 3.164), (x+d*(.585 if x < -15 and d < 0 else .989), y, 4.721), .086, WOOD, 4)
                m.beam((x, y, 3.164), (x, side*5.73, 4.61), .086, WOOD, 4)
                m.beam((x, y, 3.164), (x, side*2.82, 4.56), .082, WOOD, 4)
        m.box(x, 0, 4.58, .23, 10.17, .194, WOOD)
        m.box(x, 0, 4.774, .146, .151, 1.873, TIMBER)
        for side in (-1, 1):
            m.beam((x, side*5.97, 4.61), (x, 0, 6.55), .139, TIMBER, 4)
            if m.detail:
                m.beam((x, 0, 4.742), (x, side*2.8, 5.641), .084, OAK, 4)
    for side in (-1, 1):
        m.box(-12.93, side*3.93, 4.685, 6.87, .219, .221, TIMBER)
    if m.detail:
        for x in (-13.76, -10.48):
            m.box(x, 2.91, PORCH, .213, .599, .36, TIMBER)
        m.box(-12.12, 2.88, .649, 4.207, .517, .093, WOOD)
        for z in (.904, 1.116):
            m.box(-12.12, 3.074, z, 4.207, .111, .161, OAK)
        for x in (-13.76, -10.48):
            m.box(x, 3.128, .742, .128, .142, .453, TIMBER)


def roof(m):
    # Both pitches run unbroken over the sheltered platform.
    n = 40 if m.detail else 8
    a, b = -16.37, 16.41
    width = (b-a)/n
    for side in (-1, 1):
        def surface(x, v, dz=0):
            return x, side*HALF*v, RIDGE+v*(EAVE-RIDGE)+dz
        m.quad(surface(b, 0, -.129), surface(a, 0, -.129),
               surface(a, 1, -.129), surface(b, 1, -.129), WOOD)
        m.quad(surface(b, 1), surface(a, 1),
               surface(a, 1, -.129), surface(b, 1, -.129), TIMBER)
        for x in (a, b):
            m.quad(surface(x, 0), surface(x, 1),
                   surface(x, 1, -.129), surface(x, 0, -.129), TIMBER)
        for i in range(n):
            u = a+i*width
            v = u+width
            # Neighbouring iron sheets weather in runs. Repairs occupy one
            # or two courses rather than restarting at the opposite eave.
            middle = (i+.5)/n
            if side < 0:
                patches = ((.06, .13, 1), (.23, .35, 0), (.27, .4, 1),
                           (.53, .61, 0), (.68, .76, 2), (.71, .78, 1),
                           (.79, .89, 2), (.92, .98, 1))
            else:
                patches = ((.21, .25, 0), (.14, .24, 1), (.35, .405, 1),
                           (.44, .52, 2), (.56, .63, 0), (.69, .76, 2))
            for j in range(3):
                code = (i*71+j*53+i*j*11+side*31) % 139
                bright = any(start < middle < end and course == j
                             for start, end, course in patches)
                tint = REPAIR[code % 5] if bright else RUST[code % 7]
                p, q = j/3, (j+1)/3
                m.quad(surface(u, p), surface(v, p), surface(v, q), surface(u, q), tint)
            if m.detail:
                m.beam(surface(u, 0, .018), surface(u, 1, .018), .023, RUST[(i+2)%7], 4)
        if m.detail:
            for d in (1/3, 2/3):
                m.beam(surface(a, d, .026), surface(b, d, .026), .021, CREST, 4)
            for j in range(13):
                x = NW+.41+j*1.998
                m.beam(surface(x, .65, -.244), surface(x, .982, -.238), .119, TIMBER, 4)
                if side > 0 or x < -7.35 or x > -1.25:
                    m.beam((x, side*4.055, 3.76), surface(x, .913, -.252), .081, WOOD, 4)
            m.box(.02, side*(HALF-.056), 4.583, b-a, .142, .133, WOOD)
    m.box(.02, 0, RIDGE-.066, b-a+.063, .231, .201, CREST)


def build(m):
    base(m)
    walls(m)
    shelter(m)
    roof(m)
    # A disused station. No interior light in the freight room or office.
    m.light(-11.92, -1.782, 3.698, 4.369, "ffca8b")
    m.light(-3.74, -5.846, 3.711, 4.953, "ffe1a3")
    m.light(7.82, -5.33, 3.62, 4.014, "efc48b")
