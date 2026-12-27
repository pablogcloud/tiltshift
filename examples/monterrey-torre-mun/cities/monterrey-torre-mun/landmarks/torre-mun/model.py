"""Torre MUN · brick screens, split lift head and an elevated pool in Loma Blanca."""
from art import glass, glow, metal, silvered, warm, water


PLACE = dict(
    name='Torre MUN',
    at=[-100.43713311, 25.65942098],
    angle=9.44,
    group='building',
    view=[-1.82, 4.42, 41.69, 18.61, 56, -142],
    detail=80,
    replace=[[[-12.3, -9.64], [12.44, -9.64], [12.44, 8.87], [12.12, 8.87], [12.12, 28.32],
      [-9.81, 28.32], [-9.81, 8.87], [-12.3, 8.87]]],
    lot={'ground': [[-13.72, -11.49], [13.93, -11.49], [13.93, 10.31], [13.66, 10.31],
                [13.66, 29.77], [-11.27, 29.77], [-11.27, 10.31], [-13.72, 10.31]],
     'surface': 'plaza'},
    anchor=[0.1, 0, 87.9],
)


BRICK, EARTH, SEAM = "a9664f", "925746", "bc8063"
CEMENT, STONE, SOFFIT = "bcb7ae", "ded8cc", "918d85"
RIB, SHADE, IRON = "514c4a", "343438", "46474d"
STEEL = metal("71716e")
GRILLE = glass("292c30")
BALUSTRADE = silvered("566667")
PANE = (glass("355261"), glass("43636a"), glass("2c4753"), glass("425358"))
WARM = (warm("ceb494"), warm("dfb883"))
DECK, APARTMENT, FLOOR = 19.2, 22.9, 3
ROOF = APARTMENT + 21 * FLOOR


def windows(j, k, n):
    v = (j * (11 + k) + j * j + k * 7 + n * 15) % 47
    return WARM[v % 2] if v < 7 else PANE[v % 4]


def parking(m):
    # The south face is a tall continuous screen with the lobby beneath it.
    m.box(0, -.39, 0, 20.49, 15.38, DECK, GRILLE, top=SOFFIT)
    m.box(.02, -8.37, 3.29, 20.58, 1.07, DECK - 4.17, IRON)
    m.box(.02, -8.46, DECK - .88, 20.65, 1.23, .91, CEMENT)
    m.box(.02, -8.38, 3.04, 20.51, 1.12, .25, STEEL)
    m.box(0, -9.34, 2.94, 20.38, 1.18, .18, SOFFIT)
    w = m.wall((-10, -8.08), (10, -8.08))
    if m.detail:
        for j in range(36):
            w.panel((j + .5) * 20 / 36, 3.34, .24, DECK - 4.32, SHADE, .92)
            if j % 6 == 0:
                w.box((j + .5) * 20 / 36, 3.27, .17, .32, DECK - 4.21, STEEL, .89)
    for j in range(4):
        x = 1.61 + j * 2.18
        w.panel(x, .11, 2.12, 2.69, WARM[j % 2] if j in (1, 2) else PANE[1], .22)
        if m.detail:
            w.panel(x, .13, .07, 2.67, IRON, .28)
    for x in (-9.96, -.78, 9.99):
        m.box(x, -8.77, 0, .47, 1.62, 3.05, STONE)
    m.box(-5.27, -9.43, 2.88, 8.15, 2.29, .16, STEEL)
    m.light(-5, -9.09, 2.7, 5, "ffbf84")
    m.box(-5.27, -10.53, 2.84, 7.87, .11, .14, glow("ffcd93"))
    if m.detail:
        for j in range(3):
            w.panel(12.7 + j * 2.36, 2.45, 2.26, .18, STEEL, .2)
            m.box(2.66 + j * 2.29, -9.08, 0, .19, .19, 1.26, STEEL)

    # Open slots on the rear end, mesh screens on each side of the parking wing.
    m.box(1.14, 17.46, 0, 21.95, 21.72, DECK - .48, SHADE)
    m.box(1.13, 17.46, DECK - .48, 22.18, 21.87, .48, CEMENT, top="c6b9a7")
    w = m.wall((12.07, 28.32), (-9.79, 28.32))
    for j in range(6):
        z = j * 3.2
        w.panel(w.length / 2, z + .17, w.length - .26, 2.96, GRILLE, .08)
        w.box(w.length / 2, z + .11, w.length + .08, .59, 1.42, CEMENT, .06)
        if m.detail:
            w.panel(w.length / 2, z + 1.46, w.length, .15, STONE, .41)
    for x in (-9.52, -.33, 11.87):
        m.box(x, 28.57, 0, 1.22 if -1 < x < 0 else .44, .46, DECK + .37, STONE)
    for sign in (-1, 1):
        x = 12.12 if sign > 0 else -9.84
        m.box(x, 18.17, .22, .22, 19.81, DECK - .77, IRON)
        m.box(x + sign * .14, 18.09, 0, .41, 1.14, DECK + .22, CEMENT)
        if m.detail:
            for j in range(36):
                m.box(x + sign * .12, 8.73 + .539 * j, .41, .14, .12, DECK - 1.05, RIB)


def club(m):
    m.box(0, -.14, DECK, 19.82, 12.69, APARTMENT - DECK, GRILLE)
    m.box(-.02, -.12, APARTMENT - .25, 20.8, 14.32, .26, SOFFIT, top=CEMENT)
    for sign in (-1, 1):
        for k in range(4):
            x = -7.43 + k * 4.95
            tint = WARM[k % 2] if sign == 1 or k == 2 else PANE[1]
            m.box(x, -.14 + sign * 6.42, DECK + .09, 4.69, .19, 3.22, tint)
            m.box(x + 1.94, sign * 7.7, DECK, .58, 1.89, APARTMENT - DECK, CEMENT)
    for x in (-9.54, 11.84):
        m.box(x, 18.51, DECK, .18, 19.43, .97, BALUSTRADE)
        m.box(x, 18.51, DECK + .97, .21, 19.43, .1, STEEL)
    m.box(1.04, 16.02, DECK, 7.29, 12.85, .11, STONE)
    m.box(1.04, 16.02, DECK + .11, 6.58, 12.13, .06, water("359bad"))
    m.light(1.07, 16.46, DECK + 1.05, 7.83, "62bfff")
    for x in (-8.93, -.83, 10.8):
        m.box(x, 27.44, DECK, .24, .27, 3.38, RIB)
        m.box(x, 23.08, DECK, .24, .27, 3.38, RIB)
    m.box(.93, 25.31, DECK + 3.38, 20.82, 5.32, .24, SOFFIT, top=CEMENT)
    m.box(.91, 27.42, DECK, 20.28, .17, 1.13, EARTH)
    for x in (-6.98, 7.75):
        m.light(x, 23.51, DECK + 2.36, 8.83, "ffb56e")
        m.light(x, 10.21, DECK + 1.44, 6.2, "ffb65c")
        m.box(x - .74, 25.47, DECK + .21, 3.05, 1.45, .38, glow("ffca93"))
    m.box(1.02, 22.75, DECK + 3.32, 19.94, .23, .14, glow("f5c888"))
    m.box(.05, 8.96, DECK + .08, 18.68, .21, .12, glow("ffc484"))
    if not m.detail:
        return
    for j in range(23):
        m.box(-8.72 + j * .87, 27.73, DECK + 1.13, .1, .35, 2.25, RIB)
    for x in (-7.56, 9.33):
        for j in range(4):
            y = 11.18 + 3.03 * j
            m.box(x, y, DECK, 2.12, 1.21, .26, EARTH)
            m.box(x, y, DECK + .26, 2.08, 1.14, .17, STONE)
            m.box(x + (.82 if x > 0 else -.82), y, DECK + .42, .36, 1.14, .42, CEMENT)
        m.box(x - .74, 25.47, DECK, 3.03, 1.38, .75, "706353")
        m.box(x - .74, 25.47, DECK + .75, 3.07, 1.4, .19, "53734d")


def slots(m, east):
    sign = 1 if east else -1
    x = sign * 11.18
    m.box(x, -.39, 0, 2.29, 18.32, ROOF, BRICK, top=SOFFIT)
    outer = x + sign * 1.2
    # One slim line of punched openings between a pale reveal and a dark recess.
    m.box(outer, -.52, 0, .28, 4.02, ROOF, STONE)
    m.box(outer + sign * .16, 2.19, DECK, .19, 2.59, ROOF - DECK, SHADE)
    for i in range(28):
        h = 3.2 if i < 6 else APARTMENT - DECK if i == 6 else FLOOR
        z = 3.2 * i if i < 6 else DECK if i == 6 else APARTMENT + (i - 7) * FLOOR
        tone = WARM[0] if i < 6 and east and i % 2 else PANE[2]
        m.box(outer + sign * .18, -.54, z + .41, .12, 1.53, h - .68, tone)
        if m.detail:
            if i in (8, 9, 10, 16, 17, 18, 24, 25, 26):
                for y in (-4.82, 6.18):
                    m.box(outer, y, z + 1.12, .21, .87, .72, GRILLE)
            for y in (-5.84, 5.18):
                m.box(outer, y, z + .04, .1, 6.31, .064, EARTH)
    m.box(sign * 10.62, -.43, ROOF, 3.13, 4.22, 2, CEMENT, top=SOFFIT)
    if m.detail:
        m.box(sign * 12.23, -.52, ROOF + .17, .33, 1.44, 1.52, STEEL)


def balconies(m, north):
    y = 7.12 if north else -7.46
    sign = 1 if north else -1
    w = m.wall((sign * 10.31, y), (-sign * 10.31, y))
    gap = w.length / 4
    for k in range(5):
        s = k * gap
        w.box(s, APARTMENT, .73, 1.98, ROOF - APARTMENT, BRICK, .96)
        if m.detail:
            w.panel(s + .24, APARTMENT, .12, ROOF - APARTMENT, SEAM, 2.005)
    for k in range(4):
        u = gap * (k + .5)
        # Two balcony lines framed with dark reveals alternate with wider windows.
        inset = (k == 1 or k == 3) if north else (k == 1 or k == 2)
        depth = 1.98 if inset else 1.42
        stop = .18 if inset else 1.05
        w.box(u, APARTMENT, gap - .6, stop, ROOF - APARTMENT, SHADE, stop * .5)
        for i in range(0, 21, 1 if m.detail else 2):
            z = APARTMENT + FLOOR * i
            height = FLOOR * (1 if m.detail or i == 20 else 2)
            w.panel(u, z + .19, gap - .81, height - .29, windows(i, k, north), stop + .06)
            if m.detail:
                w.box(u, z, gap - .65, depth + .15, .19, EARTH, depth / 2, top=SOFFIT)
                w.panel(u, z + .23, .094, height - .26, RIB, stop + .16)
                w.panel(u, z + .2, gap - .78, .88, BALUSTRADE, depth + .1)
                w.panel(u, z + 1.11, gap - .73, .07, STEEL, depth + .14)
                for edge in (-1, 1):
                    w.panel(u + edge * 1.61, z + .2, .09, height - .26, RIB, stop + .15)
            else:
                w.panel(u, z, gap - .65, .56, SEAM, depth + .1)


def build(m):
    parking(m)
    club(m)
    m.box(0, -.17, APARTMENT, 20.56, 14.58, ROOF - APARTMENT, GRILLE, top=SOFFIT)
    for side in (False, True):
        slots(m, side)
        balconies(m, side)
    m.box(.1, -.25, ROOF - .36, 20.53, 18.2, .36, CEMENT)
    m.box(.1, -.25, ROOF, 19.97, 17.67, .11, SOFFIT)
    m.box(.1, -.44, ROOF + .11, 6.55, 4.19, 1.36, CEMENT, top=RIB)
    if m.detail:
        for x in (-6.4, 6.4):
            for j in (-1, 1):
                m.column(x, 2 * j, ROOF + .11, 1.06, .47, CEMENT, 8, cap=IRON)
                m.column(x, 2 * j, ROOF + .58, .76, .12, RIB, 8, cap=SHADE)
