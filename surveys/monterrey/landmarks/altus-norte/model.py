"""Altus Residencial, north tower · San Pedro Garza García."""
from art import glass, room_window, warm

BASE = [(-10, -15.9), (11, -15.9), (12, 1), (16.4, 2.7),
        (16.4, 13.2), (-14.1, 13.2), (-14.1, 2.2), (-10, .5)]
PLACE = dict(
    name="Altus Residencial · Torre Norte",
    at=[-100.3237024, 25.6489823],
    angle=-26,
    group="building",
    view=[1, -1, 30, 19, 59, 58],
    detail=72,
    replace=[BASE],
    clear=[[[-11.2, -17], [12.2, -17], [13.1, 0.3], [17.6, 2], [17.6, 14.4], [-15.3, 14.4], [-15.3, 1.4], [-11.2, -0.4]]],
    anchor=[1, 6, 62.1],
)

STEP = 3.35
COUNT = 16
DECK = 6.6
ROOF = DECK + STEP * COUNT
BODY = [(-8.4, -12.7), (10.4, -12.7), (10.4, 2.2), (15.6, 2.2),
        (15.6, 12.6), (-13.5, 12.6), (-13.5, 2.2), (-8.4, 2.2)]
PALE = "dfddd4"
FIN = "f3eee1"
FRAME = "647173"
WATER = glass("79aba5")
DARK = glass("394d54")


def base(m):
    m.prism(BASE, 0, DECK, "a59e92", "c7c1b3")
    wall = m.wall(*BASE[:2])
    for j in range(5):
        s = wall.length * (.1 + .2 * j)
        wall.panel(s, .35, 3.61, 3.96, DARK)
        if m.detail:
            wall.panel(s, .41, .11, 3.81, FRAME, .11)
            wall.panel(s, 3.55, 3.59, .08, FRAME, .11)
    wall.panel(wall.length / 2, .06, 3.13, 3.2, warm("a08e76"), .17)
    wall.box(wall.length / 2, 4.34, 8, 1.71, .25, PALE, .85)
    m.light(*wall.pt(wall.length / 2, 4, 1.22), 3.58, "f5d8ac")


def gallery(m, w, center, width):
    w.panel(center, DECK, width, ROOF - DECK, DARK)
    w.box(center, ROOF, width + .76, 3.13, .31, FIN, 1.42)
    for i in range(COUNT):
        z = DECK + i * STEP
        w.box(center, z, width, 2, .25, PALE, .99)
        w.panel(center, z + .24, width - .14, 1.02, WATER, 1.93)
        if m.detail:
            w.panel(center, z + 1.26, width, .073, FRAME, 1.97)
            for j in (-1, 0, 1):
                s = center + width * j / 3
                w.panel(s, z + .29, width / 3 - .16, 2.64,
                        room_window("486365", *w.pt(s, z)), .17)
                w.panel(s, z + .22, .058, 1.03, FRAME, 1.97)


def small_windows(m, w):
    n = max(1, int(w.length / 3.75))
    for j in range(n):
        s = (j + .5) * w.length / n
        if not m.detail:
            w.panel(s, DECK + .8, 1.11, ROOF - DECK - 1.7, glass("879998"))
            continue
        for i in range(COUNT):
            z = DECK + i * STEP
            width = 1.98 if j % 2 else 1.17
            w.panel(s, z + 1.02, width, 1.12,
                    room_window("587271", *w.pt(s, z)))
            w.panel(s, z + 1.02, .088, 1.12, FIN, .13)


def build(m):
    base(m)
    m.prism(BODY, DECK, ROOF, PALE, "999c91")
    walls = m.walls(BODY)
    for w in (walls[i] for i in (1, 3, 4, 5, 7)):
        small_windows(m, w)
    for s in (5.06, 13.74):
        gallery(m, walls[0], s, 7.85)
    for i in (2, 6):
        gallery(m, walls[i], walls[i].length / 2, 4.29)
    for i in (1, 7):
        w = walls[i]
        w.panel(w.length / 2, DECK, 1.53, ROOF - DECK, WATER, .19)
        for j in range(COUNT):
            w.panel(w.length / 2, DECK + STEP * j, 1.6, .26, FIN, .23)
    m.box(1, 6.6, ROOF, 9.5, 6.4, 1.9, "b7b8ab", top=PALE)
    if m.detail:
        for x in (-6, 8):
            m.box(x, 7, ROOF, 2.72, 3.61, 1.16, FRAME, top="c1c3b9")
        for w in walls:
            w.box(w.length / 2, ROOF, w.length, .2, .46, FIN)
