"""Museo del Vidrio · antiguas oficinas de Vidriera Monterrey · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import brass, brick, lit, metal, pavers, rectangle, standing_seam, warm


PLACE = dict(
    name='Museo del Vidrio · antiguas oficinas de Vidriera Monterrey',
    at=[-100.30623838, 25.68919577],
    angle=170.3,
    group='building',
    view=[0.62, -0.82, 5.76, 20.64, 61, 155.7],
    detail=94,
    replace=[[[-8.13, -6.04], [8.13, -6.04], [8.13, 6.04], [-8.13, 6.04]]],
    clear=[[(-9.81, -8.82), (10.76, -8.82), (10.76, 7.48), (-9.81, 7.48)]],
)


# Street corner of the original office. The six-bay front faces the
# pedestrian way, with a second entrance on the short western wall.
WIDTH, DEPTH = 16.26, 12.08
EAVES = 10.81
PLAIN = brick("b46148")
PIER = brick("aa5038")
LOWER = brick("9e4935")
COURSE = "ba6951"
LEDGE = "d08063"
BED = "7d3d2c"
HEADER = "964634"
INSET = "834836"
STONE = "d4c1a4"
IRON = metal("413c37")
PIPE = metal("994d3a")
WOOD = "613827"
DOOR = "7a4430"
DARK = "402b27"
GLASS = "435363"
GOLD = brass("b18a57")
TOP = standing_seam("ae6951")
LAMP = lit("ffe7bc")


def band(w, s, z, width, h, depth, tint):
    w.box(s, z, width, depth+.038, h, tint, (depth-.038)/2)


def arch_curve(w, s, z, width, rise, out, n):
    return [w.pt(s+width*.5*cos(pi*i/n), z+rise*sin(pi*i/n), out) for i in range(n+1)]


def arch_face(w, s, z, width, rise, out, tint, n):
    # A low segment above the sash, taller and rounder in the attic.
    c = w.pt(s, z, out)
    points = arch_curve(w, s, z, width, rise, out, n)
    for a, b in zip(points, points[1:]):
        w.model.tri(c, a, b, tint)


def moulding(w, s, z, width, rise, size, out, tint, n):
    m = w.model
    inside = arch_curve(w, s, z, width, rise, out, n)
    outside = arch_curve(w, s, z, width+2*size, rise+size, out, n)
    for j in range(n):
        m.quad(inside[j], outside[j], outside[j+1], inside[j+1],
               LEDGE if j in (0, n-1) else tint)


def door(w, s, sill, spring, width):
    m = w.model
    w.panel(s, sill, width-.082, spring-sill, WOOD, -.147)
    w.panel(s, spring-.445, width-.159, .392, warm("647580"), -.125)
    w.box(s, spring-.524, width-.032, .107, .106, DARK, -.101)
    for d in (-1, 1):
        u = s+d*width*.222
        w.box(u, sill+.035, width*.427, .147, spring-sill-.612, DOOR, -.085)
        for z, h in ((sill+.222, .536), (sill+.979, spring-sill-1.79)):
            w.panel(u, z, width*.321, h, DARK, -.003)
            w.panel(u, z+.043, width*.255, h-.092, WOOD, .011)
        w.box(s+d*.086, sill+1.259, .052, .078, .368, GOLD, .043)
        w.box(u, spring-.444, .043, .042, .396, WOOD, -.082)
    w.box(s, sill+.012, .047, .074, spring-sill-.546, DARK, -.014)
    w.box(s, sill-.148, width+.273, .536, .15, STONE, .212)
    w.box(s, sill-.296, width+.472, .942, .149, "bfa991", .427)
    w.box(s, 0, width+.601, 1.279, sill-.292, "af947c", .603)


def painted_bay(w, s, block, base, top, sill, spring, width, rise, is_door, light):
    # Keep each opening legible when the brick courses become subpixel.
    w.panel(s, base, block, top-base, PLAIN, 0)
    w.panel(s, sill, width, spring-sill, DARK, .026)
    pane = WOOD if is_door else warm("576373") if light else GLASS
    w.panel(s, sill+.079, width-.167, spring-sill-.1, pane, .053)
    arch_face(w, s, spring, width, rise, .058, DARK, 4)
    if is_door:
        w.panel(s, spring-.477, width-.194, .421, warm("59463e"), .082)
    elif w.model.detail:
        w.panel(s, sill+.517*(spring-sill), width-.074, .089, WOOD, .093)
        w.box(s, sill-.133, width+.213, .223, .114, STONE, .077)
    else:
        w.panel(s, sill-.12, width+.21, .131, STONE, .177)


def opening(w, s, block, base, top, sill, spring, width, rise, is_door, light,
            attic=False, street=True):
    # Complete brick bay around a real recess. The upper curved reveal
    # connects the brick skin to a shaded plane behind the wooden sash.
    m = w.model
    if not m.detail or (not street and not attic):
        painted_bay(w, s, block, base, top, sill, spring, width, rise, is_door, light)
        return
    n = 7 if attic else 5 if is_door else 4
    half = width/2
    for d in (-1, 1):
        u = s+d*(block+width)/4
        w.panel(u, base, (block-width)/2, top-base, PLAIN, 0)
    w.panel(s, base, width, sill-base, LOWER if base == 0 else PLAIN, 0)
    a = arch_curve(w, s, spring, width, rise, 0, n)
    b = arch_curve(w, s, spring, width, rise, -.189, n)
    for j in range(n):
        p, q = a[j], a[j+1]
        m.quad(q, p, (p[0], p[1], top), (q[0], q[1], top), PLAIN)
        m.quad(p, q, b[j+1], b[j], INSET)
    for d in (-1, 1):
        t = s+d*half
        m.quad(w.pt(t, sill), w.pt(t, spring), w.pt(t, spring, -.189),
               w.pt(t, sill, -.189), INSET)
    m.quad(w.pt(s-half, sill), w.pt(s+half, sill),
           w.pt(s+half, sill, -.19), w.pt(s-half, sill, -.19), STONE)
    w.panel(s, sill, width, spring-sill, DARK, -.189)
    arch_face(w, s, spring, width, rise, -.19, DARK, n)
    pane = warm("52616a") if light else GLASS
    arch_face(w, s, spring, width-.118, rise-.068, -.15,
              warm("645345") if is_door else pane, n)
    if is_door:
        door(w, s, sill, spring, width)
    else:
        w.panel(s, sill+.093, width-.133, spring-sill-.089, pane, -.147)
        w.box(s, sill-.116, width+.243, .302, .126, STONE, -.016)
        for d in (-1, 1):
            w.box(s+d*(half-.051), sill, .054, .065, spring-sill, WOOD, -.104)
        w.box(s, sill+.536*(spring-sill), width-.065, .082, .088, DARK, -.088)
        w.box(s, spring-.046, width-.068, .063, .071, WOOD, -.103)
        if not attic:
            w.box(s, sill+.074, .032, .034, spring-sill-.118, WOOD, -.117)
            if not light:
                for j in range(1, 6):
                    w.panel(s, sill+.112+.175*j, width-.168, .037, "635052", -.121)
    moulding(w, s, spring, width, rise, .201 if is_door else .146, .039,
             COURSE if attic else PIER, n)
    if base == 0 or attic:
        moulding(w, s, spring, width+(.41 if is_door else .3),
                 rise+(.205 if is_door else .15), .07, .093, LEDGE, n)


def stack(w, u, z, width, deep, shade):
    # Projecting courses and corbelled feet.
    for k in range(3):
        band(w, u, z+k*.106, width-.178+k*.089, .109, deep-.079+k*.04, shade)


def pin(w, u, base, cap, width, deep):
    band(w, u, base, width, cap-base-.222, deep, PIER)
    band(w, u, cap-.234, width+.166, .123, deep+.073, HEADER)
    band(w, u, cap-.112, width+.193, .112, deep+.093, LEDGE)
    if w.model.detail:
        band(w, u, cap-.431, width+.048, .089, deep+.035, COURSE)
        band(w, u, cap-.298, width+.102, .065, deep+.064, LEDGE)


def crown(w, wide, front):
    m = w.model
    s = w.length/2
    # A double attic rises through the centre of the long front. The
    # end dormer has one light between the smaller capped pilasters.
    if wide:
        span, peak, h, r, opening_width = 4.246, 16.32, 13.744, .679, 1.371
        axes = [-.938, .938]
    else:
        span, peak, h, r, opening_width = 2.741, 14.676, 12.594, .656, 1.359
        axes = [0]
    if not front:
        peak -= .296
        h -= .234
    # An enclosed backing and a deep raised cheek on each side.
    w.box(s, EAVES-.19, span-.166, .127, peak-EAVES-.298, BED, -.294)
    for i, dx in enumerate(axes):
        opening(w, s+dx, span if not wide else 1.876, EAVES-.104,
                peak-.62, EAVES+.144, h, opening_width, r,
                False, front or i == 0, True, street=front)
    for d in (-1, 1):
        u = s+d*span/2
        w.box(u, EAVES-.284, .537, .561, peak-EAVES-.124, PIER, -.177)
        pin(w, u, EAVES-.068, peak, .391, .328)
        if wide:
            # Blind rectangular panels flank the high round-headed pair.
            j = s+d*3.133
            w.box(j, EAVES-.121, 1.853, .381, 2.57, PLAIN, -.166)
            band(w, j, EAVES+2.448, 1.864, .213, .109, COURSE)
            band(w, j, EAVES+2.633, 1.86, .084, .134, LEDGE)
            if m.detail:
                w.panel(j, EAVES+.247, 1.344, 1.976, HEADER, .062)
                w.panel(j, EAVES+.346, 1.16, 1.766, PLAIN, .085)
            pin(w, s+d*4.098, EAVES-.103, EAVES+3.014, .372, .259)
        if m.detail:
            # Slightly splayed brick cheeks below the cap.
            band(w, u, peak-1.11, .467, .134, .382, COURSE)
            band(w, u, peak-.943, .501, .091, .397, LEDGE)
    w.box(s, peak-.649, span+.112, .57, .276, PIER, -.072)
    w.box(s, peak-.392, span+.131, .652, .166, COURSE, -.087)
    if m.detail:
        w.box(s, peak-.691, span-.369, .574, .084, LEDGE, -.022)
        w.box(s, peak-.269, span-.171, .534, .147, HEADER, -.065)
    if front:
        m.light(*w.xy(s, .544), EAVES+.181, 3.21 if wide else 2.437, "ffb470")


def cornice(w, wide, front):
    m = w.model
    s = w.length/2
    band(w, s, .041, w.length+.033, .379, .053, LOWER)
    band(w, s, 9.764, w.length+.081, .242, .121, COURSE)
    band(w, s, EAVES-.315, w.length+.203, .184, .186, LEDGE)
    if m.detail and front:
        # Narrow stringcourses under the sills. The centre sill of the
        # return is lower, so the upper string stops on either side.
        for z in (.869, 5.73):
            gap = (1.94 if wide else 2.33) if z < 1 else 0 if wide else 1.84
            centre = s+(1.024 if wide and z < 1 else 0)
            segments = [(0, centre-gap/2), (centre+gap/2, w.length)] if gap else [(0, w.length)]
            for a, b in segments:
                for j, paint in enumerate((HEADER, LEDGE, COURSE)):
                    band(w, (a+b)/2, z+j*.083, b-a, .085, .067+j*.03, paint)
        for z, h, deep, colour in ((9.62, .078, .063, HEADER), (9.716, .081, .089, COURSE),
                                    (10.021, .092, .146, LEDGE), (10.274, .104, .119, PIER),
                                    (10.409, .121, .147, COURSE), (10.682, .092, .213, COURSE)):
            band(w, s, z, w.length+deep, h, deep, colour)
        # Each parapet has a little drop at the outside pilaster.
        for u in (.39, w.length-.39):
            band(w, u, 9.373, .319, 1.39, .204, PIER)
            stack(w, u, 9.049, .319, .184, HEADER)
    if wide:
        for d in (-1, 1):
            for j, z in ((2.123, 5.124), (4.098, 5.382)):
                u = s+d*j
                band(w, u, z, .366, EAVES-z, .191, PIER)
                if m.detail:
                    stack(w, u, z-.314, .366, .182, COURSE)
                    for h in (5.756, 9.733, 10.403):
                        band(w, u, h, .425, .163, .246, COURSE)
                    band(w, u, 9.967, .448, .105, .264, LEDGE)
        if m.detail:
            band(w, s, 9.973, .423, .79, .24, PIER)
            stack(w, s, 9.655, .423, .263, COURSE)
    for end in (0, 1):
        # A slender rainwater pipe tucked behind the corner.
        if m.detail and not wide and front:
            u = .632 if end == 0 else w.length-.632
            m.column(*w.xy(u, .148), .165, .073, 10.349, PIPE, 7)
            for h in (.612, 3.28, 5.432, 8.165):
                w.box(u, h, .179, .214, .064, PIER, .139)


def facade(w, index):
    wide, front = index in (0, 2), index in (0, 1)
    s = w.length/2
    spans = [s-4.098]+[2.049]*4+[s-4.098] if wide else [w.length/3]*3
    a = 0
    for i, dx in enumerate(spans):
        u = a+dx*.5
        doorway = front and i == (3 if wide else 1)
        size = (1.681 if wide else 2.028) if doorway else (1.117 if wide else 1.239)
        opening(w, u, dx, 0, 5.318, .453 if doorway else 1.169,
                4.115 if doorway else 4.344, size, .363 if doorway else .218,
                doorway, front and (not wide or i in (0, 2, 4)), street=front)
        deep_sill = not wide and i == 1
        opening(w, u, dx, 5.318, EAVES, 5.437 if deep_sill else 6.093,
                9.113, 1.094 if wide else 1.168, .219, False,
                (front and (not wide or i in (1, 2, 3, 5))) or (not front and i == 1), street=front)
        a += dx
    cornice(w, wide, front)
    crown(w, wide, front)


def roof(m):
    # Four metal slopes meet a short ridge between four brick parapets.
    a, b = WIDTH/2-.093, DEPTH/2-.087
    z = EAVES-.013
    edge = rectangle(0, 0, 2*a, 2*b)
    m.box(0, 0, z-.193, WIDTH, DEPTH, .193, BED, top=HEADER)
    x = 2.537
    ridge = [(-x, 0, 14.643), (x, 0, 14.643)]
    q = [(*pt, z) for pt in edge]
    m.quad(q[0], q[1], ridge[1], ridge[0], TOP)
    m.quad(q[2], q[3], ridge[0], ridge[1], TOP)
    m.tri(q[1], q[2], ridge[1], TOP)
    m.tri(q[3], q[0], ridge[0], TOP)
    m.box(0, 0, 14.619, 2*x+.151, .22, .14, PIPE)
    for i, p in enumerate(q):
        m.beam(p, ridge[1 if i in (1, 2) else 0], .081, PIPE, 6)
    if m.detail:
        # Four small hips meet the attic openings below the main ridge.
        for d in (-1, 1):
            xx = d*(WIDTH/2-.217)
            apex = (xx, 0, 14.013)
            high = (d*2.93, 0, 14.307)
            for side in (-1, 1):
                shoulder = (xx, side*1.272, 11.617)
                m.tri(shoulder, apex, high, TOP)
                m.tri(shoulder, (xx, side*1.272, 10.761), high, PIER)
            yy = d*(DEPTH/2-.22)
            apex = (0, yy, 15.296)
            for side in (-1, 1):
                shoulder = (side*2.081, yy, 12.88)
                m.tri(shoulder, apex, (0, 0, 14.581), TOP)
                m.tri(shoulder, (side*2.081, yy, 10.761), (0, 0, 14.581), PIER)
            m.beam(apex, (0, 0, 14.639), .052, PIPE, 5)
    for x, y in rectangle(0, 0, WIDTH-.427, DEPTH-.427):
        m.box(x, y, EAVES-.365, .442, .442, .941, PIER)
        m.box(x, y, EAVES+.531, .577, .577, .137, COURSE)
        if m.detail:
            m.box(x, y, EAVES+.433, .481, .481, .078, LEDGE)


def lamp(m, x, y):
    m.lathe(x, y, [(.15, 0), (.15, .174), (.114, .246), (.083, .698),
                   (.068, .831), (.053, 3.297), (.145, 3.423)], IRON, 8)
    for j in range(4):
        a = pi*j/2+pi/4
        u, v = x+.445*cos(a), y+.445*sin(a)
        m.beam((x, y, 3.322), (u, v, 3.224), .047, IRON)
        m.column(u, v, 3.064, .089, .154, IRON, 7, upper=.052)
        m.ellipsoid(u, v, 2.942, .159, .159, .168, LAMP, 6, 4)
    m.ellipsoid(x, y, 3.544, .194, .194, .197, LAMP, 6, 4)
    m.light(x, y, 2.821, 4.643, "ffd299")


def entrance(m, w, u, width):
    if m.detail:
        for side in (-1, 1):
            j = u+side*(width*.5+.186)
            # Three-step iron railing and a hooded entrance light.
            m.beam(w.pt(j, 1.442, .22), w.pt(j, 1.026, 1.211), .031, IRON)
            for i in range(5):
                p = i*.25
                m.column(*w.xy(j, .22+p*.991), .103+(1-p)*.255,
                         .021, 1.081-.158*p, IRON, 4)
            k = u+side*(width*.5+.229)
            w.box(k, 4.473, .118, .12, .263, IRON, .121)
            m.beam(w.pt(k, 4.588, .158), w.pt(k, 4.531, .496), .038, IRON)
            m.column(*w.xy(k, .479), 4.429, .151, .108, IRON, 8, upper=.08)
            m.column(*w.xy(k, .479), 4.277, .104, .153, LAMP, 6, upper=.122)
    m.light(*w.xy(u, .826), 3.74, 4.797, "ffc07e")


def build(m):
    front, end, rear, other = m.walls(rectangle(0, 0, WIDTH, DEPTH))
    for i, w in enumerate((front, end, rear, other)):
        facade(w, i)
    roof(m)
    entrance(m, front, WIDTH/2+1.0245, 1.681)
    entrance(m, end, DEPTH/2, 2.028)
    if m.detail:
        sidewalk = [(-8.249, -8.645), (10.495, -8.645), (10.495, 6.179),
                    (8.052, 6.179), (8.052, -5.974), (-8.249, -5.974)]
        m.prism(sidewalk, 0, .081, "b69480", cap=pavers("bd9c86"))
        lamp(m, -2.415, -7.886)
        lamp(m, 5.62, -7.886)
        # Timber bench at the east end. Brass wall plaque without lettering.
        for s in (.114, .269, .424):
            m.box(-5.938, -6.345-s, .485, 1.879, .132, .076, WOOD)
        for x in (-6.715, -5.161):
            m.box(x, -6.641, .049, .093, .497, .437, IRON)
            m.box(x, -6.394, .417, .087, .084, .574, IRON)
        for z in (.694, .86):
            m.box(-5.938, -6.399, z, 1.879, .057, .134, DOOR)
        front.box(WIDTH/2-.052, 1.672, .401, .093, .846, GOLD, .061)
    else:
        m.light(-2.415, -7.886, 2.821, 4.643, "ffd299")
        m.light(5.62, -7.886, 2.821, 4.643, "ffd299")
