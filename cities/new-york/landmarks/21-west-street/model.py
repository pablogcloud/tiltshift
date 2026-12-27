"""Woven brick office tower with corner windows, stepped back over an open arcade."""
from art import brick, glass, metal, pavers, rectangle, room_window, warm, window

PLACE = dict(name="21 West Street", at=[-74.01553, 40.70639], angle=-17.4,
             group="tower", detail=70, replace=[[0, 0, 6, 6]],
             view=[0, 0, 56, 18.0, 58, 166], anchor=[-5, -6, 121])

TAN = brick("d2b48c")
PIER = brick("e0c79e")
RIB = brick("bd9a70")
PLUM = brick("86625c")
BAND = brick("dcc095")
SLOT = "7d5743"
BRONZE = metal("6d6a50")
FRAME = metal("a89c88")
GRANITE = "2b2f33"
DECK = pavers("b18b79")
PANE = "4c5e6b"

FLOOR = 3.467
SOUTH, NORTH, WEST, EAST = -10.8, 11.2, -27.0, 26.8
# Main pier centers shared by every tier, measured along each street.
LONG = [-22.8+5.675*i for i in range(9)]
SHORT = [-7.0+4.8*i for i in range(4)]


def level(n):
    """Underside of storey n. The arcade takes the first 6.4 m."""
    return 6.4+FLOOR*(n-2)


def facade(m, a, b, first, last, corners=(True, True), crest=0., piers=True, finial=False):
    """One street wall: glass strips, floor bands, then piers in front.

    Both detail levels light the same rooms. The near one adds frames.
    """
    w = m.wall(a, b)
    along_x = abs(b[0]-a[0]) > abs(b[1]-a[1])
    k = 0 if along_x else 1
    sign = 1 if b[k] > a[k] else -1
    half = .95 if along_x else .8
    z0, z1 = level(first), level(last+1)
    centers = []
    if piers:
        centers = sorted(s for s in (sign*(p-a[k]) for p in (LONG if along_x else SHORT))
                         if 2.6 < s < w.length-2.6)
    # Bay openings between the piers, then the windows inside each one.
    stops = [0]+[v for c in centers for v in (c-half, c+half)]+[w.length]
    openings = []
    for i in range(0, len(stops), 2):
        p, q = stops[i], stops[i+1]
        if i == 0 and corners[0]:
            wide = min(3., q-p-.15)
            openings.append((p+.04+wide/2, wide, True))
            p += wide+.5
        if i == len(stops)-2 and corners[1]:
            wide = min(3., q-p-.15)
            openings.append((q-.04-wide/2, wide, True))
            q -= wide+.5
        n = round((q-p)/1.7)
        if q-p < 1.3:
            continue
        n = max(1, n)
        step = (q-p)/n
        openings += [(p+step*(j+.5), min(1.55, step-.35), False) for j in range(n)]
    for s, wide, corner in openings:
        w.panel(s, z0, wide, z1-z0, glass(PANE) if not m.detail else PLUM, .05)
        for f in range(first, last+1):
            z = level(f)+.95
            paint = room_window(PANE, *w.pt(s, z))
            if m.detail:
                w.panel(s, z, wide, 2., paint, .09)
                w.panel(s, z+.96, wide, .09, FRAME, .12)
                w.panel(s, z-.16, wide+.1, .16, BAND, .12)
                if corner:
                    w.panel(s, z, .1, 2., FRAME, .12)
                    w.panel(s, z-.72, wide, .2, BAND, .08)
            elif paint.kind == window(PANE).kind:
                w.panel(s, z, wide, 2., paint, .12)
    if not m.detail:
        # Bands run the full wall and brick strips cover them between windows.
        for f in range(first, last+1):
            w.panel(w.length/2, level(f)+(0 if f == first else -.52), w.length,
                    .95 if f == first else 1.47, PLUM, .09)
        edge = 0.
        for s, wide, _ in sorted(openings)+[(w.length, 0, False)]:
            if s-wide/2-edge > .1:
                w.panel((edge+s-wide/2)/2, z0, s-wide/2-edge, z1-z0, TAN, .12)
            edge = s+wide/2
    top = z1+crest
    for s in centers:
        dark = first == 2 and last > 4
        low = level(4)-.3 if dark else z0
        w.panel(s, low, half*2, top-low, PIER, .3)
        for e, d in ((-half, 1), (half, -1)):
            p, q = w.pt(s+e, low, 0), w.pt(s+e, low, .3)
            p1, q1 = w.pt(s+e, top, 0), w.pt(s+e, top, .3)
            m.quad(*((p, q, q1, p1) if d > 0 else (q, p, p1, q1)), PIER)
        if dark:
            w.box(s, z0, half*2+.04, .42, low-z0, PLUM, .14)
            w.panel(s, z0, .8, low-z0, PIER, .38)
        if m.detail:
            for r in (-.5, 0, .5):
                w.panel(s+r, low, .22, top-low, RIB, .34)
        if finial:
            w.box(s, top-2.2, 1.3, .7, 2.9, PIER, .12)
            if m.detail:
                w.box(s, top+.7, .7, .5, .55, PLUM, .1)
    if m.detail and first == 2:
        # Three slim windows and contrasting stripes mark the base storeys.
        for f in (3, 4):
            for s, wide, _ in openings:
                for j in range(2):
                    w.panel(s, level(f)-.3+j*.42, wide+.3, .16, BAND, .11)


def parapet(m, a, b, z, h=1.1):
    w = m.wall(a, b)
    w.box(w.length/2, z-.1, w.length, .36, h+.1, TAN, -.18, BAND)
    if m.detail:
        n = max(1, round((w.length-.5)/.95))
        for i in range(n):
            w.panel((i+.5)*w.length/n, z-.35, .3, 1.1, SLOT, .05)


def path(m, points, z, h=1.1):
    for a, b in zip(points, points[1:]):
        parapet(m, a, b, z, h)


def cut(x0, y0, x1, y1, d=2.2):
    """Rectangle with a diagonal bay at every corner."""
    return [(x0+d, y0), (x1-d, y0), (x1, y0+d), (x1, y1-d),
            (x1-d, y1), (x0+d, y1), (x0, y1-d), (x0, y0+d)]


def arcade(m):
    top = 5.5
    inner = [(WEST+3.6, SOUTH), (EAST-3.6, SOUTH), (EAST-3.6, NORTH-3.6), (WEST+3.6, NORTH-3.6)]
    outer = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
    m.prism(inner, -.6, top, PLUM, cap=False)
    m.prism(outer, -.6, .1, "a9a49a")
    m.cap(outer[::-1], top, "8c7352")
    m.prism(outer, top, 6.4, BAND, cap=False)
    # The corner posts stand back so that the storeys above overhang them.
    xs = [WEST+1]+LONG+[EAST-1]
    ys = [SOUTH+1]+SHORT+[NORTH-1]
    posts = [(x, NORTH-.85) for x in xs[1:-1]]
    posts += [(x, y) for x in (WEST+.85, EAST-.85) for y in ys[1:-1]]
    posts += [(x, y) for x in (xs[0], xs[-1]) for y in (ys[0], ys[-1])]
    for x, y in posts:
        side = 1.4 if x in (xs[0], xs[-1]) else 1.75
        m.box(x, y, .1, side, side, top-.1, PLUM, top=False, bottom=False)
        if m.detail:
            m.box(x, y, .1, side+.12, side+.12, .85, "65403c", bottom=False)
            m.box(x, y, 4.1, side+.2, side+.2, .4, PLUM)
    streets = [(m.wall((EAST, NORTH), (WEST, NORTH)), [EAST-x for x in xs[::-1]]),
               (m.wall((WEST, NORTH), (WEST, SOUTH)), [NORTH-y for y in ys[::-1]]),
               (m.wall((EAST, SOUTH), (EAST, NORTH)), [y-SOUTH for y in ys])]
    shops = [m.wall(inner[2], inner[3]), m.wall(inner[3], inner[0]), m.wall(inner[1], inner[2])]
    for side, (w, stops) in enumerate(streets):
        for i, (p, q) in enumerate(zip(stops, stops[1:])):
            entry = side == 0 and i == 4
            p, q = p+.87, q-.87
            if m.detail:
                w.panel((p+q)/2, top+.05, q-p, .3, BRONZE, .06)
                w.panel((p+q)/2, top+.52, q-p, .14, PLUM, .05)
                if not entry:
                    for e, d in ((p, 1), (q, -1)):
                        w.box(e+d*.42, top-.75, .84, .7, .78, BRONZE, -.5)
                        w.box(e+d*.95, top-.38, .5, .7, .4, BRONZE, -.5)
        shop = shops[side]
        for i, s in enumerate(stops[1:-2]):
            mid = (s+stops[i+2])/2-3.6
            if not 1.2 < mid < shop.length-1.2:
                continue
            if side == 0 and i == 3:
                continue
            paint = window("66604f") if (i*3+side*2) % 5 == 0 else glass("46525a")
            shop.panel(mid, .8, 3.1, 3.9, paint, .07)
            if m.detail:
                for j in (-1, 0, 1):
                    shop.panel(mid+j*.78, .8, .09, 3.9, FRAME, .11)
                shop.panel(mid, 3.2, 3.1, .16, BRONZE, .12)
    # Main door in the fifth bay from Washington Street, squared in dark granite.
    w = streets[0][0]
    door = EAST-(LONG[4]+LONG[5])/2
    for e in (-2.35, 2.35):
        w.box(door+e, .1, 1.1, 2.2, 5.9, GRANITE, -.92)
    w.box(door, 4.9, 3.6, 2.3, 1.1, GRANITE, -.92)
    shop = shops[0]
    shop.panel(door-3.6, .1, 3.5, 4.7, warm("a98246"), .08)
    if m.detail:
        for j in range(5):
            shop.panel(door-3.6-1.7+j*.85, .1, .13, 4.7, FRAME, .13)
        shop.panel(door-3.6, 2.6, 3.5, .22, metal("b79a5a"), .14)
        for x in LONG[::2]:
            m.light(x, NORTH-2, 4.9, 4.5, "ffc27c")


def roof(m):
    """Cooling towers sit at their surveyed centers beside the bulkhead."""
    z = 113.7
    for x in (-7.2, -2.4):
        m.box(x, 0, z, 4., 3.4, 2.5, metal("cfcbb0"), top=metal("bdb99f"))
        m.column(x, 0, z+2.5, 1.45, .5, metal("8f907f"), 14 if m.detail else 8, cap=GRANITE)
        if m.detail:
            for i in range(4):
                m.box(x, 0, z+.45+i*.45, 4.1, 3.5, .1, metal("85867a"), top=False, bottom=False)
            m.box(x, 0, z+3.02, 2.5, .22, .06, metal("a3a498"), .6)
            m.box(x, 0, z+3.03, .22, 2.5, .06, metal("a3a498"), .6)
    for x in (2.6, 4.7, 6.6):
        m.box(x, 1.2, z, 1.2, 1.5, .8, metal("a9aca9"), bottom=False)
    m.box(-15.4, .8, z, 4.6, 3.6, 2.2, TAN, top=DECK, bottom=False)


def build(m):
    arcade(m)
    south = SOUTH+.02
    # Survey setbacks at 37.6, 58.4, 76.4, 93.6, 107.5 and 114.2 m.
    t0 = [(WEST, south), (EAST, south), (EAST, NORTH), (WEST, NORTH)]
    t1 = [(WEST, south), (22.7, south), (22.7, NORTH), (WEST, NORTH)]
    t2 = [(WEST, south), (19.6, south), (19.6, NORTH), (WEST, NORTH)]
    c2 = cut(WEST, south, 19.6, NORTH)
    t3 = [(-21.1, south), (13.9, south), (13.9, -7.4), (15.9, -7.4),
          (15.9, 8.4), (-24.3, 8.4), (-24.3, -7.4), (-21.1, -7.4)]
    c3 = [(-21.1, south), (13.9, south), (13.9, -7.4), (15.9, -5.4), (15.9, 6.4),
          (13.9, 8.4), (-22.3, 8.4), (-24.3, 6.4), (-24.3, -5.4), (-22.3, -7.4), (-21.1, -7.4)]
    t4 = [(-19.6, south), (12.2, south), (12.2, -4.8), (13.4, -4.8),
          (13.4, 5.6), (-21.2, 5.6), (-21.2, -4.8), (-19.6, -4.8)]
    t5 = [(-19.2, -3.1), (11.9, -3.1), (11.9, 3.8), (-19.2, 3.8)]
    z = 6.4
    for ring, top in [(t0, level(11)), (t1, level(17)), (t2, level(21)), (c2, level(22)),
                      (t3, level(26)), (c3, level(27)), (t4, level(31)), (t5, 113.7)]:
        m.prism(ring, z, top, TAN, cap=DECK)
        z = top
    z = level(31)
    m.prism(rectangle(-10.85, -6.95, 2.7, 7.7), z, 111.7, TAN, cap=DECK)
    m.prism([(-.5, south), (9.7, south), (9.7, -3.1), (2.3, -3.1), (2.3, -7.2), (-.5, -7.2)],
            z, 110.2, TAN, cap=DECK)
    m.prism([(-.5, -7.2), (2.3, -7.2), (2.3, -3.1), (-.5, -3.1)], z, 113.7, TAN, cap=DECK)
    crown = [(-9.5, south), (-.5, south), (-.5, -2), (-9.5, -2)]
    m.prism(crown, z, 119.2, TAN, cap="55575a")

    # Morris, West and Washington streets, then the exposed south returns.
    def round_street(x0, x1, y0, y1, first, last):
        facade(m, (x1, y1), (x0, y1), first, last)
        facade(m, (x0, y1), (x0, y0), first, last)
        facade(m, (x1, y0), (x1, y1), first, last)

    round_street(WEST, EAST, SOUTH, NORTH, 2, 10)
    round_street(WEST, 22.7, SOUTH, NORTH, 11, 16)
    round_street(WEST, 19.6, SOUTH, NORTH, 17, 20)
    for a, b in [((17.4, NORTH), (WEST+2.2, NORTH)), ((WEST, NORTH-2.2), (WEST, SOUTH+2.2)),
                 ((19.6, SOUTH+2.2), (19.6, NORTH-2.2))]:
        facade(m, a, b, 21, 21, corners=(False, False), crest=1.1, finial=True)
    round_street(-24.3, 15.9, -7.4, 8.4, 22, 25)
    for a, b in [((13.9, 8.4), (-22.3, 8.4)), ((-24.3, 6.4), (-24.3, -5.4)), ((15.9, -5.4), (15.9, 6.4))]:
        facade(m, a, b, 26, 26, corners=(False, False), crest=1.1, finial=True)
    # A single window faces out of each cut corner.
    for ring, n, sides in [(c2, 21, (1, 3, 5, 7)), (c3, 26, (2, 4, 6, 8))]:
        walls = m.walls(ring)
        for i in sides:
            w = walls[i]
            q = level(n)+.95
            w.panel(w.length/2, q, 1.5, 1.9, room_window(PANE, *w.pt(w.length/2, q)), .06)
            if m.detail:
                w.panel(w.length/2, q+.95, 1.5, .09, FRAME, .09)
                w.panel(w.length/2, q-.18, 1.7, .18, BAND, .09)
    round_street(-21.2, 13.4, -4.8, 5.6, 27, 30)
    facade(m, (11.9, 3.8), (-19.2, 3.8), 31, 32)
    facade(m, (-19.2, 3.8), (-19.2, -3.1), 31, 32, corners=(True, False))
    facade(m, (11.9, -3.1), (11.9, 3.8), 31, 32, corners=(False, True))
    # South walls clear of the neighboring clubhouse.
    facade(m, (WEST, south), (-21.6, south), 2, 20, corners=(True, False), piers=False)
    facade(m, (21.2, south), (EAST, south), 2, 10, corners=(False, True), piers=False)
    facade(m, (14, south), (21.2, south), 5, 10, corners=(False, False), piers=False)
    facade(m, (14, south), (22.7, south), 11, 16, corners=(False, True), piers=False)
    facade(m, (14, south), (19.6, south), 17, 20, corners=(False, True), piers=False)

    d = level(11)
    path(m, [(22.7, south), (EAST, south), (EAST, NORTH), (22.7, NORTH)], d)
    path(m, [(19.6, south), (22.7, south), (22.7, NORTH), (19.6, NORTH)], level(17))
    path(m, [(13.9, south)]+c2[1:]+[c2[0], (-21.1, south)], level(22))
    path(m, [(12.2, south)]+c3[1:]+[c3[0], (-19.6, south)], level(27))
    path(m, [(9.7, south)]+t4[1:]+[t4[0], (-12.2, south)], level(31))
    path(m, [t5[1], t5[2], t5[3], t5[0]], 113.7, .8)
    path(m, crown+crown[:1], 119.2, 1.)
    for w in m.walls(crown)[1:3]:
        for i in range(2 if w.length < 8.9 else 3):
            n = 2 if w.length < 8.9 else 3
            s = (i+.5)*w.length/n
            w.panel(s, 115.6, 1.5, 2., room_window(PANE, *w.pt(s, 115.6)), .06)
    roof(m)
