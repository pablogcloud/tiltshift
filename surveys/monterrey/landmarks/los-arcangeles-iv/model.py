"""Los Arcángeles IV, San Alberto, San Pedro Garza García."""
from art import glass, room_window, warm

DECK = [[-26, -15], [23, -15], [23, 6], [11, 14], [10, 21],
        [-10, 21], [-11, 15], [-26, 5]]
PLACE = dict(
    name="Los Arcángeles Torre IV",
    at=[-100.3422863, 25.6604982],
    angle=-40,
    group="building",
    view=[0, 0, 35, 18.82, 58, 12],
    detail=74,
    replace=[DECK],
    clear=[[[-27, -16], [24, -16], [24, 6.6], [12, 14.6], [11, 22], [-11, 22], [-12, 15.6], [-27, 5.6]]],
    anchor=[0, 1, 72],
)

PINK = "c58b70"
PALE = "e5d8c4"
LIP = "f1e5cc"
SHADE = "5d5149"
GLAZE = glass("423f39")
BASE = 9.4
STEP = 3.08
ROOF = BASE + 19 * STEP


def terrace(m):
    m.prism(DECK, 0, BASE, "b4a58e", "999082")
    front = m.wall(DECK[0], DECK[1])
    front.panel(24.5, .07, 48.8, 8.65, "d1c2aa")
    front.box(24.5, 8.85, 49, .52, .55, SHADE, .21)
    for s, width in [(6.3, 6.9), (43.6, 3.5)]:
        front.panel(s, .03, width, 3.78, "423c36", .09)
        front.box(s, 3.8, width + .76, 1.35, .24, PALE, .65)
        front.panel(s, 3.42, width - .42, .16, warm("e2c596"), .21)
        m.light(*front.pt(s, 3.36, .91), 4, "e0b480")
        if m.detail:
            for j in range(13):
                front.panel(s, .19 + .23 * j, width - .18, .085, "6b6056", .17)
    if m.detail:
        for s in range(12, 41, 4):
            front.panel(s, .13, .046, 8.68, "a28e7c", .09)
        for side in (1, 7):
            wall = m.walls(DECK)[side]
            for z in (2.2, 5.4):
                for j in range(5):
                    wall.panel(4 + 3 * j, z, 2.33, .94, SHADE)


def balconies(m):
    # A continuous pink frame flanks two recessed loggias, with a
    # shallower single band across the penthouse.
    m.box(0, -11.3, BASE, 18.8, 3.4, ROOF - BASE + .72, PINK)
    front = m.wall((-9.4, -13), (9.4, -13))
    for side in (-1, 1):
        s = 9.4 + side * 3.85
        front.panel(s, BASE, 7.14, 18 * STEP, GLAZE)
        for i in range(18):
            z = BASE + i * STEP
            if m.detail:
                for j in (-1, 0, 1):
                    x = s + j * 2.34
                    front.panel(x, z + .24, 2.22, 2.65,
                                room_window("534e41", x, -13, z), .09)
                front.box(s, z, 7.25, 1.12, .21, LIP, .56)
                front.panel(s, z + .21, 7.16, .83, glass("656252"), 1.04)
                front.panel(s, z + 1.04, 7.17, .064, SHADE, 1.07)
            else:
                front.panel(s, z, 7.27, .33, LIP, .12)
    front.panel(9.4, ROOF - 2.85, 14.82, 1.83, GLAZE)
    front.box(9.4, ROOF - .92, 16.7, 1.75, .28, PALE, .85)


def returns(m):
    m.box(0, -2, BASE, 36, 17, ROOF - BASE - .43, PALE, top="968f82")
    m.box(0, 13, BASE, 17.8, 13, ROOF - BASE - .43, PALE, top="968f82")
    for side in (-1, 1):
        x = side * 16.3
        m.box(x, -9.45, BASE, 3.52, 4.22, ROOF - BASE - .6, GLAZE)
        m.box(side * 13.9, -9.84, ROOF - .62, 9.15, 6.18, .38, LIP)
        for i in range(19):
            z = BASE + i * STEP
            if m.detail:
                m.box(x, -9.85, z, 3.96, 4.48, .17, SHADE)
            else:
                m.wall((-18, -11.57), (18, -11.57)).panel(18 + x, z, 3.5, .24, PALE)
            m.wall((-18, -10.5), (18, -10.5)).panel(18 + side * 11.86,
                z + .69, 4.49, 1.86, room_window("544f45", side * 11, -10, z))
    walls = m.walls([(-18, -7), (18, -7), (18, 6.5), (8.9, 6.5),
                     (8.9, 19.5), (-8.9, 19.5), (-8.9, 6.5), (-18, 6.5)])
    for w in walls[1:]:
        count = round(w.length / 3)
        for j in range(count):
            s = (j + .5) * w.length / count
            if not m.detail:
                w.panel(s, BASE + .7, 1.43, 56.42, glass("756d61"))
                continue
            for i in range(19):
                z = BASE + i * STEP
                w.panel(s, z + .67, 1.24 if j % 2 else 1.72, 1.76,
                        room_window("564e46", *w.pt(s, z)))


def build(m):
    terrace(m)
    returns(m)
    balconies(m)
    m.box(0, 1, ROOF - .43, 11.43, 8.6, 4.5, PINK, top="a29586")
    if m.detail:
        for x in (-5, 5):
            m.box(x, 13, ROOF - .43, 3.22, 3.55, 1.43, "857b6b", top="cac2b1")
        for x in (-8.29, 8.29):
            m.box(x, 13, ROOF - .43, .25, 13, .64, PALE)
        for x in (-3, 1, 3):
            m.column(x, 1.91, ROOF + 4.07, .085, 1.32, "7e7469", 5)
