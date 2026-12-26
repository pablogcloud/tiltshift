"""Los Arcángeles Torre III · San Pedro Garza García, Nuevo León."""
from art import glass, metal, silvered, warm


PLACE = dict(
    name='Los Arcángeles Torre III',
    at=[-100.34173382, 25.66000415],
    angle=-54,
    group='building',
    view=[-1.11, -0.44, 64.64, 18.2, 61, 34],
    detail=87,
    replace=[[[-24.2, -14.9], [25.8, -16.89], [26.64, -6.4], [22.72, 7.16], [4.7, 11.6],
      [-18.95, 7.3], [-24.9, -6.3]]],
    lot={'ground': [[-25.57, -16.2], [27.2, -18.39], [28.14, -6.28], [23.95, 8.42],
                [4.72, 13.08], [-20.04, 8.68], [-26.44, -6.1]],
     'surface': 'plaza'},
    anchor=[-6, -4, 127.7],
)


STONE = "d3c3ac"
WALL = "b1a48f"
CAP = "e0d3bd"
ONYX = "282a2c"
DARK = glass("333a41")
RAIL = glass("56746f")
CLOTH = silvered("666e6a")
DECK = 9.75
STEP = 3.58


def garage(m):
    # The road follows the long downhill face. The two solid returns frame
    # the open screen in front of the parking levels.
    ring = PLACE["replace"][0]
    m.prism(ring, 0, DECK, WALL, "a89880")
    front = m.wall(ring[0], ring[1])
    n = front.length
    front.panel(n * .5, .3, n - .81, 9.21, "393738")
    for s in (2.14, n - 2.14):
        front.box(s, 0, 4.28, .43, 10.49, STONE, .21)
    front.box(n * .5, DECK - .17, n - 8.43, 1.24, .31, "68645c", .62, CAP)
    front.panel(n * .5, 3.42, n - 8.46, .17, "565552", .21)
    front.panel(n * .5, 6.47, n - 8.46, .17, "565552", .21)
    for i in range(5):
        s = 5.66 + i * 9.58
        m.column(*front.xy(s, .84), 0, .24, DECK - .17, "bdb294",
                 7 if m.detail else 4)
    if m.detail:
        for i in range(106):
            front.panel(4.51 + i * .39, .51, .087, 8.82, "81796e", .29)
        for s in (7.2, 16.49, 24.13, 33.48, 41.96):
            front.panel(s, 8.76, .74, .17, warm("c4ac80"), .35)
            m.light(*front.pt(s, 8.42, .94), 2.93, "edce99")
        for j in (0, 1):
            z = 1.12 + 3.14 * j
            for k in range(3):
                front.panel(9.4 + k * 13.01, z, 6.72, 1.51, glass("292b2b"), .12)
    # Recessed side gate and a narrower pedestrian door.
    wall = m.wall(ring[1], ring[2])
    wall.panel(5.27, .06, 6.04, 4.16, "242426")
    wall.box(5.27, 4.14, 6.96, 1.13, .23, metal("6e6559"), .56)
    if m.detail:
        for i in range(12):
            wall.panel(5.27, .39 + .3 * i, 5.64, .11, "3b393a", .11)
        left = m.wall(ring[-1], ring[0])
        left.panel(4.5, .1, 3.2, 4.73, glass("363b3d"))
        left.panel(4.5, .24, 2.46, 3.14, warm("948677"), .09)
        left.box(4.5, 3.88, 3.87, .94, .18, "494745", .47)
        m.light(*left.pt(4.5, 3.34, .76), 3.4, "f2b878")
    m.light(*wall.pt(5.27, 3.6, .75), 4.8, "f6cc90")


def street_face(m):
    # A dark uninterrupted center separates two glazed balcony stacks. Shorter
    # blue-grey flats at the bottom project beyond the two tall side rails.
    sills = 31
    roof = DECK + sills * STEP
    m.box(-1.51, -2.64, DECK, 31.48, 10.19, roof - DECK,
          ONYX, top="696865")
    for i in range(sills):
        z = DECK + STEP * i
        foot = i < 5
        outside = -10.82 if foot else -9.78
        if foot:
            m.box(-1.25, -9, z, 34.81, 2.71, STEP, "3a3836")
            front = m.wall((-18.62, -10.355), (16.12, -10.355))
            for j in range(5):
                x = (j + .5) * 6.94
                front.panel(x, z + .37, 6.65, 2.81, CLOTH if (i + j) % 4 else DARK)
                if m.detail:
                    for u in (-1.68, 0, 1.68):
                        front.panel(x + u, z + .36, .1, 2.81, "29282a", .09)
        else:
            front = m.wall((-17.25, -7.735), (14.23, -7.735))
            for j, x in enumerate((-14.85, 11.87)):
                s = x + 17.25
                shade = CLOTH if (i + 2 * j) % 7 in (1, 3) else DARK
                front.panel(s, z + .28, 4.46, STEP - .4, shade)
                if m.detail:
                    for dx in (-1.12, 0, 1.12):
                        front.panel(s + dx, z + .28, .12, 3.17, "232329", .1)
                if (i * 13 + j * 7) % 19 == 1:
                    front.panel(s, z + .39, 1.94, 2.77, warm("998875"), .14)
        if m.detail or foot:
            m.box(-1.44, outside + 1.22, z, 32.36 if not foot else 35.75, 2.44,
                  .22, STONE, top="7c756c")
        else:
            front.panel(15.74, z, 31.52, .27, STONE, .5)
        for j, x in enumerate((-9.11, 6.21)):
            if not foot:
                front.panel(x + 17.25, z + .27, 5.8, 3.14, DARK if (i + j * 3) % 5 else CLOTH, .07)
                if m.detail:
                    front.panel(x + 17.25, z + .21, .14, 3.13, "817a70", .13)
                    if (i + 8 * j) % 15 == 3:
                        front.panel(x + 18.33, z + .26, 1.79, 2.92, warm("ab936a"), .11)
            if m.detail:
                m.box(x, outside - .09, z + .22, 5.77, .09, 1.11,
                      RAIL if (2 * i + j) % 7 else silvered("6b877f"))
                m.box(x, outside - .09, z + 1.33, 5.81, .13, .08, "a1aaa3")
                for dx in (-1.45, 0, 1.45):
                    m.box(x + dx, outside - .14, z + .22, .065, .06, 1.11, "586159")
                for dx in (-2.9, 2.9):
                    m.box(x + dx, outside + 1.01, z + .22, .08, 2.18, 1.1, RAIL)
            else:
                front.panel(x + 17.25, z + .19, 5.72, 1.25, RAIL, 1.8 if not foot else .62)
    for x, h, w in [(-17.42, 117.95, .57), (-12.44, 117.95, .81), (14.66, 111.67, .64)]:
        m.box(x, -8.73, DECK, w, 2.54, h, STONE)
    for x in (-14.35, 11.85):
        m.box(x, -10.65, DECK, .63, .94, STEP * 5 + .24, STONE)


def edge_blocks(m):
    # Two different shoulders step away below the vertical blades.
    for x, count, reach, side in [(-19.56, 11, 4.22, -1), (17.36, 13, 5.24, 1)]:
        y = -1.31 if side > 0 else -3.1
        depth = 12.29
        m.box(x, y, DECK, reach, depth, count * STEP, DARK, top="838179")
        for i in range(count):
            z = DECK + STEP * i
            if m.detail:
                m.box(x, y - .27, z, reach + .44, depth + .54, .19, STONE)
            else:
                m.wall((x - reach / 2, y - depth / 2), (x + reach / 2, y - depth / 2)).panel(
                    reach * .5, z, reach, .29, STONE)
        m.box(x + side * (reach / 2 - .19), y + .11, DECK, .59, depth + .87,
              count * STEP + 1.45, WALL)
    m.box(-16.95, -.68, DECK, .92, 15.31, 117.95, STONE)
    m.box(16.91, -.84, DECK + STEP * 13, 4.48, 12.52,
          116.95 - STEP * 13, STONE)
    m.box(19.16, -.11, DECK + STEP * 13, .5, 14.51, 117.93 - STEP * 13, CAP)


def rear(m):
    # The rear elevation has a full-height dark service strip projecting
    # between narrower window bays, with a clean concrete return on one side.
    top = DECK + STEP * 31
    m.box(.4, 4.07, DECK, 32.76, 4.35, top - DECK, DARK, top="797972")
    m.box(3.37, 7.4, DECK, 6.33, 5.01, top - DECK + 1.08, "3d4040")
    m.box(.29, 7.1, DECK, .79, 6.52, top - DECK + 3.83, STONE)
    for j, (a, b) in enumerate([(-15.98, -.13), (6.53, 15.11)]):
        w = m.wall((b, 6.25), (a, 6.25))
        n = 6 if j == 0 else 4
        pitch = w.length / n
        for i in range(31):
            z = DECK + STEP * i
            w.panel(w.length / 2, z, w.length, .26, "a9947b", .08)
            if not m.detail:
                continue
            for k in range(n):
                s = pitch * (k + .5)
                v = (k * 11 + i * 17 + j) % 31
                tint = warm("967e68") if v == 3 else (CLOTH if v % 5 == 4 else glass("465156"))
                w.panel(s, z + .26, pitch - .17, STEP - .44, tint, .11)
    if m.detail:
        w = m.wall((6.51, 9.92), (.5, 9.92))
        for i in range(31):
            w.panel(3.1, DECK + STEP * i + .37, 5.53, 2.64, "343539")
            w.panel(3.1, DECK + STEP * i + 2.34, 5.53, .23, "56585c", .13)


def crown(m):
    roof = DECK + STEP * 31
    m.box(-1.58, -.71, roof, 31.91, 13.82, .42, "b1a28e", top="857f73")
    m.box(6.69, 1.12, roof + .42, 17.7, 6.55, 4.82, WALL, top=CAP)
    m.box(2.06, -3.12, roof + .42, 10.52, 3.46, 4.34, "5f605d")
    if m.detail:
        for x in (-1.15, 2.02, 5.24):
            m.box(x, -4.87, roof + .98, 2.63, .11, 3.12, "383839")
        for x in (-13, -8):
            m.box(x, 1.72, roof + .42, 3.01, 2.36, 1.35, "575954", top="a5a095")
    for x in (-17.34, -12.4, -3.31, 5.99):
        m.box(x, -5.44, roof + .42, .63, .69, 6.31, "9c917c")
    # Sky is visible between the slats of the roof canopy.
    for y in (-10.48, -4.3, 1.92):
        m.box(-6.21, y, 127.12, 27.34, .36, .58, metal("9c9a8c"))
    n = 46 if m.detail else 21
    for j in range(n):
        x = -19.68 + 26.96 * j / (n - 1)
        m.box(x, -4.28, 127.14, .31 if m.detail else .75, 12.51, .55, "6b675e", top=CAP)


def build(m):
    garage(m)
    street_face(m)
    edge_blocks(m)
    rear(m)
    crown(m)
