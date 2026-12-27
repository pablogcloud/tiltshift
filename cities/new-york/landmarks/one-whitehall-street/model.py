"""One Whitehall Street, 1962. West faces Whitehall Street, south Bridge, north Stone."""
from math import cos, pi, sin
from art import brick, edges, glass, metal, pavers, room_window, warm

# Footprint coordinates in metres. Roof planes are moved (-.13, +.9) onto that outline.
BASE = [(-21.3, -17.5), (28.75, -18.52), (27.29, -4.32), (20.51, -5.02),
        (20.08, -.83), (17.98, 19.62), (-25, 18.93)]
DX, DY = -.13, .9


def survey(*ring):
    return [(x+DX, y+DY) for x, y in ring]


T42 = survey((-21.14, -18.37), (14.05, -19.12), (14.18, -16.62), (28.61, -16.87),
             (27.43, -5.24), (20.61, -5.93), (18.36, 16.38), (7.93, 16.44),
             (7.86, 18.57), (-24.89, 18.01))
T53 = survey((-19.7, -16.12), (12.36, -17.24), (12.3, -13.31), (28.3, -13.99),
             (27.43, -5.24), (20.61, -5.93), (18.61, 13.69), (7.99, 13.51),
             (7.93, 16.44), (-23.07, 16.51))
T70 = survey((-15.89, -12.56), (12.3, -13.31), (12.18, -8.74), (20.93, -8.99),
             (19.05, 9.69), (7.99, 9.44), (7.99, 12.44), (-18.32, 12.13))
T77 = survey((-12.95, -10.49), (12.24, -11.18), (12.18, -8.74), (20.93, -8.99),
             (20.61, -5.62), (17.55, -5.68), (17.18, -2.43), (20.24, -2.12),
             (19.24, 7.76), (8.05, 7.76), (7.99, 10.76), (-15.07, 10.57),
             (-14.7, 6.94), (-16.26, 6.94), (-14.82, -5.87), (-13.39, -5.93))
RIM = survey((-14.82, -5.87), (11.36, -6.81), (11.36, -5.74), (13.96, -5.74),
             (13.86, 6.63), (-16.26, 6.94))
STRIP = survey((12.18, -8.74), (20.93, -8.99), (20.61, -5.62), (12.18, -5.74))
NOTCH = survey((17.55, -5.68), (20.61, -5.62), (20.24, -2.12), (17.18, -2.43))
WELL = survey((-14.26, -5.31), (7.36, -6.06), (7.3, .13), (2.05, .07),
              (1.99, 6.19), (-15.57, 6.32))
# Ring, bottom and deck elevation.
TIERS = [(BASE, 0, 32.2), (T42, 32.2, 42.2), (T53, 42.2, 53), (T70, 53, 70.6), (T77, 70.6, 77)]
CROWN = 90.2

# Twenty office floors above the street storey. This rhythm meets the survey decks.
SECOND, FLOOR, BAY, LIP = 6, 3.55, 1.5, .85
VISION = glass("2d3f50")
SPANDREL = glass("565c6d")
TRIM = metal("b4babd")
PIER = "c5c8c3"
LOUVER = "2b2a33"
PARTY = brick("bcb09a")
DECK = pavers("8f8b83")
COPING = "bcc0bd"


def inside(p, ring):
    x, y = p
    hit = False
    for (a, b), (c, d) in edges(ring):
        if (b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a:
            hit = not hit
    return hit


def exposed(wall, upper):
    """Stretches of a roof edge that are not the foot of a taller wall."""
    if upper is None:
        return [(0, wall.length)]
    n = max(4, round(wall.length/.25))
    runs, start = [], None
    for i in range(n+1):
        free = i < n and not inside(wall.xy((i+.5)*wall.length/n, -.4), upper)
        if free and start is None:
            start = i
        if not free and start is not None:
            runs.append((start*wall.length/n, i*wall.length/n))
            start = None
    return runs


def street(a, b):
    """Glass faces the three streets. Walls toward the neighbors are masonry."""
    (x, y), (u, v) = a, b
    d = ((u-x)**2+(v-y)**2)**.5
    nx, ny = (v-y)/d, (x-u)/d
    return (nx < -.7 and x < 0 or ny > .7 and y > 5 or
            ny < -.7 and (y < -6 or y < -4.5 and x < 0))


def corner(m, before, after, z, top):
    """Pale pier wrapped around a street corner."""
    p, q = min(.85, before.length*.55), min(1.2, after.length*.55)
    out = .26
    edge = before.xy(before.length, out)
    ring = [before.xy(before.length-p, out),
            (edge[0]+after.sn*out, edge[1]-after.cs*out),
            after.xy(q, out), after.xy(q, 0), after.a, before.xy(before.length-p, 0)]
    m.prism(ring, z, top, PIER)


def office(m, w, z, top, margin, louver=False):
    """Dark vision panes and violet spandrels behind closely spaced metal mullions."""
    left, right = margin
    mid, width = (left+w.length-right)/2, w.length-left-right
    n = max(1, round(width/BAY))
    pitch = width/n
    w.panel(w.length/2, z, w.length, top-z, VISION if not louver else LOUVER, 0)
    if louver:
        w.panel(mid, z, width, .9, SPANDREL, .05)
        w.panel(mid, top-2.4, width, 2.4, SPANDREL, .05)
        return
    for k in range(-1, 24):
        slab = SECOND+FLOOR*k
        lo, hi = max(z, slab-.65), min(top, slab+.95)
        if hi-lo > .05 and k >= 0:
            w.panel(mid, lo, width, hi-lo, SPANDREL, .05)
            if m.detail:
                for h in (lo, hi):
                    if z+.1 < h < top-.1:
                        w.panel(mid, h-.045, width, .09, TRIM, .09)
        sill, height = slab+.95, FLOOR-1.6
        # Mechanical floors in the crown stay dark.
        if 0 <= k < 20 and sill >= z-.05 and sill+height <= top+.05:
            for i in range(n):
                s = left+(i+.5)*pitch
                paint = room_window("6f7775", *w.pt(s, sill))
                if paint.kind == 67:
                    w.panel(s, sill, pitch-.14, height, paint, .06)
                elif m.detail and (k*7+i*5+k*i) % 6 == 0:
                    w.panel(s, sill, pitch, height, glass("415a6d"), .04)


def mullions(m, w, z, top, margin, runs, lip):
    left, right = margin
    width = w.length-left-right
    n = max(1, round(width/BAY))
    for i in range(n+1):
        s = left+width*i/n
        high = top+lip if any(a-.1 <= s <= b+.1 for a, b in runs) else top
        if m.detail:
            a, b, c = w.xy(s-.055, 0), w.xy(s, .2), w.xy(s+.055, 0)
            for p, q in ((a, b), (b, c)):
                m.quad((*p, z), (*q, z), (*q, high), (*p, high), TRIM)
        else:
            w.panel(s, z, .12, high-z, TRIM, .12)


def parapet(m, w, runs, deck, lip, face, thick=.32):
    for a, b in runs:
        mid, width = (a+b)/2, b-a
        w.panel(mid, deck, width, lip, face, .05 if face is SPANDREL else 0)
        top = deck+lip
        m.quad(w.pt(a, top, .1), w.pt(b, top, .1), w.pt(b, top, -thick),
               w.pt(a, top, -thick), COPING)
        m.quad(w.pt(b, deck, -thick), w.pt(a, deck, -thick), w.pt(a, top, -thick),
               w.pt(b, top, -thick), COPING)
        if m.detail:
            w.panel(mid, top-.16, width, .16, COPING, .1)


def shell(m, ring, z, deck, upper, lip=LIP, crown=False):
    walls = m.walls(ring)
    n = len(ring)
    glazed = [street(w.a, w.b) for w in walls]
    # Positive turn at the start of each edge, between two street fronts.
    pier = [glazed[i-1] and glazed[i] and
            walls[i-1].cs*walls[i].sn-walls[i-1].sn*walls[i].cs > .5 for i in range(n)]
    for i, w in enumerate(walls):
        runs = [(0, w.length)] if crown else exposed(w, upper)
        after = (i+1) % n
        left = 1.2 if pier[i] else .12
        right = .85 if pier[after] else .12
        if w.length < 2.2:
            left, right = min(left, w.length*.55), min(right, w.length*.55)
        if not glazed[i]:
            w.panel(w.length/2, z, w.length, deck-z, PARTY, 0)
            parapet(m, w, runs, deck, lip, PARTY)
            continue
        # A blank bay closes the east end of the long crown walls.
        blank = crown and abs(w.cs) > .7
        if blank:
            if w.cs > 0:
                right = 2.4
                w.panel(w.length-1.2, z, 2.4, deck+lip-.17-z, PIER, .1)
            else:
                left = 2.4
                w.panel(1.2, z, 2.4, deck+lip-.17-z, PIER, .1)
        base = SECOND-.65 if z == 0 else z
        if w.length-left-right > .6:
            office(m, w, base, deck, (left, right), blank)
            mullions(m, w, base, deck, (left, right), runs, lip)
        else:
            w.panel(w.length/2, base, w.length, deck-base, SPANDREL, 0)
        parapet(m, w, runs, deck, lip, SPANDREL)
        if pier[i]:
            # Continuous beside the next tier, otherwise level with the coping.
            free = any(a < .3 for a, _ in runs)
            corner(m, walls[i-1], w, -1 if z == 0 else z, deck+(lip+.02 if free else 0))


def storefront(m, w):
    """Estimated street storey with glazed bays between slim pale piers."""
    n = max(2, round(w.length/6))
    pitch = w.length/n
    top = SECOND-.65
    w.panel(w.length/2, -1, w.length, top+1, "33383c", 0)
    for i in range(n):
        s = (i+.5)*pitch
        door = w.sn < -.7 and i == n//2
        wide = pitch-.9
        w.panel(s, .35, wide, 3.75, glass("415663"), .06)
        # Separate occupied shop panes, with dark bays between them.
        if door or i % 3 == 0:
            for j in ((-1, 1) if door else (-1,)):
                w.panel(s+j*wide*.25, .5, wide*.42, 3.3, warm("a79f8f"), .1)
        # Blank sign band.
        w.panel(s, 4.25, wide, .75, metal("767d80"), .1)
        if m.detail:
            for j in range(5):
                w.panel(s+(j/4-.5)*wide, .35, .09, 3.75, TRIM, .14)
            w.panel(s, 3.1, wide, .09, TRIM, .15)
        if door:
            w.box(s, 4.1, wide+.5, 1.5, .28, metal("a8afb2"), .8)
            if m.detail:
                m.light(*w.pt(s, 3.6, 1.2), 7, "ffd29a", False)
        if i:
            w.panel(i*pitch, -1, .75, top+1, PIER, .16)


def rooftop(m):
    # East roof, then the screened equipment well inside the tall rim.
    m.cap(RIM, 88.7, "9a8a74", [WELL])
    for (a, b) in edges(WELL):
        m.quad((*b, 81.6), (*a, 81.6), (*a, 88.7), (*b, 88.7), "72685f")
    m.cap(WELL, 81.6, "4c4a48")
    # City cooling tower record. The three fans are spaced by eye.
    x, y, a = -6.67, 1.84, -.012
    m.box(x, y, 81.6, 13.8, 7, 6.1, "8a7a69", a, "a08d77", False)
    for i in (-1, 0, 1):
        fx, fy = x+i*4.5, y-i*4.5*.012
        n = 16 if m.detail else 8
        m.column(fx, fy, 87.7, 1.95, .7, metal("a1a49f"), n, cap="30363a")
        if m.detail:
            for j in range(3):
                t = pi*j/3
                u, v = 1.85*cos(t), 1.85*sin(t)
                m.beam((fx-u, fy-v, 88.45), (fx+u, fy+v, 88.45), .09, "aeb2ae", 3)
    # Round tank in its own compartment.
    m.column(4.55, -2.1, 81.6, 2.1, 6.2, "8f8576", 16 if m.detail else 8, cap="7d776f")
    if m.detail:
        # Bracing across the open part of the well, below the rim.
        for p, q in (((-14.6, .2), (-11.2, -4.5)), ((-1.2, -4.8), (1.9, -1.2))):
            m.beam((*p, 88.9), (*q, 88.9), .12, "9b9d98", 4)
        for px in (4.3, 5.9):
            m.box(px, 3.6, 88.7, 1, 1.2, .8, "c0c0b8", bottom=False)
        m.box(11.8, -3.1, 88.7, 1.5, 1.6, 1, "a89a84", bottom=False)
        # Open equipment frame on the eastern roof.
        for px in (15.1, 17):
            m.box(px, 4.3, 77.5, .2, 5.6, .25, "77716a")
        for j in range(4):
            m.box(16.05, 1.9+j*1.6, 77.5, 1.9, .2, .25, "77716a")
        m.box(16.2, -.4, 77, 1.5, 1.2, 1.2, "b2b1a8", bottom=False)


def build(m):
    for i, (ring, z, deck) in enumerate(TIERS):
        upper = TIERS[i+1][0] if i < 4 else None
        if i < 4:
            shell(m, ring, z, deck, upper)
            m.cap(ring, deck, DECK)
    storeys = [w for w in m.walls(BASE) if street(w.a, w.b)]
    for w in storeys:
        storefront(m, w)
    # The top office tier supports both the crown and the narrow south bulkhead.
    shell(m, T77, 70.6, 77, RIM)
    m.cap(T77, 77, DECK)
    m.prism(NOTCH, 70.6, 73, PARTY, DECK)
    shell(m, STRIP, 77, 80.3, None, .3)
    m.cap(STRIP, 80.3, DECK)
    shell(m, RIM, 77, 88.7, None, CROWN-88.7, True)
    rooftop(m)


PLACE = dict(name="One Whitehall Street", at=[-74.0127588, 40.7038191], angle=0,
             group="tower", view=[-3, 0, 47, 18.35, 55, 118], detail=70,
             anchor=[-1, 1, CROWN], replace=[[0, 0, 6, 6]])
