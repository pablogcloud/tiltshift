"""Altus Residencial, south tower · San Pedro Garza García."""
from art import glass, room_window, warm

BASE = [(-12.7, -17.8), (5.53, -17.8), (14.1, -4.7), (14.1, 12.5),
        (-12.7, 17.1)]
PLACE = dict(
    name="Altus Residencial · Torre Sur",
    at=[-100.32365958, 25.64843167],
    angle=-20,
    group="building",
    view=[0, 0, 22, 19.12, 54, -11],
    detail=67,
    replace=[BASE],
    clear=[[[-13.9, -19], [6.3, -19], [15.3, -5], [15.3, 13.5], [-13.9, 18.5]]],
    anchor=[1, 3, 46.6],
)

STEP = 3.53
COUNT = 10
DECK = 9.4
ROOF = DECK + STEP * COUNT
BODY = [(-11.6, -14.8), (4.23, -14.8), (4.23, -11.43), (9, -11.43),
        (9, -5.5), (13.3, -5.5), (13.3, 11.94), (-12.1, 15.64),
        (-12.1, 4.21), (-10.1, 4.21), (-10.1, -9), (-11.6, -9)]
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
    for w in m.walls(BASE):
        for j in range(int(w.length / 3)):
            w.panel(1.52 + j * 3, 6.36, 2.5, 1.12, DARK)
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
    for w in (walls[i] for i in (1, 3, 4, 5, 6, 9, 11)):
        small_windows(m, w)
    for s in (4.07, 11.76):
        gallery(m, walls[0], s, 6.85)
    gallery(m, walls[2], 2.38, 4.35)
    gallery(m, walls[7], 6.34, 4.77)
    for i in (5, 9):
        w = walls[i]
        w.panel(w.length / 2, DECK, 1.53, ROOF - DECK, WATER, .19)
        for j in range(COUNT):
            w.panel(w.length / 2, DECK + STEP * j, 1.6, .26, FIN, .23)
    m.box(-1, 3.6, ROOF, 11.2, 7.2, 1.9, "b7b8ab", top=PALE)
    if m.detail:
        for x in (-6, 8):
            m.box(x, 7, ROOF, 2.72, 3.61, 1.16, FRAME, top="c1c3b9")
        for w in walls:
            w.box(w.length / 2, ROOF, w.length, .2, .46, FIN)
