"""Magma Towers · San Pedro Garza García, Nuevo León."""
from art import glass, glow, metal, silvered, warm, water


PLACE = dict(
    name='Magma Towers',
    at=[-100.32477988, 25.64828725],
    angle=-27.8,
    group='building',
    view=[6.65, 3.62, 48.4, 18.21, 58, 6],
    detail=102,
    replace=[[[-74, -6.5], [-65, -10.3], [-17, -11.7], [-17, 16.5], [-66.5, 16.5], [-66.5, 8.5],
      [-74, 5]],
     [[-17, -11.7], [17, -11.7], [17, 16.5], [-17, 16.5]],
     [[17, -11.7], [70.2, -12.4], [70.2, 1.5], [80.5, 3], [80.5, 15], [64, 15], [64, 16.5],
      [17, 16.5]]],
    lot={'ground': [[-75.7, -7.5], [-65.4, -11.95], [-17, -13.4], [17, -13.4], [71.8, -14.06],
                [71.8, 0.2], [82.16, 1.6], [82.16, 16.71], [65.6, 16.71], [65.6, 18.2],
                [-68.05, 18.2], [-68.05, 9.51], [-75.7, 6.13]],
     'surface': 'plaza'},
    anchor=[-40, 0, 104.9],
)


def shops(m):
    west, middle, east = PLACE["replace"]
    rim = west[:3] + middle[1:2] + east[1:-1] + west[4:]
    deck = 9.95
    m.prism(rim, 0, 4.25, glass("34434b"), False)
    m.prism(rim, 4.25, deck, "595555", "a29787")
    for side, wall in enumerate(m.walls(rim)):
        n = max(1, round(wall.length / 4.45))
        pitch = wall.length / n
        if pitch < 2:
            continue
        for i in range(n):
            s = pitch * (i + .5)
            door = (side, i) in ((1, 5), (3, 6))
            if m.detail:
                wall.panel(i * pitch + .2, .03, .38, 4.19, "665f59")
                wall.panel(s, .08, pitch - .68, 3.48,
                           warm("bea585") if (3 * side + i) % 4 == 2 else glass("465359"))
                wall.panel(s, .03, .12, 3.65, "272a2e", .12)
            if door:
                wall.box(s, 0, pitch, .22, 4.15, "272726", .11)
                wall.panel(s, .09, pitch - .46, 3.5, warm("dab27d"), .25)
                wall.box(s, 3.91, pitch + .18, 1.16, .2, metal("726859"), .58)
                m.light(*wall.pt(s, 3.45, .87), 4.6, "ffd29a")
            if i % 4 != 3 or side > 4:
                wall.panel(s, 5.01, pitch * .62, 3.46, glass("24313a"), .08)
                if m.detail:
                    wall.panel(s, 5.04, .1, 3.45, "454039", .16)
        if side <= 4:
            wall.panel(wall.length / 2, 4.22, wall.length, .25, glow("efb46e"), .19)
            if m.detail and wall.length > 7:
                wall.box(wall.length / 2, deck, wall.length, .08, 1.02,
                         silvered("759399"), -.13)
    # The low wing and the separate tall enclosure are visible from the west.
    m.box(-69.1, -.3, deck, 8.7, 8.6, 3.55, "74695b", top="867d72")
    m.box(-62.94, 11.6, deck, 6.5, 8.5, 5.18, "6c6359", top="999083")
    for x in (-69.1, -62.94):
        m.box(x, -4.61 if x < -65 else 7.33, deck + .48,
              6 if x < -65 else 4, .09, 2.04, glass("2d3940"))
    m.box(71.46, 8.67, deck, 14.41, 10.16, .28, "77716c")
    if m.detail:
        for x in (68.2, 72.5, 76.8):
            m.box(x, 8.68, 10.23, 2.8, 4.15, 1.1, "827e75", top="565655")


def garden(m):
    # Raised overflow pool, timber stair and the long sheltered bar beyond it.
    m.box(0, 1.7, 9.95, 36.6, 25.1, .21, "9d7656", top="b38662")
    m.box(0, -2.1, 10.16, 25.6, 6.5, 1.02, "b0815f", top="c19d7a")
    m.box(0, -2.1, 11.18, 25.16, 6.1, .08, water("50a5ba"))
    m.box(0, -5.38, 10.67, 20.56, .14, .55, silvered("63a1b0"))
    m.box(-.75, 10.3, 10.16, 27.8, 7.7, 4.17, glass("41565a"))
    m.box(-.75, 8.46, 14.32, 31.72, 12.34, .33, "815941", top="544f4a")
    m.box(-.75, 8.46, 14.65, 31.76, 12.38, .13, metal("525553"))
    m.box(.35, 4.29, 10.16, 19.65, 1.38, 1.13, "956348", top="463e37")
    if m.detail:
        for x in (-13.5, 13.5):
            for i in range(5):
                m.box(x + (1 if x > 0 else -1) * i * .32, -2.1,
                      10.16, .32, 4.78, .96 - .19 * i, "bc8c63")
            m.box(x, 6.34, 10.16, .25, .28, 4.21, "383c40")
        for x in range(-12, 13, 3):
            m.box(x, 6.34, 10.16, .1, .14, 4.12, "3d3a31")
        for x in (-14, -8, 7, 14):
            m.box(x, -9.17, 10.16, 3.25, 1.34, .76, "8e6853")
            m.box(x, -9.17, 10.92, 3.21, 1.22, .55, "667452")
        m.box(0, 5.92, 13.88, 20.4, .26, .17, glow("ecb778"))
    for x in (-17, 17):
        m.tree(x, 5.2, 10.16, 5.18, "palm")
    for x in (-8, 8):
        m.light(x, 2.51, 12.01, 4.38, "f8c28d")
    m.light(0, -3.6, 11.64, 5.38, "75c9ed")


def openings(m, wall, end, bottom, top, floors, code):
    # A full-width balcony, a single opening and a pair of slits all use one
    # structural bay. Vary them across storeys and from one face to another.
    n = max(1, round(wall.length / 2.79))
    step = wall.length / n
    rise = (top - 16.3) / floors
    for j in range(0, floors, 1 if m.detail else 2):
        for i in range(n):
            k = (j * 37 + i * 173 + code * 271) % 8191
            a = (k * (k + 71) + j * 41 + code) % 509
            s = (i + .5) * step
            z = 16.3 + rise * j
            if end and a % 11 < 5:
                continue
            if z < bottom + .25:
                continue
            pane = warm("d8af7c") if a % 23 == 2 else glass(("293239", "43505a", "33373c")[a % 3])
            balcony = not end and a % 6 == 0
            tall = rise * (.81 if m.detail else 1.38)
            if balcony:
                w = step * .89
                wall.panel(s, z, w, tall, pane, .09)
                if m.detail:
                    depth = .87 + .24 * (a % 4)
                    wall.box(s, z - .12, w + .12, depth, .19, "28292b", depth / 2)
                    wall.panel(s, z + .06, w + .08, 1.03, silvered("63737b"), depth)
                    wall.panel(s, z + 1.02, w + .08, .1, "28272a", depth + .06)
                    for dx in (-.5, .5):
                        edge = s + dx * w
                        p, q = wall.pt(edge, z), wall.pt(edge, z, depth)
                        m.quad(p, q, wall.pt(edge, z + 1.08, depth),
                               wall.pt(edge, z + 1.08), "33363a")
                else:
                    wall.panel(s, z, w, .9, "232628", .29)
            elif a % 7 < 2 or end:
                w = step * (.23 if a % 4 else .45)
                wall.panel(s, z + .11, w, tall, pane, .06)
                if m.detail and a % 2 and not end:
                    wall.panel(s - .31 * step, z + .11, step * .19, tall, pane, .06)
            elif a % 13:
                h = tall * (.61 if a % 5 < 2 else .9)
                wall.panel(s, z + tall - h, step * (.59 if a % 2 else .86), h, pane, .07)
                if m.detail and a % 3 == 1:
                    wall.panel(s, z + tall - h, .11, h, "282b2f", .15)


def tower(m, x, floors, peak):
    ridge = x + (-6.35 if x < 0 else 6.35)
    ring = [(x - 20, -6.47), (ridge, -7.93), (x + 20, -6.61),
            (x + 20, 6.42), (ridge, 7.61), (x - 20, 6.73)]
    deck, trim = 9.95, peak - 2.06
    m.prism(ring, deck, 17.7, silvered("546a78"), False)
    m.cap(ring, trim, "767474")
    for j, wall in enumerate(m.walls(ring)):
        def corners(point):
            u, v = point
            inner = (u - x) * (1 if x < 0 else -1)
            base = deck + max(0, (inner + 6.35) * .291 - (v + 6.47) * .24)
            edge = peak - abs(u - ridge) * .074
            return base, edge

        a, b = wall.a, wall.b
        lo, left = corners(a)
        hi, right = corners(b)
        tone = ("78726d", "66615f", "595451", "6a6664", "605c5c", "504d4b")[j]
        m.quad(wall.pt(0, lo, .018), wall.pt(wall.length, hi, .018),
               wall.pt(wall.length, right, .018), wall.pt(0, left, .018), tone)
        if max(lo, hi) > deck + .5:
            if m.detail:
                for i in range(1, 10):
                    t = i / 10
                    h = (1 - t) * lo + t * hi - deck
                    if h > .2:
                        wall.panel(wall.length * t, deck, .13, h, "252932", .07)
            m.beam(wall.pt(0, lo, .1), wall.pt(wall.length, hi, .1),
                   .16, "363234", 4)
        elif wall.length > 9:
            for i in range(3):
                wall.panel((i + .5) * wall.length / 3, 11.3,
                           1.8 if j in (2, 5) else 2.55, 3.28, glass("293036"), .09)
        openings(m, wall, j in (2, 5), max(lo, hi), trim, floors,
                 j + (7 if x > 0 else 0))
        if m.detail:
            m.beam(wall.pt(0, left - .12), wall.pt(wall.length, right - .12),
                   .12, metal("5c5855"), 4)
    m.box(x, 0, trim, 12.45, 6.27, 1.36, "605f5b", top="898782")
    if m.detail:
        for dx in (-11.75, 11.75):
            m.box(x + dx, .12, trim, 4.2, 3.74, .9, "61605e", top="434344")
            for dy in (-.91, .91):
                m.column(x + dx, .12 + dy, trim + .9, .72, .12, "55585a", 8)


def build(m):
    shops(m)
    garden(m)
    tower(m, -40, 24, 104.9)
    tower(m, 40.2, 20, 92)
