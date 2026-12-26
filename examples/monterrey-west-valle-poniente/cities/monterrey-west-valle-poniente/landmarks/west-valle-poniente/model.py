"""WEST Valle Poniente · the first two towers and their club terrace on Alfonso Reyes."""
from art import glass, lit, metal, rectangle, silvered, warm, water


PLACE = dict(
    name='WEST Valle Poniente',
    at=[-100.4422879, 25.65979114],
    angle=-77.3,
    group='building',
    view=[-3.26, -5.7, 35.59, 18.36, 55, 99],
    detail=88,
    replace=[[[-52.2, -33.29], [18.81, -35.37], [18.81, -19.14], [43.1, -18.27], [46.22, -15.4],
      [46.22, 14.73], [-44.9, 15.83], [-52.2, 11.16]]],
    lot={'ground': [[-54.31, -35.57], [20.97, -37.49], [20.97, -21.36], [44.88, -20.47],
                [48.4, -15.5], [48.4, 16.96], [-45.51, 18.03], [-54.31, 12.37]],
     'surface': 'plaza'},
    anchor=[-26.73, 0.57, 83.3],
)


SHELL, LIGHT, SAND = "d1c5b2", "e6ded1", "bbae9b"
FRAME, FIN, CORE = "524e48", "706c64", "4e4c49"
LOBBY = glass("283638")
RAIL = silvered("526668")
WINDOW = (glass("365059"), glass("273d46"), glass("426068"), glass("2e454d"))
GOLD = (warm("d7b286"), warm("c4ac8b"))
POST = metal("7e837b")
CLUB, STOREY = 5.78, 3.29
STEP = CLUB + 21 * STOREY
CROWN = STEP + 2 * STOREY


def pane(r, i, k):
    key = (r * 13 + i * 11 + k * 5 + r * i * 3 + r * r) % 37
    return GOLD[key % 2] if key < 6 else WINDOW[key % 4]


def elevation(m, wall, k):
    # West fronts have three tall framed window stacks. On the back,
    # two sets of recessed balconies flank a pale strip of small windows.
    n = wall.length
    half = n / 2
    rear = k == 2
    if rear:
        for sign in (-1, 1):
            wall.panel(half + sign * .261 * n, CLUB, n * .334, STEP - CLUB, LOBBY, .047)
    else:
        wall.panel(half, CLUB, n - 1.51, STEP - CLUB, SAND, .054)
    for i in range(0, 21, 1 if m.detail else 2):
        z = CLUB + i * STOREY
        h = STOREY if m.detail or i == 20 else STOREY * 2
        if rear:
            for sign in (-1, 1):
                x = half + sign * .261 * n
                if i < 18:
                    wall.panel(x, z + .18, n * .319, h - .27, pane(i, sign + 1, k), .11)
                    if m.detail:
                        wall.box(x, z, n * .335, 1.04, .24, "8d8377", .46)
                        wall.panel(x, z + .24, n * .325, .98, RAIL, .91)
                        wall.panel(x, z + 1.16, n * .325, .094, FRAME, 1)
                        wall.panel(x, z + .22, .19, h - .27, CORE, .21)
                    else:
                        wall.panel(x, z, n * .335, 1.42, RAIL, .39)
                else:
                    wall.panel(x, z + .36, n * .295, h - .63, pane(i, sign, 5), .14)
                    if m.detail:
                        for j in (-1, 0, 1):
                            wall.panel(x + j * n * .073, z + .34, .18, h - .55, POST, .19)
                wall.panel(half + sign * 1.39, z + .81, 1.36, h - 1.44, pane(i, sign, 1), .12)
        else:
            for j, x in enumerate((.137, .314, .5, .686, .863)):
                w = n * (.162 if j in (0, 4) else .144)
                wall.panel(n * x, z + .37, w, h - .66, pane(i, j, k), .15)
                if m.detail:
                    for dx in (-1, 1):
                        wall.panel(n * x + dx * w * .166, z + .34, .12, h - .58, "49585a", .23)
                    if 0 < j < 4:
                        wall.panel(n * x, z + .38, w, .83, RAIL, .41)
                    if j in (0, 4):
                        wall.panel(n * x, z + .93, w, .11, "566869", .28)
        if m.detail and not rear:
            wall.panel(half, z, n - 1.27, .22, LIGHT, .25)
    if not rear:
        for t in (.237, .405, .595, .763):
            wall.box(n * t, CLUB, .58, .89, STEP - CLUB - .12, FRAME, .39)
        wall.box(half, STEP - .87, n * .538, 1, .85, FRAME, .45)
    else:
        for t in (.094, .427, .573, .906):
            wall.box(n * t, CLUB, .32, 1.11, STEP - CLUB - 3 * STOREY, FIN, .48)
        wall.box(half, STEP - 3 * STOREY - .46, n * .814, 1.13, .52, FIN, .48)
    wall.box(half, STEP - .23, n, .74, .57, LIGHT, .28)


def short_side(m, wall, k):
    n = wall.length
    dark = .81 if k == 1 else .19
    mid = n * (1 - dark)
    wall.panel(mid, CLUB, n * .329, STEP - CLUB, CORE, .047)
    for j in range(0, 21, 1 if m.detail else 2):
        z = CLUB + j * STOREY
        h = STOREY if m.detail or j == 20 else STOREY * 2
        wall.panel(mid, z + .3, n * .31, h - .36, pane(j, k, 7), .116)
        wall.panel(n / 2, z + .56, n * .12, h - .84, pane(j, k, 12), .11)
        wall.panel(n * dark, z + 1.06, 1.51, h - 1.67, pane(j, k, 19), .11)
        if m.detail:
            wall.box(mid, z, n * .34, 1.02, .25, SAND, .39)
            wall.panel(mid, z + .24, n * .331, .96, RAIL, .86)
            wall.panel(mid, z + 1.17, n * .335, .11, FIN, .94)
            wall.panel(n / 2, z + .56, .16, h - .8, "343b3b", .17)
        else:
            wall.panel(mid, z, n * .33, 1.2, RAIL, .33)


def residences(m, x, y, w, d):
    foot = rectangle(x, y, w, d)
    m.prism(foot, CLUB, STEP, SHELL, SAND)
    for k, wall in enumerate(m.walls(foot)):
        if k in (0, 2):
            elevation(m, wall, k)
        else:
            short_side(m, wall, k)
    # A continuous top slab sails over the inset penthouses. At its four
    # corners the full-height cheek walls stop short of the balcony edges.
    top = rectangle(x, y, w * .723, d * .685)
    m.prism(top, STEP, CROWN, LIGHT, False)
    for k, wall in enumerate(m.walls(top)):
        n = wall.length
        bays = 5 if k in (0, 2) else 3
        for j in range(2):
            z = STEP + j * STOREY
            for i in range(bays):
                wall.panel(n * (i + .5) / bays, z + .34, n / bays - .56, STOREY - .55,
                           pane(j + 21, i, k), .09)
                if m.detail:
                    wall.panel(n * (i + .5) / bays, z + .34, .13, STOREY - .55, POST, .16)
        if k in (0, 2):
            wall.box(n / 2, STEP + .21, n + 6.92, .2, 1.06, RAIL, d * .14)
    for sx in (-1, 1):
        for sy in (-1, 1):
            px = x + sx * (w / 2 - .45)
            py = y + sy * (d / 2 - 1.72)
            m.box(px, py, CLUB, 1.42, 4.21, CROWN - CLUB, FIN)
            if m.detail:
                m.box(px + sx * .731, py + sy * .54, STEP + 1.46, .081, 1.17, 3.82, CORE)
                m.box(px + sx * .04, py + sy * 2.11, CLUB, 1.19, .16, STEP - CLUB, SAND)
    m.box(x, y, CROWN, w + 1.32, d + 1.26, 1.04, FIN, top="a7a39b")
    m.box(x, y + 1.65, CROWN + 1.01, 10.3, 5.49, .84, "7a7773", top="bdb9b2")
    if m.detail:
        for i in (-1, 1):
            for j in (-1, 1):
                m.column(x + i * 7.12, y + j * 1.48, CROWN + 1.04, 1.17, .39, "646363", 10)
                m.box(x + i * w * .47, y + j * d * .48, CROWN + 1.04, .25, .25, .63, FIN)
                m.box(x + i * w * .47, y + j * d * .48, CROWN + 1.67, .26, .26, .18, lit("ff7454"))


def podium(m):
    ring = PLACE["replace"][0]
    m.prism(ring, 0, CLUB - .48, "8e8073", False)
    m.prism(ring, CLUB - .48, CLUB, LIGHT, "c1b6a6")
    # The club presents a stone retaining wall to the avenue. Arrival is
    # recessed behind the bevel and the parking bays open on the return.
    for k, wall in enumerate(m.walls(ring)):
        n = wall.length
        if k == 0:
            wall.panel(n / 2, .41, n - .91, 4.42, "9d8b7a")
            wall.panel(4.79, .12, 6.42, 4.15, "272a28", .12)
            wall.box(4.79, 4.17, 7.72, 1.24, .44, SAND, .43)
            if m.detail:
                for j in range(12):
                    wall.box(11.2 + j * 4.81, .17, .48, .43, 4.81, "897a6d", .14)
            wall.box(n / 2, CLUB, n, .22, 1.03, RAIL, -.3)
        elif k in (1, 2, 3, 5):
            wall.panel(n / 2, .27, n - .75, 4.94, LOBBY)
            wall.box(n / 2, 4.81, n + .35, 1.25, .29, SAND, .56)
            count = round(n / 3.12)
            if m.detail:
                for j in range(count):
                    wall.box(n * (j + .5) / count, .04, .31, .5, 5.19, SHELL, .23)
            if k == 2:
                wall.panel(.49 * n, .31, 4.68, 4.17, warm("c5a878"), .13)
                wall.box(.49 * n, 4.46, 7.24, 1.92, .32, FIN, .83)
                m.light(*wall.pt(n * .49, 4.41, 1.17), 9.28, "ffc684")
            elif k == 5:
                for t in (.21, .79):
                    wall.panel(t * n, .27, 6.94, 4.64, warm("997954"), .11)
                    wall.box(t * n, 4.34, 11.81, 1.53, .44, CORE, .81)
                    m.light(*wall.pt(t * n, 4.26, .98), 9, "ffca87")
        elif k in (4, 7):
            wall.row(3, .39, 4.13, n * .25, "313234", out=.091)
            if m.detail:
                for i in range(5):
                    wall.panel(n / 2, 1.14 + i * .69, n * .96, .17, FIN, .15)


def pool(m):
    z = CLUB
    m.box(-25.1, -25.43, z, 26.5, 10.72, .17, LIGHT)
    m.box(-25.1, -25.43, z + .17, 25.29, 9.43, .06, water("5e9f9c"))
    m.box(7.25, -24.69, z, 18.42, 10.99, .21, "82915b")
    m.light(-24.31, -24.74, z + .31, 14, "69c3be")
    for x in (-5.52, 5.47, 13.82):
        for side in (-1, 1):
            m.box(x, -30.57 + side * 1.62, z, .28, .28, 3.59, FRAME)
    m.box(4.16, -30.57, z + 3.51, 20.92, 4.37, .42, SAND, top="ad9476")
    if m.detail:
        for j in range(23):
            m.box(-5.71 + j * .9, -30.57, z + 3.92, .21, 4.4, .16, FRAME)
        for j in range(8):
            x = -35.41 + j * 3.02
            m.box(x, -18.31, z, 1.57, 2.54, .29, FIN, top=LIGHT)
            m.box(x, -17.42, z + .29, 1.46, .73, .55, SAND)
        for x in (-7.7, -44.9):
            for y in (-21.2, -26.6):
                m.column(x, y, z, .08, 2.74, CORE, 6)
                m.column(x, y, z + 2.74, 1.82, .44, "e4d4b9", 8, .23)
    for x in (-46, -38, -31, -24, -17, -9, -2, 6, 14):
        m.box(x, -15.94, z, 3.3, 1.83, .62, SAND, top="76824d")
        m.tree(x, -15.94, z + .62, 5.26)
        if x in (-38, -24, -9, 6):
            m.light(x, -15.94, z + .74, 5.9, "ffda9c")
    if m.detail:
        for x in (-40, -30, -20, -10, 0, 10):
            m.box(x, -31.96 - (x + 40) * .022, z, 8.64, .77, .71, "63744c")


def build(m):
    podium(m)
    pool(m)
    residences(m, -26.73, .57, 33.21, 27.59)
    residences(m, 26.73, -.57, 31.72, 26.31)
