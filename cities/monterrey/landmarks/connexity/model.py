"""Connexity, Monterrey, Nuevo León."""
from art import curtain, glass, metal, rectangle


PLACE = dict(
    name="Connexity",
    at=[-100.3035335, 25.6299622],
    angle=70,
    group="building",
    view=[1, 4, 39, 18.12, 54, -43],
    detail=90,
    replace=[rectangle(2.5, 8.0, 45, 36)],
    clear=[[(-21, -11), (26, -11), (26, 27), (-21, 27)]],
    anchor=[0, 0, 90.2],
)


STONE = "b4ad9e"
WALL = "66564e"
RIM = "ded7c9"
DARK = metal("3e4144")
PANE = curtain("45606b")


def build(m):
    # The garage steps back from the office block at the entrance.
    m.box(3.5, 8, 0, 42.5, 35, 12, DARK)
    m.box(-18.7, 7, 0, 1.95, 24, 5.2, glass("45545a"))
    for z in (4.8, 8.2, 11.5):
        m.box(2.5, 8, z, 45, 36, 0.5, STONE)
    for x in (-16, -7, 2, 11, 20):
        m.box(x, -9.2, 0, 1, 1.6, 11.5, STONE)
    m.box(2.5, 8, 12, 44.4, 35.4, 24.5, PANE)
    m.box(2.5, 8, 36.5, 44.8, 35.8, 0.6, RIM, top="aca397")
    for z in (16, 20, 24, 28, 32, 36):
        m.box(2.5, 8, z, 44.6, 35.6, 0.28, DARK)
    for x in (-18.7, 23.6):
        m.box(x, 19.5, 12, 2.6, 12.9, 25.6, WALL)
    if m.detail:
        for i in range(23):
            m.box(-19.3 + 1.98 * i, -9.77, 12, 0.1, 0.19, 24.4, DARK)
        for i in range(18):
            m.box(-19.79, -9 + 1.98 * i, 12, 0.19, 0.1, 24.4, DARK)
    # T-shaped upper volume and recessed corner common room.
    m.box(3, 8.5, 37.1, 11.5, 8.6, 52.8, WALL, top="a39b8f")
    m.box(-2.6, -1.9, 37.1, 31.6, 12.8, 5.8, PANE)
    m.box(15.4, 0, 37.1, 4.4, 8.8, 5.8, glass("86534b"))
    m.box(18.5, -7, 37.1, 0.65, 0.65, 5.8, STONE)
    m.light(15, -5, 40, 8, "ff4f38")
    m.box(-0.6, -1.65, 42.9, 35.4, 11.9, 45.0, curtain("526469"))
    for x in (-19.1, 18.2):
        m.box(x, 3.3, 37.1, 1.4, 3.9, 53.1, WALL)
    for i in range(16):
        z = 42.9 + 3 * i
        m.box(-0.5, -2, z, 38.2, 14, 0.3, RIM)
        if m.detail:
            m.box(-0.5, -8.85, z + 0.3, 37.8, 0.1, 0.8, glass("71858a"))
            for x in (-19.4, 18.4):
                m.box(x, -3.8, z + 0.3, 0.1, 10, 0.8, glass("71858a"))
    for x in (-12, -4, 4, 12):
        m.box(x, -8.2, 42.9, 0.27, 1.5, 45.2, STONE)
    if m.detail:
        for x in range(-17, 18, 2):
            m.box(x, -7.65, 43, 0.11, 0.19, 44.8, DARK)
        for y in (4, 9, 14):
            m.box(-19.7, y, 0, 0.5, 0.6, 4.8, RIM)
    m.box(-5, 0, 88.2, 8, 5, 1.5, STONE, top="888984")
    m.light(-19.9, 6.5, 3.7, 7, "ffdfae")
