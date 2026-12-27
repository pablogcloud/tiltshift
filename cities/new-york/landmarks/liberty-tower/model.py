"""Liberty Tower. White Gothic terra cotta under a steep copper roof with stone dormers."""
from math import cos, hypot, pi, sin
from art import (ashlar, brick, glass, metal, room_window, standing_seam, warm, along)

PLACE = dict(name="Liberty Tower", at=[-74.0093859, 40.708852], angle=0,
             group="tower", detail=90, replace=[[0, 0, 5, 5]],
             anchor=[0, 0, 118], view=[0, 0, 84, 18.55, 43, -33])

# Survey outline: west, south, east and north corners.
SITE = [(-16.3, -5.24), (-.66, -15.68), (16.33, 4.83), (.61, 15.86)]
STONE = ashlar("e9e3d6")
PALE = "f0ebdf"
SHADE = "cbc3b3"
REVEAL = "8f897e"
SASH = metal("33383b")
PANE = "3f505c"
COPPER = standing_seam("7b8b86")
DARK = metal("59645f")
TAN = brick("b3a48c")
WHITE = "dfdbd0"
BRONZE = metal("a38d62")

DEEP = .45            # window plane behind the street face
BASE, SHAFT, CROWN, CORNICE, EAVE, SLOPE = 10.6, 21.4, 76.1, 92.2, 95.5, 98.3
RIDGE, TOP = 116.75, 117.78
FLOOR = (CORNICE-SHAFT)/22


def inset(ring, gaps):
    """Move each wall inward by its own distance."""
    lines = []
    for (a, b), g in zip(zip(ring, ring[1:]+ring[:1]), gaps):
        n = hypot(b[0]-a[0], b[1]-a[1])
        u = (b[0]-a[0])/n, (b[1]-a[1])/n
        lines.append(((a[0]-u[1]*g, a[1]+u[0]*g), u))
    out = []
    for (p, u), (q, v) in zip(lines[-1:]+lines[:-1], lines):
        t = ((q[0]-p[0])*v[1]-(q[1]-p[1])*v[0])/(u[0]*v[1]-u[1]*v[0])
        out.append((p[0]+u[0]*t, p[1]+u[1]*t))
    return out


def slab(w, s0, s1, z0, z1, back, front, paint, top=True, bottom=True, ends=True):
    """A projecting block with no hidden back."""
    m, p = w.model, w.pt
    m.quad(p(s0, z0, front), p(s1, z0, front), p(s1, z1, front), p(s0, z1, front), paint)
    if ends:
        m.quad(p(s1, z0, front), p(s1, z0, back), p(s1, z1, back), p(s1, z1, front), paint)
        m.quad(p(s0, z0, back), p(s0, z0, front), p(s0, z1, front), p(s0, z1, back), paint)
    if top:
        m.quad(p(s0, z1, front), p(s1, z1, front), p(s1, z1, back), p(s0, z1, back), paint)
    if bottom:
        m.quad(p(s0, z0, back), p(s1, z0, back), p(s1, z0, front), p(s0, z0, front), paint)


def extrude(w, points, back, front, paint, roof=None, skip=()):
    """Convex elevation (along, height), counterclockwise as seen from outside."""
    m, p = w.model, w.pt
    face = [p(s, z, front) for s, z in points]
    for i in range(1, len(face)-1):
        m.tri(face[0], face[i], face[i+1], paint)
    for i, (a, b) in enumerate(zip(points, points[1:]+points[:1])):
        if i not in skip:
            tilted = abs(a[0]-b[0]) > .01
            m.quad(p(*a, front), p(*a, back), p(*b, back), p(*b, front),
                   roof if roof and tilted else paint)


def layout(w, corner, pier, widths):
    """Return the bay limits between solid piers."""
    k = (w.length-2*corner-pier*(len(widths)-1))/sum(widths)
    s, bays = corner, []
    for width in widths:
        bays.append((s, s+width*k))
        s += width*k+pier
    return bays


def lights(m, w, s0, s1, z, h, n, out=-DEEP+.05, gap=.36):
    """Double-hung rooms. Distant bays already carry one dark strip."""
    width = (s1-s0-gap*(n-1))/n
    for i in range(n):
        s = s0+width/2+i*(width+gap)
        paint = room_window(PANE, *w.pt(s, z))
        if m.detail:
            w.panel(s, z, width-.12, h, paint, out)
            w.panel(s, z+h*.49, width-.12, .1, SASH, out+.04)
        elif paint.kind == 67:
            w.panel(s, z, width-.12, h, paint, out)


def finial(m, x, y, z, h, r):
    """An abstract leaf knop without figurative carving."""
    n = 6 if m.detail else 4
    m.column(x, y, z, r*.45, h*.35, PALE, n, cap=False)
    m.column(x, y, z+h*.35, r*.5, h*.3, PALE, n, upper=r, cap=False)
    m.column(x, y, z+h*.65, r, h*.35, PALE, n, upper=r*.25)


def pinnacle(m, x, y, z, h, r, angle):
    m.box(x, y, z, 2*r, 2*r, h*.52, STONE, angle, bottom=False)
    m.box(x, y, z+h*.52, 2.3*r, 2.3*r, h*.05, PALE, angle)
    m.column(x, y, z+h*.57, r*1.3, h*.28, STONE, 4, upper=r*.25, phase=angle+pi/4, cap=False)
    finial(m, x, y, z+h*.8, h*.2, r*.55)
    if m.detail:
        for sx, sy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            u, v = sx*r*1.02, sy*r*1.02
            m.column(x+u*cos(angle)-v*sin(angle), y+u*sin(angle)+v*cos(angle),
                     z+h*.53, r*.24, h*.2, PALE, 4, upper=.03, phase=angle, cap=False)


def street_front(m, w, bays, counts, dormers, entrance=None):
    L = w.length
    edges = [(0, bays[0][0])]+[(a[1], b[0]) for a, b in zip(bays, bays[1:])]+[(bays[-1][1], L)]
    # Continuous piers, from the raised base to the crown.
    for i, (a, b) in enumerate(edges):
        slab(w, a, b, -1.2, EAVE, -DEEP, 0, STONE, top=False, bottom=False)
        mid = (a+b)/2
        if m.detail:
            for z in (CROWN+.9, CORNICE-2.1):
                slab(w, a-.08, b+.08, z, z+.32, 0, .22, PALE)
            for k in (-.3, 0, .3):     # rounded upper pilasters, abstracted to ribs
                c = mid+k*(b-a)
                slab(w, c-.11, c+.11, CROWN+1.2, CORNICE-2.1, 0, .16, PALE, False, False)
            # Plain blocks stand in for the figures below the cornices.
            slab(w, mid-.42, mid+.42, CROWN-1.25, CROWN-.1, 0, .55, SHADE)
            slab(w, mid-.4, mid+.4, CORNICE-1.5, CORNICE-.1, 0, .5, SHADE)
    for i, ((a, b), n) in enumerate(zip(bays, counts)):
        gap = .36
        entry = i == entrance
        high = SLOPE+3 if i in dormers else EAVE
        # A single dark plane sits behind each bay.
        w.panel((a+b)/2, 18.1 if entry else 1, b-a, high-(18.1 if entry else 1), glass(PANE), -DEEP+.02)
        width = (b-a-gap*(n-1))/n
        for j in range(1, n):
            c = a+j*(width+gap)-gap/2
            thick = gap/2 if not (n == 4 and j != 2) else .09
            slab(w, c-thick, c+thick, 17.8 if entry else 4.2, high, -DEEP+.02, -.14, PALE,
                 False, False, ends=m.detail)
        # Basement shops, blank of signs, then the tall rusticated first story.
        if not entry:
            slab(w, a, b, -1.2, .7, -DEEP, -.12, SHADE, bottom=False, ends=False)
            slab(w, a, b, 3.1, 4.6, -DEEP, -.06, STONE, ends=False)
            slab(w, a, b, 9.35, BASE, -DEEP, -.05, STONE, top=False, ends=False)
            if m.detail:
                slab(w, a, b, 7.9, 8.2, -DEEP, -.2, PALE, ends=False)
                w.panel((a+b)/2, .75, b-a-.5, 2.2,
                        warm("806a4c") if i % 2 == 0 else glass("2d3a42"), -DEEP+.06)
                w.panel((a+b)/2, .75, .12, 2.3, SASH, -DEEP+.1)
            lights(m, w, a, b, 4.7, 3.1, n)
            for f, z in enumerate((BASE, BASE+3.6, BASE+7.2)):
                slab(w, a, b, z+3.05, z+4.35 if f < 2 else SHAFT+.9, -DEEP, -.08, STONE, top=m.detail, bottom=m.detail, ends=False)
                if f == 0:
                    slab(w, a, b, z, z+.75, -DEEP, -.08, STONE, bottom=False, ends=False)
                lights(m, w, a, b, z+.85, 2.1, n)
                if f < 2:              # stepped drip mould
                    slab(w, a-.45, b+.45, z+3.15, z+3.43, -.08, .26, PALE, bottom=m.detail)
        else:
            slab(w, a, b, 20.6, SHAFT+.9, -DEEP, -.08, STONE, ends=False)
            lights(m, w, a, b, 18.6, 1.9, n)
        slab(w, a-.25, b+.25, SHAFT-.1, SHAFT+.32, -.08, .38, SHADE, bottom=m.detail)
        # Seventeen repeated floors, the frieze floor, and the crown.
        for f in range(22 + (4 if i in dormers else 1)):
            z = SHAFT+f*FLOOR if f < 22 else CORNICE+(f-22)*3.05
            sill = z+.98
            if z+3 > high+.2:
                break
            lights(m, w, a, b, sill, 1.95, n)
            if f:
                slab(w, a, b, z-.3, sill-.04, -DEEP+.02, -.1, STONE, top=m.detail, bottom=m.detail, ends=False)
                if m.detail and f < 22:  # blind arcade shown as short dark niches
                    cells = 6 if n == 2 else 9
                    for k in range(cells):
                        c = a+(k+.5)*(b-a)/cells
                        w.panel(c, z+.02, (b-a)/cells*.5, .62, REVEAL, -.08)
        slab(w, a, b, high-.4, high, -DEEP+.02, -.1, STONE, top=False, ends=False)
        slab(w, a, b, CROWN+FLOOR-.12, CROWN+FLOOR+.18, -.1, .3, PALE, bottom=m.detail)
        if i not in dormers:
            slab(w, a, b, CORNICE-FLOOR-.12, CORNICE-FLOOR+.18, -.1, .3, PALE, bottom=m.detail)
    # Base mouldings. The entrance breaks through the lower course.
    spans = [(0, L)] if entrance is None else [(0, bays[entrance][0]-1.1), (bays[entrance][1]+1.1, L)]
    for a, b in spans:
        slab(w, a, b, 3.55, 4.05, 0, .3, PALE)
        slab(w, a, b, BASE-.3, BASE+.2, 0, .42, PALE)
        if m.detail:
            slab(w, a, b, 9.0, 9.2, 0, .16, PALE)
    if m.detail:                        # shallow horizontal courses at the base
        for a, b in edges:
            for z in (5.2, 6.1, 7, 7.9):
                w.panel((a+b)/2, z, b-a, .07, REVEAL, .025)
    slab(w, -.6, L+.6, CROWN-.32, CROWN+.35, -.1, .78, PALE)
    # The two topmost cornices stop at the dormers.
    a = -.6
    for i in [*dormers, None]:
        b = bays[i][0] if i is not None else L+.6
        slab(w, a, b, CORNICE-.3, CORNICE+.38, -.1, .9, PALE)
        slab(w, a, b, EAVE-.2, EAVE+.18, -.95, .3, PALE)
        if i is not None:
            a = bays[i][1]


def dormer(m, w, a, b, peak):
    """Flush terra-cotta gable that carries the bay above the eaves."""
    side, mid, low = .72, (a+b)/2, SLOPE+3
    reach = 6.6
    for c, d in ((a-side, a), (b, b+side)):
        slab(w, c, d, EAVE, low+1.5, -1.5, .06, STONE, bottom=False)
        slab(w, c-.12, d+.12, low+1.5, low+1.8, -1.55, .2, PALE)
        slab(w, c+.1, d-.1, low+1.8, low+2.9, -.9, -.1, SHADE, bottom=False)
    # Cheeks and sloping roof behind, then the thin front gable.
    extrude(w, [(a-.3, EAVE), (b+.3, EAVE), (b+.3, low+.4), (mid, peak-.5), (a-.3, low+.4)],
            -reach, -DEEP-.02, STONE, COPPER, skip=(0,))
    extrude(w, [(a, low), (b, low), (b, low+.6), (mid, peak-.25), (a, low+.6)],
            -DEEP, -.06, STONE, skip=(0, 2, 3))
    for q in ([(b+.1, low+.5), (b+.1, low+1), (mid, peak+.2), (mid, peak-.3)],
              [(mid, peak-.3), (mid, peak+.2), (a-.1, low+1), (a-.1, low+.5)]):
        extrude(w, q, -.7, .14, PALE)
    if m.detail:
        for k in range(3):
            c = mid+(k-1)*.85
            w.panel(c, low+.35, .58, 1.75 if k == 1 else 1.15, glass(PANE), -.02)
    x, y = w.xy(mid, -.25)
    finial(m, x, y, peak, 1.5, .5)


def portal(m, w, a, b):
    """Tudor entrance, corbelled canopy, buttresses and three-sided oriel."""
    mid = (a+b)/2
    slab(w, a, b, -1.2, 11, -DEEP, -.3, STONE, bottom=False, ends=False)
    half = (b-a)/2-.55
    arch = [(mid-half, 0), (mid+half, 0), (mid+half, 6.1), (mid+half*.72, 7.1), (mid, 7.9),
            (mid-half*.72, 7.1), (mid-half, 6.1)]
    extrude(w, arch, -.3, -.24, glass("4a4d4c"), skip=range(7))
    w.panel(mid, 2.95, 2*half, 1.25, BRONZE, -.2)
    w.panel(mid, .1, 2*half-.3, 2.8, warm("8a7048"), -.2)
    if m.detail:
        for k in range(5):
            c = mid-half+.1+k*(2*half-.2)/4
            slab(w, c-.09, c+.09, 0, 2.95, -.2, -.08, BRONZE, False, False)
        for k in range(1, 6):
            c = mid-half+k*2*half/6
            slab(w, c-.07, c+.07, 4.2, 6.9, -.24, -.1, PALE, False, False)
        slab(w, mid-half, mid+half, 4.15, 4.4, -.24, -.02, PALE)
        for p, q in zip(arch[2:], arch[3:]):
            m.beam(w.pt(*p, -.15), w.pt(*q, -.15), .17, PALE)
        for s in (mid-half-.12, mid+half+.12):
            m.column(*w.xy(s, -.15), 0, .17, 6.2, PALE, 6)
    slab(w, a, b, 9, BASE+.35, -.3, 1.0, PALE)
    slab(w, a, b, 8.65, 9, -.3, .6, SHADE)
    for s in (a-.62, b+.62):
        # Curved brackets widen toward the canopy, then a panelled buttress rises.
        for z, zz, out in ((-1.2, 5.6, .3), (5.6, 7.2, .5), (7.2, 8.7, .82), (8.7, 11, 1.2)):
            slab(w, s-.55, s+.55, z, zz, 0, out, STONE, top=zz == 11, bottom=z > 0)
        slab(w, s-.46, s+.46, 11, 16, 0, .62, STONE, bottom=False)
        if m.detail:
            w.panel(s, 11.8, .46, 3.4, SHADE, .65)
        x, y = w.xy(s, .3)
        m.column(x, y, 16, .62, 1.8, PALE, 4, upper=.12, phase=w.angle+pi/4)
        finial(m, x, y, 17.5, .8, .28)
    outer = [w.xy(a+.12, -.1), w.xy(a+1, 1.0), w.xy(b-1, 1.0), w.xy(b-.12, -.1)]
    m.prism(outer, BASE+.35, 18.1, STONE, PALE)
    for k, (p, q) in enumerate(zip(outer, outer[1:])):
        face, count = m.wall(p, q), 3 if k == 1 else 1
        for z in (11.5, 15.1):
            for j in range(count):
                s = (j+.5)*face.length/count
                width = face.length/count-.24
                face.panel(s, z, width, 2.25, room_window(PANE, *face.pt(s, z)), .04)
                if m.detail:
                    face.panel(s, z+1.1, width, .1, SASH, .07)
        slab(face, -.08, face.length+.08, 14.05, 14.3, 0, .14, PALE)
        slab(face, -.1, face.length+.1, 17.75, 18.15, 0, .24, PALE)
        for j in range(count+1 if k == 1 else 1):
            s = (j+.5)*face.length/(count+1 if k == 1 else 1)
            slab(face, s-.24, s+.24, 18.1, 18.6, -.2, .2, PALE, bottom=False)


def north_front(m, w):
    """Pale brick party wall with terra-cotta bands, gable and tall flue."""
    L, out = w.length, -.1
    columns = (2.6, 4.7, 6.9, 10.6, 14.4)
    for a, b in ((0, 1.2), (L-1.2, L)):
        slab(w, a, b, -1.2, EAVE, out, 0, STONE, top=False, bottom=False)
        slab(w, a-.5, b+.5, CROWN-.32, CROWN+.35, out, .5, PALE)
        slab(w, a-.5, b+.5, CORNICE-.3, CORNICE+.38, out, .5, PALE)
    for z in (CROWN-3.1, CROWN-.2, CORNICE-2.6, CORNICE, EAVE-.4):
        w.panel(L/2, z, L-2.4, .42, WHITE, out+.03)
    for f in range(23):
        z = SHAFT+f*FLOOR+.98
        for s in columns:
            paint = room_window(PANE, *w.pt(s, z))
            w.panel(s, z, 1.05, 1.9, paint, out+.05)
            if m.detail:
                w.panel(s, z+.92, 1.05, .1, SASH, out+.09)
    left, right, apex = 5.4, 14.7, 10.6
    extrude(w, [(left, EAVE), (right, EAVE), (right, 107.4), (apex, 114.3), (left, 104)],
            -8.6, out, TAN, COPPER, skip=(0,))
    for q in ([(right, 107), (right, 107.5), (apex, 114.8), (apex, 113.9)],
              [(apex, 113.9), (apex, 114.8), (left-.2, 104.3), (left-.2, 103.5)]):
        extrude(w, q, -.75, .1, PALE)
    # Raised white brick grid, reduced to broad bands.
    for z, a, b in ((98.4, left, 16.5), (101.8, left, 16.5), (105.1, 6.6, 16.5), (108.4, 8.3, 13.6)):
        w.panel((a+b)/2, z, b-a, .32, WHITE, out+.03)
    for s, z in ((left+.25, 103.8), (8.4, 109.6), (12.6, 110.3), (14.55, 107)):
        w.panel(s, EAVE, .4, z-EAVE, WHITE, out+.035)
    for z, group in ((96, (6.9, 10.6, 13.65)), (99.3, (6.9, 10.6, 13.65)), (105.7, (10.6,))):
        for s in group:
            w.panel(s, z, 1.05, 1.9, room_window(PANE, *w.pt(s, z)), out+.05)
            if m.detail:
                w.panel(s, z+.92, 1.05, .1, SASH, out+.09)
    x, y = w.xy(apex, -.3)
    finial(m, x, y, 114.6, 2.4, .65)
    x, y = w.xy(left+.3, -.4)
    m.box(x, y, 103.6, 1.1, 1.1, 1.3, PALE, w.angle)
    finial(m, x, y, 104.9, 1.9, .5)
    # The flue sets the surveyed maximum. Its open terra-cotta lattice stays simple.
    slab(w, right, 16.6, EAVE, 112.4, -2.9, 0, TAN, top=False, bottom=False)
    m.quad(w.pt(16.6, EAVE, -2.9), w.pt(right, EAVE, -2.9), w.pt(right, 112.4, -2.9),
           w.pt(16.6, 112.4, -2.9), TAN)
    c, (x, y) = (right+16.6)/2, w.xy((right+16.6)/2, -1.45)
    m.box(x, y, 112.4, 2.5, 3.5, .5, PALE, w.angle)
    m.box(x, y, 112.9, 1.75, 2.75, 4.4, STONE, w.angle, bottom=False)
    m.box(x, y, 117.3, 2.3, 3.3, TOP-117.3, PALE, w.angle, top=glass("30353a"))
    if m.detail:
        for s in (right+.17, 16.43):
            w.panel(s, EAVE, .3, 16.9, WHITE, .03)
        w.panel(c, 113.4, 1.3, 3.4, REVEAL, -.05)
        for k in range(3):
            for a, b in ((-.6, .6), (.6, -.6)):
                m.beam(w.pt(c+a, 113.45+k*1.1, -.03), w.pt(c+b, 114.5+k*1.1, -.03), .07, PALE, 3)


def roof(m, walls):
    low = inset(SITE, [.75]*4)
    m.prism(low, EAVE, SLOPE, DARK, cap=False)
    m.prism(inset(SITE, [.5]*4), SLOPE-.25, SLOPE+.08, DARK, bottom=True)
    foot = inset(SITE, [.9]*4)
    # The ridge deck follows the centreline between Liberty Street and the north wall.
    start, end = along(SITE[0], SITE[1], .5), along(SITE[2], SITE[3], .5)
    n = hypot(end[0]-start[0], end[1]-start[1])
    u, v = (end[0]-start[0])/n, (end[1]-start[1])/n
    p, q = along(start, end, .27), along(start, end, .7)
    ridge = [(p[0]-v, p[1]+u), (p[0]+v, p[1]-u), (q[0]+v, q[1]-u), (q[0]-v, q[1]+u)]
    m.prism(foot, SLOPE, RIDGE, COPPER, "8b8a80", roof=ridge)
    for a, b in zip(ridge, ridge[1:]+ridge[:1]):
        slab(m.wall(a, b), 0, hypot(b[0]-a[0], b[1]-a[1]), RIDGE-.25, RIDGE+.3, -.18, .12, DARK)
    if m.detail:
        for a, b in zip(foot, ridge):
            m.beam((*a, SLOPE), (*b, RIDGE), .13, DARK, 4)
        x, y = along(p, q, .8)
        m.box(x, y, RIDGE, 1.1, 1.1, .7, metal("8b9290"), .9, bottom=False)

    def lucarne(w, s, z, run):
        depth = .9+(run-.9)*(z-SLOPE)/(RIDGE-SLOPE)
        back = .9+(run-.9)*(z+2.3-SLOPE)/(RIDGE-SLOPE)
        extrude(w, [(s-.72, z), (s+.72, z), (s+.72, z+1.75), (s, z+2.2), (s-.72, z+1.75)],
                -back-.25, -depth+.32, DARK, COPPER, skip=(0,))
        w.panel(s, z+.25, 1.05, 1.4, room_window(PANE, *w.pt(s, z)), -depth+.36)

    long, front = 8.35, 7.2
    for w in (walls[1], walls[3]):
        L = w.length
        for f, z in ((.13, 98.7), (.5, 98.7), (.87, 98.7), (.44, 103.6), (.56, 103.6), (.5, 108.6)):
            lucarne(w, L*f, z, long)
    for f, z in ((.2, 98.7), (.8, 98.7)):
        lucarne(walls[0], walls[0].length*f, z, front)
    lucarne(walls[2], 3.6, 98.7, 8.1)
    # Windows in the short vertical copper story.
    for w, places in ((walls[0], (.13, .22, .78, .87)), (walls[1], (.1, .17, .46, .54, .83, .9)),
                      (walls[3], (.1, .17, .46, .54, .8, .88)), (walls[2], (.13, .23))):
        for f in places:
            s = w.length*f
            w.panel(s, EAVE+.45, 1.2, 1.75, room_window(PANE, *w.pt(s, EAVE)), -.7)


def build(m):
    walls = m.walls(SITE)
    m.prism(inset(SITE, [DEEP, DEEP, .1, DEEP]), -1.2, EAVE, STONE, SHADE)
    # The plain north face gets a continuous brick skin.
    w = walls[2]
    w.panel(w.length/2, SHAFT-3, w.length-2.4, EAVE-SHAFT+3, TAN, -.085)
    liberty, nassau, place = walls[0], walls[1], walls[3]
    front = layout(liberty, 1.8, 1.35, (3.5, 5.3, 3.5))
    east = layout(nassau, 1.7, 1.3, (1, 1, 1, 1, 1))
    west = layout(place, 1.7, 1.3, (1, 1, 1, 1, 1.34))
    street_front(m, liberty, front, (2, 4, 2), (1,), entrance=1)
    street_front(m, nassau, east, (2,)*5, (1, 3))
    street_front(m, place, west, (2, 2, 2, 2, 3), (1, 3))
    portal(m, liberty, *front[1])
    north_front(m, w)
    roof(m, walls)
    dormer(m, liberty, *front[1], 109.4)
    for w, bays in ((nassau, east), (place, west)):
        for i in (1, 3):
            dormer(m, w, *bays[i], 107.8)
    for (x, y), w in zip(inset(SITE, [.75]*4), walls):
        pinnacle(m, x, y, EAVE, 6.4, .78, w.angle)
