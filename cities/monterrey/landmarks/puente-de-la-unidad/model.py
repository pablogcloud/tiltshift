"""Puente de la Unidad · local city study at the Río Santa Catarina."""
from math import hypot, sqrt

from art import along, edges, lit, metal, pavement


PLACE = dict(
    name="Puente de la Unidad",
    at=[-100.38017631, 25.66805609],
    angle=2.26,
    group="bridge",
    view=[26.05, 56.34, 35.25, 17.12, 70, -105],
    detail=172,
    anchor=[0, -43, 88],
)

# All elevations in the recipe are local to the public terrain sample.
DATUM = 590.75
WHITE = "e8e3d5"
GREY = "a3a39a"
FRAME = "575f68"
RED = "962e2a"
ROAD = pavement("686d78")
WALK = "cdbfb0"
PAINT = "f4eacd"
FEET = "b1aca0"


def deck_level(y):
    # The first part follows a shallow vertical curve, then a steady grade.
    if y < -50:
        return 599.52 + .0164*(y+71.9) - DATUM
    if y < 0:
        return 601.1 + .0244*y - DATUM
    if y < 42:
        return 601.1 + .0174*y - DATUM
    return 601.83 + .03134*(y-42) - DATUM


def half(y):
    if y < -24:
        return 13
    if y < 20:
        return 13 + (y+24)*4.2/44
    return max(14.1, 17.2 - max(0, y-42)*3.1/144)


def pier(m, y, base, top, feet, cap):
    # Transverse concrete support. The side tapers are visible below the deck.
    p = [(-feet, y-1.47), (feet, y-1.47), (feet, y+1.47), (-feet, y+1.47)]
    q = [(-cap, y-1.77), (cap, y-1.77), (cap, y+1.77), (-cap, y+1.77)]
    m.prism(p, base, top-1.13, FEET, roof=q)
    m.box(0, y, top-1.13, 2*cap+.9, 4.15, 1.13, GREY, bottom=False)
    m.box(0, y, top-.06, 2*cap-.5, 3.7, deck_level(y)-top-.29, FRAME, bottom=False)
    if m.detail:
        m.box(0, y, base, 2*feet+.8, 4.2, 1.65, "9a988d", bottom=False)
        for side in (-1, 1):
            m.box(side*(cap-.8), y, top, 1.7, 2.95, .44, FRAME)


def roadway(m):
    # The long central bay has two broad side girders supporting the stay shoes.
    stations = [-71.9, -50, -24, -17, -7, 0, 20, 42, 76, 113, 149, 186, 232.5]
    for a, b in zip(stations, stations[1:]):
        def strip(left, right, h, tint):
            p, q = deck_level(a)+h, deck_level(b)+h
            m.quad((left(a), a, p), (right(a), a, p), (right(b), b, q), (left(b), b, q), tint)

        def spine(offset, z, end, t, shade):
            m.quad((offset(a), a, deck_level(a)+z), (offset(b), b, deck_level(b)+z),
                   (end(b), b, deck_level(b)+t), (end(a), a, deck_level(a)+t), shade)

        def constant(k):
            return lambda y: k

        strip(lambda y: -half(y), half, 0, ROAD)
        strip(lambda y: -half(y), half, -.56, FRAME)
        strip(constant(-2.86), constant(2.86), .13, WALK)

        for side in (-1, 1):
            def edge(d):
                return lambda y: side*(half(y)-d)

            mouth = -24 <= a < (0 if side < 0 else -7)
            spine(edge(0), -1.63, edge(0), -.01 if mouth else .26, WHITE)
            spine(edge(2.07), -1.63, edge(2.07), -.53, GREY)
            strip(edge(0), edge(2.07), -1.63, GREY)
            if not mouth:
                strip(edge(0), edge(1.43), .26, WHITE)
                spine(edge(1.43), 0, edge(1.43), .26, GREY)
            strip(constant(2.57*side), constant(2.86*side), .32, WHITE)
            spine(constant(2.86*side), .02, constant(2.86*side), .32, GREY)
            strip(constant(3.28*side), constant(3.43*side), .067, PAINT)
            # Interrupt the outer rail and edge line where the approaches join.
            if not mouth:
                strip(edge(1.91), edge(2.08), .061, PAINT)

            for x, z, color in [(constant(2.69*side), 1.07, WHITE), (edge(.29), 1.19, RED)]:
                if mouth and color == RED:
                    continue
                u, v = (x(a), a, deck_level(a)+z), (x(b), b, deck_level(b)+z)
                m.wire(u, v, .105 if color == RED else .072, color)
                if m.detail:
                    m.wire((*u[:2], u[2]-.34), (*v[:2], v[2]-.34), .048, WHITE)
                n = max(1, round((b-a)/(3.25 if m.detail else 12)))
                for i in range(n):
                    pt = along(u, v, i/n)
                    m.wire(pt, (*pt[:2], pt[2]-.99), .062, "828681")

            if m.detail:
                n = max(1, round((b-a)/8))
                for i in range(n):
                    y0, y1 = a+(b-a)*(i+.22)/n, a+(b-a)*(i+.70)/n
                    lo = side*6.4
                    m.quad((lo, y0, deck_level(y0)+.078), (lo+.18, y0, deck_level(y0)+.078),
                           (lo+.18, y1, deck_level(y1)+.078), (lo, y1, deck_level(y1)+.078), PAINT)
                if a < 149 and a >= 0:
                    # Short dashes mark the transition into the wider shoulder.
                    for k in range(n):
                        y = a+(b-a)*(k+.3)/n
                        if half(y) > 15.1:
                            m.box(10.16*side, y, deck_level(y)+.067, .13, 2.4, .027, PAINT, bottom=False)
        if m.detail:
            n = max(1, round((b-a)/5.9))
            for i in range(n):
                y = a+(b-a)*i/n
                m.box(0, y, deck_level(y)-1.47, half(y)*2-2, .38, .96, FRAME)

    for y in (-71.9, 232.5):
        m.box(0, y, deck_level(y)-1.46, 2*half(y), .32, 1.49, WHITE)
    for y, base in ((186, 1.5), (232.5, 3.3)):
        pier(m, y, base, deck_level(y)-1.72, 4.5, 11.94)
    # The broad foot leaves the traffic passage beneath the mast free.
    for y, base in ((-60.5, 4.4), (-5.8, -.6)):
        pier(m, y, base, deck_level(y)-1.38, 7.85, 9.2)
    for y in range(5, 232, 19):
        for side in (-1, 1):
            m.box(2.68*side, y, deck_level(y)+.75, .25, .61, .24, lit("e9ceb0"))
            if m.detail:
                m.box(2.68*side, y, deck_level(y)+.26, .16, .24, .5, FRAME, bottom=False)
        if y % 2:
            m.light(0, y, deck_level(y)+2.06, 12.7, "ffdaaa")


def ramp(m, route):
    # Each run follows the measured diagonal band of raised surface to grade.
    frames = []
    for k, (x, y, z, ground) in enumerate(route):
        a, b = route[max(k-1, 0)], route[min(k+1, len(route)-1)]
        dx, dy = b[0]-a[0], b[1]-a[1]
        t = hypot(dx, dy)
        frames.append((x, y, z-DATUM, -dy/t, dx/t))
        if k and k < len(route)-1 and ground is not None:
            m.column(x, y, ground-DATUM-1.25, .92, z-ground+.2, FEET, 8, 1.45)
            m.box(x, y, z-DATUM-1.34, 3.65, 3.7, .52, GREY)

    def at(f, u, v):
        x, y, z, a, b = f
        return x+a*u, y+b*u, z+v

    for j, (a, b) in enumerate(zip(frames, frames[1:])):
        def face(x0, x1, z0, z1, color):
            m.quad(at(a, x0, z0), at(a, x1, z1), at(b, x1, z1), at(b, x0, z0), color)

        face(-3.27, 3.27, 0, 0, ROAD)
        face(3.27, -3.27, -.99, -.99, GREY)
        for d in (-1, 1):
            if not j and d*a[0] < 0:
                face(d*3.27, d*3.27, -.99, 0, GREY)
                continue
            face(d*3.27, d*3.27, -.99, .16, WHITE)
            face(d*3.27, d*2.81, .16, .16, WHITE)
            face(d*2.81, d*2.81, .16, -.03, GREY)
            if m.detail:
                face(d*2.61, d*2.48, .056, .056, PAINT)
            u, v = at(a, d*3.04, 1.09), at(b, d*3.04, 1.09)
            m.wire(u, v, .098, RED)
            n = max(1, round(hypot(v[0]-u[0], v[1]-u[1])/(3.65 if m.detail else 10)))
            for k in range(n):
                p = along(u, v, k/n)
                m.wire(p, (*p[:2], p[2]-.95), .066, GREY)


WEST = [
    (-11.2, -.2, 601.15, None), (-15.2, -9, 600.99, None),
    (-20.2, -15.7, 600.58, None), (-26.5, -19.7, 600.06, 592.5),
    (-34.7, -22.1, 599.76, None), (-45, -20.8, 599.72, None),
    (-65, -16.56, 599.36, 593.7), (-85, -11.25, 599.13, None),
    (-105, -3, 598.54, 595.4), (-120, 3.68, 598.14, None),
    (-139, 12.58, 597.52, 596.52), (-158, 21.83, 596.82, None),
]
EAST = [
    (11.24, -7, 600.99, None), (14.27, -19.52, 600.84, None),
    (19.65, -27.41, 600.5, 592.44), (26.12, -31.93, 599.99, None),
    (34.6, -34.2, 599.23, None), (46, -35.22, 598.37, 592.1),
    (68, -35.97, 597.15, None), (93, -36.6, 595.62, 590.6),
    (118, -37.45, 594.29, None), (142, -38.26, 592.72, 589.1),
    (163, -39.07, 591.51, None), (186, -39.96, 590.1, 587.88),
    (202, -40.68, 588.83, None), (216, -41.31, 587.96, None),
]

# Axial dimensions of the mast profile. North face leans 60° to the deck.
DECK = deck_level(0)
HEAD = 133
SLOPE = sqrt(3)


def front(z):
    return -.78-z/SLOPE


def back(z):
    # The south arris curves through a waist before the parallel upper stem.
    if z > 70:
        return front(z)-20/SLOPE
    t = z/70
    return -64*(1-t)**3 - 3*49*t*(1-t)**2 - 3*39*t*t*(1-t) + (front(70)-20/SLOPE)*t**3


def shaft(m):
    def pt(side, yz):
        return (side*2.5, yz[0], DECK+yz[1])

    def boundary(a, b, color):
        m.quad(pt(-1, a), pt(-1, b), pt(1, b), pt(1, a), color)

    # Rings cut through both sides of the shaft. Each opening has a deep
    # cylindrical reveal and a small white accent on the inner edge.
    def eye(corners, center, radius):
        n = 8 if m.detail else 4
        outer = []
        for a, b in edges(corners):
            for i in range(n):
                outer.append(along(a, b, i/n))

        def radial(q, r):
            dy, dz = q[0]-center[0], q[1]-center[1]
            d = hypot(dy, dz)
            return center[0]+r*dy/d, center[1]+r*dz/d

        for a, b in edges(outer):
            u, v = radial(a, radius), radial(b, radius)
            boundary(u, v, "99978a")
            for side in (-1, 1):
                p, q = radial(a, radius+.19), radial(b, radius+.19)
                m.quad(pt(side, a), pt(side, b), pt(side, q), pt(side, p), WHITE)
                m.quad(pt(side, p), pt(side, q), pt(side, v), pt(side, u), lit("e6e8e2"))
        m.light(0, center[0], DECK+center[1], 3*radius, "c8dffd")

    def flanks(a, b):
        boundary((front(a), a), (front(b), b), "d5cfbe")
        boundary((back(b), b), (back(a), a), "e1d9c8")

    def face(a, b):
        flanks(a, b)
        for d in (-1, 1):
            p, q = (front(a), a), (back(a), a)
            u, v = (front(b), b), (back(b), b)
            m.quad(pt(d, p), pt(d, q), pt(d, v), pt(d, u), WHITE)

    # The deck climbs almost a metre and a half across the broad foot.
    face(-1.6, 0)
    lower = [(back(0), 0), (front(0), 0), (front(30), 30), (back(30), 30)]
    eye(lower, (-34.8, 14.5), 5.85)
    flanks(0, 30)
    n = 10 if m.detail else 5
    for i in range(n):
        face(30+i*4*(10/n), 30+(i+1)*4*(10/n))
    face(70, 113)
    # The top edge is square to the 60° shaft and the tip is visibly capped.
    head = [(back(113), 113), (front(113), 113), (front(HEAD), HEAD), (back(HEAD-5), HEAD-5)]
    eye(head, (front(125.6)-5.78, 125.6), 2.86)
    for a, b in zip(head[1:], head[2:]+head[:1]):
        boundary(a, b, "e7dfd2")

    if m.detail:
        # Recess and shadow at the narrow maintenance door at the north foot.
        def plate(size, start, end, offset, paint):
            def at(s, h):
                return (s*size*.5, front(h)+offset, DECK+h)
            m.quad(at(-1, start), at(1, start), at(1, end), at(-1, end), paint)

        plate(1.75, .14, 5.3, .052, "544f49")
        plate(1.46, .22, 5.05, .092, "202933")
        for i in range(16):
            z = 33 + i*5.25
            boundary((front(z)+.024, z), (front(z+.059)+.024, z+.059), "c1bcae")
        for side in (-1, 1):
            for z in (25.5, 42, 61, 80, 100, 113):
                m.wire(pt(side, (front(z), z)), pt(side, (back(z), z)), .027, "b7b2a3")

    m.box(0, front(132)-1, DECK+132.94, .43, .44, .29, lit("da4936"))
    m.light(0, front(132)-1, DECK+133.25, 3.4, "f1634f", True)
    for side in (-1, 1):
        m.light(3.45*side, -31, DECK+4.2, 28.9, "fff0d7")
        m.light(3.46*side, -48, DECK+76, 35, "cddcf1")


def stays(m):
    ice, steel = lit("b7d4e8"), metal("929da6")
    for side in (-1, 1):
        for i in range(13):
            y = 19.6+i*12.78
            z = 16.55+i*8.47
            p = (side*1.55, front(z), DECK+z)
            q = (side*(half(y)-.91), y, deck_level(y)+.25)
            m.wire(p, q, .154, ice)
            if m.detail:
                length = sum((a-b)**2 for a, b in zip(p, q))**.5
                def up(d):
                    return along(q, p, d/length)

                m.beam(up(3.8), q, .258, steel, 6, .38)
                m.beam(up(3.9), up(3.55), .321, FRAME, 6)
                m.beam(up(.76), up(.49), .442, "536477", 6)
                m.box(q[0], y, q[2]-.04, 1.22, 2.57, .19, "85909a")
                m.beam(p, along(p, q, .97/length), .289, steel, 6)
            if i % 3 == 0:
                m.light(q[0], y, q[2]+.94, 8.35, "d8e8ff")

        # Vertical rear pair held down in separate shoes on the south abutment.
        rear_height = 109.36
        sy = back(rear_height)
        x = side*1.04
        p, q = (x, sy, DECK+rear_height), (x, sy, 9.4)
        m.wire(p, q, .174, "bcbdbb")
        m.box(x, sy, 8.22, 1.37, 2.68, 1.21, GREY)
        m.column(x, sy, 9.4, .46, 1.37, steel, 6, .29)
        m.box(x, sy, p[2]-.73, .82, 1, 1.46, "727b7f")


def build(m):
    roadway(m)
    ramp(m, WEST)
    ramp(m, EAST)
    shaft(m)
    stays(m)

