"""Torres Acacia · offset residential slabs and the elevated garden on Frida Kahlo."""
from art import glass, lit, metal, rectangle, silvered, warm, water


PLACE = dict(
    name='Torres Acacia',
    at=[-100.32158773, 25.64661726],
    angle=-34.9,
    group='building',
    view=[-5.13, -7.66, 40.59, 18.19, 56, 57],
    detail=90,
    replace=[[[-61.6, -37.27], [-37.9, -37.27], [-37.9, -20.0], [-20.15, -20.0], [-20.15, -34.55],
      [8.38, -34.55], [8.38, -19.71], [24.87, -19.71], [24.87, -37.54], [46.68, -37.54],
      [46.68, -19.51], [52.6, -19.51], [52.6, 15.93], [12.06, 15.36], [12.06, 5.21],
      [-55.31, 5.21], [-55.31, -15.4], [-61.6, -15.4]]],
    lot={'ground': [[-63.43, -39.07], [-36.1, -39.07], [-36.1, -22.14], [-22.07, -22.14],
                [-22.07, -36.4], [10.31, -36.4], [10.31, -21.85], [23, -21.85], [23, -39.36],
                [48.72, -39.36], [48.72, -21.69], [54.62, -21.69], [54.62, 17.83],
                [10.15, 17.46], [10.15, 7.22], [-57.42, 7.22], [-57.42, -13.49],
                [-63.43, -13.49]],
     'surface': 'plaza'},
    anchor=[-32.33, -4.88, 95.4],
)


DECK = 5.72
FLOOR = 3.28
ROOF = DECK + FLOOR * 26
PALE, EDGE, DARK = "cdc9c1", "e2e0d9", "252a2e"
PANEL = glass("182e3e")
END = glass("142433")
SHADOW = "333b3f"
BALCONY = silvered("465862")
POST = metal("5c6464")
APARTMENTS = (glass("1b3344"), glass("284053"), glass("304b5b"), glass("243849"))
ILLUMINATED = (warm("b3a083"), warm("d8ceb1"))


def facade(m, wall, bays, k):
    # Each square in the pale frame spans two apartment levels.
    half = wall.length * .5
    width = wall.length / bays
    for i in range(bays + 1):
        x = i * width
        if m.detail:
            wall.box(x, DECK, .39, .63, ROOF - DECK + .29, PALE, .31)
        else:
            wall.panel(x, DECK, .54, ROOF - DECK, PALE, .61)
    for j in range(13):
        z = DECK + 2 * FLOOR * j
        if m.detail:
            wall.box(half, z, wall.length, .55, .49, PALE, .26)
            wall.panel(half, z + FLOOR, wall.length, .16, DARK, .22)
        else:
            wall.panel(half, z, wall.length, .67, PALE, .59)
        for i in range(bays):
            x = (i + .5) * width
            bay = ((i + k) % 6 in (1, 3, 4)) if bays == 13 else ((i + k) % 5 in (1, 2, 4))
            if not m.detail:
                if (i * 11 + j * 7 + k * 3) % 8 < 2:
                    wall.panel(x, z + .74, width - .84, FLOOR - .8, ILLUMINATED[i % 2], .14)
                if bay:
                    wall.panel(x, z + FLOOR, width - .52, .58, BALCONY, .21)
                continue
            for level in range(2):
                t = z + level * FLOOR
                q = (i * 17 + j * 37 + level * 27 + i * j * 9 + k * 13) % 53
                mat = ILLUMINATED[q % 2] if q < 9 else APARTMENTS[q % 4]
                wall.panel(x, t + .21, width - .37, FLOOR - .27, mat, .065)
                if bay:
                    wall.panel(x, t + .23, width - .41, 1.06, BALCONY, .4)
                    wall.panel(x, t + 1.28, width - .42, .105, POST, .49)
                else:
                    wall.panel(x, t + 1.01, width - .4, .13, DARK, .14)
            wall.panel(x, z + .36, .114, 2 * FLOOR - .36, DARK, .16)


def highrise(m, x, y, w, depth, angle, bays):
    face = rectangle(x, y, w, depth, angle)
    m.prism(face, DECK, ROOF + .17, PANEL, "b1b0aa")
    for k, wall in enumerate(m.walls(face)):
        width = wall.length
        if k in (0, 2):
            facade(m, wall, bays, k + bays)
            wall.box(width / 2, ROOF, width + .51, .91, .56, EDGE, .19)
        else:
            wall.panel(width / 2, DECK, width, ROOF - DECK, END, .061)
            wall.panel(width / 2, DECK, .81, ROOF - DECK, DARK, .15)
            wall.box(width / 2, ROOF, width, .34, .56, EDGE)
            if m.detail:
                # Smooth glazed ends with a center reveal and sparse ventilation.
                for r in range(13):
                    wall.panel(width / 2, DECK + 2 * FLOOR * r, width - .11, .092, "29353e", .1)
                    if (r + k) % 3:
                        wall.panel(width * (.26 if r % 2 else .72), DECK + 5 + r * 2 * FLOOR,
                                   .79, .75, "202a31", .13)
    m.box(x, y + 3.7, ROOF + .17, 13.61, 6.77, 4.23, "b8b9b4", angle, "d1d0c9")
    if m.detail:
        for sign in (-1, 1):
            m.box(x + 4.91 * sign, y - .08, ROOF + .19, 3.29, 1.31, 2.84, "92958f", angle)
            m.box(x + 10.56 * sign, y + 3.15, ROOF + .16, 2.87, 2.24, .65, "898d87", angle)
            m.column(x + 10.56 * sign, y + 3.15, ROOF + .79, .81, .17, SHADOW, 8)
            for j in (0, 1, 2):
                m.box(x + 4.04 * sign, y + .216, ROOF + 1.17 + j * .5,
                      3.24, .51, .19, POST, angle)
            m.box(x + 15.4 * sign, y - 5.22, ROOF + .14, .26, .26, 1.2, POST)
            m.box(x + 15.4 * sign, y - 5.22, ROOF + 1.34, .22, .22, .18, lit("e88a6a"))


def promenade(m):
    floor = PLACE["replace"][0]
    m.prism(floor, 0, .32, "918e84", "b4b1a6")
    m.prism(floor, .32, DECK - .87, PANEL, False)
    m.prism(floor, DECK - .87, DECK, PALE, "bdbab0")
    # Two recessed courts give access to the residential lobbies.
    for k, wall in enumerate(m.walls(floor)):
        n = wall.length
        if k in (10, 11, 12, 13, 14, 15, 16, 17):
            wall.panel(n / 2, .32, n, DECK - 1.22, "858782", .076)
            if n > 14:
                wall.row(round(n / 7), .94, 2.62, 3.78, END, out=.16)
        else:
            if k in (2, 6):
                wall.panel(n / 2, .33, 7.16, 4.31, warm("95886f"), .18)
                wall.box(n / 2, 4.51, 9.34, 1.86, .31, "807263", .88)
                m.light(*wall.pt(n / 2, 4.1, 1.19), 10.41, "ffd391")
            else:
                wall.box(n / 2, 4.67, n, 1.16, .33, PALE, .38)
            if m.detail:
                count = max(2, round(n / 3.12))
                for j in range(count):
                    wall.box((j + .5) * n / count, .32, .28, .41, 4.61, "45494b", .21)
                    if k in (0, 4, 8) and j % 3 == 0:
                        wall.panel((j + .5) * n / count, .43, n / count - .32, 3.86, warm("9f927c"), .085)
                wall.panel(n / 2, 3.87, n, .12, DARK, .12)
    # Upper retail galleries stop at the structural back wall of the lower projections.
    for x, y, w, d, rise in ((-49.75, -28.11, 23.7, 17.92, 5.35),
                             (-5.88, -27.14, 28.53, 14.81, 4.58),
                             (35.77, -28.21, 21.81, 18.66, 4.58)):
        ring = rectangle(x, y, w - 1.14, d - 1.37)
        m.prism(ring, DECK, DECK + rise - .89, END, False)
        m.box(x, y, DECK + rise - .92, w + .54, d + .34, .92, EDGE, top="a5a5a1")
        for wall in m.walls(ring):
            n = wall.length
            wall.panel(n / 2, DECK + .18, n, .8, BALCONY, .17)
            if m.detail:
                count = round(n / 2.58)
                for j in range(count):
                    wall.panel((j + .5) * n / count, DECK + .02, .11, rise - 1.01, POST, .067)
                wall.box(n * .69, DECK, 2.82, .88, rise - .8, "c8c6bd", .18)
        for m1 in (-1, 1):
            m.box(x, y + m1 * d * .5, DECK + rise, w, .24, .29, EDGE)
        if m.detail:
            # Projecting corner shades, shopfront screens and parapets vary
            # along the three sections of the arcade.
            front = y - d / 2
            lip = DECK + rise
            sign = -1 if x < -10 else 1
            m.box(x + sign * (w * .5 - .19), y, lip,
                  .27, d, .38, PALE)
            m.box(x - sign * w * .04, front - .43, 4.33,
                  w * .85, 1.44, .34, "9f907b")
            for j in range(10):
                m.box(x + .16 * w + j * .31, front + .14,
                      DECK, .15, .6, rise - .5, "876f59")
            for j in (1, -1):
                vx = x + j * w * .27
                m.box(vx, front - .76, 0, 2.44, .69, .54, "8e8678", top="828457")
                m.box(vx, front - .76, .54, 2.23, .58, .38, "6b7751")
            if x < 0:
                m.box(x - .06 * w, y + 2, lip, w * .61, d * .67, .59, PALE, top="b3b3ad")
                m.box(x + .24 * w, y - d * .31, lip, w * .43, d * .31, .15, PALE)
                for j in range(13):
                    m.box(x + .04 * w + j * .031 * w, y - d * .31, lip + .15,
                          .31, d * .31, .15, "afa591")
            for j in range(3):
                m.box(x - w * .32, y + j * 2.1, DECK + rise, 2.72, 1.75, 1.31, "898e89", top="c4c4b9")
                m.column(x - w * .32, y + j * 2.1, DECK + rise + 1.3, .64, .17, SHADOW, 8)


def garden(m):
    z = DECK
    # The blue padel court connects the slabs. The shallower pool faces Frida Kahlo.
    m.box(1, -1.06, z, 20.18, 10.34, .13, "345679")
    m.box(1, -1.06, z + .12, .16, 10.12, .81, "74808b")
    m.box(14.91, -15.68, z, 17.95, 7.1, .34, EDGE)
    m.box(14.91, -15.68, z + .33, 17.27, 6.52, .03, water("639b9a"))
    m.box(16.9, -9.24, z, 17.6, 5.11, .15, "987963")
    m.light(15.7, -15.42, z + .49, 9.7, "74bcbb")
    if m.detail:
        for side in (-1, 1):
            vx = 1 + side * 10
            m.box(vx, -1.06, z + .13, .1, 10.08, 2.84, BALCONY)
            m.box(1 + side * 6.91, -1.06, z + .14, .12, 9.83, .035, "e1dfda")
            m.box(1, -1.06 + side * 5.05, z + .98, 20, .1, .092, POST)
            for x in range(-9, 12, 2):
                m.box(x, -1.06 + side * 5.05, z + .14, .092, .092, 2.94, POST)
            m.box(1, -1.06 + side * 5.05, z + 3.07, 20, .093, .12, POST)
        for j in range(6):
            x = 11.4 + j * 2.21
            m.box(x, -9.24, z + .14, 1.16, 2.81, .32, "756450", top="e2dbcd")
            m.box(x, -8.22, z + .46, 1.16, .78, .29, PALE)
    for x in (30.91, 43.34):
        for y in (-15.64, -9.17):
            for dx in (-4.72, 4.72):
                for dy in (-2.18, 2.18):
                    m.box(x + dx, y + dy, z, .21, .21, 3.48, "5b5147")
            m.box(x, y, z + 3.43, 10.54, 5.19, .32, "b19779", top="c8ae8c")
            if m.detail:
                for dx in (-3.12, 0, 3.12):
                    m.box(x + dx, y, z + 3.74, .15, 5.17, .08, "786455")
    for x, y, w, d in ((-32, -16.86, 18, 3.12), (-15, -16.86, 6.14, 3.11),
                       (2.87, -13.2, 3.27, 8.04), (50.68, -11, 2.05, 11.6)):
        m.box(x, y, z, w, d, .31, PALE, top="718258")
        if m.detail:
            m.tree(x, y, z + .31, 3.1)
    if m.detail:
        for x, y in ((-34.1, -21.05), (-23.9, -21.05), (11.61, -20.79), (21.04, -20.79)):
            m.box(x, y, 0, 2.22, 1.49, .52, "a7a495", top="778556")
            m.tree(x, y, .52, 5.73)
        for x in (-40.37, -36.44, -27.1, -24.47, -18.67, -11.37):
            m.box(x, -17.82, z, 2.32, 1.35, .63, "7b8c63")
        for x in (23.17, 41.46):
            m.box(x, -6.32, z, 2.18, 1.72, .79, PALE, top="90a36b")
            m.tree(x, -6.32, z + .79, 3.07)
    for x in (-43, -22, 14, 46):
        m.light(x, -14.9, z + 1.12, 5.12, "ffcd92")


def build(m):
    promenade(m)
    garden(m)
    highrise(m, -32.33, -4.88, 42.48, 16.54, -.0052, 13)
    highrise(m, 32.33, 4.88, 36.72, 17.91, .0122, 10)
