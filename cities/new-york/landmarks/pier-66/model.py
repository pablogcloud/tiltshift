"""Pier 66, Hudson River Park. A narrow timber pier with a square outer end,
and the boathouse at its shore end under a twisted metal roof.

Local x runs along the pier toward the shore and y toward West 27th Street.
Zero is the inner corner where the walkway meets the boathouse platform.
Heights start at the river. The map's shore is almost level with the water, so
the deck sits lower than the surveyed one and eases down over its last metres.
"""
from math import ceil, hypot, pi
from art import glass, lit, metal, warm

G = 1.15                    # fixed deck
FLOAT = .5                  # floating docks
SHORE = .5
END = 31.2                  # start of the slope down to the esplanade

BOARDS = ("a7998c", "9f9185")
FASCIA = "7d7268"
FENDER = "8c8a76"
PILE = "655e55"
CONCRETE = "c9c3b7"
ZINC = metal("8b979d")
BAND = metal("9aa5aa")
TRIM = metal("6c787e")
ROOF = "aebbc0"
SEAM = "94a3a9"
PANEL = ("f8f0cc", "eee6c2")
LOUVER = metal("aab3b5")
SLOT = "7d898e"
WOOD = ("a8774f", "966743")
POST = metal("6f675b")
RAIL = metal("8f8779")
DARK = metal("3b4648")
FLOATS = "e4d7ab"
ALUM = metal("bcc3c3")

# Boathouse corners and roof height above the deck at each: SW, SE, NE, NW.
HOUSE = [(3.93, -.32), (30.44, .18), (30.11, 16.77), (3.6, 16.28)]
TOPS = (7.1, 4.5, 7.3, 4.2)
BASE = 2.75                 # louvres and doors
SILL = 3.2                  # foot of the pale panels
FACE = .55                  # metal edge of the roof

PLACE = dict(name="Pier 66 Boathouse", at=[-74.008786, 40.752359], angle=-28.98, group="park",
             order=60, anchor=[17, 8, 9], view=[-37, 5, 2, 18.3, 57, 72], detail=95,
             area=[(-113.5, -4.8), (37, -4.8), (32.1, 17), (0, 17.1), (-19.6, 16.7), (-19.6, 3.6),
                   (-51.9, 1.4), (-51.9, 7.7), (-71.4, 7.7), (-105, 0), (-105.1, 17.5), (-119, 17.6),
                   (-119, 7.4), (-113.5, 7.4)],
             replace=[[(3.2, -.8), (30.9, -.3), (30.6, 17.2), (3.1, 16.8)]],
             pierCut=[[(-114.2, -5.6), (38.4, -5.6), (36.6, 3), (-114.2, 3)],
                      [(-119.8, 2.9), (-104.4, 2.9), (-104.4, 18.3), (-119.8, 18.3)],
                      [(-72.2, 2.9), (-51.2, 2.9), (-51.2, 8.4), (-72.2, 8.4)],
                      [(-20.3, 2.9), (37, 2.9), (33, 18), (-20.3, 18)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def deck(m, x0, x1, y0, y1, step=1.02):
    """Boards laid across the pier, over one plain edge."""
    n = max(1, round((x1-x0)/step)) if m.detail else 1
    for i in range(n):
        a, b = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n
        m.quad((a, y0, G), (b, y0, G), (b, y1, G), (a, y1, G), BOARDS[i % 2])
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, G-.42, ring, G, FASCIA)
    m.cap(ring[::-1], G-.42, FASCIA)


def bents(m, xs, y0, y1):
    for x in xs:
        m.box(x, (y0+y1)/2, G-.72, .45, y1-y0-.2, .32, PILE, top=False)
        n = max(2, round((y1-y0)/2.4)) if m.detail else 2
        for i in range(n):
            m.column(x, y0+.45+(y1-y0-.9)*i/(n-1), -1, .2, G+.4, PILE, 6 if m.detail else 3, cap=False)


def fender(m, a, b):
    """Timber wale held off the deck edge by blocks, with piles below."""
    length = hypot(b[0]-a[0], b[1]-a[1])
    ux, uy = (b[0]-a[0])/length, (b[1]-a[1])/length
    nx, ny = uy, -ux        # away from the deck
    flat = abs(ux) > abs(uy)
    def bar(s, out, z, w, d, h, tint):
        m.box(a[0]+ux*s+nx*out, a[1]+uy*s+ny*out, z, w if flat else d, d if flat else w, h, tint)
    bar(length/2, .62, G-.36, length, .28, .4, FENDER)
    if m.detail:
        n = round(length/2)
        for i in range(n+1):
            s = .15+(length-.3)*i/n
            bar(s, .24, G-.32, .62, .5, .3, FENDER)
            bar(s, .74, -.8, .26, .24, G+.72, FENDER)
    else:
        n = max(1, round(length/8))
        for i in range(n+1):
            bar(.2+(length-.4)*i/n, .72, -.8, .3, .26, G+.72, FENDER)


def railing(m, path, z=G, step=2.4):
    for a, b in zip(path, path[1:]):
        length = hypot(b[0]-a[0], b[1]-a[1])
        za, zb = (a[2] if len(a) > 2 else z), (b[2] if len(b) > 2 else z)
        p, q = (*a[:2], za), (*b[:2], zb)
        top = [(*e[:2], e[2]+1.08) for e in (p, q)]
        m.beam(*top, .05 if m.detail else .075, RAIL, 4 if m.detail else 3)
        if m.detail:
            for h in (.22, .43, .64, .85):
                m.wire((*p[:2], p[2]+h), (*q[:2], q[2]+h), .018, RAIL)
        n = max(1, ceil(length/(step if m.detail else 12)))
        for i in range(n+1):
            x, y, h = mix(p, q, i/n)
            m.box(x, y, h, .09, .09, 1.08, POST, top=False, bottom=False)


def lamp(m, x, y=-3.75, h=6.3):
    """Dark pole with a short arm and a hanging metal shade."""
    m.column(x, y, G, .09, h, DARK, 6 if m.detail else 3, .065)
    m.beam((x, y, G+h-.9), (x, y+1.15, G+h-.9), .045, DARK, 4 if m.detail else 3)
    if m.detail:
        m.beam((x, y, G+h-.2), (x, y+1.1, G+h-.88), .025, DARK, 3)
        m.column(x, y+1.1, G+h-1.35, .34, .28, DARK, 9, .09)
        m.column(x, y+1.1, G+h-1.45, .16, .12, lit("ffe7bd"), 7)
    else:
        m.column(x, y+1.1, G+h-1.4, .33, .35, lit("ffe0ad"), 4, .1, cap=DARK)
    m.light(x, y+1.1, G+h-1.5, 9, "ffc583", True)


def bench(m, x, y, along=True, w=1.9):
    a = 0 if along else pi/2
    if not m.detail:
        m.box(x, y, G, w, .5, .46, WOOD[1], a, bottom=False)
        return
    for s in (-.7, .7):
        m.box(x+(s if along else 0), y+(0 if along else s), G, .1, .5, .38, DARK, a, top=False, bottom=False)
    for s in (-.19, 0, .19):
        m.box(x+(0 if along else s), y+(s if along else 0), G+.38, w, .155, .08, "a58a70", a)


def pier(m):
    deck(m, -113.45, END, -4.15, 0)
    deck(m, -113.45, -105.1, 0, 7.45)
    deck(m, -119, -105.1, 7.45, 17.5)
    # Concrete platform under and around the boathouse.
    ring = [(0, 0), (END, 0), (END, 17), (0, 17.1)]
    m.prism(ring, G-.5, G, FASCIA, CONCRETE)
    # Both surfaces ease down to the slanted line of the bulkhead.
    a, b, c = (36.6, -4.15), (35.6, 0), (32, 16.98)
    m.quad((END, -4.15, G), (*a, SHORE), (*b, SHORE), (END, 0, G), BOARDS[1])
    m.quad((END, 0, G), (*b, SHORE), (*c, SHORE), (END, 17, G), CONCRETE)
    # A thin lip carries them over the edge of the map's esplanade.
    for p, q, tint in ((a, b, BOARDS[1]), (b, c, CONCRETE)):
        m.quad((*p, SHORE), (p[0]+2.3, p[1], .3), (q[0]+2.3, q[1], .3), (*q, SHORE), tint)
    m.quad((END, -4.15, -.6), (*a, -.6), (*a, SHORE), (END, -4.15, G), FASCIA)
    m.quad((*c, -.6), (END, 17, -.6), (END, 17, G), (*c, SHORE), FASCIA)
    step = 6 if m.detail else 12
    bents(m, [-110+step*i for i in range(int(140/step)+1)], -4.15, 0)
    bents(m, (-112.4, -106.2), 0, 7.4)
    bents(m, (-118, -112, -106.2), 7.5, 17.4)
    bents(m, [2+step*i for i in range(int(28/step)+1)], .2, 16.9)
    fender(m, (-113.4, -4.15), (36.3, -4.15))
    fender(m, (-1, 0), (-50.5, 0))
    fender(m, (-105.1, 7.8), (-105.1, 17.4))
    fender(m, (-105.2, 17.5), (-119, 17.5))
    fender(m, (-119, 17.3), (-119, 7.6))
    # Rails break at the catwalk, the ramp and the platform.
    railing(m, [(31.2, -4), (-113.3, -4), (-113.3, 7.6), (-118.85, 7.6), (-118.85, 17.35),
                (-105.25, 17.35), (-105.25, -.15), (-69.7, -.15)])
    railing(m, [(-67.7, -.15), (.15, -.15), (.15, 8.2)])
    railing(m, [(.15, 12.4), (.15, 16.95), (3.4, 16.95)])
    railing(m, [(31.2, -4), (36.3, -4, SHORE)])
    for i in range(12):
        lamp(m, 25-12*i)
    for x in (-77, -53, -29):
        for i in (-1, 0, 1):
            bench(m, x+3*i, -2.4)
    for y in (3.9, 6.8):
        bench(m, -107.4, y, False)


def canopy(m):
    """Steel shade frame over the outer end, twisted like the boathouse roof."""
    x0, x1, y0, y1 = -114, -106.2, 8.3, 15.7
    def top(x, y):
        return G+3.8+1.45*(y-y0)/(y1-y0)*(x1-x)/(x1-x0)
    n = 4
    for i in range(n+1):
        x = x0+(x1-x0)*i/n
        m.beam((x, y0, top(x, y0)), (x, y1, top(x, y1)), .07, ALUM, 4 if m.detail else 3)
    for i in range(4 if m.detail else 2):
        y = y0+(y1-y0)*i/(3 if m.detail else 1)
        m.beam((x0, y, top(x0, y)), (x1, y, top(x1, y)), .07, ALUM, 4 if m.detail else 3)
    # Alternate bays carry a fine mesh, drawn as shallow slats.
    for i in (0, 1, 3):
        a, b = x0+(x1-x0)*i/n+.1, x0+(x1-x0)*(i+1)/n-.1
        rows = 11 if m.detail else 3
        for j in range(rows):
            p, q = y0+(y1-y0)*(j+.12)/rows, y0+(y1-y0)*(j+.7)/rows
            f = [(a, p, top(a, p)), (b, p, top(b, p)), (b, q, top(b, q)), (a, q, top(a, q))]
            m.quad(*f, "7f8a8d")
            m.quad(*f[::-1], "6d787b")
    for x in (-113, -110.1, -107.2):
        for y in (9.5, 14.5):
            m.beam((x, y, G), (x, y, top(x, y)), .09, POST, 6 if m.detail else 3)
            if m.detail:
                for s in (-1, 1):
                    m.beam((x, y, G+2.5), (x+s*1.1, y, top(x, y)), .045, POST, 3)


def roof_at(s, t):
    """Point on the roof, s along the pier and t across it. Straight in both."""
    a, b, c, d = HOUSE
    x, y = mix(mix(a, b, s), mix(d, c, s), t)
    south, north = TOPS[0]+(TOPS[1]-TOPS[0])*s, TOPS[3]+(TOPS[2]-TOPS[3])*s
    return x, y, G+south+(north-south)*t


def side(m, a, b, ha, hb, bays, doors=()):
    """One elevation: louvred base, metal band, pale wedge of ribbed panels."""
    w = m.wall(a, b)
    def quad(s0, s1, low, high, tint, out=.0):
        """Bounds measured from the deck. A tuple gives a sloping edge."""
        def z(edge, s):
            return G+(edge[0]+(edge[1]-edge[0])*s/w.length if isinstance(edge, tuple) else edge)
        m.quad(w.pt(s0, z(low, s0), out), w.pt(s1, z(low, s1), out),
               w.pt(s1, z(high, s1), out), w.pt(s0, z(high, s0), out), tint)
    L = w.length
    eave = (ha-FACE, hb-FACE)
    quad(0, L, 0, BASE, ZINC)
    n = round(L/1.02) if m.detail else round(L/4.08)
    for i in range(n):
        s0, s1 = L*i/n, L*(i+1)/n
        bay = int(4*(i+.5)/n*L/16.6)
        tint = PANEL[i % 2] if m.detail else PANEL[0]
        if (bay*5+round(ha*10)) % 7 == 1:
            tint = warm(tint)
        quad(s0, s1, SILL, eave, tint)
    # Projecting band over the base, and the deep roof edge.
    w.box(L/2, G+BASE, L+.1, .3, SILL-BASE, BAND, .1)
    pitch = L/bays
    for i in range(bays):
        s = pitch*(i+.5)
        if i in doors:
            for k in (-1, 1):
                if m.detail:
                    for j in range(6):
                        w.panel(s+k*pitch*.235, G+.08+j*.41, pitch*.44, .4, WOOD[(j+i) % 2], .16)
                else:
                    w.panel(s+k*pitch*.235, G+.08, pitch*.44, 2.45, WOOD[0], .16)
            w.box(s, G+2.52, pitch*1.02, .4, .2, TRIM, .3)
        elif i % 3 == 1:
            w.panel(s, G+.12, pitch*.8, 2.4, glass("41535b"), .04)
            if m.detail:
                w.box(s, G+.1, .1, .1, 2.45, TRIM, .06)
                w.box(s, G+1.75, pitch*.8, .1, .1, TRIM, .06)
        else:
            w.panel(s, G+.35, pitch*.8, 2.15, SLOT if m.detail else LOUVER, .04)
            if m.detail:
                for j in range(5):
                    z = G+.4+j*.42
                    m.quad(w.pt(s-pitch*.4, z, .13), w.pt(s+pitch*.4, z, .13),
                           w.pt(s+pitch*.4, z+.33, .06), w.pt(s-pitch*.4, z+.33, .06), LOUVER)
    for i in range(bays+1) if m.detail else ():
        w.box(min(L-.1, max(.1, i*pitch)), G, .18, .16, BASE, TRIM, .05, False)
    if m.detail:
        for i in range(0, n+1, 2):
            s = min(L-.05, max(.05, L*i/n))
            high = G+eave[0]+(eave[1]-eave[0])*s/L
            m.beam(w.pt(s, G+SILL, .03), w.pt(s, high, .03), .045, PANEL[1], 3)


def boathouse(m):
    a, b, c, d = HOUSE
    sw, se, ne, nw = TOPS
    side(m, a, b, sw, se, 9, (0, 1))
    side(m, b, c, se, ne, 6)
    side(m, c, d, ne, nw, 9)
    side(m, d, a, nw, sw, 5, (1, 2, 3))
    # Straight seams run across the building, so the twist needs no curved parts.
    n = 14 if m.detail else 7
    over = .014
    def edge(s, t, drop=0.):
        x, y, z = roof_at(s, t)
        return x, y, z-drop
    span = 1+2*over
    cuts = [-over+span*i/n for i in range(n+1)]
    lo, hi = -over*1.6, 1+over*1.6
    for s0, s1 in zip(cuts, cuts[1:]):
        p, q, r, t = edge(s0, lo), edge(s1, lo), edge(s1, hi), edge(s0, hi)
        o = edge((s0+s1)/2, .5)
        for u, v in ((p, q), (q, r), (r, t), (t, p)):
            m.tri(u, v, o, ROOF)
        for near, far in ((p, q), (r, t)):
            m.quad((*near[:2], near[2]-FACE), (*far[:2], far[2]-FACE), far, near, TRIM)
        # Soffit seen from the walkway.
        m.quad(*[(e[0], e[1], e[2]-FACE) for e in (t, r, q, p)], TRIM)
        if m.detail:
            a0, b0 = edge(s0, lo, -.02), edge(s0, hi, -.02)
            m.beam(a0, b0, .045, SEAM, 3)
    if m.detail:
        # A second seam halfway across each strip, just proud of the metal.
        for s0, s1 in zip(cuts, cuts[1:]):
            for k in (.5,):
                s = s0+(s1-s0)*k
                m.beam(edge(s, lo, -.03), edge(s, hi, -.03), .035, SEAM, 3)
    for s, flip in ((cuts[0], True), (cuts[-1], False)):
        p, q = edge(s, lo), edge(s, hi)
        if flip:
            p, q = q, p
        m.quad((*p[:2], p[2]-FACE), (*q[:2], q[2]-FACE), q, p, TRIM)
    # One square vent and a pair of small stacks toward the south edge.
    x, y, z = roof_at(.24, .15)
    m.box(x, y, z-.15, .95, .8, .75, ALUM, bottom=False)
    for s in (.63, .66):
        x, y, z = roof_at(s, .14)
        m.column(x, y, z-.1, .2, .75, ALUM, 7 if m.detail else 4)
    if m.detail:
        # Shaded work lights over the walkway.
        for s in (6.5, 14.5, 22.5):
            m.box(3.93+s, -.62, G+2.45, .3, .3, .16, DARK)
            m.box(3.93+s, -.62, G+2.4, .2, .2, .05, lit("ffe3b3"))
    for s in (6.5, 14.5, 22.5):
        m.light(3.93+s, -.8, G+2.3, 5, "ffcf95")


def slab(m, ring, top, tint, side_tint, depth=.55):
    m.prism(ring, top-depth, top, side_tint, tint)


def ramp(m, a, b, width):
    """Aluminium gangway between two points at walking height."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    length = hypot(dx, dy)
    nx, ny = -dy/length*width/2, dx/length*width/2
    p, q = (a[0]-nx, a[1]-ny, a[2]), (b[0]-nx, b[1]-ny, b[2])
    r, t = (b[0]+nx, b[1]+ny, b[2]), (a[0]+nx, a[1]+ny, a[2])
    m.quad(p, q, r, t, "aaa79d")
    low = [(x, y, z-.2) for x, y, z in (p, q, r, t)]
    m.quad(*low[::-1], TRIM)
    m.quad(low[0], low[1], q, p, ALUM)
    m.quad(low[2], low[3], t, r, ALUM)
    for u, v in ((p, q), (t, r)):
        m.beam((*u[:2], u[2]+1.05), (*v[:2], v[2]+1.05), .05, ALUM, 4 if m.detail else 3)
        n = max(2, round(length/1.5)) if m.detail else 1
        for i in range(n+1):
            x, y, z = mix(u, v, i/n)
            m.box(x, y, z, .07, .07, 1.05, ALUM, top=False, bottom=False)
        for i in range(n if m.detail else 0):
            e, f = mix(u, v, i/n), mix(u, v, (i+1)/n)
            if i % 2:
                e, f = f, e
            m.beam((*e[:2], e[2]+.05), (*f[:2], f[2]+1), .028, ALUM, 3)


def docks(m):
    # Low timber float west of the boathouse, reached by a broad gangway.
    x0, x1, y0, y1 = -19.5, -6.75, 3.7, 16.6
    slab(m, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], FLOAT, "b8ada0", PILE)
    if m.detail:
        for i in range(6):
            x = x0+.9+i*2.13
            m.box(x, (y0+y1)/2, FLOAT, 1.05, y1-y0-.1, .03, "ada194", bottom=False)
    ramp(m, (.1, 10.3, G), (-9.2, 10.3, FLOAT+.1), 3.7)
    for x, y in ((-19.9, 6), (-19.9, 14.6), (-8, 17), (-8, 3.3)):
        m.column(x, y, -1, .22, 3.6, PILE, 7 if m.detail else 4)
    # Catwalk beside the pier, then the hinged ramp to the kayak dock.
    x0, x1 = -87.8, -67.7
    low = G-.27
    ramp(m, (-69.6, 2.1, G), (x0, 2.1, low), 1.5)
    m.box((x1-69.6)/2, 1.43, G-.25, 1.9, 2.86, .24, ALUM, top="aaa79d")
    for x, z in ((-87.3, low), (-77.9, (G+low)/2)):
        m.box(x, .72, z-.45, .5, 1.5, .24, PILE)
    railing(m, [(x1, 2.8), (-69.6, 2.8)], step=2)
    railing(m, [(x0, 2.8, low), (x0, 1.4, low)], step=2)
    for x in (-87.2, -78, -68.4):
        m.column(x, 2.5, -1, .2, G+.75, PILE, 6 if m.detail else 3)
    ramp(m, (-67.7, 2.1, G), (-57.4, 2.1, FLOAT+.08), 1.4)
    ring = [(-71.36, 4.47), (-58.07, 4.14), (-58.07, 1.38), (-51.94, 1.37), (-51.94, 7.64), (-71.36, 7.68)]
    slab(m, ring, FLOAT, FLOATS, "cdbf93")
    if m.detail:
        # Joints between the plastic cubes.
        for i in range(1, 12):
            x = -71.36+i*1.62
            m.box(x, 6.05 if x < -58.1 else 4.5, FLOAT, .07, 3.1 if x < -58.1 else 6.1, .02, "c5b78b", bottom=False)
        m.box(-61.6, 6.1, FLOAT, 19.2, .07, .02, "c5b78b", bottom=False)
    for x in (-70.2, -60.4):
        m.column(x, 4, -1, .16, 3.2, DARK, 6 if m.detail else 3)


def build(m):
    pier(m)
    canopy(m)
    boathouse(m)
    docks(m)
