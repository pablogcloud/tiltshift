"""Steeplechase Pier, Coney Island, as rebuilt in 2013.

Local y runs along the pier toward the boardwalk, x toward the east, with the
origin where the two cross arms meet the main deck. Heights are above the sea.
The outline and deck level follow the city's hydrography structure survey.
The canopies carry plain slats only, without their lettering.
"""
from math import cos, hypot, pi
from art import lit, metal, water

G = 3.88                # surveyed deck, 12.73 ft
FOOT, LAND = 244, 274.4   # landward stretch eased down to the map's promenade
LOW = 1.98
RAIL = 1.1

DECK = ("c0ae99", "b9a792")
JOINT = "d8cebf"
IPE = ("a4846a", "98795f")
SEAT = "a58d77"
HANDRAIL = "9a7f69"
BEAM = "b7b1a6"
UNDER = "7d786f"
PILE = "8b867d"
ALLOY = metal("cdd3d4")
MESH = "d6dbdb"
STEEL = metal("b6bdbf")
SLAT = "b4babb"
DARK = metal("2d3339")
SHADE = water("2a759c")    # sea in the shadow of the deck

# Surveyed corners, counterclockwise from the boardwalk down the west side.
WEST = [(-7.7, 274.4), (-7.6, 159.4), (-4.95, 159.3), (-4.67, 86.6), (-11.2, 86.5),
        (-10.85, 62.8), (-4.87, 62.8), (-4.57, 2.58), (-34.67, 2.58), (-34.27, -4.95),
        (-4.79, -4.69), (-4.93, -66.8)]
EAST = [(2.6, -67), (2.72, -4.47), (32.3, -4.46), (32.25, 2.63), (2.6, 2.47),
        (1.76, 160), (1.85, 237), (2.1, 274.4)]
OUTLINE = WEST+EAST

PLACE = dict(name="Steeplechase Pier", at=[-73.98343, 40.57014], angle=9.25, group="attraction",
             order=30, anchor=[-1, 0, 9], view=[-3, 50, 3, 17.75, 58, -42], detail=70,
             area=OUTLINE, clear=[OUTLINE],
             pierCut=[[(-5.4, -67.6), (3.1, -67.6), (2.4, 160), (-5.4, 160)],
                      [(-8.3, 158.8), (2.7, 158.8), (2.7, 275.2), (-8.3, 275.2)],
                      [(-11.8, 62.2), (-4, 62.2), (-4, 87.2), (-11.8, 87.2)],
                      [(-35.3, -5.6), (33, -5.2), (33, 3.2), (-35.3, 3.2)]])


def level(y):
    return G if y <= FOOT else G+(LOW-G)*(y-FOOT)/(LAND-FOOT)


def across(path, y):
    """Where one long edge of the main deck lies at y."""
    for (a, b), (c, d) in zip(path, path[1:]):
        if b <= y <= d:
            return a+(c-a)*(y-b)/(d-b)
    return path[0][0] if y < path[0][1] else path[-1][0]


LEFT = [(-4.93, -67), (-4.68, -4.7), (-4.57, 2.6), (-4.87, 62.8), (-4.67, 86.6), (-4.95, 159.35)]
RIGHT = [(2.6, -67), (2.72, -4.47), (2.6, 2.47), (1.76, 160), (1.85, 237), (2.1, 274.4)]


def west(y):
    return -7.65 if y > 159.35 else across(LEFT, y)


def east(y):
    return across(RIGHT, y)


def inward(path, d):
    """Move an open counterclockwise path inward, keeping its corners square."""
    normals = []
    for (a, b), (c, e) in zip(path, path[1:]):
        k = hypot(c-a, e-b)
        normals.append((-(e-b)/k, (c-a)/k))
    out = []
    for i, (x, y) in enumerate(path):
        u, v = normals[max(0, i-1)], normals[min(i, len(normals)-1)]
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((x+(u[0]+v[0])*k, y+(u[1]+v[1])*k))
    return out


def strip(m, x0, x1, y0, y1, tint, lift=0):
    """Planks between two edges given as numbers or functions of y."""
    f = x0 if callable(x0) else lambda y: x0
    g = x1 if callable(x1) else lambda y: x1
    a, b = level(y0)+lift, level(y1)+lift
    m.quad((f(y0), y0, a), (g(y0), y0, a), (g(y1), y1, b), (f(y1), y1, b), tint)


def slab(m, x, y, z, w, d, h, tint, top=None):
    m.box(x, y, z, w, d, h, tint, top=top, bottom=False)


def planks(m, x0, x1, y0, y1, step):
    n = max(1, round((y1-y0)/step)) if m.detail else 1
    for i in range(n):
        strip(m, x0, x1, y0+(y1-y0)*i/n, y0+(y1-y0)*(i+1)/n, DECK[i % 2])


def sea(m):
    """Close the gap in the map's water below the surveyed pier."""
    with m.drape():
        for x0, x1, y0, y1 in ((-5.5, 3.2, -67.6, -5.6), (-35.3, 33, -5.6, 3.2), (-5.5, 3.2, 3.2, 62.2),
                               (-11.8, 3.2, 62.2, 87.2), (-5.5, 3.2, 87.2, 154.5)):
            m.quad((x0, y0, .16), (x1, y0, .16), (x1, y1, .16), (x0, y1, .16), SHADE)


def deck(m):
    # Boards run across the main deck, with pale joints between the pours.
    stops = (-66.85, -36, -4.6, 2.5, 34, 62.8, 86.55, 122, 159.35, 206, FOOT, LAND)
    for a, b in zip(stops, stops[1:]):
        planks(m, west, east, a, b, 1.2)
    if m.detail:
        for y in stops[2:-2]:
            strip(m, west, east, y-.11, y+.11, JOINT, .03)
    planks(m, -11.05, west, 62.8, 86.55, 1.2)
    # Arms, boarded the other way.
    for x0, x1 in ((-34.5, -4.68), (2.66, 32.28)):
        n = 24 if m.detail else 1
        for i in range(n):
            a, b = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n
            # The inner boards share the exact edge of the main deck.
            c, d = a, b
            if x0 < 0 and i == n-1:
                b, d = west(-4.75), west(2.55)
            if x0 > 0 and i == 0:
                a, c = east(-4.75), east(2.55)
            m.quad((a, -4.75, G), (b, -4.75, G), (d, 2.55, G), (c, 2.55, G), DECK[i % 2])
    # Edge beams and the soffit.
    path = []
    for p, q in zip(OUTLINE, OUTLINE[1:]):
        path.append(p)
        if min(p[1], q[1]) < FOOT < max(p[1], q[1]):
            t = (FOOT-p[1])/(q[1]-p[1])
            path.append((p[0]+(q[0]-p[0])*t, FOOT))
    path.append(OUTLINE[-1])
    for p, q in zip(path, path[1:]):
        a, b = level(p[1]), level(q[1])
        m.quad((*p, a-.62), (*q, b-.62), (*q, b), (*p, a), BEAM)
    under = [p for p in OUTLINE if p[1] < FOOT]
    under = [(-7.67, FOOT)]+under+[(1.9, FOOT)]
    m.cap(under[::-1], G-.62, UNDER)
    return path


def bent(m, x, y, width, along=False, top=G):
    """Concrete cap on a row of piles. The seabed hides their feet."""
    w, d = (.85, width) if along else (width, .85)
    slab(m, x, y, top-1.3, w, d, .72, BEAM)
    n = 3 if m.detail else 2
    for i in range(n):
        s = (i/(n-1)-.5)*(width-1.3)
        px, py = (x, y+s) if along else (x+s, y)
        m.column(px, py, -1.6, .27, top+.35, PILE, 6 if m.detail else 3, cap=False)


def piles(m):
    step = 6.1 if m.detail else 12.2
    n = int((FOOT+65)/step)
    for i in range(n+1):
        y = -65+step*i
        if abs(y) > 5:
            a, b = west(y), east(y)
            bent(m, (a+b)/2, y, b-a-.3)
    for i in range(5 if m.detail else 3):
        bent(m, -7.9, 64+(5.2 if m.detail else 10.4)*i, 5.6)
    for i in range(6 if m.detail else 3):
        s = (5.05 if m.detail else 10.1)*i
        bent(m, -33.2+s, -1.15, 7, True)
        bent(m, 31-s, -.95, 6.7, True)


def railing(m, path):
    """Aluminum panels of leaning pickets below a reclaimed timber rail."""
    line = [(*p, level(p[1])) for p in inward(path, .16)]
    for a, b in zip(line, line[1:]):
        length = hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = -(b[1]-a[1])/length*.1, (b[0]-a[0])/length*.1

        def at(s, h, side=0):
            t = s/length
            return (a[0]+(b[0]-a[0])*t+nx*side, a[1]+(b[1]-a[1])*t+ny*side, a[2]+(b[2]-a[2])*t+h)
        # Flat handrail, outer face, inner face and top.
        for u, v in (((-1, RAIL-.09), (-1, RAIL)), ((-1, RAIL), (1, RAIL)), ((1, RAIL), (1, RAIL-.09))):
            m.quad(at(0, u[1], u[0]), at(length, u[1], u[0]), at(length, v[1], v[0]), at(0, v[1], v[0]), HANDRAIL)
        if m.detail:
            m.wire(at(0, .12), at(length, .12), .025, MESH)
            m.wire(at(0, .97), at(length, .97), .025, MESH)
            k = max(1, round(length/.55))
            for i in range(k):
                s = length*(i+.35)/k
                m.wire(at(s, .12), at(s+min(.1, length-s), .97), .02, MESH)
        else:
            m.wire(at(0, .5), at(length, .5), .06, MESH)
        n = max(1, round(length/(2.44 if m.detail else 9.8)))
        for i in range(n):
            x, y, z = at(length*i/n, 0)
            slab(m, x, y, z, .09, .09, RAIL-.09, ALLOY, top=ALLOY)


def bench(m, x, y, along=True, length=5.4):
    """Seat with its back on one side for half the length, then on the other."""
    def part(s, o, z, l, w, h, tint):
        if along:
            slab(m, x+o, y+s, z, w, l, h, tint)
        else:
            slab(m, x+s, y+o, z, l, w, h, tint)
    part(0, 0, G+.38, length, .84, .1, SEAT)
    for q in (-1, 1):
        part(q*length/4, q*.36, G+.52, length/2, .08, .42, SEAT)
    if m.detail:
        for s in (-.44, 0, .44):
            part(s*length, 0, G, .07, .7, .38, STEEL)


def lamp(m, x, y):
    """Black boardwalk post with a tiered hood."""
    z = level(y)
    m.column(x, y, z-.5, .11, 5.15, DARK, 6 if m.detail else 3, .075, cap=False)
    if m.detail:
        m.column(x, y, z, .17, .7, DARK, 6)
        m.column(x, y, z+4.6, .2, .1, DARK, 8)
        m.column(x, y, z+4.7, .19, .42, lit("ffe3b0"), 8, .23, cap=False)
        m.column(x, y, z+5.1, .56, .12, DARK, 10, .44)
        m.column(x, y, z+5.26, .4, .24, DARK, 10, 0)
        m.cap([(x+.56*c, y+.56*s) for c, s in ((1, 0), (.5, -.87), (-.5, -.87), (-1, 0), (-.5, .87), (.5, .87))],
              z+5.1, DARK)
    else:
        m.column(x, y, z+4.65, .24, .45, lit("ffe3b0"), 4, cap=False)
        m.column(x, y, z+5.1, .56, .4, DARK, 5, 0)
    m.light(x, y, z+4.8, 13, "ffc987", True)


def canopy(m, side):
    """A long slatted wing on one row of posts, rising toward the sea end."""
    x0, x1 = (4.1, 31.4) if side > 0 else (-6.1, -33.4)
    south, north, post = -4.95, -.35, -3.45

    def z(t, y):
        return G+3.45+1.2*t+.3*(y-south)/(north-south)

    def bar(p, q, half, depth, tint, lengthwise=True):
        """Thin rectangular bar along the arm or across it."""
        (ax, ay, az), (bx, by, bz) = p, q
        if lengthwise and bx < ax or not lengthwise and by < ay:
            (ax, ay, az), (bx, by, bz) = q, p
        ox, oy = (0, half) if lengthwise else (-half, 0)
        a, b, c, d = (ax-ox, ay-oy), (bx-ox, by-oy), (bx+ox, by+oy), (ax+ox, ay+oy)
        if not lengthwise:
            a, b, c, d = (ax+half, ay), (bx+half, by), (bx-half, by), (ax-half, ay)
        m.quad((*a, az), (*b, bz), (*c, bz), (*d, az), tint)
        m.quad((*d, az-depth), (*c, bz-depth), (*b, bz-depth), (*a, az-depth), tint)
        m.quad((*a, az-depth), (*b, bz-depth), (*b, bz), (*a, az), tint)
        m.quad((*c, bz-depth), (*d, az-depth), (*d, az), (*c, bz), tint)

    # Seven open slats up close, five from afar. Finer ones break into dashes.
    n = 7 if m.detail else 5
    for i in range(n):
        w = (north-south)/n
        y = south+w*(i+.5)
        bar((x0, y, z(0, y)), (x1, y, z(1, y)), w*.38, .07, SLAT)
    bar((x0, post, z(0, post)-.2), (x1, post, z(1, post)-.2), .1, .2, STEEL)
    for i in range(7):
        t = (i+.35)/6.7
        x = x0+(x1-x0)*t
        m.column(x, post, G, .11, z(t, post)-.3-G, STEEL, 7 if m.detail else 3, cap=False)
        if m.detail:
            bar((x, south, z(t, south)-.08), (x, north, z(t, north)-.08), .05, .12, STEEL, False)
    for i in range(3):
        t = (i+.62)/3.2
        bench(m, x0+(x1-x0)*t, -2.75, False, 6)


def lounger(m):
    """The shared timber wave on the west platform."""
    x0, x1, y0, y1 = -9.5, -6, 67.6, 81.8
    n = 56 if m.detail else 16

    def z(t):
        return G+.52-.27*cos(2*pi*4*t)*(1-.25*t)

    for i in range(n):
        a, b = i/n, (i+1)/n
        p, q, u, v = y0+(y1-y0)*a, y0+(y1-y0)*b, z(a), z(b)
        tint = IPE[i % 2 if m.detail else 0]
        m.quad((x0, p, u), (x1, p, u), (x1, q, v), (x0, q, v), tint)
        m.quad((x1, p, G), (x1, q, G), (x1, q, v), (x1, p, u), IPE[1])
        m.quad((x0, q, G), (x0, p, G), (x0, p, u), (x0, q, v), IPE[1])
    m.quad((x0, y0, G), (x1, y0, G), (x1, y0, z(0)), (x0, y0, z(0)), IPE[1])
    m.quad((x1, y1, G), (x0, y1, G), (x0, y1, z(1)), (x1, y1, z(1)), IPE[1])


def lookout(m):
    """Long ramp to a raised platform, with steps down to the pier's tip."""
    x0, x1, h = -2.6, .4, .9
    start, crest, end = -42.5, -56, -61
    m.quad((x0, crest, G+h), (x1, crest, G+h), (x1, start, G+.03), (x0, start, G+.03), DECK[1])
    m.quad((x0, end, G+h), (x1, end, G+h), (x1, crest, G+h), (x0, crest, G+h), DECK[0])
    for x, s in ((x0, -1), (x1, 1)):
        ring = [(x, end, G), (x, crest, G), (x, start, G), (x, start, G+.03), (x, crest, G+h), (x, end, G+h)]
        for i in range(1, 5):
            face = (ring[0], ring[i], ring[i+1])
            m.tri(*(face if s > 0 else face[::-1]), IPE[1])
        top = [(x, start, G+.95), (x, crest, G+h+.95), (x, end, G+h+.95)]
        m.rail(top, .035 if m.detail else .05, ALLOY, 4 if m.detail else 3)
        if m.detail:
            for a, b in zip(top, top[1:]):
                for d in (.32, .64):
                    m.wire((*a[:2], a[2]-d), (*b[:2], b[2]-d), .018, MESH)
            for i in range(10):
                y = start+(end-start)*i/9
                z = G+h*min(1, (start-y)/(start-crest))
                slab(m, x, y, z, .06, .06, .95, ALLOY)
    m.quad((x0, end, G), (x1, end, G), (x1, end, G+h), (x0, end, G+h), IPE[1])
    for i in range(2):
        slab(m, (x0+x1)/2, end-.25-.5*i, G, x1-x0, .5, .6-.3*i, IPE[1], DECK[1])


def build(m):
    sea(m)
    path = deck(m)
    piles(m)
    railing(m, path)
    for side in (-1, 1):
        canopy(m, side)
    lounger(m)
    lookout(m)
    # Benches alternate from side to side all the way out.
    for i in range(18):
        y = 266-15*i
        if y > FOOT-3:
            continue
        if not 60 < y < 90:
            bench(m, west(y)+1.35, y)
        if y-7.5 > 6:
            bench(m, east(y-7.5)-1.35, y-7.5)
    for x, y in ((-3.5, -14), (1.2, -21), (-3.5, -29), (1.2, -36)):
        bench(m, x, y)
    for i in range(14):
        y = 258-23*i
        if abs(y) > 6:
            x = -11 if 63 < y < 86 else west(y)+.02
            lamp(m, x if i % 2 == 0 else east(y)-.02, y)
    lamp(m, -20, 2.5)
    lamp(m, 18, 2.5)
