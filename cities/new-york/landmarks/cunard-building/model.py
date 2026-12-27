"""Cunard Building. A limestone Broadway palace front on a brick H of offices."""
from math import cos, pi, sin

from art import Model, ashlar, brick, circle, edges, glass, metal, room_window, standing_seam, window

PLACE = dict(name="Cunard Building", at=[-74.0140007, 40.7057685], angle=0,
             group="tower", detail=85, view=[10, -8, 47, 17.65, 60, -16],
             anchor=[20, -8, 104.3], replace=[[0, 0, 10, 10]])

STONE, TRIM, SHADE = "cfc6b4", "e0d8c7", "a79e8d"
LIME, BRICK, GRANITE = ashlar("cfc6b4"), brick("b7a48c"), "bdbab2"
ROOF, DARK, STEEL = "74767a", metal("38393a"), metal("a9b0b3")
PANE = "46545e"
BLUR = {0: "8b877d", 1: "746b60"}  # Windows and masonry seen together from afar.

# Broadway line, south to north. t runs along it, o projects toward the street.
S0, D = (16.78, -37.83), (.5226, .8525)


def front(t, o=0):
    return (S0[0]+D[0]*t+D[1]*o, S0[1]+D[1]*t-D[0]*o)


LONG, P1, P2, INSET = 59.45, 13., 45., -1.7
SW, SE, NE, NW = (-42.43, -22.19), (15.55, -39.82), (47.96, 13.03), (-20.38, 43.61)
WEST = (-36.84, -5.5)
SOUTH = [WEST, (-22.4, -10), (-17, -1), (-12.5, .3), (-1.9, -6.3), (-.8, -11), (-13.6, -30.95)]
NORTH = [(20.6, 25.27), (14.3, 14.4), (10.1, 13.1), (-.4, 19.5), (-1.5, 24.1), (3.6, 32.88)]
BODY = SOUTH + [SE, S0, front(P1), front(P1, INSET), front(P2, INSET), front(P2), NE] + NORTH + [NW]
UPPER = [(-35, -6)] + SOUTH[1:] + [(7.5, -37.37), (15.7, -24.8), front(10.4, -2.9), front(46.3, -2.9),
         (34.6, 5.7), (39.3, 14.1), (19.5, 22.6)] + NORTH[1:5] + [(2.5, 30.3), (-19.6, 40.2)]
ATTIC = [(19.9, -25.7), (37, 2.2), (23.6, 10.4), (7.6, -15.8)]


def level(k):
    return 26.5 + 3.79*(k-5)


def sash(m, w, s, z, width, height, out=.07, sill=True):
    m_tint = room_window("5b6972", *w.pt(s, z))
    w.panel(s, z, width, height, m_tint, out)
    if m.detail and sill:
        w.panel(s, z-.26, width+.24, .24, TRIM, out)


def rows(m, w, bays, first, last, width, kind=1, skip=()):
    """One column per bay. The overview keeps every occupied room."""
    for s in bays:
        ks = [k for k in range(first, last+1) if (k, s) not in skip]
        if not m.detail and kind is not None:
            w.panel(s, level(ks[0])+.9, width, level(ks[-1])+3-level(ks[0])-.9, BLUR[kind], .05)
        for k in ks:
            z = level(k)+.9
            if m.detail or kind is None:
                sash(m, w, s, z, width, 2.15, sill=kind != 2)
            elif room_window("5b6972", *w.pt(s, z)) == window("5b6972"):
                w.panel(s, z, width, 2.15, window("5b6972"), .1)


def even(w, n, margin=1.2):
    return [margin+(w.length-2*margin)*(i+.5)/n for i in range(n)]


def band(w, z, h, depth, tint=TRIM, a=0, b=None, out=0):
    b = w.length if b is None else b
    w.box((a+b)/2, z, b-a, depth*2, h, tint, out)


def pierced(m, w, a, b, z, top, out, back, holes, tint):
    """A thick stone front with real openings and reveals."""
    flat = Model()
    flat.cap([(a, z), (b, z), (b, top), (a, top)], 0, "ffffff", holes)
    for p, q, r, _ in flat.faces:
        m.tri(*[w.pt(v[0], v[1], out) for v in (p, q, r)], tint)
    for hole in holes:
        for (s, u), (t, v) in edges(hole):
            m.quad(w.pt(s, u, out), w.pt(t, v, out), w.pt(t, v, back), w.pt(s, u, back), SHADE)
    for s, flip in ((a, 0), (b, 1)):
        p = [w.pt(s, z, back), w.pt(s, z, out), w.pt(s, top, out), w.pt(s, top, back)]
        m.quad(*(p[::-1] if flip else p), tint)
    m.quad(w.pt(a, top, out), w.pt(b, top, out), w.pt(b, top, back), w.pt(a, top, back), SHADE)


def arched(s, z, width, height, n):
    r, y = width/2, z+height-width/2
    return [(s-r, z), (s+r, z)] + [(s+r*cos(pi*i/n), y+r*sin(pi*i/n)) for i in range(n+1)]


def rect(s, z, width, height):
    return [(s-width/2, z), (s+width/2, z), (s+width/2, z+height), (s-width/2, z+height)]


def colonnade(m, w, middle, pitch, z, h, r, out):
    """Three open bays, paired columns between them and one at either end."""
    places = [middle-1.5*pitch+r, middle+1.5*pitch-r]
    places += [middle+i*pitch+j*r*1.45 for i in (-.5, .5) for j in (-1, 1)]
    for s in places:
        m.column(*w.xy(s, out), z, r, h, TRIM, 10 if m.detail else 6, r*.86, cap=False)
        if m.detail:
            w.box(s, z, r*2.3, r*2.3, .3, TRIM, out)
            w.box(s, z+h-.35, r*2.5, r*2.3, .35, TRIM, out)


def broadway(m):
    w = m.wall(front(0), front(LONG))
    arc = 10 if m.detail else 5
    mid = (P1+P2)/2
    # Four-storey rusticated base with five great arches.
    pavilions = ((0, P1, P1/2), (P2, LONG, (P2+LONG)/2))
    for a, b, c in pavilions:
        holes = [arched(c, .3, 4.7, 10.9, arc), rect(c, 14, 3, 7.9)]
        holes += [rect(c+e*4.5, z, 1.35, h) for e in (-1, 1) for z, h in ((1.5, 3.3), (7.7, 1.8), (14.3, 3.2), (19.4, 2.3))]
        pierced(m, w, a, b, -2, 26.4, 0, INSET, holes, LIME)
        w.panel(c, .3, 4.8, 11, glass("35383a"), INSET+.08)
        for e in (-1, 1):
            w.panel(c+e*4.5, 1.4, 1.4, 20.4, glass(PANE), INSET+.6)
        w.panel(c, 14, 3, 7.9, glass(PANE), INSET+.7)
        band(w, 18, 1, .1, TRIM, c-1.5, c+1.5, INSET+.8)
    holes = [arched(mid+i*7.3, .3, 4.7, 10.9, arc) for i in (-1, 0, 1)]
    holes += [rect(mid, 13.9, 21.9, 8.6)]
    holes += [rect(s, z, 1.35, h) for s in (P1+1.9, P2-1.9) for z, h in ((1.5, 3.3), (14.3, 3.2), (19.4, 2.3))]
    pierced(m, w, P1, P2, -2, 26.4, -.45, -2.1, holes, LIME)
    m.quad(w.pt(P1, -2, -2.1), w.pt(P2, -2, -2.1), w.pt(P2, 26.4, -2.1), w.pt(P1, 26.4, -2.1), SHADE)
    for i in (-1, 0, 1):
        s = mid+i*7.3
        w.panel(s, .3, 4.8, 11, glass("35383a"), -2)
        w.panel(s, 14.3, 3.2, 3.9, room_window("5b6972", *w.pt(s, 14)), -2)
        for e in (-.9, .9):
            w.panel(s+e, 19.5, 1.4, 2.2, glass(PANE), -2)
        if m.detail:
            w.box(s, 18.3, 3.9, .5, .4, TRIM, -1.9)
    for s in (P1+1.9, P2-1.9):
        w.panel(s, 1.4, 1.45, 20.4, glass(PANE), -1.1)
    colonnade(m, w, mid, 7.3, 13.9, 8.6, .52, -1.05)
    if m.detail:
        for s in (P1/2, mid-7.3, mid, mid+7.3, (P2+LONG)/2):
            o = -.45 if P1 < s < P2 else 0
            # Bronze transoms, doors, blank keystone and granite steps.
            for z, h in ((3.6, .45), (7.4, .3)):
                w.panel(s, z, 4.7, h, metal("6d5a41"), INSET+.14 if not o else -1.9)
            for e in (-.95, .95):
                w.panel(s+e, .4, .16, 10, metal("6d5a41"), INSET+.14 if not o else -1.9)
            w.panel(s, .45, 1.6, 2.7, window("8f7a55"), INSET+.14 if not o else -1.9)
            w.box(s, 10.9, .8, .7, 1.7, TRIM, o+.1)
            for j in range(2):
                w.box(s, -.5, 5.2-j*.5, 1.6-j*.7, 1+j*.22, GRANITE, o-.1)
        # Two blank roundels beside the centre arches.
        for s in (P1+4.7, P2-4.7):
            m.tri(*[w.pt(s+.75*sin(a), 9.2-.75*cos(a), -.38) for a in (0, 2.094, 4.189)], TRIM)
            for i in range(10):
                a, b = 2*pi*i/10, 2*pi*(i+1)/10
                m.tri(w.pt(s, 9.2, -.39), w.pt(s+.8*sin(a), 9.2-.8*cos(a), -.39),
                      w.pt(s+.8*sin(b), 9.2-.8*cos(b), -.39), TRIM)
    for a, b, o in ((0, P1, 0), (P1, P2, -.45), (P2, LONG, 0)):
        band(w, 12.5, .9, .3, TRIM, a, b, o)
        band(w, 22.7, .45, .22, TRIM, a, b, o)
        band(w, 25.5, 1, 1, TRIM, a, b, o)
        if m.detail:
            band(w, 25, .5, .55, SHADE, a, b, o)
    # Pedestals and blunt obelisks above the entablature.
    for i in (-1.5, -.5, .5, 1.5):
        x, y = w.xy(mid+i*7.3, -.6)
        m.box(x, y, 26.5, 1.3, 1.1, 1.3, TRIM, w.angle, bottom=False)
        ring = circle(x, y, .72, 4, w.angle+pi/4)
        m.prism(ring, 27.8, 30, TRIM, roof=circle(x, y, .4, 4, w.angle+pi/4))
        m.beam(w.pt(mid+i*7.3, 13.6, .3), w.pt(mid+i*7.3, 27.8, 4.2), .1, STEEL, 4)

    # End pavilions rise sheer for fourteen floors.
    for a, b, c in pavilions:
        bays = [c+(i-1.5)*2.75 for i in range(4)]
        rows(m, w, bays, 5, 15, 1.55, None)
        for s in bays:
            w.panel(s, level(16)+.4, 1.7, 6.6, glass(PANE), .07)
            sash(m, w, s, level(18)+.8, 1.55, 1.9)
            for k in (16, 17):
                if room_window("5b6972", *w.pt(s, level(k))) == window("5b6972"):
                    w.panel(s, level(k)+.8, 1.6, 2, window("5b6972"), .11)
            if m.detail:
                w.panel(s, level(17)-.35, 1.7, .9, metal("6a675e"), .12)
        for i in range(5):
            w.box(c+(i-2)*2.75, level(16)+.2, .75, .7, 7, TRIM)
        band(w, level(18)-.35, .7, .65, TRIM, a, b)
        band(w, level(6)-.2, .4, .16, TRIM, a, b)
        band(w, level(15)-.2, .4, .16, TRIM, a, b)
        band(w, 79.1, 1.1, .28, TRIM, a, b)
        for s in (a+1.1, b-1.1):  # plain blocks where the carved groups sit
            w.box(s, 80.2, 1.8, 1.2, 1.1, TRIM, -.7)
        if m.detail:
            for s in (a+.65, b-.65):
                for z in range(14):
                    w.box(s, 28+z*3.79, 1.25, .16, 1.75, TRIM)
    # Recessed centre: eight windows, the outer two within quoined strips.
    c = m.wall(front(P1, INSET), front(P2, INSET))
    bays = [1.75] + [5.4+i*(c.length-10.8)/5 for i in range(6)] + [c.length-1.75]
    rows(m, c, bays, 5, 18, 1.6, None)
    band(c, level(18)-.3, .65, .5)
    band(c, level(6)-.2, .4, .16)
    band(c, level(15)-.2, .35, .14)
    # High Ionic loggia below the main cornice.
    x, y, back = 10.4, 46.3, -2.9
    mid = (x+y)/2
    holes = [rect(mid, 81.6, 21.4, 7.7)]
    holes += [rect(s, z, 1.6, h) for s in (x+3.1, y-3.1) for z, h in ((80.7, 1.8), (83.6, 5.4))]
    pierced(m, w, x, y, 79.3, 92, INSET, back-.6, holes, LIME)
    m.quad(w.pt(x, 79.3, back+.02), w.pt(y, 79.3, back+.02), w.pt(y, 92, back+.02), w.pt(x, 92, back+.02), SHADE)
    for i in (-1, 0, 1):
        for e in (-1.35, 1.35):
            s = mid+i*7.1+e
            w.panel(s, 82.4, 1.9, 6.7, glass(PANE), back+.07)
            if room_window("5b6972", *w.pt(s, 85)) == window("5b6972"):
                w.panel(s, 86.3, 1.8, 2.4, window("5b6972"), back+.12)
    for s in (x+3.1, y-3.1):
        w.panel(s, 80.6, 1.7, 8.5, glass(PANE), back+.1)
    colonnade(m, w, mid, 7.1, 81.6, 7.7, .48, -2.25)
    band(w, 79.7, .5, .3, TRIM, x, y, INSET)
    band(w, 89.4, .4, .22, TRIM, x, y, INSET)
    band(w, 90.7, 1.3, 1, TRIM, x-.8, y+.8, INSET)
    if m.detail:
        band(w, 90.2, .5, .5, SHADE, x, y, INSET)
        for i in range(36):
            w.box(x+.5+i, 92, .28, .28, .75, TRIM, INSET-.1)
    band(w, 92.75, .22, .22, TRIM, x, y, INSET-.1)


def walls(m):
    """Exact ground outline below, survey setbacks and two light courts above."""
    ring = m.walls(BODY)
    for i, w in enumerate(ring):
        # Broadway's base is a separate pierced slab. Courts start at their floors.
        low = 26.4 if 8 <= i <= 12 else 11.2 if i < 6 or 14 <= i <= 18 else -2
        m.quad(w.pt(0, low), w.pt(w.length, low), w.pt(w.length, 79.4), w.pt(0, 79.4),
               LIME if 7 <= i <= 13 else BRICK)
    m.cap(BODY, 79.4, ROOF)

    # Courts and the lower southwest corner.
    court = [WEST, SW, SOUTH[-1], (-10.7, -26.5), (-26.5, -17), (-22.4, -10)]
    m.prism(court, -2, 23.7, BRICK, ROOF)
    m.cap([SOUTH[5], SOUTH[4], SOUTH[3], SOUTH[2], SOUTH[1], (-26.5, -17), (-10.7, -26.5)], 11.4, ROOF)
    yard = NORTH[::-1]
    m.cap(yard, 11.4, ROOF)
    y = m.wall(NORTH[0], NORTH[-1])
    m.quad(y.pt(0, -2), y.pt(y.length, -2), y.pt(y.length, 12.2), y.pt(0, 12.2), LIME)
    band(y, 11.8, .45, .25)
    if m.detail:
        m.box(6.5, 23.2, 11.4, 5, 2, 1.8, STEEL, -.43, bottom=False)

    # Set-back upper storeys share the court walls with the body.
    for i, w in enumerate(m.walls(UPPER)):
        if i == 9:
            continue
        street = i in (7, 8, 10, 11, 12, 18)
        m.quad(w.pt(0, 79.4), w.pt(w.length, 79.4), w.pt(w.length, 92), w.pt(0, 92),
               LIME if 7 <= i <= 12 else BRICK)
        if w.length > 5:
            for s in even(w, max(1, round(w.length/3.3))) if i != 19 else ():
                for z in (81.7, 85.6):
                    if m.detail or street:
                        sash(m, w, s, z, 1.45, 2.1)
                    elif room_window("5b6972", *w.pt(s, z)) == window("5b6972"):
                        w.panel(s, z, 1.45, 2.1, window("5b6972"), .1)
                if not m.detail and not street:
                    w.panel(s, 81.7, 1.45, 6, BLUR[1], .05)
        band(w, 89.4, .8, .45 if street or i == 19 else .15)
    m.cap(UPPER, 92, ROOF)

    # Court and party walls. Regular single sash, twenty-two floors in all.
    for i in (1, 2, 3, 4, 5, 15, 16, 17, 14, 18):
        w = ring[i]
        if w.length < 4:
            continue
        rows(m, w, even(w, round(w.length/3), .9), 5 if i in (1, 2) else 3, 18, 1.4)
    w = ring[6]
    rows(m, w, even(w, 8), 12, 18, 1.4)
    w = ring[0]
    rows(m, w, even(w, 5), 5, 18, 1.4)


def greenwich(m):
    w = m.wall(NW, WEST)
    full = m.wall(NW, SW)
    groups, bays, s = (1, 3, 1, 1, 4, 3, 2, 3, 1, 1), [], 2.2
    for g in groups:
        for _ in range(g):
            bays.append(s)
            s += 2.1
        s += .8
    k = (w.length-4.2)/(bays[-1]-bays[0])
    bays = [2.1+(b-2.2)*k for b in bays]
    arch = (bays[6]+bays[9])/2
    skip = {(3, b) for b in bays[6:10]}
    if m.detail:
        rows(m, w, bays, 3, 18, 1.3, 1, skip)
    else:
        for i, b in enumerate(bays):
            rows(m, w, [b], 4 if 6 <= i < 10 else 3, 18, 1.3)
    # Two attic floors behind the setback, under a stone cornice.
    a = m.wall((-19.6, 40.2), (-35, -6))
    for b in bays[1:-1]:
        for z in (81.6, 85.4):
            sash(m, a, b*a.length/w.length, z, 1.3, 2.1)
    band(a, 90.2, .7, .75)
    for f in (.2, .78):  # stepped gable parapets
        a.box(a.length*f, 92, 9.5, .5, 1, BRICK, -.3, TRIM)
        a.box(a.length*f, 93, 5, .5, 1.2, BRICK, -.3, TRIM)
    # Granite basement on the slope and two lower office floors.
    m.quad(full.pt(0, -2, .1), full.pt(full.length, -2, .1), full.pt(full.length, 3.8, .1), full.pt(0, 3.8, .1), GRANITE)
    more = [w.length+2.2+i*2.7 for i in range(5)]
    for b in bays[:6]+bays[10:]+more:
        for z, h in ((4.6, 3.2), (11.2, 2.7)):
            sash(m, full, b, z, 1.35, h)
        if m.detail:
            full.panel(b, .1, 1.35, 2.5, DARK, .16)
    for b in more:
        sash(m, full, b, level(3)+.9, 1.35, 2.3)
    band(full, 16.6, .7, .28)
    band(full, 3.6, .3, .2, GRANITE)
    full.panel(arch, -1.2, 7, 4.2, metal("83817a"), .17)
    full.arch(arch, 3.8, 9.8, 18.2, TRIM, .32, 14 if m.detail else 8)
    full.arch(arch, 4, 7.4, 16.8, glass("3b4348"), .4, 14 if m.detail else 8)
    for z in (9.7, 15.6):
        full.box(arch, z, 7.4, 1.2, .5, DARK, .5)
    if m.detail:
        for j in range(-3, 4):
            full.panel(arch+j*1.05, 4, .13, 15.4 if abs(j) < 3 else 14, DARK, .46)
        for z in (6, 7.8, 12, 13.8, 17.6):
            full.panel(arch, z, 7.2, .11, DARK, .46)
    for z in (level(16)-.25, level(18)-.4, 79):
        band(w, z, .5, .22)


def morris(m):
    w = m.wall(NE, NORTH[0])
    # Two rusticated bays turn the corner, then a plain limestone wing.
    turn = 11.2
    m.quad(w.pt(0, -2, .12), w.pt(turn, -2, .12), w.pt(turn, 26.4, .12), w.pt(0, 26.4, .12), LIME)
    w.arch(5.8, .1, 5.6, 11.6, TRIM, .16, 8)
    w.arch(5.8, .1, 4.7, 11, glass("35383a"), .22, 8)
    w.panel(5.8, 14, 3, 7.7, TRIM, .18)
    w.panel(5.8, 14.4, 2.3, 7, glass(PANE), .25)
    band(w, 12.5, .8, .35, TRIM, 0, turn)
    band(w, 22.7, .45, .3, TRIM, 0, turn)
    band(w, 25.5, 1, 1, TRIM, 0, turn)
    lower = [turn+2+i*3.1 for i in range(6)]
    for s in lower:
        for z, h in ((1.4, 3.2), (7, 2.7), (14, 2.6)):
            sash(m, w, s, z, 1.6, h)
    rows(m, w, lower, 4, 4, 1.6, None)
    bays = [2.3, 5.4, 8.5]+lower
    rows(m, w, bays, 5, 18, 1.55, 0)
    for z in (level(6)-.2, level(15)-.2, level(18)-.3, 79.1):
        band(w, z, .45 if z < 79 else 1.1, .22)
    # Street front of the court, with its broad shallow bay window.
    y = m.wall(NORTH[0], NORTH[-1])
    for s in (2, 4.7, y.length-4.7, y.length-2):
        for z in (1.2, 6.6):
            sash(m, y, s, z, 1.6, 2.9)
    y.box(y.length/2, .6, 6.2, 1, 9.1, DARK, 0)
    for i in range(4):
        y.panel(y.length/2+(i-1.5)*1.45, 1.1, 1.25, 8.1, glass(PANE), .56)
    # Brick west wing over two storeys of limestone.
    e = m.wall(NORTH[-1], NW)
    m.quad(e.pt(0, -2, .1), e.pt(e.length, -2, .1), e.pt(e.length, 13.4, .1), e.pt(0, 13.4, .1), LIME)
    band(e, 13.4, .5, .25)
    bays = even(e, 8)
    for s in bays:
        for z, h in ((1.2, 3), (7.4, 2.7), (15.6, 2.4)):
            sash(m, e, s, z, 1.6, h, .15)
    rows(m, e, bays, 3, 18, 1.5)
    for z in (level(16)-.25, level(18)-.4, 79):
        band(e, z, .5, .22)


def crown(m):
    # Brick penthouses follow the city's upper roof planes.
    west = [(-17.2, 35.1), (-25.8, 6), (-29, -1.5), (-29.4, -4.2), (-27.4, -6.7), (-24.6, -6.8),
            (-22.8, -5.2), (-18.7, 1.5), (-11.9, 3), (7.3, -8.7), (10.9, -10.9), (23.8, 10.3),
            (32.1, 5.3), (36.9, 13.2), (20.3, 20.6), (12.8, 8.3), (-9.5, 22), (-5.8, 28.1)]
    south = [(-7.4, -27.2), (-2.9, -30.8), (-1.9, -33.4), (.9, -34.3), (7, -36), (15.1, -22.8),
             (7, -17.7), (3, -15.9), (-1.7, -23.5), (-4.2, -22)]
    for ring in (west, south):
        m.prism(ring, 92, 97.6, BRICK, "696c70")
        for w in m.walls(ring):
            if w.length > 6:
                for s in even(w, round(w.length/4)):
                    if m.detail:
                        w.panel(s, 93.4, 1.3, 1.9, glass(PANE), .06)
                if m.detail:
                    band(w, 97.4, .4, .16)
    # Limestone attic and the mansard behind Broadway's high cornice.
    m.prism(ATTIC, 92, 98, LIME, cap=False)
    x, y = (sum(p[i] for p in ATTIC)/4 for i in (0, 1))
    top = [(x+(a-x)*.92, y+(b-y)*.92) for a, b in ATTIC]
    m.prism(ATTIC, 98, 104.3, standing_seam("5d646b"), "60646a", roof=top)
    for i, w in enumerate(m.walls(ATTIC)):
        band(w, 97.4, .7, .4)
        if i == 0:
            for s in (1.6, 7.5, 9.4, 11.3, 14.5, 16.4, 18.3, 21.5, 23.4, 25.3, w.length-1.6):
                sash(m, w, s, 94.4, 1.1, 1.6, sill=False)
    # Cooling plant, visible in the state's 2018 and 2024 overhead images.
    a = -.547
    def fan(x, y, z, r):
        m.column(x, y, z, r, .45, "d3d6d5", 12 if m.detail else 8, cap=DARK)
    m.box(-3.5, 7.8, 98.2, 11.4, 4.6, 3.3, "bfc4c3", a, bottom=False)
    for i in (-1, 0, 1):
        fan(-3.5+i*3.7*cos(a), 7.8+i*3.7*sin(a), 101.5, 1.55)
    m.box(27.4, 13.2, 97.6, 6, 5, 3.4, "bfc4c3", a, bottom=False)
    fan(27.4, 13.2, 101, 1.8)
    for i in range(5):
        x, y = -13.6-i*1.25, 27.6-i*3.8
        m.box(x, y, 98, 7.2, 2.3, 1.9, "aeb4b4", a, bottom=False)
        if m.detail:
            for j in (-1.5, -.5, .5, 1.5):
                m.column(x+j*1.7*cos(a), y+j*1.7*sin(a), 99.9, .66, .2, DARK, 8)
    m.box(-20.6, 5.8, 97.6, 4.6, 4.2, 4.4, BRICK, a, "9b968b", bottom=False)
    m.column(-16.4, 5.2, 97.6, .95, 3.6, STEEL, 8)
    if m.detail:  # open steel frame beside the towers
        for i in range(4):
            for u, v, l, d in ((i*2.4-3.6, 0, .18, 6.4), (0, i*2-3, 7.6, .18)):
                m.box(8.6+u*cos(a)-v*sin(a), 1.6+u*sin(a)+v*cos(a), 99.4, l, d, .22, DARK, a)
        for u in (-3.6, 3.6):
            for v in (-3, 3):
                m.box(8.6+u*cos(a)-v*sin(a), 1.6+u*sin(a)+v*cos(a), 97.6, .2, .2, 1.9, DARK, a)


def build(m):
    walls(m)
    broadway(m)
    greenwich(m)
    morris(m)
    crown(m)
