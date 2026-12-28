"""Torre Meridiano, Centro. Local −X looks onto Dr. Coss."""
from art import ashlar, glass, metal, room_window, warm, washed

SITE = [[-18.8, -11.1], [21, -11.1], [21, -14.2], [35, -14.2],
        [35, -1], [39, -1], [39, 12.6], [19, 12.6], [19, 11.1], [-18.8, 11.1]]
PLACE = dict(
    name="Torre Meridiano", at=[-100.3083045, 25.6690659], angle=-13.5,
    group="building", view=[6, 0, 37, 18.48, 64, 64], detail=135,
    replace=[SITE], anchor=[0, 0, 80.5],
    clear=[[[-19.6, -11.9], [20, -11.9], [20, -15], [36, -15], [36, -2], [39.8, -2], [39.8, 13.4], [18, 13.4], [18, 11.9], [-19.6, 11.9]]],
)
STONE = ashlar("d7c8b4")
SHADE = metal("363a41")
SPANDREL = metal("43566a")
FRAME = metal("869097")
BRONZE = metal("916950")
ROOF = "aba79d"


def garage(m):
    # Dr. Coss vestibule set behind the screen, with paired vehicle portals.
    m.box(1.6, 0, 0, 32.8, 21.8, 5.3, SHADE, bottom=False)
    lobby = m.wall((-14.8, 10.9), (-14.8, -10.9))
    for i in range(3):
        s = 3.9 + 7 * i
        lobby.panel(s, .15, 6.65, 3.7, warm("756452") if i == 1 else glass("18212a"))
        lobby.box(s, 3.92, 6.8, .25, .86, BRONZE, .1)
        lobby.panel(s, 4.15, 2.2, .19, warm("f2d399"), .26)
        m.column(-17.8, 7.0 - 7 * i, 0, .5, 5.35, STONE, n=10)
    for j in range(5):
        m.box(-18.4 + j * .7, 0, 0, .78, 4.1, (j + 1) * .18, STONE, bottom=False)
    m.box(0, 0, 5.3, 37.6, 22.2, 28.1, SHADE)
    m.box(0, 0, 5.15, 37.7, 22.3, .18, BRONZE)
    screen = m.wall((-18.8, 11.1), (-18.8, -11.1))
    for j in range(9):
        z = 5.7 + j * 3.05
        if m.detail:
            for r in range(4):
                screen.row(28, z + .59 * r, .36, .39, "0a0e15", .45, .08)
        else:
            screen.panel(11.1, z, 21.5, 1.93, "272d36", .08)
    # Offset service head on the back of the garage.
    rear = [(18, -11.1), (21, -11.1), (21, -14.2), (35, -14.2),
            (35, -1), (39, -1), (39, 12.6), (18, 12.6)]
    m.prism(rear, 0, 33.5, STONE, cap=ROOF)
    for wall in m.walls(rear)[1:6]:
        for j in range(9):
            wall.panel(wall.length / 2, 6 + 3 * j, wall.length * .78, 1.12, SHADE, .09)
        wall.box(wall.length / 2, 33.5, wall.length, .25, .66, STONE)
    for x in (24, 29):
        m.box(x, 4, 33.5, 3, 6, .66, FRAME, top=SHADE)


def offices(m):
    shell = [(-18.8, -10.85), (18.8, -10.85), (18.8, 10.85), (-18.8, 10.85)]
    m.prism(shell, 33.4, 77.7, SPANDREL, cap=ROOF)
    for i, wall in enumerate(m.walls(shell)):
        count = 8 if i % 2 else 14
        step = wall.length / count
        for j in range(11):
            sill = 33.85 + j * 3.94
            for k in range(count):
                s = (k + .5) * step
                pane = room_window("21374a", *wall.pt(s, sill))
                wall.panel(s, sill, step - .055, 3.22, pane, .07)
            if m.detail:
                wall.panel(wall.length / 2, sill - .18, wall.length, .11, FRAME, .09)
        if m.detail:
            for k in range(1, count):
                wall.panel(k * step, 33.6, .075, 43.7, FRAME, .11)
        wall.box(wall.length / 2, 77.7, wall.length, .42, .7, SHADE)
    # Pale, nested stone frames turn around the sides, leaving the west end glass.
    for side in (-1, 1):
        w = m.wall((-18.8, -11.1), (18.8, -11.1)) if side < 0 else m.wall((18.8, 11.1), (-18.8, 11.1))
        s = 9.4 if side < 0 else 28.2
        w.box(18.8, 0, 37.6, .45, 33.6, STONE, -.1)
        w.box(s, 0, 18.8, .62, 53.4, STONE, .04)
        w.box(s - 8 * side, 53.4, 2.8, .62, 3.3, STONE, .04)
        w.box(s, 56.7, 18.8, .62, 1.52, STONE, .04)
        for j in range(9):
            w.panel(s, 6.2 + 3.02 * j, 11.6, 1.08, SHADE, .4)
            w.panel(s - side * 17, 6.2 + 3.02 * j, 10.8, 1.08, SHADE, .23)
        w.panel(s, 32.7, 11.5, 19.5, glass("283947"), .42)
        for j in range(5):
            w.panel(s, 35 + 3.85 * j, 11.58, .87, STONE, .48)
        w.panel(s + side * 8.7, .4, .68, 32, washed("e1c592"), .4)
    m.box(1, 1, 77.7, 14.5, 8.3, 2.8, FRAME, top="b6b7ae")
    for x in (-11, 12):
        m.box(x, 3, 77.7, 4, 7, 1.4, SHADE, top=FRAME)
        if m.detail:
            for y in (1.6, 4.5):
                m.column(x, y, 79.1, 1.22, .3, SHADE, 10)


def build(m):
    garage(m)
    offices(m)
