"""Pier 26, Hudson River Park. An ecological pier with a cantilevered timber
tide deck, a planted scrub garden, a netted sports court, a lawn and a wood.

Local x runs along the pier toward the city, y toward the north edge. The
outline follows the city's pier survey. The deck eases down at its city end to
meet the map's flat pier head, where the restaurant and boathouse stay as mapped.
"""
from math import atan2, cos, hypot, pi, sin
from art import clear_glass, leaf, lit, metal, pavers
from details import shrub

G = 2.3                       # main deck above the map's datum
MEET, BREAK, END = .95, 45, 111.2
S, N = -14.5, 23.1            # long edges of the pier

BOARDS = ("b09c88", "a5917d")
JOIST = "7d6b5b"
CONCRETE = pavers("dcd7cc")
FASCIA = "aba79f"
SHADE = "4b5a5e"
PILE = "8d8980"
STEEL = metal("b9c0c0")
WHITE = "eef1ee"
SCRUB = "8a9a58"
WOODLAND = "79904f"
LAWN = "8dbb62"
GRAVEL = "cdbfa6"
COURT = "5a7fa6"
COURT_EDGE = "7fb3d1"
CORD = .035                   # ball net mesh, drawn coarser than life
NET = clear_glass("4fb3de")
MARSH = "8ca350"
MUD = "5d5848"
ROCKS = ("8b8b84", "77796f", "9c9a90")

# Survey outline of the western end, then the two long sides.
TIP = [(-142.3, S), (-146.1, -2.9), (-104.4, 19.2), (-107.6, 20.4), (-105, 25.8), (-96, 22.8)]
VOID = [(-134, -5.5), (-97, -8.5), (-97, 14.1)]
OUTLINE = [(-142.3, S), (END, S), (END, N), (18, N)] + TIP[:0:-1]


PLACE = dict(name="Pier 26", at=[-74.0145, 40.7212], angle=-8.96, group="park",
             anchor=[-20, 4, 9], view=[-32, 3, 1, 17.75, 56, 62], detail=100,
             area=OUTLINE, clear=[OUTLINE],
             pierCut=[[(-142.6, S-.3), (END-.5, S-.3), (END-.5, N+.5), (-96, N+.5), (-104.4, 19.2), (-146.5, -2.9)],
                      [(-108.2, 20.3), (-104.4, 18.6), (-95.5, N-.1), (-95.5, 23.2), (-105, 26.4)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def level(x):
    return G if x <= BREAK else G+(MEET-G)*(x-BREAK)/(END-BREAK)


def ccw(ring):
    area = sum(a*d-b*c for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]))
    return ring if area > 0 else ring[::-1]


def half(ring, u, v, limit):
    """Part of a convex ring where u*x + v*y is at most the limit."""
    out = []
    for p, q in zip(ring, ring[1:]+ring[:1]):
        d, e = u*p[0]+v*p[1]-limit, u*q[0]+v*q[1]-limit
        if d <= 0:
            out.append(p)
        if d*e < 0:
            out.append(mix(p, q, d/(d-e)))
    return out


def sheet(m, ring, tint, dz=0.):
    """One convex paved or planted surface, following the deck's slope."""
    for part in (half(ring, 1, 0, BREAK), half(ring, -1, 0, -BREAK)):
        part = ccw(part)
        for i in range(2, len(part)):
            m.tri(*[(*p, level(p[0])+dz) for p in (part[0], part[i-1], part[i])], tint)


def timber(m, ring, dz=0., turn=0., step=2.4):
    """Planked deck. Alternate broad courses of weathered boards."""
    if not m.detail:
        return sheet(m, ring, BOARDS[0], dz)
    u, v = cos(turn), sin(turn)
    along = [u*x+v*y for x, y in ring]
    k = 0
    a = min(along)
    while a < max(along)-.01:
        part = half(half(ring, u, v, a+step), -u, -v, -a)
        if len(part) > 2:
            sheet(m, part, BOARDS[k%2], dz)
        a, k = a+step, k+1


def curb(m, ring, h, tint, top):
    """Raised bed with its own edge."""
    ring = ccw(ring)
    for p, q in zip(ring, ring[1:]+ring[:1]):
        m.quad((*p, level(p[0])), (*q, level(q[0])), (*q, level(q[0])+h), (*p, level(p[0])+h), tint)
    sheet(m, ring, top, h)


def railing(m, path, height=1.1, gap=4.):
    """Path points carry their own deck height."""
    for a, b in zip(path, path[1:]):
        length = hypot(b[0]-a[0], b[1]-a[1])
        turn = atan2(b[1]-a[1], b[0]-a[0])
        for h in ((.45, .78, height) if m.detail else (height,)):
            p, q = (a[0], a[1], a[2]+h), (b[0], b[1], b[2]+h)
            m.beam(p, q, .045 if h == height else .025, STEEL, 3)
        if m.detail:
            n = max(1, round(length/gap))
            for i in range(n):
                x, y, z = mix(a, b, i/n)
                m.box(x, y, z, .09, .09, height, STEEL, turn, top=False, bottom=False)


def lamp(m, x, y, h=8.2, z=None):
    z = level(x) if z is None else z
    m.column(x, y, z, .1, h, STEEL, 6 if m.detail else 3, .07, cap=False)
    m.box(x, y+.35, z+h-.12, .34, .95, .16, STEEL if m.detail else lit("ffe3b4"))
    if m.detail:
        m.quad((x-.14, y+.75, z+h-.14), (x+.14, y+.75, z+h-.14), (x+.14, y, z+h-.14), (x-.14, y, z+h-.14), lit("ffe3b4"))
    m.light(x, y, z+h-.25, 12, "ffc987", True)


def block(m, x, y, w, turn=0., z=None, depth=.7, h=.48):
    """Solid timber bench."""
    m.box(x, y, level(x) if z is None else z, w, depth, h, JOIST, turn, top="c2ad95", bottom=False)


def structure(m):
    """Concrete deck edge, pile bents over a shaded void."""
    south = [(-97, S), (BREAK, S), (END, S)]
    north = [(END, N), (BREAK, N), (-96, N)]
    for path in (south, north):
        for a, b in zip(path, path[1:]):
            m.quad((*a, level(a[0])-.75), (*b, level(b[0])-.75), (*b, level(b[0])), (*a, level(a[0])), FASCIA)
            s = 1.3 if path is south else -1.3
            c, d = (a[0], a[1]+s), (b[0], b[1]+s)
            m.quad((*c, -.3), (*d, -.3), (*d, level(d[0])-.1), (*c, level(c[0])-.1), SHADE)
    step = 6.5 if m.detail else 13
    for i in range(int(172/step)):
        x = -94+step*i
        for y in (S+.55, N-.55):
            m.column(x, y, -.6, .36, level(x)-.1, PILE, 7 if m.detail else 4, cap=False)
    if m.detail:
        # Dark timber fenders along the south face.
        for i in range(14):
            x = -80+12*i
            m.box(x, S-.16, level(x)-1.5, .8, .3, 1.35, "4e4a45")


def tide_z(x):
    """The prow lifts gently toward the river."""
    return G+max(0, -97-x)*.012


def tide_deck(m):
    def z(p):
        return (*p, tide_z(p[0]))

    def plate(ring, k=0):
        ring = ccw(ring)
        for i in range(2, len(ring)):
            m.tri(z(ring[0]), z(ring[i-1]), z(ring[i]), BOARDS[k%2])

    sw, nw, jog = TIP[0], TIP[1], TIP[2]
    apex, se, ne = VOID
    # South arm, prow and north arm around the triangular opening.
    n = 9 if m.detail else 1
    for i in range(n):
        a, b = i/n, (i+1)/n
        plate([mix((-134, S), (-97, S), a), mix((-134, S), (-97, S), b), mix(apex, se, b), mix(apex, se, a)], i)
        inner, outer = (apex, ne), ((-138.5, 1.13), (-97, 23.1))
        plate([mix(*inner, a), mix(*inner, b), mix((-138.5, 1.13), jog, b), mix((-138.5, 1.13), jog, a)], i)
    plate([sw, (-134, S), apex, (-138.5, 1.13), nw], 1)
    plate([ne, (-97, N), jog])
    plate([(-97, N), TIP[5], TIP[4], TIP[3], jog], 1)

    # Outer faces lean inward below the deck, like a hull.
    def hull(path, inward, drop=1.05):
        for a, b in zip(path, path[1:]):
            dx, dy = b[0]-a[0], b[1]-a[1]
            k = inward/hypot(dx, dy)
            low = [(p[0]-dy*k, p[1]+dx*k, tide_z(p[0])-drop) for p in (a, b)]
            m.quad(low[0], low[1], z(b), z(a), JOIST)
            if m.detail:
                m.beam((*a, tide_z(a[0])+.05), (*b, tide_z(b[0])+.05), .09, BOARDS[0], 4)
    hull([TIP[5], TIP[4], TIP[3], jog, nw, sw, (-97, S)], .8)
    hull([apex, ne], .7)
    hull([se, apex], .7)

    # Tidal shelf, planted marsh, retaining wall and rocks inside the opening.
    m.prism(ccw([(-115.5, -6.2), (-104, -7.2), (-104, 9), (-115.5, 2.9)]), -.2, .48, MUD, MARSH)
    m.prism(ccw([(-104, -8.1), (-97, -8.6), (-97, 14.2), (-104, 10.4)]), -.2, 1.45, "c6c1b5", SCRUB)
    m.quad((-97, -8.5, 1.4), (-97, 14.1, 1.4), (-97, 14.1, G), (-97, -8.5, G), JOIST)
    m.quad((-97, 14.1, 1.4), (-97, -8.5, 1.4), (-97, -8.5, G), (-97, 14.1, G), JOIST)
    count = 26 if m.detail else 8
    for i in range(count):
        t = (i+.5)/count
        x = -131+16*(i*.618 % 1)
        y = -5.4+(.4+(x+131)*.42)*t
        m.ellipsoid(x, y, .22, .85+.3*(i%3), .7+.2*(i%2), .42, ROCKS[i%3], 6 if m.detail else 4, 2 if not m.detail else 3, i*.9)
    # Breakwater just outside the north arm.
    for i in range(24 if m.detail else 8):
        t = (i+.5)/(24 if m.detail else 8)
        x, y = mix((-134, 5.2), (-110, 18), t)
        s = .9+1.1*(i*.618 % 1)
        m.ellipsoid(x-s*.47, y+s*.88, .1, 1.+.25*(i%3), .8, .5, ROCKS[(i+1)%3], 6 if m.detail else 4, 3 if m.detail else 2, i*.7)

    # Galvanised V-shaped walk stepping down over the marsh.
    a, tip, b = (-97.2, 11.9), (-126.5, -3.2), (-97.2, -6.4)
    low = 1.15
    for p, q in ((a, tip), (tip, b)):
        d = hypot(q[0]-p[0], q[1]-p[1])
        nx, ny = -(q[1]-p[1])/d*.95, (q[0]-p[0])/d*.95
        zp, zq = (G+.02 if p != tip else low), (G+.02 if q != tip else low)
        ring = [(p[0]-nx, p[1]-ny, zp), (q[0]-nx, q[1]-ny, zq), (q[0]+nx, q[1]+ny, zq), (p[0]+nx, p[1]+ny, zp)]
        m.quad(*ring, "99a3a6")
        for c, e in ((ring[1], ring[0]), (ring[3], ring[2])):
            m.quad((*c[:2], c[2]-.25), (*e[:2], e[2]-.25), e, c, STEEL)
            railing(m, [e, c], 1.05, 3)
    m.column(*tip, low-.05, 1.35, .08, "99a3a6", 10 if m.detail else 6)
    for x, y in ((-126.5, -3.2), (-112, 4.4), (-112, -4.8)):
        m.column(x, y, -.4, .22, 1.5, PILE, 6 if m.detail else 3, cap=False)
    # Concrete columns below the arms.
    for x, y in ((-138, -10), (-124, -12), (-110, -12), (-134, -.5), (-122, 6), (-110, 12.3)):
        m.column(x, y, -.8, .5, tide_z(x)+.6, PILE, 8 if m.detail else 4, cap=False)

    edge = [(-96.4, 22.6), (-104.8, 25.4), (-107.1, 20.6), (-104.3, 18.9), (-145.7, -3), (-142.1, S+.25), (-97, S+.25)]
    railing(m, [z(p) for p in edge], 1.15, 2.6)
    railing(m, [z(p) for p in ((-97.6, 14.1), (-134.6, -5.4), (-97.6, -8.8))], 1.15, 2.6)
    # Long tapered timber seats on both arms, loungers at the prow.
    turn = atan2(jog[1]-nw[1], jog[0]-nw[0])
    for t in (.2, .37, .54, .71, .86):
        x, y = mix((-139, -4.5), (-102.5, 14.8), t)
        block(m, x-1.4, y+2.4, 4.6, turn, tide_z(x), .85)
    for x in (-128, -121, -114):
        block(m, x, -11.4, 1.8, 0, tide_z(x), .8)
    for i in range(5):
        lounger(m, -140.2, -12.3+1.75*i, pi, tide_z(-140))


def lounger(m, x, y, turn, z=None):
    z = level(x) if z is None else z
    c, s = cos(turn), sin(turn)

    def at(u, v, h):
        return x+u*c-v*s, y+u*s+v*c, z+h
    m.quad(at(-.35, -.36, .38), at(1.05, -.36, .34), at(1.05, .36, .34), at(-.35, .36, .38), "cdb79c")
    m.quad(at(-.95, -.36, .98), at(-.35, -.36, .38), at(-.35, .36, .38), at(-.95, .36, .98), "cdb79c")
    if m.detail:
        m.quad(at(-.95, .36, .96), at(-.35, .36, .36), at(-.35, -.36, .36), at(-.95, -.36, .96), JOIST)
        for u in (-.3, .8):
            m.box(*at(u, 0, 0), .06, .6, .36, STEEL, turn, top=False, bottom=False)


def swing_shed(m, x, y, turn=0.):
    """Slatted timber portal with two hanging benches facing the river."""
    w, d, h = 4.2, 6.4, 3.3
    z = G+.16
    c, s = cos(turn), sin(turn)

    def at(u, v):
        return x+u*c-v*s, y+u*s+v*c
    m.box(x, y, G, w, d, .3, JOIST, turn, top=BOARDS[0], bottom=False)
    slat = "a3907c"
    if m.detail:
        for v in (-d/2, d/2):
            for u in (-w/2+.25, 0, w/2-.25):
                m.box(*at(u, v), z, .14, .14, h, STEEL, turn, bottom=False)
            for i in range(11):
                m.box(*at(0, v), z+.25+.28*i, w, .2, .1, slat, turn)
        for u in (-w/2+.3, w/2-.3):
            m.box(*at(u, 0), z+h-.18, .12, d, .16, STEEL, turn)
        for i in range(17):
            m.box(*at(0, -d/2+d*i/16), z+h, w+.5, .1, .2, slat, turn)
        for v in (-1.45, 1.45):
            m.box(*at(0, v), z+.5, .5, 2.1, .09, "8a5f45", turn)
            m.box(*at(.27, v), z+.6, .07, 2.1, .45, "8a5f45", turn)
            for k in (-1, 1):
                m.beam((*at(0, v+k), z+.55), (*at(0, v+k), z+h), .03, STEEL, 3)
    else:
        for v in (-d/2, d/2):
            m.box(*at(0, v), z, w, .2, h, slat, turn, bottom=False)
        m.box(x, y, z+h, w+.5, d, .2, slat, turn)


def court(m):
    x0, x1, y0, y1 = -27.5, 17.5, -5.2, 12.2
    sheet(m, [(-31, -7.5), (21, -7.5), (21, y0), (-31, y0)], CONCRETE)
    sheet(m, [(-31, y1), (21, y1), (21, 14), (-31, 14)], CONCRETE)
    sheet(m, [(-31, y0), (x0, y0), (x0, y1), (-31, y1)], CONCRETE)
    sheet(m, [(x1, y0), (21, y0), (21, y1), (x1, y1)], CONCRETE)
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    b = 1.5
    core = [(x0+b, y0+b), (x1-b, y0+b), (x1-b, y1-b), (x0+b, y1-b)]
    for i in range(4):
        sheet(m, [ring[i], ring[(i+1)%4], core[(i+1)%4], core[i]], COURT_EDGE)
    sheet(m, core, COURT)
    if m.detail:
        z = G+.07
        for x in (x0+2.6, -5, x1-2.6):
            m.quad((x-.07, y0+2.4, z), (x+.07, y0+2.4, z), (x+.07, y1-2.4, z), (x-.07, y1-2.4, z), WHITE)
        for y in (y0+2.4, y1-2.4):
            m.quad((x0+2.6, y-.07, z), (x1-2.6, y-.07, z), (x1-2.6, y+.07, z), (x0+2.6, y+.07, z), WHITE)
        for i in range(16):
            a, c = pi*i/8, pi*(i+1)/8
            p, q = [(-5+r*cos(t), 3.5+r*sin(t), z) for t, r in ((a, 2.3), (a, 2.16))]
            u, v = [(-5+r*cos(t), 3.5+r*sin(t), z) for t, r in ((c, 2.3), (c, 2.16))]
            m.quad(q, p, u, v, WHITE)
        for x, s in ((x0+2.2, 1), (x1-2.2, -1)):
            for y in (1.9, 5.1):
                m.box(x, y, G, .1, .1, 2.1, WHITE)
            m.box(x, 3.5, G+2.05, .1, 3.3, .1, WHITE)
    # Ball nets rise to peaks at the corners. White posts lean outward.
    long = [(0, 6.4), (.2, 4.9), (.4, 3.5), (.6, 3.5), (.8, 4.9), (1, 6.4)]
    short = [(0, 6.4), (.5, 5.2), (1, 6.4)]
    for i, form in enumerate((long, short, long, short)):
        a, c = ring[i], ring[(i+1)%4]
        d = hypot(c[0]-a[0], c[1]-a[1])
        nx, ny = (c[1]-a[1])/d, -(c[0]-a[0])/d
        feet = [(*mix(a, c, t), G+.05) for t, _ in form]
        tops = []
        for (t, h), foot in zip(form, feet):
            corner = t in (0, 1)
            lean = .13*h
            px, py = foot[0]+nx*lean, foot[1]+ny*lean
            if corner:   # corner posts lean along both faces
                sx = 1 if foot[0] > -5 else -1
                sy = 1 if foot[1] > 3 else -1
                px, py = foot[0]+sx*lean, foot[1]+sy*lean
            tops.append((px, py, G+h))
        for j in range(len(form)-1):
            m.quad(feet[j], feet[j+1], tops[j+1], tops[j], NET)
            span = hypot(feet[j+1][0]-feet[j][0], feet[j+1][1]-feet[j][1])
            for k in range(1, 9 if m.detail else 4):
                t = k/(9 if m.detail else 4)
                m.wire(mix(feet[j], tops[j], t), mix(feet[j+1], tops[j+1], t), CORD, "3f9ecb")
            n = round(span/(.9 if m.detail else 2.2))
            for k in range(1, n):
                m.wire(mix(feet[j], feet[j+1], k/n), mix(tops[j], tops[j+1], k/n), CORD, "3f9ecb")
            m.beam(tops[j], tops[j+1], .06, COURT_EDGE, 3)
        for j in range(len(form)-1):
            m.beam(feet[j], tops[j], .13, WHITE, 5 if m.detail else 3)


def gardens(m):
    # River side: cross deck, scrub garden, diagonal path and sun deck.
    timber(m, [(-97, S), (-90, S), (-85, 14), (-97, 14)], turn=pi/2)
    sheet(m, [(-90, S), (END, S), (END, -7.5), (-88.8, -7.5)], CONCRETE)
    timber(m, [(-97, 14), (21, 14), (21, 20.4), (-97, 20.4)], step=3.2)
    curb(m, [(-92, 20.4), (21, 20.4), (21, N), (-92, N)], .4, JOIST, SCRUB)
    timber(m, [(-97, 20.4), (-92, 20.4), (-92, N), (-97, N)])
    sheet(m, [(-85.6, 10.5), (-73, 10.5), (-66, 14), (-85, 14)], CONCRETE)
    sheet(m, [(-73, 10.5), (-40, -7.5), (-31, -7.5), (-66, 14)], CONCRETE)
    curb(m, [(-88.8, -7.5), (-40, -7.5), (-73, 10.5), (-85.6, 10.5)], .22, "b8b2a6", SCRUB)
    sheet(m, [(-87.9, .6), (-55.5, .6), (-58.6, 2.3), (-87.6, 2.3)], GRAVEL, .3)
    timber(m, [(-31, -7.5), (-31, 14), (-66, 14)], turn=2.59)
    swing_shed(m, -77.5, 6.2)
    swing_shed(m, -61.5, -2.6)
    # Low timber wall and tiers of seats along the windy north edge.
    for x, w in ((-79, 16), (-57, 16), (-35, 16), (-13, 16), (8, 14)):
        block(m, x, 20.1, w*.55, 0, G, .8, .5)
        if m.detail:
            m.box(x, 22.85, G+.35, w, .16, 1.05, "968371", top=BOARDS[0], bottom=False)

    # City side: lawn, planted strip, raised boardwalk and small wood.
    sheet(m, [(21, -7.5), (END, -7.5), (END, 13.4), (21, -1)], LAWN, 0)
    curb(m, [(21, -1), (END, 13.4), (END, 15.4), (21, 1.4)], .25, "b8b2a6", SCRUB)
    curb(m, [(21, 5.4), (END, 19.4), (END, N), (21, N)], .22, "b8b2a6", WOODLAND)

    def rise(x):
        return .12+.75*max(0, 1-abs(x-56)/50)
    a = [(21, 1.4), (END, 15.4), (END, 19.4), (21, 5.4)]
    n = 22 if m.detail else 5
    for i in range(n):
        p, q = i/n, (i+1)/n
        s, t = mix(a[0], a[1], p), mix(a[0], a[1], q)
        u, v = mix(a[3], a[2], q), mix(a[3], a[2], p)
        quad = [(*w, level(w[0])+rise(w[0])) for w in (s, t, u, v)]
        m.quad(*quad, BOARDS[i%2 if m.detail else 0])
        for c, d in ((quad[0], quad[1]), (quad[2], quad[3])):
            m.quad((c[0], c[1], level(c[0])), (d[0], d[1], level(d[0])), d, c, JOIST)
    for y0, y1 in ((1.55, 15.55), (5.25, 19.25)):
        pts = [mix((21, y0), (END-1, y1), i/6) for i in range(7)]
        railing(m, [(*p, level(p[0])+rise(p[0])) for p in pts], 1.05, 3)
    # Diagonal link from the promenade and the winding woodland path.
    timber(m, [(21, 18.4), (34, 7.5), (38.2, 8.1), (21, 22.6)], .5, turn=-.7)
    for a, b in zip(WALK, WALK[1:]):
        sheet(m, [(a[0], a[1]-.9), (b[0], b[1]-.9), (b[0], b[1]+.9), (a[0], a[1]+.9)], GRAVEL, .34)
    # Timber seats step along the edge of the lawn.
    for i in range(6):
        block(m, 29+14.5*i, -7.3, 6.5, 0, None, .9, .45)


# Centre of the winding woodland path.
WALK = [(33, 19), (42, 12.2), (48, 12.6), (55, 17.6), (64, 18), (71, 15.2), (78, 15.8), (88, 19.4), (99, 20.4), (END, 21.2)]

TREES = [(-55, 11.2, 5.4, "maple"), (-46, 6.2, 5, "maple"), (-46.5, 12, 5.6, "maple"), (-37.5, .9, 5.2, "maple"),
         (-36, 11.6, 5.4, "maple"), (-61, 12.6, 4.8, "maple"),
         (-84, 8.2, 3.6, "cedar"), (-82, -4.6, 3.4, "cedar"), (-71, -5.2, 4, "cedar"), (-67.5, 5.2, 3.6, "cedar"),
         (-54.5, -5.6, 3.8, "cedar"), (-49.5, -4.4, 3.2, "cedar"),
         (-70, 21.8, 4, "birch"), (-46, 21.8, 4.4, "birch"), (-24, 21.8, 4.2, "birch"), (-2, 21.8, 4.4, "birch"),
         (15, 21.8, 4.2, "birch")]
WOOD = [(25, 10), (27.5, 14.8), (30, 7.9), (40, 18.5), (44.5, 21), (46, 9.9), (51, 20.4), (52.5, 11.4), (58, 13.2),
        (60, 21.2), (67, 20.8), (69, 12.9), (75, 20.6), (81, 21.6), (84, 15.7), (91, 16.8), (94, 22)]
GREEN = [(41, -4.2), (52, -3.4), (60, 1.2), (69, -2.6), (77, 3.4), (85, -1.6), (93, 6), (100, 1), (105, 9)]


def planting(m):
    for x, y, h, kind in TREES:
        m.tree(x, y, G+.1, h, kind)
    for i, (x, y) in enumerate(WOOD):
        m.tree(x, y, level(x)+.2, 5.4+.55*(i*3%5), ("oak", "birch", "sweetgum")[i%3])
    for i, (x, y) in enumerate(GREEN):
        m.tree(x, y, level(x), 5+.4*(i%4), ("oak", "elm")[i%2])
    if not m.detail:
        return
    tones = ("7f9a4d", "a3a65a", "6f9150", "b7a864", "8d7f5a")
    for i in range(44):                        # north edge grasses
        x = -90+2.5*i
        shrub(m, x, 21.5+.45*(i%2), G+.36, .5+.12*(i%3), leaf(tones[i%5]), 5)
    for i in range(70):                        # scrub garden
        u, v = (i*.618034)%1, (i+.5)/70
        y = -6.7+16.4*v
        x0, x1 = -87.5+.178*(y+7.5), -41.5-1.833*(y+7.5)
        x = x0+(x1-x0)*u
        if .1 < y < 2.8 or any(abs(x-a) < 3 and abs(y-b) < 4.1 for a, b in ((-77.5, 6.2), (-61.5, -2.6))):
            continue
        shrub(m, x, y, G+.2, .55+.14*(i%4), leaf(tones[i*3%5]), 5)
    for i in range(46):                        # strip beside the boardwalk
        x = 22.5+1.92*i
        shrub(m, x, .2+(x-21)*.1575, level(x)+.2, .5+.12*(i%3), leaf(tones[(i*2)%5]), 5)
    for i in range(46):                        # woodland floor
        x = 23+87*((i+.5)/46)
        low = 5.4+(x-21)*.155
        y = low+.9+(N-low-1.8)*((i*.618034)%1)
        near = min(abs(y-(a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])))
                   for a, b in zip(WALK, WALK[1:]) if a[0] <= x <= b[0]) if x >= 33 else 9
        if near > 1.6 and not (x < 38 and abs(y-(20.4-(x-21)*.84)) < 3.2):
            shrub(m, x, y, level(x)+.2, .6+.15*(i%3), leaf(tones[i%3]), 5)
    for i in range(40):                        # marsh grass and bank
        x, y = -114.5+10*((i*.618034)%1), -5+(i+.5)/40*8
        m.column(x, y, .46, .42, .85, leaf(("a9bd62", "85a04b")[i%2]), 5, .06, cap=False)
    for i in range(12):
        shrub(m, -102.6+4*((i*.618034)%1), -4.5+1.2*i, 1.4, .5, leaf(tones[i%4]), 5)



def build(m):
    structure(m)
    tide_deck(m)
    gardens(m)
    court(m)
    planting(m)
    railing(m, [(-97, S+.25, G), (BREAK, S+.25, G), (END, S+.25, MEET)])
    railing(m, [(END, N-.2, MEET), (BREAK, N-.2, G), (-96.4, N-.2, G)])
    for x in (-86, -62, -38, -14, 10, 34, 58, 82, 104):
        lamp(m, x, -8.1)
    for x in (-88, -50, -29, 19):
        lamp(m, x, 14.6)
    for x in (45, 73, 98):
        lamp(m, x, 5.9+(x-21)*.155)
    # Rows of timber loungers face the sunset.
    for row, (x, y, n) in enumerate(((-52, 9, 6), (-41, 4.4, 6), (-39, 10, 6))):
        for i in range(n):
            lounger(m, x+1.25*i, y-.62*i, 2.05)
